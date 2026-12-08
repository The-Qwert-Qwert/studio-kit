#!/usr/bin/env python3
"""Sandboxed 5-line Bahasa Indonesia TTS audition harness (DECISIONS.md D11).

Runs inside sandbox/tts-bench/ so it never touches tools/voice.config.json or
projects/*/audio/. Normalises candidate WAVs to -16 LUFS, 24 kHz mono, measures
duration, 24 fps frame counts, WPM, and repeat drift, and builds a blind A/B
listening folder for the owner.

Commands:
    python3 tools/tts-bench.py init
    python3 tools/tts-bench.py ingest --candidate qwen3-0.6b-id --raw-dir sandbox/tts-bench/raw/qwen3-0.6b-id
    python3 tools/tts-bench.py blind-pack
"""

import argparse
import json
import math
import os
import random
import shutil
import subprocess
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_BENCH = os.path.join(ROOT, "sandbox", "tts-bench")

# Aligned with BRIEF.md & projects/ep01/brief.md:
# third-person Bahasa Indonesia narrator, plain witness register, zero dialogue.
BENCH_LINES = [
    {
        "id": "B01",
        "focus": "kampung_nouns_and_pacing",
        "speaker": "narrator",
        "text": "Iyan berdiri di depan pintu kamar belakang, memegang senter yang hampir redup.",
    },
    {
        "id": "B02",
        "focus": "schwa_vs_open_e_vowels",
        "speaker": "narrator",
        "text": "Sapu lidi itu disandarkan melintang di ambang pintu, tanpa suara dan tanpa pesan.",
    },
    {
        "id": "B03",
        "focus": "reduplication_and_affixes",
        "speaker": "narrator",
        "text": "Pelan-pelan ia mengangkatnya, lalu menaruhnya kembali di sudut dinding yang lembap.",
    },
    {
        "id": "B04",
        "focus": "numbers_and_ordinary_details",
        "speaker": "narrator",
        "text": "Di atas meja kayu, ada tiga gelas teh yang masih hangat dan sebuah jerigen kosong.",
    },
    {
        "id": "B05",
        "focus": "flat_turn_and_closing_line",
        "speaker": "narrator",
        "text": "Kunci rumahnya sendiri sudah tergantung di paku ketiga dari kiri, berkarat.",
    },
]


def wav_duration(path):
    with wave.open(path, "rb") as w:
        return round(w.getnframes() / float(w.getframerate()), 3)


def normalise(src, dst):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg is required on PATH to normalise audition clips")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", src,
            "-ac", "1", "-ar", "24000",
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-c:a", "pcm_s16le", dst,
        ],
        check=True,
    )


def cmd_init(bench_dir):
    os.makedirs(bench_dir, exist_ok=True)
    os.makedirs(os.path.join(bench_dir, "raw"), exist_ok=True)
    os.makedirs(os.path.join(bench_dir, "norm"), exist_ok=True)
    lines_path = os.path.join(bench_dir, "lines.json")
    with open(lines_path, "w", encoding="utf-8") as f:
        json.dump(BENCH_LINES, f, indent=2, ensure_ascii=False)
    print(f"Initialized {os.path.relpath(bench_dir, ROOT)}")
    print("Next: generate B01.wav..B05.wav (and optional B01_r2.wav..B05_r2.wav for drift checks)")
    print("into sandbox/tts-bench/raw/<candidate>/, then run:")
    print("  python3 tools/tts-bench.py ingest --candidate <name> --raw-dir sandbox/tts-bench/raw/<name>")


