# Tech notes — rendering

Facts about the pipeline that cost time to learn, kept next to the code. Verified on
Remotion **4.0.548** (the version `scaffold/` installs) on 6 Dec 2026, by reading the
CLI and the Remotion docs.

## Hardware encoding

| What | Truth |
| --- | --- |
| `--hardware-acceleration` | values `disable` (default), `if-possible`, `required`. `required` **fails** the render when no hardware encoder exists. |
| `--crf` | **incompatible** with hardware encoding. With `if-possible` it silently falls back to software; with `required` it throws. |
| `--video-bitrate` | the way to control quality and file size when encoding in hardware. `8M` was the figure Remotion recommends for H.264 1080p as a software-encoding equivalent. |

So the hardware render is:

```bash
npx remotion render src/index.ts Slice out/slice.mp4 \
  --hardware-acceleration=if-possible --video-bitrate=8M
```

and the software render still uses `--crf`. They are alternatives, not additions.
`scaffold/` exposes both: `npm run render` (CRF) and `npm run render:gpu`.

## Checking that the GPU is actually used

```bash
npx remotion gpu --gl=angle      # prints how Chrome is using the GPU
```

The `gpu` command exists and accepts `--gl` (verified against `remotion gpu --help`).
A machine with an integrated GPU and a discrete one will happily render on the wrong
adapter; this is the check, not a guess from the device name.

## Failure signature: encoder advertised, device missing

Observed on this build machine (Remotion 4.0.548, 6 Dec 2026). The ffmpeg that
Remotion ships lists `h264_nvenc` in `-encoders` even when there is no usable NVIDIA
device, so `--hardware-acceleration=if-possible` selects it and dies mid-encode:

```
Error: FFmpeg closed its Remotion shared-memory ACK pipe with 3 frame(s) pending.
```

A direct encode with the same binary confirms the cause:

```bash
npx remotion ffmpeg -loop 1 -i out/still.png -t 1 -c:v h264_nvenc -y /tmp/nv.mp4
# frame=0 ... Conversion failed!
```

What follows from it, measured on that machine:

| Setting | Result |
| --- | --- |
| `if-possible` (encoder listed, no device) | crashes with the ACK-pipe error, **no fallback** |
| `required` (same machine) | same crash — it does **not** fail early with a clean message |
| `disable` | renders normally |

So `if-possible` is right for a machine whose GPU works, and wrong as a default
everywhere else. Prove the encoder before trusting it: `npm run gpu:check`, then
`npm run gpu:prove` (30 frames). If either fails, use `npm run render:sw` and stop
suspecting the composition.

## Not verified here

- Encoder availability per vendor and driver. `if-possible` handles it without a
  crash, but "hardware was used" needs the `gpu` command's output on the actual
  build machine, not on a document.
- Memory behaviour when a local LLM and a render share one machine. Keep one heavy
  job at a time, and unload before rendering.
