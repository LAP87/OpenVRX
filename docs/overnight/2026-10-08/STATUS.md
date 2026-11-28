# Verification log, October 8–16, 2026

This log follows the [October 8 plan](../../NATTPASS_2026-10-08.md). The initial checkout was hub `87a5717`, Core `e113cf6` and Puck `08aa8f4`. The work covered genlock (C1), the field store and fuzz campaign (C3), and the TV/VCR filter menu (C2). The results below are tied to specific builds, simulation cases or source reviews. Physical HDMI, SDRAM and receiver behaviour awaited bench measurements.

## Genlock, field-store and filter changes

- **C1.** Core `3aed0b7` keeps the complete vsync pulse after three early triggers cut a frame. The next frame can recover time in blanking. Both preserve the last blanking line, where display scaling and the row index reset. [Verification](evidence/C1.json)
- **C3.** A strict replay of seed 126 on `e113cf6` and C1 `629806f` found a stale SDRAM read and an X/Z pixel. The read fix alone left a previously unwritten ring slot visible. Checking the LOW write address, word number and data against the independent mixer stream caught an incorrect-address implementation. On `8d7b0e9`, the old stimulus passed across 216 lines with the strict checks intact. Unwritten ring slots display black. M4 and M6 built, the frozen 490-test suite passed and the fix merged as `edb85d0`. [Original finding and replays](../2026-10-07/LOW_BUF_FINDING.md) · [C3 acceptance](evidence/C3_fix.json)
- **C2.** The filter selection sends a requested TV/VCR setting to both TVP decoders. The controller reconciles the request when polls and any in-flight transfer complete. The OLED, OSD and log report the requested setting. Picture quality and lock with real video still required measurement. [Focused tests](evidence/C2_FOCUSED_ACCEPTANCE.json) · [Full-suite review](evidence/C2_SUITE_ROOT_REVIEW.json) · [Integration](evidence/C2_INTEGRATION.json)

## Fuzz coverage and recovery

The first 20 cases produced 14 passes and six failures. Three traces ended after an accepted SDRAM read but before its closing marker. Three exposed the first-frame check after BUF→LOW. The campaign runner was also revised so warnings, missing raw artifacts and surviving child processes could not hide behind an apparent pass. Later, seed 1249 produced 72 checked lines against the required 144. The run stopped at 49 passes and one failure while the display coverage was investigated. [Initial results](evidence/C3_initial_findings.json)

Core `2dca245` introduced an explicit `--recovery-fields` option, default zero. A clean suffix follows the original disturbed input without rewriting its bytes or control edges. Results with four clean fields therefore have their own run identity. On this version the 100 scaled seeds 1200–1299 passed with ten original fields, four recovery fields and density 1. Full-geometry NTSC and PAL checks and denser scaled cases have separate records. [100-seed result](evidence/recovery-group-1200-1299.json) · [Recovery acceptance](evidence/recovery-campaign-acceptance.json)

At density 2.5, all ten simulator processes for 1305–1314 returned PASS. The review could not exercise the required negative controls for 1309 within four recovery fields. A passive trace showed the early LOW triggers landing during genlock holdoff. A separately identified 44-recovery-field scenario met the review criteria. Its success applies to that longer input. The four-field limitation is preserved, and the already recorded 1310–1314 cases were reviewed separately. [Four-field discrepancy](evidence/recovery-dense-round-1305-1314-failure.json) · [Telemetry](evidence/seed1309-telemetry-probe.json) · [44-field replay](evidence/seed1309-recovery44-native.json)

The headline 260-seed campaign spans different source versions and stimulus histories. The original `db0035f` metadata covers 200 distinct seeds, 199 passes and one failure. The eventual account was 257 passes on the original stimuli and three with four clean recovery fields. Preserve those denominators and the 144-line coverage threshold when citing it. [Evidence inventory](evidence/mixed260-evidence-discovery.json)

## Revisions and FPGA builds