def cmd_ingest(bench_dir, candidate, raw_dir):
    lines_path = os.path.join(bench_dir, "lines.json")
    if not os.path.exists(lines_path):
        cmd_init(bench_dir)
    with open(lines_path, encoding="utf-8") as f:
        lines = json.load(f)

    norm_dir = os.path.join(bench_dir, "norm", candidate)
    os.makedirs(norm_dir, exist_ok=True)
    results = []

    for item in lines:
        lid = item["id"]
        src = None
        for ext in (".wav", ".mp3", ".ogg", ".flac"):
            p = os.path.join(raw_dir, lid + ext)
            if os.path.exists(p):
                src = p
                break
        if not src:
            print(f"  WARN  missing {lid}.* in {raw_dir}")
            continue
        dst = os.path.join(norm_dir, f"{lid}.wav")
        normalise(src, dst)
        dur = wav_duration(dst)
        words = len(item["text"].split())
        wpm = round(words / dur * 60, 1) if dur else 0.0

        drift_sec = None
        for ext in (".wav", ".mp3", ".ogg", ".flac"):
            r2 = os.path.join(raw_dir, f"{lid}_r2{ext}")
            if os.path.exists(r2):
                dst2 = os.path.join(norm_dir, f"{lid}_r2.wav")
                normalise(r2, dst2)
                drift_sec = round(abs(wav_duration(dst2) - dur), 3)
                break

        entry = {
            "id": lid,
            "focus": item["focus"],
            "words": words,
            "duration_sec": dur,
            "frames_24fps": math.ceil(dur * 24),
            "wpm": wpm,
            "repeat_drift_sec": drift_sec,
        }
        results.append(entry)
        drift_txt = f" | drift {drift_sec:.3f}s" if drift_sec is not None else ""
        print(f"  {candidate}/{lid}: {dur:.3f}s ({entry['frames_24fps']}f, {wpm} wpm){drift_txt}")

    total_sec = round(sum(r["duration_sec"] for r in results), 3)
    total_words = sum(r["words"] for r in results)
    avg_wpm = round(total_words / total_sec * 60, 1) if total_sec else 0.0
    # 30s episode with ~6s of silence leaves ~24s of narration (D4)
    projected_budget = round(avg_wpm * (24 / 60)) if avg_wpm else 0
    report = {
        "candidate": candidate,
        "lines_count": len(results),
        "total_words": total_words,
        "total_duration_sec": total_sec,
        "avg_wpm": avg_wpm,
        "projected_30s_word_budget_at_24s_speech": projected_budget,
        "lines": results,
    }
    rep_path = os.path.join(norm_dir, "report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"Saved report: {os.path.relpath(rep_path, ROOT)}")
    print(f"Projected 30s episode word budget (~24s speech): ~{projected_budget} words at {avg_wpm} wpm")


def cmd_blind_pack(bench_dir, seed):
    norm_root = os.path.join(bench_dir, "norm")
    candidates = sorted(
        d for d in os.listdir(norm_root)
        if os.path.isdir(os.path.join(norm_root, d))
    ) if os.path.isdir(norm_root) else []
    if len(candidates) < 2:
        raise SystemExit("Need at least 2 ingested candidates in sandbox/tts-bench/norm/")

    rng = random.Random(seed)
    shuffled = list(candidates)
    rng.shuffle(shuffled)

    blind_dir = os.path.join(bench_dir, "blind-pack")
    if os.path.exists(blind_dir):
        shutil.rmtree(blind_dir)
    os.makedirs(blind_dir, exist_ok=True)

    mapping = {}
    for idx, cand in enumerate(shuffled):
        label = f"voice_{chr(65 + idx)}"
        mapping[label] = cand
        out_cand = os.path.join(blind_dir, label)
        os.makedirs(out_cand, exist_ok=True)
        cdir = os.path.join(norm_root, cand)
        for fn in sorted(os.listdir(cdir)):
            if fn.endswith(".wav") and not fn.endswith("_r2.wav"):
                shutil.copy2(os.path.join(cdir, fn), os.path.join(out_cand, fn))

    key_path = os.path.join(bench_dir, "blind_answer_key.json")
    with open(key_path, "w", encoding="utf-8") as f:
        json.dump({"seed": seed, "mapping": mapping}, f, indent=2)
    print(f"Created blind pack in {os.path.relpath(blind_dir, ROOT)} ({len(mapping)} voices)")
    print(f"Answer key kept at {os.path.relpath(key_path, ROOT)} (do not send to listener)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench-dir", default=DEFAULT_BENCH)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    p_ing = sub.add_parser("ingest")
    p_ing.add_argument("--candidate", required=True)
    p_ing.add_argument("--raw-dir", required=True)
    p_bl = sub.add_parser("blind-pack")
    p_bl.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    if args.cmd == "init":
        cmd_init(args.bench_dir)
    elif args.cmd == "ingest":
        cmd_ingest(args.bench_dir, args.candidate, args.raw_dir)
    elif args.cmd == "blind-pack":
        cmd_blind_pack(args.bench_dir, args.seed)


if __name__ == "__main__":
    main()