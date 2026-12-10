# Voice Audition — neugi-com/swarai

- **Model:** `neugi-com/swarai` (Apache-2.0 weights; D11 provenance note: fine-tuned on `X-lord/Dataset-Text-To-Speech-Indonesia`, which contains copyrighted audiobook material — owner acknowledged)
- **Voice ID:** `swarai`
- **Target pacing:** ~131 WPM (measured 129.5 WPM across ep01 L01–L08)

## Listening Test Answers

1. **Kampung pronunciation:** Pronounces Indonesian words (*neneknya*, *melintang*, *berkarat*, *kampung*) naturally without English-phoneme artifacts.
2. **Witness vs. performer register:** Flat, unhurried third-person witness tone rather than dramatic trailer delivery.
3. **Slow reads & silences:** Holds steady pacing down to 83–105 WPM on short/slow lines (`L07`, `L01`) without trailing distortion.
4. **Season consistency:** Single fixed speaker weight (`swarai`) reproducible from local checkpoint across sessions.
5. **Repeat-take register (`01` vs `05`):** Duration varies slightly between takes as expected, while pitch and witness register stay consistent.
