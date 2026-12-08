#!/usr/bin/env python3
"""Rebuild a chapter voice-over manifest from the wav files that exist.

Walks script.json, finds which lines already have audio, and writes one
complete manifest with exact 3-decimal durations and ceiling-rounded 24 fps
frame counts. Never writes audio and never calls any TTS engine.

    python3 tools/vo-status.py --script projects/ep01/script.json --audio projects/ep01/audio
"""

import argparse
import json
import math
import os


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--config", default=os.path.join(os.path.dirname(__file__), "voice.config.json"))
    ap.add_argument("--slice-audio", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    script = load(args.script)
    episodes = script["episodes"]
    out = args.out or os.path.join(args.audio, "manifest.json")

    cfg = load(args.config) if os.path.exists(args.config) else {}
    target_wpm = cfg.get("target_wpm")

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
            dur = round(float(env["duration_sec"]), 3)
            words = len(line["text"].split())
            entries.append({
                "id": lid,
                "episode": ep["episode"],
                "role": line["speaker"],
                "text": line["text"],
                "duration_sec": dur,
                "frames_24fps": math.ceil(dur * 24),
                "words": words,
                "wpm": round(words / dur * 60, 1) if dur else None,
                "chars": len(line["text"]),
                "wav": os.path.relpath(wav, os.path.dirname(os.path.abspath(out))),
            })

    total = round(sum(e["duration_sec"] for e in entries), 3)
    words = sum(e["words"] for e in entries)
    manifest = {
        "voice": cfg.get("voice", "unlocked"),
        "engine": cfg.get("engine", "unset"),
        "lines": entries,
        "total_speech_sec": total,
        "total_frames_24fps": math.ceil(total * 24),
        "total_words": words,
        "episode_wpm": round(words / total * 60, 1) if total else None,
        "done": len(entries),
        "remaining": len(missing),
    }
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"{len(entries)} done | {len(missing)} remaining | {total:.3f}s "
          f"({manifest['total_frames_24fps']} frames @ 24fps), {words} words, {manifest['episode_wpm']} wpm\n")
    for ep in episodes:
        rows = [e for e in entries if e["episode"] == ep["episode"]]
        sec = round(sum(r["duration_sec"] for r in rows), 3)
        w = sum(r["words"] for r in rows)
        left = [lid for (e2, lid) in missing if e2 == ep["episode"]]
        print(f"{ep['episode']} \"{ep['title']}\": {len(rows)}/{len(ep['lines'])} lines, "
              f"{sec:.3f}s ({math.ceil(sec * 24)}f), {w} words"
              + (f", pending {','.join(left)}" if left else ""))

    if target_wpm:
        off = [e for e in entries if e["wpm"] and abs(e["wpm"] - target_wpm) > 20]
        print(f"\nlines >20 wpm away from {target_wpm} wpm:")
        for e in off:
            print(f"  {e['id']} {e['wpm']} wpm ({e['duration_sec']}s): {e['text'][:60]}")
        if not off:
            print("  none")
    print(f"\nmanifest: {out}")


if __name__ == "__main__":
    main()