# October 7–8 verification evidence

These public records cover simulation, source review and FPGA builds. The full host logs and bitstreams were kept under `private/notes/overnight_2026-10-07/` or Core's ignored `gateware/sim/build/fuzz/` directory.

| Question | Records |
|---|---|
| Which revision and suite ran? | [Baseline](baseline.json) · [Baseline log](baseline-core-7cc4eda.log) · [Final suite](final-suite.json) · [Final log](final-suite.log) |
| Which builds met timing and I/O constraints? | [M4](m4_dual_mix.build.json) · [M6](m6_puck_proto.build.json) · [TMDS packing](tmds-fuses.log) |
| Did the runner preserve stimulus and resume the right round? | [Contract tests](campaign-contract-tests.log) · [Six-seed density comparison](integrated-density-parity.json) · [Quick tests](integrated-light-gate.log) |
| Did the mixer check both returning channels? | [Targeted tests](targeted-mixer-display.log) · [Field-boundary witness](issue18.json) |
| Why did two seed-126 reports differ? | [Original seed 48](r03-seed48.json) · [Original seed 126](r03-seed126.json) · [Strict reread](integrated-retained-log-review.json) · [RGB trace](transition-probe-126.json) · [Review](low-buf-review.json) · [Negative controls](upstream-oracle-negative-controls.json) |
| What did full PAL/LOW cover? | [Run contract and results](r06-pal-low-full.json) · [Raw log](r06-pal.log) · [Zero-work resume](r06-pal-resume.log) |
| What was published? | [Integration](final-integration.json) · [Build verification](final-build-verification.log) · [Puck contract](final-puck.json) · [Puck log](final-puck.log) · [Checkpoint](final-checkpoint.json) |

For PAL, older vsync notes expressed elapsed periods in nominal 1,650-clock lines. Actual frame length comes from counted line starts, because the individual lines can vary in length. Treat older campaign results according to their checker revision. [Final report](../FINAL_REPORT.md)
