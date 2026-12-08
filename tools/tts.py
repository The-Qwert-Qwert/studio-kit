#!/usr/bin/env python3
"""Batch voice-over for a studio series (local TTS per D11, or cloud fallback).

Reads a script.json (chapter format with episodes[].lines matching
shared/script.schema.json, or flat {"lines": [...]}), speaks every line with
the locked voice, normalises loudness (-16 LUFS, 24 kHz mono), and writes
durations + cache keys so a line is never silently re-performed.

Usage:
    python3 tools/tts.py --script projects/ep01/script.json --out projects/ep01/audio
    python3 tools/tts.py --script projects/ch01/script.json --out projects/ch01/audio --episode ep01
"""

import argparse
import array
import base64
import hashlib
import json
import math
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave

FRAME_MS = 20
HERE = os.path.dirname(os.path.abspath(__file__))


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def sha1(*parts):
    h = hashlib.sha1()
    for p in parts:
        h.update(str(p).encode())
        h.update(b"\x1f")
    return h.hexdigest()


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def extract_lines(script, episode_filter=None):
    """Support both chapter scripts (episodes[].lines) and flat scripts."""
    if isinstance(script, list):
        return script
    if isinstance(script, dict) and isinstance(script.get("episodes"), list):
        collected = []
        available = []
        for ep in script["episodes"]:
            ep_id = ep.get("episode") or ep.get("id")
            available.append(ep_id)
            if episode_filter and ep_id != episode_filter:
                continue
            for line in ep.get("lines", []):
                item = dict(line)
                if ep_id and "episode" not in item:
                    item["episode"] = ep_id
                collected.append(item)
        if episode_filter and episode_filter not in available:
            die(f"episode '{episode_filter}' not found (available: {', '.join(map(str, available))})")
        return collected
    if isinstance(script, dict) and isinstance(script.get("lines"), list):
        return script["lines"]
    return []


def role_for(cfg, name):
    """Resolve a script speaker to {voice, style, pitch, gain_db}."""
    roles = cfg.get("roles") or {"narrator": {}}
    fb = cfg.get("fallback_role") or next(iter(roles))
    if name not in roles:
        print(f"  warn: speaker '{name}' is not a role; using '{fb}'")
        name = fb
    merged = dict(cfg["base"])
    merged.update({k: v for k, v in roles.get(name, {}).items() if v is not None})
    return name, merged


def synth_local_cmd(text, style, voice, cmd_template, raw_out):
    if not cmd_template:
        die("backend is 'local_cmd' but 'local_cmd' is empty in voice.config.json")
    parts = [
        part.format(text=text, style=style, voice=voice, out=raw_out)
        for part in shlex.split(cmd_template)
    ]
    subprocess.run(parts, check=True)
    if not os.path.exists(raw_out):
        die(f"local_cmd finished without writing {raw_out}")


def synth_gemini(text, style, voice, model, endpoint, key, raw_out, retries=4):
    body = {
        "model": model,
        "input": [{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": text,
                "annotations": [{"type": "speech_metadata", "style": style}],
            }],
        }],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }
    data = json.dumps(body).encode()
    payload = None
    for attempt in range(retries):
        req = urllib.request.Request(
            endpoint, data=data, method="POST",
            headers={"x-goog-api-key": key, "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                payload = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            raw = e.read().decode(errors="replace")
            m = re.search(r"retry in ([\d.]+)s", raw) or re.search(r'"retryDelay":\s*"(\d+)s"', raw)
            if e.code == 429 and attempt < retries - 1:
                time.sleep(float(m.group(1)) + 1 if m else 21)
                continue
            die(f"HTTP {e.code}: {raw[:300]}")
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            die(f"network: {e}")
    if payload is None:
        die("no response")

    audio = None
    for step in payload.get("steps", []):
        if step.get("type") != "model_output":
            continue
        for c in step.get("content", []):
            if c.get("type") == "audio" and c.get("data"):
                audio = base64.b64decode(c["data"])
    if not audio:
        die(f"no audio in response: {json.dumps(payload)[:300]}")
    with open(raw_out, "wb") as f:
        f.write(audio)


def normalise(src, dst, loud, pitch=1.0, gain_db=0.0):
    chain = []
    if abs(pitch - 1.0) > 1e-6:
        chain.append(f"rubberband=pitch={pitch:.5f}:formant=preserved")
    chain.append(f"loudnorm=I={loud['i']}:TP={loud['tp']}:LRA={loud['lra']}")
    if abs(gain_db) > 1e-6:
        chain.append(f"volume={gain_db}dB")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", src, "-ac", "1", "-ar", "24000",
         "-af", ",".join(chain), "-c:a", "pcm_s16le", dst],
        check=True,
    )


