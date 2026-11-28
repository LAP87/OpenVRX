# Overnight pass, 2026-10-07: full-chain noise campaign

> Historical assignment, 2026-10-17. The living plan is [Work plan](ARBETSPLAN.md); evidence and outcome are under [overnight/2026-10-07](overnight/2026-10-07/STATUS.md) and Core `gateware/sim/FUZZ_2026-10-07.md`.

The goal was a repeatable, seeded disturbance campaign through the complete video chain. The assignment required deterministic generators, replayable source vectors, an independent chain checker, and no masking of known finding #17. Every finding needed a focused regression and negative control; local fixes were to be isolated, otherwise filed as strict xfails. Hardware was not part of this work.

1. **Stimulus generator:** seeded sync/noise/dropout disturbances and a density control; save enough metadata to recreate each stream.
2. **Chain test:** run captured streams through model and implementation; compare field/line invariants. Retain exact failure vectors.
3. **Campaign:** at least 200 scaled seeds, 10 full geometry, 50 forced B-edge cases; half at density 2.5. Re-run seed 126 against the final base and record totals.
4. **Closeout:** log all seeds, findings, fixes, and remaining limits in the Core campaign report. Optional additional sweeps only after the required campaign.

Outcome: campaign later reached 2,032 seeds across the chain; nine findings were fixed. The remaining 260-seed campaign and specific LOW/BUF evidence are documented in the linked status/findings files.