| Revision | Scope verified |
|---|---|
| `ff9bfec` | Fixed UP-RUN-01, a runner cache issue where a receipt could cover only some of the requested test identities. The frozen full run passed 683 tests in 43 files. [Fix](evidence/up-run-01-fix.json) · [Suite](evidence/core-ff9bfec-full-suite.json) |
| `0503dac` | 695 tests in 43 files, including seven formal proofs and fourteen expected counterexamples. M0, M4 and M6 builds were checked independently. [Suite and builds](evidence/core-0503-gate.json) |
| `46a1e4f` | 728 tests in 45 files. Nineteen cocotb XML reports included one deliberately failing SDRAM timing case with the expected tRCD violation. Default, HDMI, VINTERP and combined builds each have a separate record. [Suite](evidence/core-46a1-full-suite.json) · [Combined builds](evidence/core-46a1-combined-builds.json) |
| `bf05ac0` | 757 tests in 48 files. Default builds passed. With HDMI alone, M0/M4/M6 reached minimum reported frequencies of 152.09/105.22/106.04 MHz against 75 MHz. VINTERP alone also routed for M4 and M6. With **HDMI and VINTERP together**, M4 reached 96.75 MHz and M6 failed legal placement before timeout. [Suite](evidence/core-bf05-full-suite.json) · [HDMI](evidence/core-bf05-hdmi-builds.json) · [Combined placement failure](evidence/core-bf05-combined-builds-stop.json) |
| Puck `f210a10` | Pinned Core `bf05ac0` after the candidate passed three existing schematic/gateware tests. Earlier ESD and ADS1115 checks cover the named data-sheet properties and connections. Board-level protection, analog range and RF performance were still unmeasured. [Puck pointer](evidence/puck-link-bf05.json) · [Candidate tests](evidence/puck-bf05-candidate-gate.json) |

## Combined video path and remaining FIFO question

On frozen `bf05ac0`, the scaled BUF test passed 414,720 independently predicted RGB pixels, 324 lines and nine VIC 4 AVI packets through the real framebuffer and TMDS link. The later scaled LOW case passed ten frames, 360 active lines and 460,800 pixels with HDMI and VINTERP enabled. It exercised LOW's zero interpolation weight. Full PAL/VIC 19, standard changes and physical display compatibility remained separate questions. [BUF trace](evidence/core-bf05-combined-native-scenario.json) · [LOW trace](evidence/core-bf05-combined-low-ntsc.json)

On October 16, Core `b4a5db7` added a registered FIFO read path at the two mixer inputs. Four targeted FIFO cases and the runner fixture passed. Two selected registered-FIFO formal proofs and their counterexample were checked separately. Both mixer scenarios agreed with the reference model (72 decisions/25,920 words and 144 decisions/31,320 words). **The mixer check remained inconclusive** because a deliberately late read register also produced the same 72 decisions and 25,920 words. The available trace lacked per-edge input-empty, pop and read-data observations. An idle read cycle might have masked the timing change. The group paused further runs pending a requirement that could distinguish the two behaviours. [Targeted checks](evidence/core-b4a5-targeted-gate.json) · [Mixer stop](evidence/core-b4a5-mixer-fifo-stop.json) · [Interpretation](evidence/core-b4a5-mixer-negative-cause-audit.json)

## Supporting records

### Genlock, field-store checks and runners

- [C2 SUITE ACCEPTANCE](evidence/C2_SUITE_ACCEPTANCE.json) · [C2 BUILD GATE](evidence/C2_BUILD_GATE.json) · [C2 BUILD ROOT REVIEW](evidence/C2_BUILD_ROOT_REVIEW.json) · [C2 FOCUSED FAILURE REVIEW](evidence/C2_FOCUSED_FAILURE_REVIEW.json)
- [seed126 triage](evidence/seed126-triage.json) · [seed126 39c7dc9](evidence/seed126-39c7dc9.json) · [checker ring binding](evidence/checker-ring-binding.json) · [seed126 8d7b0e9](evidence/seed126-8d7b0e9.json)
- [C3 campaign](evidence/C3_campaign.json) · [AIO MONEAGLE 2026 10 09](../../bench/AIO_MONEAGLE_2026-10-09.md) · [C3 bench packet](evidence/C3_bench_packet.json) · [C3 campaign 606659f](evidence/C3_campaign_606659f.json)
- [C3 active display window](evidence/C3_active_display_window.json) · [seed1345 baseline review](evidence/seed1345-baseline-review.json) · [seed1345 extended contract](evidence/seed1345-extended-contract.json) · [seed1345 extended acceptance](evidence/seed1345-extended-acceptance.json)
- [seed1345 suffix review](evidence/seed1345-suffix-review.json) · [upstream suite runner audit](evidence/upstream-suite-runner-audit.json) · [up run 01 council](evidence/up-run-01-council.json) · [upstream 0503 source audit](evidence/upstream-0503-source-audit.json)