def envelope(wav_path, frame_ms=FRAME_MS):
    with wave.open(wav_path, "rb") as w:
        rate = w.getframerate()
        n = w.getnframes()
        raw = w.readframes(n)
    samples = array.array("h")
    samples.frombytes(raw)
    step = max(1, int(rate * frame_ms / 1000))
    out = []
    for i in range(0, len(samples), step):
        chunk = samples[i:i + step]
        if not chunk:
            break
        out.append((sum(float(s) * float(s) for s in chunk) / len(chunk)) ** 0.5 / 32768.0)
    peak = max(out) if out else 1.0
    if peak > 0:
        out = [v / peak for v in out]
    dur = round(n / rate, 3)
    return {
        "frame_ms": frame_ms,
        "duration_sec": dur,
        "frames_24fps": math.ceil(dur * 24),
        "rms": [round(v, 4) for v in out],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--episode", default=None, help="optional episode id (e.g. ep01)")
    ap.add_argument("--config", default=os.path.join(HERE, "voice.config.json"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--rebuild-stale", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--target-sec", type=float, default=None)
    args = ap.parse_args()

    cfg = load_json(args.config)
    if not cfg.get("locked"):
        die("voice.config.json is not marked locked; refusing to generate VO on an unlocked voice")

    backend = cfg.get("backend") or ("gemini" if "gemini" in cfg.get("engine", "").lower() else "local_cmd")

    script = load_json(args.script)
    lines = extract_lines(script, episode_filter=args.episode)
    if not isinstance(lines, list) or not lines:
        die("script has no lines")
    bad = [l for l in lines if not l.get("id") or not l.get("text")]
    if bad:
        die(f"{len(bad)} line(s) missing id or text")
    ids = [l["id"] for l in lines]
    if len(set(ids)) != len(ids):
        die("duplicate line ids")

    os.makedirs(args.out, exist_ok=True)
    os.makedirs(os.path.join(args.out, "raw"), exist_ok=True)

    manifest_path = os.path.join(args.out, "manifest.json")
    prev = {}
    if os.path.exists(manifest_path):
        prev = {x["id"]: x for x in load_json(manifest_path).get("lines", [])}

    plan = []
    for l in lines:
        role_name, role = role_for(cfg, l.get("speaker", "narrator"))
        key = sha1(cfg.get("engine", ""), role.get("voice", cfg["voice"]),
                   role["style"], role.get("pitch", 1.0), l["text"])
        wav = os.path.join(args.out, f"{l['id']}.wav")
        exists = os.path.exists(wav)
        old_key = prev.get(l["id"], {}).get("cache_key")
        stale = exists and old_key and old_key != key
        unverified = exists and not old_key
        perform = args.force or not exists or (stale and args.rebuild_stale)
        plan.append({**l, "role_name": role_name, "role": role, "cache_key": key,
                     "exists": exists, "stale": stale, "unverified": unverified,
                     "perform": perform})

    n_unverified = sum(1 for p in plan if p["unverified"])
    if n_unverified:
        print(f"  warn: {n_unverified} line(s) have audio without a cache key; assuming match.")
    n_stale = sum(1 for p in plan if p["stale"] and not p["perform"])
    n_perform = sum(1 for p in plan if p["perform"])
    print(f"{len(plan)} lines | {n_perform} to perform | {len(plan) - n_perform - n_stale} cached | {n_stale} stale")

    if args.dry_run:
        for p in plan:
            if p["perform"]:
                ep_tag = f" [{p['episode']}]" if p.get("episode") else ""
                print(f"  would perform {p['id']}{ep_tag} ({p['role_name']}, backend={backend})")
        return

    todo = [p for p in plan if p["perform"]]
    if todo:
        if not shutil.which("ffmpeg"):
            die("ffmpeg is required on PATH to normalise VO audio (-16 LUFS, 24 kHz mono)")
        if backend == "gemini" and not os.environ.get("GEMINI_API_KEY"):
            die("GEMINI_API_KEY is not set for gemini backend.")

    interval = cfg.get("rate_limit", {}).get("min_interval_sec", 0)
    last = 0.0
    for p in todo:
        if interval > 0 and last > 0:
            gap = interval - (time.time() - last)
            if gap > 0:
                print(f"  rate limiter: waiting {gap:.0f}s")
                time.sleep(gap)
        role = p["role"]
        voice = role.get("voice", cfg["voice"])
        raw = os.path.join(args.out, "raw", f"{p['id']}.wav")
        if backend == "local_cmd":
            synth_local_cmd(p["text"], role["style"], voice, cfg.get("local_cmd", ""), raw)
        elif backend == "gemini":
            synth_gemini(p["text"], role["style"], voice, cfg["engine"],
                         cfg["endpoint"], os.environ["GEMINI_API_KEY"], raw)
        else:
            die(f"unsupported backend '{backend}' (expected 'local_cmd' or 'gemini')")

        normalise(raw, os.path.join(args.out, f"{p['id']}.wav"), cfg["loudness"],
                  role.get("pitch", 1.0), role.get("gain_db", 0.0))
        last = time.time()
        print(f"  {p['id']} [{p['role_name']}]: {os.path.getsize(raw)} bytes")

    manifest = {"voice": cfg["voice"], "engine": cfg["engine"], "backend": backend, "lines": []}
    for p in plan:
        wav = os.path.join(args.out, f"{p['id']}.wav")
        if not os.path.exists(wav):
            die(f"missing output for {p['id']}")
        env = envelope(wav)
        with open(os.path.join(args.out, f"{p['id']}.env.json"), "w", encoding="utf-8") as f:
            json.dump(env, f)
        words = len(p["text"].split())
        dur = env["duration_sec"]
        entry = {
            "id": p["id"],
            "role": p["role_name"],
            "text": p["text"],
            "duration_sec": dur,
            "frames_24fps": env["frames_24fps"],
            "words": words,
            "wpm": round(words / dur * 60, 1) if dur else None,
            "chars": len(p["text"]),
            "cache_key": p["cache_key"],
            "performed": p["perform"],
        }
        if p.get("episode"):
            entry["episode"] = p["episode"]
        manifest["lines"].append(entry)

    total = round(sum(x["duration_sec"] for x in manifest["lines"]), 3)
    words = sum(x["words"] for x in manifest["lines"])
    manifest["total_speech_sec"] = total
    manifest["total_frames_24fps"] = math.ceil(total * 24)
    manifest["total_words"] = words
    manifest["episode_wpm"] = round(words / total * 60, 1) if total else None
    if args.target_sec:
        manifest["coverage_of_target"] = round(total / args.target_sec, 3)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"\n{words} words, {total:.3f}s ({manifest['total_frames_24fps']} frames @ 24fps) at {manifest['episode_wpm']} wpm")
    print(f"manifest: {manifest_path}")


if __name__ == "__main__":
    main()