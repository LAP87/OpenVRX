# IQ PLL: initial model experiment, 2026-11-05

Task 74 / Core #28 is partially complete and not accepted. A new private integer model was compared with the original phase-difference method on the same hash-bound IQ input. Core base: `a6e3c2bb473ef18442ac32a06e81c9bbb615029c`. No RTL changed.

Parameters: 40 MHz sample rate, 60 rows, seed 1, 2.8 MHz/V deviation, 12 MHz channel, 4.2 MHz video low-pass. PLL: kp 3/8, ki 1/32, power IIR 1/256, amplitude weight capped at 2. The phase detector uses an idealized atan2 LUT; loop updates use integers. No post-hoc timing adjustment was made. Original SNR and sync metrics were retained.

| IQ bits/axis | C/N (dB) | Phase-difference SNR | Weighted-PLL SNR | Phase-difference sync hits | PLL sync hits |
|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 5.62 | 9.33 | 0.000 | 0.000 |
| 4 | 8 | 10.59 | 12.93 | 0.034 | 0.017 |
| 4 | 12 | 14.78 | 16.31 | 0.186 | 0.085 |
| 7 | 4 | 5.15 | 9.92 | 0.000 | 0.000 |
| 7 | 8 | 11.34 | 13.68 | 0.068 | 0.034 |
| 7 | 12 | 15.65 | 17.44 | 0.305 | 0.068 |

The matrix completed rc0 in 3.462 s with bound inputs unchanged. Better luma SNR is insufficient: the requirement to match or exceed sync hits failed at 8 and 12 dB for both bit depths. Neither method found sync at 4 dB. This does not establish receiver sensitivity or a working RF chain.

Targeted verification initially reported 8 PASS and 2 FAIL (pytest 1.37 s; driver 1.742 s). The six original IQ tests and two new properties passed. Both directions of the new phase-ramp test missed the TURN/10000 limit: mean absolute error was about 814,302 versus a limit of 429,497 phase-increment integer units. The wrong-loop-sign test was not reached; no verified semantic negative is claimed.

Original code, contract, XML, and logs are preserved privately in `private/notes/dev_2026-11-05/iq-results/`. Independent rereading checked both job hash bindings and all ten XML outcomes. No signals or reruns. No quick/full suite, Core commit, Core main merge, or hardware acceptance.

Next: review phase-ramp quantization error and loop timing before considering a separate experiment. Coefficients and error limits were not changed after seeing the results. This is a recorded limitation, not a finished PLL delivery.

## Follow-up, 2026-11-06

Mean frequency error over the fixed final 512-sample window is zero in both directions. A separate unwrapped floating-point recurrence of the same equations differs from the integer loop by at most 1.414 phase units. Integer-rounded axes on a radius-100 circle already permit a phase error of `asin(sqrt(0.5)/100)`, about 4,833,577 phase units. Requiring instantaneous increment error below 429,497 was therefore unjustified. The original failing test file and results remain preserved; loop coefficients and video predicates are unchanged.

New tests separate mean frequency from ripple. A derived absolute impulse sum for LUT, frequency, and proportional rounding yields an error budget of 6.8444, conservatively below 7 phase units versus the floating-point recurrence. **All 12 targeted tests pass in 1.53 s**, including the six original IQ tests. This verifies the model only; it does not meet the sync objective.

Sync diagnostics retain the original ±3-sample window: on a clean edge both methods find it at +1. In the 4-bit, C/N12 noise case, the PLL is already low in 20 of 59 search windows at −40 samples. These are early crossings, not fixed extra latency or an established physical cause. The wrong loop sign does worsen image metrics: SNR falls from 16.313 to 4.836 dB, and sync hits from 5/59 to 0/59. A later diagnostic draft failed while exporting a complex eigenvalue to JSON; it saved no result and is not evidence, and was not rerun.

The quick suite was interrupted when Baldur's Gate 3 started. After checking PID, process group, start ticks, and command, SIGTERM was sent only to the owned suite; its cleanup stopped the workers. All saved owned process identities were then gone and the build lock was free. **43 requested tests passed; 677 tests in 415 processes remain**, rc3. All 4,792 source/runtime/helper bindings were unchanged. No Core commit or PR had been published at that point; the quick suite was incomplete.

Resume only after the gaming pause and a fresh quota check. Continue the saved pending list with the original fingerprint gate; do not rerun the 43 completed tests. A future separate model track could compare the same IQ streams through the existing pulse-width and period-following composite decoder. It must not replace or overwrite the missed slicer objective in #28.

## Published model branch, 2026-11-06

[Core draft PR #32](https://github.com/LAP87/OpenVRX-Core/pull/32), commit `81a448c4a464de7c7c90a2b035ee4e226925911a`, contains the model, tests, and report `docs/IQ_PLL_2026-11-06.*`. The sync objective remains unmet; #28 stays open and phase difference remains the default.

The prepared resume completed after the game ended: **720 requested PASS across 458 test units**. The 43 earlier receipts were reused exactly; only the remaining 415 units ran in a fresh identical source copy. Driver 89.841 s, rc0; all 5,191 bound source/runtime/helper/raw-data files were unchanged. The original interrupted build files, logs, and traces remain intact. The 12 targeted tests pass separately and are not extra outcomes in the suite's 720.

Final review checked exact outcome identity, unchanged original IQ definitions and test file, negative cause claims, and actual Git blob/archive/source identity for the commit's 259 files. Full suite, Core main merge, FPGA, and hardware are not included. The experiment is complete and reported; the desired sync improvement remains unresolved.
