# Which samples contribute to Capture pixels?

Task 79, frozen Core `031bba053943ee04ce303ae75b5e701746169c97`, tree `83734acc12ba3c4708a002fef3fd85abd9279fc5`. First model observation with row/field-dependent content. **Numeric replay and eight corruption checks passed; a timing gate added by root review failed. This package was stop-reviewed, not accepted as timing or RTL evidence.** No producer changed and no model rerun occurred.

## Coverage and method

Unlike earlier flat grayscale bars, two NTSC frames use 974 distinct 8-part code patterns, one per active source row, varying by global row and horizontal segment. Input is rectangular six-bit video with sync/blank/white codes 4/20/60; it is not filtered IQ or measured C5 levels. H is 2542.222 samples, 40 MS/s, COMB=1, AVG=8, WHITE_X8=20, original boot control.

Two list wrappers retained model memory values and only recorded which input sample wrote each location. For each output pixel they stored the current sample and actual previous-row comb partner. Original stepping, level tracking, line decisions, and pixel function were unchanged. This records model dependencies; it is not an independent implementation of control timing.

| Check | Result |
|---|---:|
| Distinct source-row patterns | 974/974 |
| Output words / line starts | 350,640 / 974 |
| Pixels numerically checked | 701,280 |
| Closed rows | 973 (700,560 pixels) |
| Last row | 360 words / 720 pixels, no end marker; not counted as closed |
| Pixels with previous-row partner | 698,400 |
| Partner pixels where current and partner code differ | 676,729 (96.90%) |
| Source frames / output starts | 487 + 487 |
| Independent arithmetic | `16 ± trunc(abs(c_now+c_prev−40)×701/256)`, clipped 1..254 |

Primary validator and root’s separate pixel replay checked output values, source row, F/row label, and partner row/position against stored input bytes. Root derived source codes from row/segment formula without importing DUT or primary oracle. This clean-level case has correct row labels; the [#34 counterexample](CAPTURE_STARTUP_NATIVE_2026-11-07.md) at other levels remains unresolved.

Eight actual corruptions were rejected: pixel bit, partner from wrong row, wrong F, copied pixels from another row, missing comb partner, wrong COMB selection, false hardware claim, false native claim. Original package was validated before and after corruption. Root’s continuation read the same eight saved copies; it created no new checks.

## Why root review stopped

After the model run, root added a requirement that the first current input sample must not precede active start 362. That boundary was not justified by the original task contract. It cannot by itself establish a production bug, and it was not changed just to make the check pass.

| First pixel position from physical source-row start | Rows |
|---:|---:|
| 360 | 25 |
| 361 | 276 |
| 362 | 667 |
| 363 | 4 |
| 364 | 2 |

Thus 301 rows begin with a current sample from the last 1–2 back-porch samples, while the comb partner may lie within previous-row active content. Observed values are consistent with that pairing. This experiment does not establish the intended horizontal phase/crop. Before a fix or stronger timing acceptance, define an anchored resampling contract distinguishing valid NCO/PLL phase from misplaced image content. No alignment search was performed to improve the numbers.

The original failing root helper, log, contract, and raw data are preserved. A separate bound continuation only completed checks on existing corruption copies, source archives, hash bindings, and process exits. The original full pixel loop, model, and root job were not rerun.

## Runs and limits

Model: 4.824 s, rc0; primary replay/corruptions: 2.130 s, rc0; first root review: 1.638 s, rc1; stop continuation: 0.491 s, rc0; final: 0.280 s, rc0. No signals or timeout. 264 Git/archive/source files unchanged; 480 unique existing bindings checked. Raw inventory: 25 files, 18,472,353 bytes, with hashes/sizes.

Python 3.12.12, stdlib only. Model argv used resolved Python and therefore base install `sys.prefix`; preparation’s venv probe was not this phase’s prefix. The discrepancy is recorded. No packages installed/switched.

[Observer and primary validator](../research/experiments/capture_pixel_provenance_2026-11-07/) and [machine-readable summary](CAPTURE_PIXEL_PROVENANCE_2026-11-07.json) are published. Out of scope: full production chain, independent timing, RTL, IQ/noise/color, PAL, relock, measured C5 levels, FPGA, hardware. The stopped council proposal for #34 has not resumed.
