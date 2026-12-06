#!/usr/bin/env python3
"""Batch voice-over for a studio series.

Reads a script.json, speaks every line with the locked voice, normalises
loudness, writes an RMS envelope per line for the mouth animation, and records
a cache key so a later config change can never silently re-perform a line.

    GEMINI_API_KEY="..." python3 tools/tts.py \
        --script projects/ep01/script.json \
        --out projects/ep01/audio \
        --target-sec 30

Supports both canonical chapter/episode script.json (`episodes[].lines`) and
flat `{"lines": [...]}`. Pass `--episode ep01` to process one episode from a
multi-episode script.json.
"""

import argparse
import array
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave

FRAME_MS = 20
HERE = os.path.dirname(os.path.abspath(__file__))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def sha1(*parts):
    h = hashlib.sha1()
    for p in parts:
        h.update(str(p).encode("utf-8"))
        h.update(b"\x1f")
    return h.hexdigest()


def load_json(path):
    if not os.path.exists(path):
        die(f"missing file: {path}")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def extract_lines(script, episode_filter=None):
    if isinstance(script, list):
        return script
    if isinstance(script, dict):
        if "episodes" in script:
            lines = []
            for ep in script.get("episodes") or []:
                ep_id = ep.get("episode") or ep.get("id")
                if episode_filter and ep_id != episode_filter:
                    continue
                for line in ep.get("lines") or []:
                    lines.append(line)
            if episode_filter and not lines:
                die(f"episode '{episode_filter}' not found or has no lines")
            return lines
        if "lines" in script:
            return script["lines"]
    return []


def role_for(cfg, name):
    """Resolve a script speaker to {voice, style, pitch, gain_db}."""
    roles = cfg["roles"]
    fb = cfg.get("fallback_role") or next(iter(roles))
    if name not in roles:
        print(f"  warn: speaker '{name}' is not a role; using '{fb}'")
        name = fb
    merged = dict(cfg["base"])
    merged.update({k: v for k, v in roles.get(name, {}).items() if v is not None})
    return name, merged


def synth(text, style, voice, model, endpoint, key, retries=4):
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
    data = json.dumps(body).encode("utf-8")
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
    return audio


