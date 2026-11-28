# October 7–8 verification results

At 07:47 Stockholm time on October 8, Core `fb6896a`, Puck `8917d27` and the hub report `0865e80` were on their respective main branches. These runs exercised the software models, RTL and FPGA builds. The receiver still awaited a physical bench test.

| Check | Result | Record |
|---|---|---|
| Core baseline, `7cc4eda` | 395 passed, 1 expected failure, 1:25:56 | [Baseline log](evidence/baseline-core-7cc4eda.log) |
| Frozen final suite, `aece6eb` | 432 passed, 2 expected failures (#17/#18), exit 0 in 1:26:02. All 171 source hashes matched before and after | [Metadata](evidence/final-suite.json) · [Log](evidence/final-suite.log) |
| M4 and M6 | Both met their clock requirements using 25 BSRAM each. Build inputs matched the baseline and final code | [M4](evidence/m4_dual_mix.build.json) · [M6](evidence/m6_puck_proto.build.json) |
| Mixer and display | 29 passed, 1 expected failure (#18). Both A and B return paths matched the model, and a bad display address was detected | [Targeted tests](evidence/targeted-mixer-display.log) |
| Full PAL/LOW, seed 49 | Eight input fields, four complete LOW output frames and 2,880 lines in 1,160.8 s. Only the known #17 event remained. Repeating the identical contract ran zero new seeds | [PAL run](evidence/r06-pal-low-full.json) · [Resume log](evidence/r06-pal-resume.log) |
| Puck | Its Core pointer moved to `fb6896a`. One schematic/gateware contract test with negative controls passed in 1.35 s | [Metadata](evidence/final-puck.json) · [Log](evidence/final-puck.log) |

Core preserved the branch history through `059aadd`. Only three Markdown files differed between the frozen and published Core. The other 168 files matched byte for byte. [Integration comparison](evidence/final-integration.json)

A fuzz round now requires the same settings, tools, sources and seed definitions to resume. Twenty-eight small runner controls passed. Restored checks catch corrupted reads without a later display decision, stale field-store data despite camera lead, and insufficient display coverage during a mode switch. Opus's 1,772 first-run seeds used the earlier checkers. R05 was deferred to avoid duplicating them. [Oracle controls](evidence/upstream-oracle-negative-controls.json)

Three findings remained open at handoff. BUF→LOW could enable video before genlock and valid ring data (#17). A new output field could be invisible to the store when F stayed constant and line numbers increased (#18). In LOW→BUF, seed 126 exposed RGB before the first published BUF field (OVN-F1). The last case was outside the fixed regression seeds. Its [diagnosis and October 9 follow-up](LOW_BUF_FINDING.md) distinguish the later fix from this overnight result. [Plan](WORKPLAN.md) · [Task register](tasks.json) · [Status](STATUS.md) · [Coordination](COORDINATION.md)
