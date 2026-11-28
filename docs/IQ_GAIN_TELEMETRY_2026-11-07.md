# New seed-2 case: input codes, gain tracking, and missing image

Task 81, Core `031bba053943ee04ce303ae75b5e701746169c97`, tree `83734acc12ba3c4708a002fef3fd85abd9279fc5`. New model case: seed 2, C/N 12 dB, 7+7-bit IQ, two NTSC frames/1,050 rows. Actual IQ, demodulated arrays, input codes, and pixel telemetry were saved. This fills the data gap for this case only; old seed-1 files were not regenerated/replaced.

FS 40 MHz, deviation 2.8 MHz/V, channel 12 MHz, video LP 4.2 MHz. Weighted integer PLL coefficients and ideal phase LUT unchanged. Both demodulators received a reconstruction of the same saved integer IQ pairs. IQ SHA-256 `ca8fc0ca6fe44363d1b464cdd53e60c7c00f2077f02a054aa423983b9f4b7ab1`. 146,813,315 source-array bytes saved before Capture.

Capture unchanged: COMB1/AVG8/WHITE_X8=20/boot check. Nominal scale round(22+0.22×IRE), clipped to six bits. All input arrays written/hash-bound before two independently started observations.

| Path | Output pixels | Closed rows | Structurally valid | Valid rows with original RMSE <16 | H-lock share |
|---|---:|---:|---:|---:|---:|
| Phase difference | 119,520 | 166 | 164 | 0 | 92.86% |
| Weighted PLL | 0 | 0 | 0 | 0 | 98.86% |

PLL completed normally. Empty output is the result, not an execution failure. It was not rerun with different settings. High H-lock does not imply a recovered field; why the PLL case emits no rows remains unresolved.

## Fixed mapping vs adaptive levels

Passive memory tags recorded input samples contributing to every output pixel plus blank/sync/gain. Original model methods/values were unchanged. Root independently replayed float-to-code conversion and pixel arithmetic without importing DUT or primary oracle.

At identical observed sample times, two alternative fixed mappings were defined: noisy codes and clean source codes under nominal blank22/sync13/gain1246. Gain came from original table formula, not fitting. Both use original sign/magnitude truncation and clipping.

- A = noisy fixed mapping − clean fixed mapping.
- B = actual adaptive pixel − noisy fixed mapping.
- Actual pixel − clean fixed mapping = A+B.

For phase-difference’s 52,480 pixels in valid-row bar centers:

| Term | Mean per pixel (Y-code²) |
|---|---:|
| A² | 937.484 |
| B² | 445.385 |
| 2AB | 50.546 |
| (A+B)² | 1433.415 |

Mean A error is +0.875 Y codes, B is +15.907. Integer totals exactly satisfy residual²=A²+B²+2AB. Adaptive mapping increases residual against this nominal reference in this case. This does not prove fixed gain would recover more rows or be correct for real C5. B can include desired and erroneous level correction; do not hide cross-term or interpret terms as independent causal shares. PLL has no pixels, so pixel metrics are unavailable, not zero-error.

The original Y-bar quality check remains failed here. Startup #34, row identity, control timing, noiseless color, physical RF/ADC/FPGA are not accepted by this comparison.

## Runs and preserved helper failure

Initial helper raised `ValueError` unpacking three CLI arguments into two variables, before output folder/import/data generation: rc1, 0.838 s, no signals. Original helper/contract/log preserved. A separately bound continuation changed only argument slice `[1:]` to `[1:3]` and completed not-yet-started work; original helper was never rerun. Source-generation phase timeout limited to 59 s.

Only one source generation (4.676 s), one first phase-difference observation (5.124 s), and one first PLL observation (4.365 s). Root 6.920 s and final 4.069 s, rc0. No generation or observation repeated. Six owned source-byte/pixel/gain/cross-term/native/hardware corruptions rejected and rechecked. No signals/timeouts. 264 Git/archive/source files and 4,809 bindings unchanged. Raw inventory 44 files/159,367,593 bytes, hashes/sizes. Python 3.12.12, actual venv prefix, NumPy 2.5.3; no installs.

[Machine-readable summary](IQ_GAIN_TELEMETRY_2026-11-07.json), [helpers](../research/experiments/iq_gain_telemetry_2026-11-07/). Next question: why H-locked PLL yields no rows. A passive state trace on saved codes may follow pulse width, V arm, active countdown with unchanged bytes/output. That adds observation, not a route to a green result. No producer fix or restart of stopped council review.
