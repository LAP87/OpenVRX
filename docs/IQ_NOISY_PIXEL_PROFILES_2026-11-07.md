# Noisy profiles: average structure survives, pixel error remains high

Task 80 reads the 17 saved model cases from Task 75, Core `031bba053943ee04ce303ae75b5e701746169c97`. No IQ, code stream, or video was regenerated; no receiver model, pytest suite, RTL, or hardware job ran. This adds diagnostics only. The prior result stands: no noisy row met both structural validity and the frozen pixel budget (RMSE <16).

## Fixed center-bar measurement

Each of the eight original gray bars is 90 pixels wide. The analysis reads its center 40 pixels (positions 25–64), with no alignment search, offset removal, or gain fitting. It records histograms, p10/p50/p90, means, and error against `16 + 31 × bar` for all closed rows and separately for structurally valid closed rows. Empty selections remain empty; they are not counted as perfect black rows.

The table uses structurally valid rows. Ideal means are 16, 47, 78, 109, 140, 171, 202, and 233.

| Case | Valid rows | Means across the eight bar centers |
|---|---:|---|
| Clean phase difference, 7-bit | 972 | 16.0 / 45.0 / 74.3 / 105.4 / 135.4 / 167.4 / 197.3 / 229.3 |
| C/N12 phase difference, 7-bit | 134 | 32.2 / 59.0 / 89.6 / 119.4 / 149.9 / 181.6 / 210.2 / 232.1 |
| C/N12 weighted PLL, 7-bit | 50 | 28.9 / 58.8 / 91.5 / 124.4 / 157.7 / 190.7 / 220.8 / 241.6 |

All seven steps rise in these three cases, so the average retains the bars' horizontal structure across surviving rows. This does not show that any individual row is aligned, sharp, or usable. At C/N12, noisy center-bar RMSE remains about 33–44 Y codes for phase difference and 21–37 for PLL; the means hide substantial spread.

## Error distribution

Before computing it, the analysis defined an exact decomposition of mean squared error into variation within rows, variation between row means, and squared global bias against the bar targets. Integer moments and rational arithmetic verify the identity without rounding residue. This diagnostic does not correct the image or change acceptance criteria.

| C/N12, 7-bit | Within rows | Between row means | Global bias |
|---|---:|---:|---:|
| Phase difference, 134 valid rows | 62.25% | 30.89% | 6.86% |
| Weighted PLL, 50 valid rows | 67.92% | 9.60% | 22.48% |

These shares cover the error in the eight fixed bar centers. Within-row variation is not necessarily white noise; timing, filtering, or other structured errors may contribute. The next experiment should track individual samples and level/sync state rather than adjust global contrast.

## Lock and endpoint codes are not image-quality measures

Task 75 metadata reports 82 occurrences of code 0 or 63 among 2,669,333 code samples for C/N12 phase-difference/7-bit (about 30.72 ppm), and 9 (3.37 ppm) for PLL. Saved lock traces show 87.75% and 93.24% locked time, while only 134 and 50 closed rows are structurally valid.

These are reread metadata, not new code-stream measurements. Codes 0 and 63 may be legitimate endpoints; the counters do not identify individual clipping events. A low overall rate cannot rule out occasional disturbance to level tracking or sync. The lock flag does not certify a fully recovered video field.

The noisy IQ and input-code substitutions were not saved in the four original packages, only their hashes. Output words have no emission timestamps. This analysis therefore cannot associate an error pixel with a specific input code, lock event, or source row. Surviving rows are a selected subset, not a measure of full receiver sensitivity.

## Verification and next step

Initial analysis took 0.728 s and root 0.639 s; both returned rc0. All prior parser counts and full-row squared errors match the original receipts. An independent reader, without importing the primary reader or DUT, reproduced the profiles and exact error decomposition. Six planted corruptions were rejected: a raw pixel change, a histogram bin change, a foreign node, and false cause, native, and hardware claims. The original remained valid before and after; final review read the same copies.

The 264 Git/archive/source files and 480 existing bindings were unchanged. The raw inventory covers 37 original, analysis, and verification files (22,887,944 bytes), with hashes and sizes. No signals, timeouts, errors, or retries occurred. Python 3.12.12 used the actual venv prefix and standard library only.

[Machine-readable profiles](IQ_NOISY_PIXEL_PROFILES_2026-11-07.json) and the [exact primary reader](../research/experiments/iq_noisy_profiles_2026-11-07/) are preserved. A new experiment must save actual IQ, input codes, and timestamped pixel/level state from the outset; it must not regenerate old cases and present substitutions as original evidence. No cause, producer fix, improved image, FPGA, or hardware result is approved here.
