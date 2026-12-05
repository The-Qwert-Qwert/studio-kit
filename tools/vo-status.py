#!/usr/bin/env python3
"""Rebuild a chapter voice-over manifest from the wav files that exist.

Why this exists: tools/tts.py rewrites manifest.json from the lines passed to it,
so a chapter built across several days of quota would end up with a manifest that
only describes the last day. This script walks script.json, finds which lines
already have audio (chapter folder first, then the older slice folder), and
writes one complete manifest plus a per-episode report.

It never writes audio and never calls the API.

    python3 tools/vo-status.py --script projects/ep01/script.json \
        --audio projects/ep01/audio
"""
import argparse
import json
import os

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--slice-audio", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    script = load(args.script)
    episodes = script["episodes"]
    out = args.out or os.path.join(args.audio, "manifest.json")

    entries, missing = [], []
    for ep in episodes:
        for line in ep["lines"]:
            lid = line["id"]
            wav = os.path.join(args.audio, f"{lid}.wav")
            if not os.path.exists(wav) and args.slice_audio:
                alt = os.path.join(args.slice_audio, f"{lid}.wav")
                if os.path.exists(alt):
                    wav = alt
            env_p = wav[:-4] + ".env.json"
            if not os.path.exists(wav) or not os.path.exists(env_p):
                missing.append((ep["episode"], lid))
                continue
            env = load(env_p)
            dur = env["duration_sec"]
            words = len(line["text"].split())
            entries.append({
                "id": lid,
                "episode": ep["episode"],
                "role": line["speaker"],
                "text": line["text"],
                "duration_sec": round(dur, 2),
                "words": words,
                "wpm": round(words / dur * 60, 1) if dur else None,
                "chars": len(line["text"]),
                "wav": os.path.relpath(wav, os.path.dirname(os.path.abspath(out))),
            })

    total = sum(e["duration_sec"] for e in entries)
    words = sum(e["words"] for e in entries)
    manifest = {
        "voice": load(os.path.join(os.path.dirname(__file__), "voice.config.json"))["voice"],
        "engine": "gemini-3.8-flash-tts",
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
        rows = [e for e in entries if e["episode"] == ep["episode"]]
        sec = sum(r["duration_sec"] for r in rows)
        w = sum(r["words"] for r in rows)
        left = [lid for (e2, lid) in missing if e2 == ep["episode"]]
        print(f"{ep['episode']} \"{ep['title']}\": {len(rows)}/{len(ep['lines'])} lines, "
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
