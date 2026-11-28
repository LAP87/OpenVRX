# Remaining software workstreams

Checked 2026-11-07 against actual remote heads: Core `a6e3c2bb473ef18442ac32a06e81c9bbb615029c`, hub `592283f6623f79c4e55a2bccb12cd348542c4258`, Puck `0d09424741ff518a3769935ea79a6bb73b007f72`. Core has four open issues (#27–29 and #34) and model proposals PR #30–33. This is a selection from those sources and saved experiments, not a complete inventory of every possible feature. No tests or simulations were run for this review.

## Priority order

1. **Correct composite-decoder startup.** [Core #34](https://github.com/LAP87/OpenVRX-Core/issues/34) has a real RTL counterexample: 243 line starts in the first field receive a label that is one too low. Model and RTL make the same error. Review the concrete correction proposal, then implement it separately using the correct source row as an independent oracle. See the [native result](CAPTURE_STARTUP_NATIVE_2026-11-07.md). Rerunning the suite alone adds no coverage.

2. **Trace each pixel through the image pipeline.** Task 75 repeats the same gray bars on every row and frame, so its pixel metric can miss a stale or misplaced row. Tasks 76–77 added time-based row identity but do not verify each pixel's provenance through, for example, the 1H comb. A new synthetic pattern varying by row and field can distinguish legitimate comb filtering from a wrong row, duplication, or stale frame. Derive the oracle from the source pattern and intended filter behavior. Negative cases: wrong line delay, duplicated line, and stale field. This needs a new test contract, not a rerun of the gray bars.

3. **Explain why noisy IQ does not recover an image.** In [PR #33](https://github.com/LAP87/OpenVRX-Core/pull/33), no row met both structural validity and the frozen pixel budget at C/N 4, 8, or 12 dB. The [PLL experiment](IQ_PLL_PARTIAL_2026-11-05.md) improved luma SNR but worsened the sync metric. The useful next step is a bounded cause check on existing raw data: where do level selection, pulse qualification, and line position lose contact with the source? Do not change coefficients or thresholds to obtain a pass. Run a new simulation only if analysis yields a testable hypothesis.

4. **Establish what six-bit color can reproduce.** [Core #27](https://github.com/LAP87/OpenVRX-Core/issues/27) and [PR #31](https://github.com/LAP87/OpenVRX-Core/pull/31) leave quality at measured C5 levels unresolved. A distinct model experiment can separate clipping, quantization, and decoder errors using known color truth, the same analog synthetic signal before quantization, and unchanged error metrics. The goal is an honest quality floor and a concrete error cause; a synthetic level adjustment does not prove C5 firmware or the radio can deliver that scale.

5. **Relock and format transitions after a stable image.** The new IQ/Capture chain was checked with two NTSC frames, not with interrupted signal, level-scale changes, or PAL/NTSC transitions in one stream. A future check should measure the last correct line, black/stale content during interruption, and the first correctly identified recovered image. First establish what unchanged Capture supports. PAL color is a separate feature and must not be assumed. Do this after the startup contract to avoid investigating the same fault twice.

## Task 78 design review stopped before the first vote

The first external call to the default DeepSeek reviewer failed. The local budget client's ledger entry 3048 classifies it as `quota_exhausted`; the worker saved `A0Error` and no ballot. Driver rc1 in 0.971 s, no signals. On reread, all 4,812 bound source, runtime, and helper files were unchanged.

The predefined stop rule applies: Mercury was not started, and there was no retry or alternate model/provider. Root withheld the ballot after the operational failure. **0/3 YES; the design is not approved.** This is an operational stop, not a substantive rejection of the proposal. No model, RTL, or production fix was made. Do not automatically start a new review to bypass the stop.

## What requires the bench

Real receiver sensitivity, camera color quality, breadboard signal integrity, physical HDMI latency, and the actual diversity gain from two receivers require measurements. Models can sharpen hypotheses and catch logic errors; they cannot establish these properties.
