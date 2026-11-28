# First-field row numbers shift in the clean reference chain

Task 76, unchanged Core `031bba0`. Timing observer on the same clean bypass code stream as task 75 found a bounded issue: **243 row starts in the first field are labeled one below the active source-row index.** Later fields align in this case. This is a reference-model result; RTL and hardware were not tested with this stream.

## Row accounting

Input has 974 active source rows. Observer sees 973 output row starts and 972 end markers:

| Source frame / half | Output F | Starts | Output row number minus active source index |
|---|---:|---:|---:|
| 0 / first | 1 | 243 | −1 |
| 0 / second | 0 | 243 | 0 |
| 1 / first | 1 | 244 | 0 |
| 1 / second | 0 | 243 | 0 |

First active source row (global row 20) has no output row start. First output row 0 is time-associated with source row 21 (active index 1). Final source row 1050 sends 360 words but no end marker before input ends. Thus 974 = one row without start + 972 closed rows + one unclosed final row. No extra or duplicate starts were found.

Association uses observed `last_start` and nearest known input H-start; all are within 64 samples. Raw words/tags were not shifted or corrected. F is the model’s own field counter, not a claim about physical TVP F.

## Observed startup sequence

The original model starts sync=4 and blank=20 (`boot_slice=12`). It reaches 13 at sample 5,083 and 14 at 10,167. The first wide-pulse plateau on source row 4 contains 936 consecutive code-13 values. The original slicer compares the previous eight-sample sum using strict less-than:

`8 × 13 < 8 × 13` is false when the slicer is at 13.

So this plateau does not qualify as a wide pulse during that sweep step. After the step to 14, the pulse on source row 5 is accepted: V-arm at sample 10,776, pulse width 600, countdown 16. The fixed countdown starts active output on source row 21, labeled 0. Later V arms occur on row 267, then 4 and 267, yielding correctly labeled starts 283, 20, and 283.

Frozen-model source references: [initial levels/sweep](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/gateware/model/cvbs_capture_ref.py#L68), [strict slicer](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/gateware/model/cvbs_capture_ref.py#L284), [V arm](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/gateware/model/cvbs_capture_ref.py#L269), [countdown/row start](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/gateware/model/cvbs_capture_ref.py#L371). None changed.

## Verification and limits

First private observer run: 5.580 s, rc0, no signal/timeout. It saved code bytes, row/marker times, state changes without mutating producer. Input-code and output-entry SHA-256 exactly match task 75. All 4,805 bound source/runtime/helper/dependency files unchanged. A separate stdlib reviewer with no producer imports checked every row/marker event against binary entries and recomputed source geometry. No new C/N sweep, pytest, HDL, proof, or FPGA run.

[JSON receipt](CAPTURE_STARTUP_ROW_2026-11-06.json) contains mapping/V events and raw file hashes/sizes. [Observer source](../research/experiments/observe_capture_timing.py) can be run against Core `031bba0`, task 75’s published `docs/IQ_CAPTURE_2026-11-06.json`, and a new output folder; existing output folders are rejected. Normal quota/build-lock requirements still apply; do not restart old runs.

This shows timing-related row-label shift in one clean model case. Flat bars and 1H comb do not prove every pixel’s source; for example, source row 20 may contribute through the comb despite lacking its own output start. Hot relock, other levels, actual C5 samples, and RTL remain unverified. No producer fix was made. Next warranted step is an independent native replay with the same bytes/timestamps before changing startup/F policy. Any first field without reliable row identity needs an explicit contract; rewriting labels or weakening thresholds is not a fix. Production change requires council/model/negative/build gates.
