#!/usr/bin/env python3
"""Rebuild a chapter voice-over manifest from the wav files that exist.

It never writes audio and never calls the API.

    python3 tools/vo-status.py --script projects/ep01/script.json \
        --audio projects/ep01/audio
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--slice-audio", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--config", default=os.path.join(HERE, "voice.config.json"))
    args = ap.parse_args()

    script = load(args.script)
    episodes = script.get("episodes") or [{"episode": "ep01", "title": "", "lines": script.get("lines", [])}]
    out = args.out or os.path.join(args.audio, "manifest.json")

    voice_cfg = load(args.config) if os.path.exists(args.config) else {}
    voice_name = voice_cfg.get("voice", "<unlocked>")
    engine_name = voice_cfg.get("engine", "<unlocked>")

    entries, missing = [], []
    for ep in episodes:
        ep_id = ep.get("episode") or ep.get("id") or "ep01"
        for line in ep.get("lines") or []:
            lid = line["id"]
            wav = os.path.join(args.audio, f"{lid}.wav")
            if not os.path.exists(wav) and args.slice_audio:
                alt = os.path.join(args.slice_audio, f"{lid}.wav")
                if os.path.exists(alt):
                    wav = alt
            env_p = wav[:-4] + ".env.json"
            if not os.path.exists(wav) or not os.path.exists(env_p):
                missing.append((ep_id, lid))
                continue
            env = load(env_p)
            dur = env["duration_sec"]
            words = len(line["text"].split())
            rel_wav = os.path.relpath(wav, os.path.dirname(os.path.abspath(out))).replace("\\", "/")
            entries.append({
                "id": lid,
                "episode": ep_id,
                "role": line["speaker"],
                "text": line["text"],
                "duration_sec": round(dur, 2),
                "words": words,
                "wpm": round(words / dur * 60, 1) if dur else None,
                "chars": len(line["text"]),
                "wav": rel_wav,
            })

    total = sum(e["duration_sec"] for e in entries)
    words = sum(e["words"] for e in entries)
    manifest = {
        "voice": voice_name,
        "engine": engine_name,
        "lines": entries,
        "total_speech_sec": round(total, 2),
        "total_words": words,
        "episode_wpm": round(words / total * 60, 1) if total else None,
        "done": len(entries),
        "remaining": len(missing),
    }
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"{len(entries)} done | {len(missing)} remaining | {total:.2f}s total, {words} words, "
          f"{manifest['episode_wpm']} wpm\n")
    for ep in episodes:
        ep_id = ep.get("episode") or ep.get("id") or "ep01"
        title = ep.get("title", "")
        rows = [e for e in entries if e["episode"] == ep_id]
        sec = sum(r["duration_sec"] for r in rows)
        w = sum(r["words"] for r in rows)
        left = [lid for (e2, lid) in missing if e2 == ep_id]
        label = f'{ep_id} "{title}"' if title else ep_id
        print(f"{label}: {len(rows)}/{len(ep.get('lines') or [])} lines, "
              f"{sec:.2f}s measured, {w} words"
              + (f", pending {','.join(left)}" if left else ""))
    off = [e for e in entries if e["wpm"] and abs(e["wpm"] - 101) > 15]
    print("\nlines more than 15 wpm away from the 101 wpm target:")
    if not off:
        print("  none")
    for e in off:
        print(f"  {e['id']} {e['wpm']} wpm ({e['duration_sec']}s, {e['words']} words): {e['text'][:60]}")
    print(f"\nmanifest: {out}")


if __name__ == "__main__":
    main()