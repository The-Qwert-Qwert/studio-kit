#!/usr/bin/env python3
import argparse
import os
import sys

VENV_DIR = os.path.expanduser(os.environ.get("SWARAI_VENV", "~/venvs/tts-qwen3"))
VENV_PY = os.path.join(VENV_DIR, "bin", "python")

try:
    import torch
    import soundfile as sf
    from qwen_tts import Qwen3TTSModel
except ImportError:
    if (
        os.path.exists(VENV_PY)
        and os.path.abspath(sys.prefix) != os.path.abspath(VENV_DIR)
        and os.environ.get("SWARAI_REEXEC") != "1"
    ):
        os.environ["SWARAI_REEXEC"] = "1"
        os.execv(VENV_PY, [VENV_PY, __file__, *sys.argv[1:]])
    raise


def main():
    ap = argparse.ArgumentParser(description="Generate one Bahasa Indonesia WAV with neugi-com/swarai")
    ap.add_argument("--text", required=True, help="Line text to synthesize")
    ap.add_argument("--out", required=True, help="Output .wav path")
    ap.add_argument("--model-dir", default=os.path.expanduser("~/models/swarai"))
    ap.add_argument("--speaker", default="swarai")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    dtype = torch.bfloat16 if device.startswith("cuda") else torch.float32

    model = Qwen3TTSModel.from_pretrained(args.model_dir, device_map=device, dtype=dtype)
    wavs, sr = model.generate_custom_voice(
        text=args.text,
        language="auto",
        speaker=args.speaker,
    )
    audio = wavs[0] if isinstance(wavs, (list, tuple)) or getattr(wavs, "ndim", 1) > 1 else wavs
    sf.write(args.out, audio, sr, subtype="PCM_16")


if __name__ == "__main__":
    main()