### Recovery and individual seeds

- [field growth audit](evidence/field-growth-audit.json) · [generic suffix pure review](evidence/generic-suffix-pure-review.json) · [recovery native 1400](evidence/recovery-native-1400.json) · [recovery native 1601](evidence/recovery-native-1601.json)
- [core recovery helper](evidence/core-recovery-helper.json) · [recovery scaled pal 1600](evidence/recovery-scaled-pal-1600.json) · [recovery full ntsc 1500](evidence/recovery-full-ntsc-1500.json) · [recovery round adapter](evidence/recovery-round-adapter.json)
- [recovery round 1201 1203](evidence/recovery-round-1201-1203.json) · [recovery round 1204 1208](evidence/recovery-round-1204-1208.json) · [recovery round 1209 1218](evidence/recovery-round-1209-1218.json) · [recovery round 1219 1238](evidence/recovery-round-1219-1238.json)
- [recovery round 1239 1258](evidence/recovery-round-1239-1258.json) · [recovery round 1259 1278](evidence/recovery-round-1259-1278.json) · [recovery round 1279 1299](evidence/recovery-round-1279-1299.json) · [recovery dense round 1300 1304](evidence/recovery-dense-round-1300-1304.json)
- [seed1309 low trigger triage](evidence/seed1309-low-trigger-triage.json) · [seed1309 recovery window pure](evidence/seed1309-recovery-window-pure.json) · [remaining 1310 1314 replay](evidence/remaining-1310-1314-replay.json)

### Core builds, source audits and Puck revisions

- [core bf05 combined low preflight](evidence/core-bf05-combined-low-preflight.json) · [core bf05 combined native preflight](evidence/core-bf05-combined-native-preflight.json) · [puck bf05 integration preflight](evidence/puck-bf05-integration-preflight.json) · [core bf05 combined placement audit](evidence/core-bf05-combined-placement-audit.json)
- [core bf05 default builds](evidence/core-bf05-default-builds.json) · [core bf05 vinterp builds](evidence/core-bf05-vinterp-builds.json) · [gowin.cpp](https://github.com/trabucayre/openFPGALoader/blob/bf2b52916e7b6216ba1cc0b30933827d7735b05d/src/gowin.cpp) · [spiFlash.cpp](https://github.com/trabucayre/openFPGALoader/blob/bf2b52916e7b6216ba1cc0b30933827d7735b05d/src/spiFlash.cpp)
- [upstream 072dbd source audit](evidence/upstream-072dbd-source-audit.json) · [esd9b-d.pdf](https://www.onsemi.com/pdf/datasheet/esd9b-d.pdf) · [esd9b](https://www.onsemi.com/products/discrete-power-modules/esd-protection-diodes/esd9b) · [tvp5150am1.pdf](https://www.ti.com/lit/ds/symlink/tvp5150am1.pdf)
- [puck aed469 esd reference audit](evidence/puck-aed469-esd-reference-audit.json) · [puck aed469 source audit](evidence/puck-aed469-source-audit.json) · [upstream df512 source audit](evidence/upstream-df512-source-audit.json) · [core 46a1 default builds](evidence/core-46a1-default-builds.json)
- [core 46a1 vinterp builds](evidence/core-46a1-vinterp-builds.json) · [core 46a1 hdmi builds](evidence/core-46a1-hdmi-builds.json) · [puck link 46a1](evidence/puck-link-46a1.json) · [puck 82444 source audit](evidence/puck-82444-source-audit.json)
- [ADS1115IDGSR](https://www.ti.com/product/ADS1115/part-details/ADS1115IDGSR) · [ads1115](https://www.ti.com/lit/gpn/ads1115) · [puck ads1115 reference audit](evidence/puck-ads1115-reference-audit.json) · [puck rssi claim council stop](evidence/puck-rssi-claim-council-stop.json)
- [upstream bf05 source audit](evidence/upstream-bf05-source-audit.json) · [core bf05 collection pure](evidence/core-bf05-collection-pure.json) · [upstream 46a1 source audit](evidence/upstream-46a1-source-audit.json) · [upstream b4a5 source audit](evidence/upstream-b4a5-source-audit.json)
- [core b4a5 registered fifo formal](evidence/core-b4a5-registered-fifo-formal.json)
