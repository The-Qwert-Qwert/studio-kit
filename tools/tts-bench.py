#!/usr/bin/env python3
"""Audition and compare Indonesian TTS candidates before locking DECISIONS.md D2.

Runs completely inside sandbox/tts-bench/ so it never modifies tools/voice.config.json
or projects/*/audio/. Normalises every candidate to -16 LUFS, 24 kHz mono, measures
duration, WPM against the 101 wpm studio target, and run-to-run drift, then
creates a blind A/B listening folder for the Pro Team.

Commands:
    python3 tools/tts-bench.py init
    python3 tools/tts-bench.py ingest --candidate qwen3-id --raw-dir sandbox/tts-bench/raw/qwen3-id
    python3 tools/tts-bench.py blind-pack
"""

import argparse
import json
import os
import random
import shutil
import subprocess
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_BENCH = os.path.join(ROOT, "sandbox", "tts-bench")

BENCH_LINES = [
    {
        "id": "B01",
        "focus": "casual_jakarta_particles",
        "speaker": "boy",
        "text": "Lho, kok jam segini lampu kamar sebelah masih nyala terus, sih?",
    },
    {
        "id": "B02",
        "focus": "schwa_vs_open_e_vowels",
        "speaker": "narrator",
        "text": "Teh hangat di meja mulai dingin, sementara besok pagi ia harus berangkat sebelum subuh.",
    },
    {
        "id": "B03",
        "focus": "reduplication_and_affixes",
        "speaker": "narrator",
        "text": "Pelan-pelan anak-anak kos keluar dari gang kampung, membawa tas yang tiba-tiba terasa berat.",
    },
    {
        "id": "B04",
        "focus": "numbers_and_code_switching",
        "speaker": "boy",
        "text": "Deadline-nya jam 14.30 di kampus, padahal ongkos ojek tinggal Rp 25.000.",
    },
    {
        "id": "B05",
        "focus": "narrator_101wpm_pacing",
        "speaker": "narrator",
        "text": "Ia menatap layar ponselnya sebentar, lalu meletakkan kunci motor di atas meja tanpa suara.",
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
    script_path = os.path.join(bench_dir, "bench-lines.json")
    with open(script_path, "w", encoding="utf-8") as f:
        json.dump({"language": "id", "target_wpm": 101, "lines": BENCH_LINES}, f, indent=2, ensure_ascii=False)
    print(f"Initialized benchmark script at {os.path.relpath(script_path, ROOT)}")
    print("Next: generate B01.wav..B05.wav (and optional B01_r2.wav, B05_r2.wav for drift checks)")
    print("into sandbox/tts-bench/raw/<candidate>/, then run:")
    print("  python3 tools/tts-bench.py ingest --candidate <name> --raw-dir sandbox/tts-bench/raw/<name>")


def cmd_ingest(bench_dir, candidate, raw_dir):
    script_path = os.path.join(bench_dir, "bench-lines.json")
    if not os.path.exists(script_path):
        cmd_init(bench_dir)
    with open(script_path, encoding="utf-8") as f:
        lines = json.load(f)["lines"]

    norm_dir = os.path.join(bench_dir, "norm", candidate)
    os.makedirs(norm_dir, exist_ok=True)

    rows = []
    for line in lines:
        lid = line["id"]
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
        words = len(line["text"].split())
        wpm = round(words / dur * 60, 1) if dur else 0.0

        drift_sec = None
        for ext in (".wav", ".mp3", ".ogg", ".flac"):
            r2 = os.path.join(raw_dir, f"{lid}_r2{ext}")
            if os.path.exists(r2):
                dst2 = os.path.join(norm_dir, f"{lid}_r2.wav")
                normalise(r2, dst2)
                drift_sec = round(abs(wav_duration(dst2) - dur), 3)
                break

        rows.append({
            "id": lid,
            "focus": line["focus"],
            "words": words,
            "duration_sec": dur,
            "wpm": wpm,
            "wpm_delta_from_101": round(wpm - 101, 1),
            "repeat_drift_sec": drift_sec,
        })
        drift_txt = f" | drift {drift_sec:.3f}s" if drift_sec is not None else ""
        print(f"  {candidate}/{lid}: {dur:.2f}s ({wpm} wpm){drift_txt}")

    report = {
        "candidate": candidate,
        "lines": rows,
        "avg_wpm": round(sum(r["wpm"] for r in rows) / len(rows), 1) if rows else None,
    }
    rep_path = os.path.join(norm_dir, "report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"Saved report: {os.path.relpath(rep_path, ROOT)}")


def cmd_blind_pack(bench_dir, seed):
    norm_root = os.path.join(bench_dir, "norm")
    if not os.path.isdir(norm_root):
        raise SystemExit("No normalized candidates found. Run ingest first.")
    candidates = sorted(
        d for d in os.listdir(norm_root)
        if os.path.isdir(os.path.join(norm_root, d))
    )
    if not candidates:
        raise SystemExit("No candidate folders in sandbox/tts-bench/norm/")

    rng = random.Random(seed)
    shuffled = list(candidates)
    rng.shuffle(shuffled)

    blind_dir = os.path.join(bench_dir, "blind")
    if os.path.exists(blind_dir):
        shutil.rmtree(blind_dir)
    os.makedirs(blind_dir, exist_ok=True)

    labels = {}
    for idx, cand in enumerate(shuffled):
        code = f"voice_{chr(65 + idx)}"
        labels[code] = cand
        cdir = os.path.join(norm_root, cand)
        for fn in sorted(os.listdir(cdir)):
            if fn.endswith(".wav") and not fn.endswith("_r2.wav"):
                shutil.copy2(os.path.join(cdir, fn), os.path.join(blind_dir, f"{code}_{fn}"))

    key_path = os.path.join(bench_dir, "blind_answer_key.json")
    with open(key_path, "w", encoding="utf-8") as f:
        json.dump({"seed": seed, "mapping": labels}, f, indent=2)
    print(f"Created blind pack in {os.path.relpath(blind_dir, ROOT)} with {len(labels)} candidate(s).")
    print(f"Answer key kept separate at {os.path.relpath(key_path, ROOT)} (do not send to reviewer).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench-dir", default=DEFAULT_BENCH)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    p_ing = sub.add_parser("ingest")
    p_ing.add_argument("--candidate", required=True)
    p_ing.add_argument("--raw-dir", required=True)
    p_blind = sub.add_parser("blind-pack")
    p_blind.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    if args.cmd == "init":
        cmd_init(args.bench_dir)
    elif args.cmd == "ingest":
        cmd_ingest(args.bench_dir, args.candidate, args.raw_dir)
    elif args.cmd == "blind-pack":
        cmd_blind_pack(args.bench_dir, args.seed)


if __name__ == "__main__":
    main()
