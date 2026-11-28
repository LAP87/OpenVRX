# RTL counterexample: first-field row labels

Task 77 confirms [the model finding from task 76](CAPTURE_STARTUP_ROW_2026-11-06.md) in an Icarus run of unchanged `cvbs_capture.v`. **243 first-field row starts are labeled one below the source active-row index.** Tracked in [Core #34](https://github.com/LAP87/OpenVRX-Core/issues/34). No producer fix was made.

## Independent checks

| Check | Result |
|---|---|
| Compile / VVP | Both rc0; 0.012 / 30.014 s |
| Native vs saved model | All 351,252 entries bit-identical |
| Independent source-row identity | **FAIL on 243/973 row starts** |
| Wrapper | rc1, exact `AssertionError: source_row_identity` |
| Timeout, signal, rerun | None |

This is a semantic counterexample, not DUT acceptance. Model agreement alone would have accepted the same bad labels. A crash/compile error is not a negative control.

The first output F=1/row=0 occurs at testbench sample counter 51,220 while source row 21 has active index 1. Source row 20 (active index 0) has no output row start. The next 242 starts in that field are also one low; later labels agree:

| Source frame / half | Output F | Starts | Label minus active source index |
|---|---:|---:|---:|
| 0 / first | 1 | 243 | −1 |
| 0 / second | 0 | 243 | 0 |
| 1 / first | 1 | 244 | 0 |
| 1 / second | 0 | 243 | 0 |

Run produced 972 end markers. Final source row 1050 sent its words but had no end marker; that is distinct from missing start on row 20. No extra timing offset was fitted; first word event must be within ACT_START±64 of its source row. Native row-start counters were 4 or 5 samples after model word events on 429/544 rows; this includes testbench counter convention and RTL pipeline, not physical system latency.

## Exact run

Frozen Core `031bba053943ee04ce303ae75b5e701746169c97`, tree `83734acc12ba3c4708a002fef3fd85abd9279fc5`. DUT and gain-table bytes also match remote Core `main` `a6e3c2b`. This is source parity, not fresh main/top/build acceptance.

Used the 2,669,333 saved six-bit codes from tasks 75/76 directly, no IQ generation or model rerun. SHA-256: `9b5f8fd7b7592e240c20fad0b794b267406fcee1327e03ad4ccdd58320b38412`.

Parameters read from compiled VVP: COMB=1, AVG=8, WHITE_X8=20, ACT_START=362, V_LINES=16, BOOT_INIT=12. Original 40 MHz clock, four reset edges, eight drain edges, and 4,194,304-sample memory retained. Only testbench change was display of existing counter `i` beside entry. No port/clock/F/gain/RTL changes.

Icarus/VVP 12.0 and Python 3.12.12. Two separately named version probes, then exactly one compile and simulation. Driver 31.727 s; all 4,811 bindings unchanged. VVP `readmemh` warning for unused 4M memory was retained; explicit n=2,669,333 was consumed; RESULT reports 351,252 entries. All owned processes exited.

## Replay and next gate

Root imported no producer code. It checked each hex sample against saved codes, parsed all 53-bit output entries against model, confirmed compiled parameters, and recomputed source-row identity from raw timestamps/H geometry. See [JSON receipt](CAPTURE_STARTUP_NATIVE_2026-11-07.json) and [saved experiment helpers](../research/experiments/capture_startup_native_2026-11-07/).

For a fresh authorized replay, copy experiment files to a new scratch directory, check out `031bba0` separately, recreate codes with [task 76 observer](../research/experiments/observe_capture_timing.py) and task 75’s published JSON, run `runtime_probe`, then `native_witness` into new output. Existing output folders are rejected. Do not rerun historical jobs or overwrite their raw data.

The witness checks both identity with the frozen failing model and correct source-row labels. It is a historical counterexample, not a ready acceptance test after future model/RTL work.

The model trace suggests why: startup slice moves 12→13→14 and misses the first 13-code wide plateau; V-arm occurs on source row 5 instead of 4. Countdown 16 then starts active output on row 21. Native execution confirms shifted labels but is not a physical receiver measurement or validation of other levels, hot relock, `WHITE_X8=31`, or integrated M4/M6.

Before a fix, define startup contract and required council/owner gate. Do not rewrite saved labels, silently change F policy, or hide all video. A fix must preserve useful recovery and prior behavior under focused tests, model, the native counterexample, and fresh affected build. This report does not claim full suite, route, Puck, or hardware acceptance.
