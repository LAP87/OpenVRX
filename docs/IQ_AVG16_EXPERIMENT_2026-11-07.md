# AVG16 captures fields in the model, but the image is not accepted

Task 83 tested one source-defined alternative: Capture(avg=16) on frozen Core `031bba053943ee04ce303ae75b5e701746169c97`. It reused the exact saved seed-2/CN12/7-bit PLL codes from tasks 81–82, COMB=1, WHITE_X8=20, original boot control. No new IQ, parameter search, producer/default change. Saved AVG8 baseline was not rerun.

## Field capture and pixel quality are separate

| Check | Saved AVG8 | First AVG16 case |
|---|---:|---:|
| Closed output rows | 0 | 723 |
| Structurally valid rows | 0 | 723 |
| Observed V arms | 0 | 3 |
| Output F phases | none | both: 480 / 243 rows |
| Valid rows with original pixel RMSE <16 | 0 | 0 |

AVG16 passed the predefined field-capture gate (≥400 structurally valid rows, both F phases, at least one V arm). That is not image acceptance. Pixel thresholds stayed fixed; no RMS offset/gain/timing correction was applied.

Source-time mapping also found shifted row labels:

| Output row number minus active source-row index | Rows |
|---:|---:|
| −4 | 20 |
| −3 | 70 |
| −2 | 108 |
| −1 | 179 |
| 0 | 346 |

Thus 377/723 closed rows were shifted. AVG16 does not resolve startup issue #34, and F-phase groups are diagnostic source-time mapping, not a new mixer F-bit policy.

## Real model negative: remove V but retain active video

After the positive run, an owned input copy replaced only the 76 geometric vertical intervals with ordinary H lines (188 samples code 13, remainder 22). All active source changes were byte-identical. The exact copy/hash was bound before a separate first AVG16 model run. It produced **zero V arms and zero output words**: the model did not fabricate an image from H-only input. This supports the positive field capture depending on vertical sync. It is a real input mutation through the model, not metadata-only assertion or RTL test.

## Timing and limits

First H lock came at sample 25,435 for AVG16 vs saved AVG8 at 30,516: 5,081 samples earlier in this case (~127.025 µs at 40 MS/s). This is startup/acquisition behavior, not a general latency gain. A fixed 16-sample boxcar has analytically four more samples group delay than an 8-sample boxcar (0.1 µs at 40 MS/s); it does not determine adaptive slicer edge/lock time. AVG16’s first word appeared 368–377 samples after synthetic H start. AVG8 produced no words to compare; added picture/HDMI latency is unmeasured.

Positive run 3.474 s, negative 2.778 s, both rc0. Root independently replayed words/markers, original pixel metrics, timestamps/source-row mapping, and actual V mask without importing DUT/primary reader. Six additional owned corruption copies were rejected; same copies rechecked in final. No errors/signals/timeouts/reruns. 264 Git/archive/source files unchanged. Python 3.12.12, stdlib only, no installs.

[Machine-readable result](IQ_AVG16_EXPERIMENT_2026-11-07.json) and [experiment helpers](../research/experiments/iq_avg16_2026-11-07/) are saved. Model already has AVG parameter; static presence proves no working FPGA configuration. No HDL, place-and-route, hardware, or Core commit; production default remains 8 and stopped design council did not restart. Next step, if authorized, is a separate first RTL check of existing parameter and shifted labels, not a sweep of more averaging windows until a metric passes.