def normalise(src, dst, loud, pitch=1.0, gain_db=0.0):
    """Loudness first, then the role's relative gain, so the gain survives."""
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
    return {"frame_ms": frame_ms, "duration_sec": round(n / rate, 3),
            "rms": [round(v, 4) for v in out]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--episode", default=None,
                    help="filter a single episode id (e.g. ep01) from a chapter script.json")
    ap.add_argument("--config", default=os.path.join(HERE, "voice.config.json"))
    ap.add_argument("--force", action="store_true",
                    help="re-perform every line (changes the performance; use sparingly)")
    ap.add_argument("--rebuild-stale", action="store_true",
                    help="re-perform lines whose text, voice, style or pitch changed")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--target-sec", type=float, default=None,
                    help="episode runtime in seconds, only for the coverage report")
    args = ap.parse_args()

    if not os.path.exists(args.config):
        die(f"{args.config} not found; copy tools/voice.config.template.json, pick a voice, and lock it")

    cfg = load_json(args.config)
    if not cfg.get("locked"):
        die("voice.config.json is not marked locked; refusing to build a voice-over on an unlocked voice")

    script = load_json(args.script)
    lines = extract_lines(script, args.episode)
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
        role_name, role = role_for(cfg, l.get("speaker", ""))
        key = sha1(role.get("voice", cfg["voice"]), role["style"],
                   role.get("pitch", 1.0), l["text"])
        wav = os.path.join(args.out, f"{l['id']}.wav")
        exists = os.path.exists(wav)
        old_key = prev.get(l["id"], {}).get("cache_key")
        stale = bool(exists and old_key and old_key != key)
        unverified = bool(exists and not old_key)
        perform = args.force or not exists or (stale and args.rebuild_stale)
        plan.append({**l, "role_name": role_name, "role": role, "cache_key": key,
                     "exists": exists, "stale": stale, "unverified": unverified,
                     "perform": perform})

    n_unverified = sum(1 for p in plan if p["unverified"])
    if n_unverified:
        print(f"  warn: {n_unverified} line(s) have audio but no cache key (built before the "
              f"manifest existed). Assuming they match the current config; --force re-performs them.")
    n_stale = sum(1 for p in plan if p["stale"] and not p["perform"])
    n_perform = sum(1 for p in plan if p["perform"])
    print(f"{len(plan)} lines | {n_perform} to perform | {len(plan) - n_perform - n_stale} cached | {n_stale} stale")
    if n_stale:
        print(f"  {n_stale} line(s) changed in the script or the voice config but already have audio.")
        print("  Keeping the existing performance. Re-perform them with --rebuild-stale.")
        print("  (The API is non-deterministic: re-performing a cached line changes how it sounds.)")
    if args.dry_run:
        for p in plan:
            if p["perform"]:
                print(f"  would perform {p['id']} ({p['role_name']})")
        return

    todo = [p for p in plan if p["perform"]]
    if todo:
        if not shutil.which("ffmpeg"):
            die("ffmpeg is required by tts.py to normalise WAV loudness/sample rate; install ffmpeg first")
        if not os.environ.get("GEMINI_API_KEY"):
            die("GEMINI_API_KEY is not set. Read it from the vault into the command's "
                "environment; never echo it.")

    interval = cfg["rate_limit"]["min_interval_sec"]
    last = 0.0
    for p in todo:
        gap = interval - (time.time() - last)
        if gap > 0:
            print(f"  rate limiter: waiting {gap:.0f}s")
            time.sleep(gap)
        role = p["role"]
        audio = synth(p["text"], role["style"], role.get("voice", cfg["voice"]),
                      cfg["engine"], cfg["endpoint"], os.environ["GEMINI_API_KEY"])
        raw = os.path.join(args.out, "raw", f"{p['id']}.wav")
        with open(raw, "wb") as f:
            f.write(audio)
        normalise(raw, os.path.join(args.out, f"{p['id']}.wav"), cfg["loudness"],
                  role.get("pitch", 1.0), role.get("gain_db", 0.0))
        last = time.time()
        print(f"  {p['id']} [{p['role_name']}]: {len(audio)} bytes")

    manifest = {"voice": cfg["voice"], "engine": cfg["engine"], "lines": []}
    for p in plan:
        wav = os.path.join(args.out, f"{p['id']}.wav")
        if not os.path.exists(wav):
            die(f"missing output for {p['id']}")
        env = envelope(wav)
        with open(os.path.join(args.out, f"{p['id']}.env.json"), "w", encoding="utf-8") as f:
            json.dump(env, f)
        words = len(p["text"].split())
        dur = env["duration_sec"]
        manifest["lines"].append({
            "id": p["id"],
            "role": p["role_name"],
            "text": p["text"],
            "duration_sec": dur,
            "words": words,
            "wpm": round(words / dur * 60, 1) if dur else None,
            "chars": len(p["text"]),
            "cache_key": p["cache_key"],
            "performed": p["perform"],
        })

    total = sum(x["duration_sec"] for x in manifest["lines"])
    words = sum(x["words"] for x in manifest["lines"])
    manifest["total_speech_sec"] = round(total, 2)
    manifest["total_words"] = words
    manifest["episode_wpm"] = round(words / total * 60, 1) if total else None
    if args.target_sec:
        manifest["coverage_of_target"] = round(total / args.target_sec, 3)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    by_role = {}
    for x in manifest["lines"]:
        r = by_role.setdefault(x["role"], {"lines": 0, "sec": 0.0, "words": 0})
        r["lines"] += 1
        r["sec"] += x["duration_sec"]
        r["words"] += x["words"]
    for r, v in by_role.items():
        wpm_str = f"{v['words'] / v['sec'] * 60:.0f} wpm" if v["sec"] else "n/a wpm"
        print(f"  {r}: {v['lines']} lines, {v['sec']:.1f}s, {v['words']} words, {wpm_str}")

    print(f"\n{words} words, {total:.1f}s of speech at {manifest['episode_wpm']} wpm")
    if args.target_sec:
        print(f"coverage of a {args.target_sec:.0f}s episode: "
              f"{manifest['coverage_of_target'] * 100:.0f}% "
              f"({'fits' if manifest['coverage_of_target'] <= 0.82 else 'TOO DENSE — trim lines or lengthen shots'})")
    print(f"manifest: {manifest_path}")


if __name__ == "__main__":
    main()