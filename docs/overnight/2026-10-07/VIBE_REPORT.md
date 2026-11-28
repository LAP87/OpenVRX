# Hub documentation review, October 7–8

Vibe checked the hub contributor brief and review against frozen Core `7cc4eda` and inspected the overnight branch. Results from this review are source observations. Codex ran the builds and tests separately. The actual baseline contained 396 tests, with 395 passes and one expected failure for Core #17. [Baseline log](evidence/baseline-core-7cc4eda.log)

The sources confirmed the 360-word completeness check for stored lines, invalidation of an entire TVP poll after a NACK, black fallback for a missing first line, a held CDC trigger count, and the 10 ms I²C stretch limit. The mixer can use its partner to decide a paired line on return and suppresses isolated lines when both inputs are bad. The separate luma-noise statistic counts samples outside 16–235 over a 1,024-sample window. It does not drive the mixer. Timing estimates from reported builds and formal checks need their stated clock, reset and coverage assumptions.

Two issues remained in this snapshot. BUF→LOW could display before the ring was ready (#17). A downstream field boundary could be missed when F remained constant and line numbers advanced (#18). Results from the older branch checkers had their own scope.

**Correction, October 8 at 05:33.** The initial review assumed seed 126's LOW→BUF interval was blank. A subsequent trace using identical camera/control bytes showed active RGB on all 72 sampled lines, including 45 before publication. Core retained the strict checksum. The proposed relaxation in `3ad2c2b` was rejected. [Trace](evidence/transition-probe-126.json) · [Diagnosis and later fix](LOW_BUF_FINDING.md) · [Final report](FINAL_REPORT.md)
