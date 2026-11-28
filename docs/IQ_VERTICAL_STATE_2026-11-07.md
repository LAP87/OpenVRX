# H-locked PLL video, no image: no broad pulse qualifies as a line pulse

Task 82 traces the exact saved PLL codes from Task 81 (seed 2, C/N12, 7+7-bit). A passive state observer evaluated unchanged Capture once. No IQ or code stream was regenerated. This adds observation coverage on the same input, not a second variant with a better image result. Core `031bba053943ee04ce303ae75b5e701746169c97`; COMB1/AVG8/WHITE_X8=20/original boot check.

## Verified chain in this model case

1. The slicer produces 3,332 completed low pulses after the original three-low/three-high debounce. Only two reach 600 samples; the longest is 827.
2. Neither pulse start matches the H-following start accepted for the current or pending line.
3. Therefore no broad pulse qualifies for the current line's `_line_class_update`, and no vertical arm occurs.
4. The active countdown stays at −1 through 1,050 ACT_CHECK evaluations. `numbered` and `cur_active` remain false, and no image row is emitted.

This explains the empty output despite 98.86% H-locked time in Task 81. It establishes neither a hardware fault nor that every noisy receiver behaves this way.

| Width reaches 600 at | Raw pulse start | Accepted current line pulse | Pending line pulse | Start difference |
|---:|---:|---:|---|---:|
| sample 678108 | 677509 | 676243 | none | +1266 samples |
| sample 679771 | 679172 | 678735 | none | +437 samples |

The first difference is close to half a line. A long raw pulse alone is insufficient: [the step logic](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/gateware/model/cvbs_capture_ref.py) ties classification to `cur_edge` or `pend_edge`, and pending classification does not arm vertical. Both links are false in these events. `seen_normal` is true, so the later rearm gate did not block these pulses.

The saved synthetic source's IRE array contains 24 broad-pulse windows. In 22, no overlapping detected pulse reaches 600 samples. This reflects the original adaptive slicer and timing, not a hypothetical fixed threshold. The trace shows how the pulses are classified and why the vertical gate never opens; it does not isolate every contribution from demodulation, filtering, and adaptive level tracking to pulse fragmentation.

## Independent reread

The observer replaces no methods and writes no producer state. It logs 29 state fields across 9,300 events: pulse starts/ends, threshold crossings, line starts, level changes, and active checks. Both empty output bytes and lock event `[30516,true]` match Task 81.

Root reconstructs the slicer's registered eight-sample sum from code changes and logged level changes. A separate three-low/three-high parser reproduces all 3,332 pulse start, end, and width values. Vertical conditions are checked from logged state transitions and the frozen source rules. No Capture or IQ model runs in this reread.

Eight planted corruptions were rejected: wrong pulse width, fabricated vertical arm, changed countdown, false output equivalence, moved lock event, false general cause, and unsupported native/hardware claims. The same copies were reread in final review. These are raw-data/metadata checks, not new RTL counterexamples.

## Preserved helper errors

The model-observation wrapper exited rc1 after saving all data. Its final check compared the model's list of tuples with JSON's list of lists, incorrectly reporting different lock traces despite identical event values. The original helper, contract, log, and false flag are preserved. A separate bound root continuation reads only existing JSON/raw files and verifies the exact time index and boolean lock value; it rejects a deliberately moved lock event. The model was not rerun.

A separate preparation lookup assumed that `array` had `__file__`; the module is built into the current Python. The error and the truncated tool diagnostic were saved before the first root job; no root job needed a rerun.

The single model observation took 6.228 s, with no signals or timeouts. Root took 1.893 s and final 0.494 s, rc0. The 264 Git/archive/source files and 471 existing bindings were unchanged. The raw inventory contains 31 files (39,070,187 bytes), with hashes and sizes. Python 3.12.12 used the actual venv prefix and standard library only; nothing was installed.

[Machine-readable state result](IQ_VERTICAL_STATE_2026-11-07.json) and [exact observer/root sources](../research/experiments/iq_vertical_state_2026-11-07/) are preserved. This finding applies to this unchanged model case. No producer fix, independent RTL reproduction, improved image, physical sensitivity, or hardware result is approved. The stopped design review was not restarted.

A possible separate experiment is to try the model's existing longer slicer average on the same saved codes. It must be a predefined first parameter check, retain pixel requirements, and report both no improvement and any added delay; no automatic parameter search or default change.
