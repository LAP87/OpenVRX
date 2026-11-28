# Work plan

This is the only living OpenVRX plan (started 2026-10-17). Dated plans and overnight reports are historical records; the index is at the end. Add new decisions, task IDs, and status here.

## Current status (source snapshot: 2026-11-07)

The first hardware checks succeeded on a Tang Nano 20K: M0 output and corrected motion passed, including a flash power cycle (private bench image plus the fix in Core `b440ece`, task 46). M2a passed on 2026-10-21 after disabling `IOREG=1` by default (`4aa41f2`, task 47). The first camera image reached HDMI on 2026-10-22 through XIAO/C5VRX → resistor DAC → TVP5150 module → M4. It was noisy with wandering hue from the source; the M6 SDRAM self-test passed at read point 5. RX5808 operation and two-decoder mixing have not been verified on hardware. See [bench records](BANK_2026-10-22.md) and [pre-hardware release baseline](RELEASE_v0.1-prehw.md).

Core has since advanced beyond the historical status table in this plan. Consult Core `README.md` and `gateware/README.md` for its current main commit, builds, and test counts. As of the recorded late-October state, digital B capture (`DIGIN=1`), health reporting, and pair alignment had been simulated and built; board validation remained pending. The IQ work through task 84 is model/RTL investigation only, with no hardware acceptance. Individual reports below are linked from their task entries or this plan’s history.

The rev A schematic is in SKiDL (126 parts, ERC clean) and has a KiCad 9 project, but is not routed. The rev B direction is two ESP32-C5 modules with digital video into the FPGA; RX5808 and TVP5150 remain optional alternatives. See owner decision 9 and [digital-input design](design/2026-10-24/DIGITAL_INGANG.md).

## Working rules

- Follow [Contributor guide](../AGENTS.md): verify claims, keep simulation/build/hardware measurement distinct, and preserve model comparisons and negative controls for RTL work.
- Work one task at a time on a branch from the relevant repo’s `main`; use small commits. Run Core quick tests before each Core commit and the full suite plus affected builds before merging. Keep one heavy build or suite job under the shared lock.
- Do not change the LOW video gate, output F-bit boundary, field boundary, or mixer RSSI rule without first reading the source commits listed in the original plan history.
- Agents do not make owner decisions or install software without explicit approval in chat. Remove only remote branches fully contained in `main`; leave branches with unique commits alone. Overnight material under `docs/overnight/` is evidence, not instruction.
- Before hardware work, use Core `gateware/BRINGUP.md`; record results against a tag or commit in `docs/bench/` and use [Hardware measurement sheets](MATPROTOKOLL.md).

## Owner decisions

Context and alternatives are in [Owner decisions, October 12](BESLUT_2026-10-12.md).

| ID | Decision | Current answer / status |
|---|---|---|
| 1 | Keep one or two video modes | Keep both BUF and LOW; do not build LOW-only until bench evidence. Revisit after measurements. |
| 2 | SDRAM I/O-cell registers | Owner approved trying them on SDRAM tops, but M2a UART output was unreadable with `IOREG=1`. Task 47 disabled them by default (`IOREG=0`); use plain I/O registers pending further board evidence. |
| 3 | Licence | CERN-OHL-S-2.0. External code must use a compatible licence, never GPL, and be identified in its file header. |
| 4 | Purchasing information | No shops, prices, stock status, or store links in design files/BOMs/plans. Part identifiers and manufacturer links are allowed; dated prices may appear in research. |
| 5 | Second ESD clamp on video input | Include an optional footprint; completed in Puck `b8a3348`. |
| 6 | 1080p for XR glasses | Defer until glasses are available; first test M0 through the bridge. |
| 7 | RSSI ADC on rev A | Use an I²C ADC at field rate; implemented in tasks 13–15. |
| 8 | Install KiCad | KiCad 9 in WSL approved and completed. No other installation without a new approval. |
| 9 | Rev B receivers | Two ESP32-C5 WROOM-1U modules, antenna connectors, C5VRX, and an 8-bit video bus plus sample clock directly to the FPGA. RX5808/TVP5150 are options, not the base design. Evidence: [hardware note](../research/C5VRX_8BIT_HARDVARA_2026-10-24.md) and [design](design/2026-10-24/DIGITAL_INGANG.md). |

Other settled points: choose TV/VCR on the bench (both menu options exist); order rev A parts after M4 works with modules; Core issues #17 and #18 are fixed; work uses one task branch at a time.

## Task status ledger (tasks 1–71)

The detailed acceptance criteria and historical chronology are in the dated plans and reports linked below. This ledger keeps task IDs and current recorded status together. “Complete” means the planned software/document deliverable is complete; board verification is stated separately where still open.

| Task ID(s) | Scope | Status |
|---|---|---|
| 1–8 | Initial plan, mixer, pins/startup, SDRAM, output, small items, research, initial board list | Complete as recorded in [2026-10-05 plan](ARBETSPLAN_2026-10-05.md). Hardware measurements stayed open. |
| 9 | BUF vertical interpolation (`VINTERP`) | Complete, Core `83476b1`; default off, both M4/M6 variants built; screen quality unmeasured. |
| 10 | HDMI AVI infoframe option | Complete, Core `9164d12`; DVI remains default; display test open. |
| 11 | Variable LOW line before/after vsync | Complete, Core `46a1e4f`; default after vsync. |
| 12 | 1080p options research | Complete, hub `e012835`; no owner choice/build. |
| 13 | Rev A RSSI ADC | Complete, Puck `82444fa`; ADS1115, real receiver span unmeasured. |
| 14 | Core RSSI calibration/health/log | Complete, Core `3bb863b`; real warning threshold awaits bench. |
| 15 | SCAN and saved settings | Complete, Core `bf05ac0`; on-board persistence unmeasured. |
| 16 | Re-run C3 seeds after field-store fix | Complete, Core `df512fe`. |
| 17 | Rev A layout guide | Complete, Puck `aed469b`. |
| 18 | KiCad starter project | Complete later under task 26, Puck `b589ab3`. |
| 19 | Document flash settings recovery | Complete, Core `2b67dea`; hardware flash test open. |
| 20 | Codex acceptance gates | Complete, Core `072dbde` plus hub acceptance comment. |
| 21 | Combined M6 `HDMI=1` + `VINTERP=1` build | Complete, Core `c822606`. |
| 22 | Resolve Vibe branches | Complete, Core `b4a5db7`. |
| 23 | Adversarial review of RSSI/SCAN/flash/HDMI/interpolation | Complete: hub `4ded81a`; Core `8a71a0a`, with remaining strict xfails tracked. |
| 24 | Quick/full test runner | Complete, Core `ff2efce`; quick list 702/771, full 907 s at that baseline. |
| 25 | Pre-hardware tags | Complete: Core `ff2efce`, Puck `c80ed57`, hub `fc25a74`. |
| 26 | KiCad rev A project | Complete, Puck `b589ab3`; unrouted. |
| 27 | Research index | Complete, hub `25b099e`. |
| 28 | Single living plan | Complete, hub `8bf8927`. |
| 29 | Remote branch cleanup | Complete; later cleanup recorded in [Publication cleanup, November 27](STADNING_2026-11-27.md). |
| 30 | Identify receiver ICs | Complete, hub `0f6c1dc`; several premium-product ICs remain unverified. |
| 31 | First bench day: M0/M2a/EDID/latency | Partial: M0 and M2a passed; EDID/multiple displays/remaining measurements open. |
| 32 | Order/confirm modules | Owner orders recorded 2026-10-22; complete material confirmation remains owner-led. |
| 33 | Core #21 RSSI margin | Complete, Core `e77fac6`; `MARGIN_PCT=10`, bench setting still required. |
| 34 | Core #22 SCAN ties | Complete, Core `e77fac6`; equal score retains start channel; RSSI tie-break awaits bench. |
| 35 | Core #23 HDMI range | Complete, Core `c852cb9`; FULL default, LTD scales to 16–235; display choice unmeasured. |
| 36 | Core #24 `VINTERP` proof | Complete, Core `78fbb41` within stated geometry; larger source-line case is documented as a formal gap. |
| 37 | Rev A schematic round 2 | Open before board order. |
| 38 | Rev B concept | Open after bench/M4 evidence. |
| 39 | Codex root acceptance | External review item. |
| 40 | Goggles/XR test set | Owner decision open. |
| 41 | Receiver/3.3 and 5.8 GHz module research | Complete, hub `9a65d67`; research notes 3.3 GHz is not licence-free in Sweden. |
| 42 | Flight view/menu/HOLD/save status | Owner-approved and merged 2026-10-21, Core `fcad832`. |
| 43 | Receiver boundary description | Complete, Puck `06e7f0e`. |
| 44 | SDR card research for PC analog-video capture | Complete, hub `5530d51`. |
| 45 | Double-height OSD | Open; requires owner decision. |
| 46 | M0 motion fix | Complete, Core `b440ece`; 5,000-frame model regression; board check recorded. |
| 47 | M2a unreadable UART | Complete, Core `4aa41f2`; `IOREG=0` default fixes board readout. |
| 48 | TVP address build option then auto-detection | Complete: `TVP_ADDR=5D`, then task 50 auto-detection. |
| 49 | Plain I/O registers / SDRAM self-test | Complete, Core `5d1ee55`; hardware sweep/self-test follow-up remains. |
| 50 | Try TVP addresses 5C/5D | Complete, Core `717847e`; YOUT7/RESETB physical check remains. |
| 51 | Treat unknown decoder status as bad; faster poll | Complete, Core `3fa56b5`; free-run/line-spread bench check remains. |
| 52 | Small findings F2/F7–F10/F13 | Complete, Core `e71a268`. |
| 53 | `LOW=1` M4 build option | Complete, Core `50273d3`; built, not by itself a hardware validation. |
| 54 | Second bench day / analog receiver checks | Partial: first C5VRX image and M6 self-test recorded; TV/VCR, RSSI/noise, and dual-receiver checks remain. |
| 55 | Computer-controlled bench tools | Complete, hub `1bcf341`; continuous UART log exposed BL616 bridge silence (power cycle needed). |
| 56 | C5VRX host console | Code complete, hub `9264e46`; device/usbipd hardware route remained unverified. |
| 57 | HDMI capture and quality metrics | Code complete, hub `933924f`; UVC grabber and M0 real-capture calibration remain. |
| 58 | M6 UART command channel (`DEVCMD=1`) | Complete, Core `26e6fa2`; built/simulated, board UART test blocked by bridge. |
| 59 | UART field dump | Complete, Core `8a92575`; built/simulated, board capture not verified. |
| 60 | Bench quality loop | Plan complete, hub `5997d9c`; measurements not run, paired-line instrumentation absent. |
| 61 | Reproducibility/CI draft | Guide complete, hub `43e454a`; Core CI remains unmerged/unrun pending owner choice. |
| 62 | Bench-rig materials | Complete, hub `0c16fca`; purchasing remains owner-controlled. |
| 63 | C5VRX GPIO2 sample-clock build | Built 2026-10-24; later upstream clock PR had unresolved pin/Q-sign issue. |
| 64 | `cvbs_capture` digital composite input | Complete and merged; simulated/build documented in Core README; real-board test is task 68. |
| 65 | FPGA color demodulation | Open after task 67. |
| 66 | Rev B C5 module hardware note | Planned Puck design deliverable after digital-video validation; still part of rev B work. |
| 67 | IQ receiver-boundary simulation | Model work opened; later model-only outcomes are tasks 73–84. |
| 68 | Direct C5→M4 first hardware test | Partial: unstable image observed; later level/line-start fixes built, final board verification open. |
| 69 | Digital B health/probe | RTL and probe complete/merged; B dump and two-channel pairing on hardware open. |
| 70 | Orange Pi 5/RTL8852BE probe | Level 2 reached; owner paused receiver exploration; probe retained as tool. |
| 71 | Digital bus pair alignment | Complete in simulation/build and merged as Core `2b90f96`; load/compare on board remains open. |
## Open work

### Needs the board

| Task | Work / owner | Status |
|---|---|---|
| 31 | Bench day 1: M0 on displays, M2a phase/read point, home-display EDIDs, camera-to-Moneagle latency. Owner. | Partly complete: M0 and M2a verified; multiple displays, EDID, and remaining measurements are open. See [handoff](bench/HANDOFF_CLAUDE_2026-10-20.md), [bench record](BANK_2026-10-21.md). |
| 32 | Order/confirm modules for M3/M4 and check materials. Owner. | Orders recorded 2026-10-22; check [Bring-up materials](MATERIAL_UPPSTART.md). |
| 37 | Rev A schematic round 2: expose OLED and RX5808 SPI in the sandwich, complete connector/pin and BOM updates. | Open before board order; routing is owner-led. |
| 38 | Rev B concept after bench; specify receiver, LNA/filter options, 5 V power, RSSI ADC, and 1080p path. | Open after task 31/M4 evidence. |
| 40 | Goggles/XR display test set. Owner. | Open. |
| 54 | Bench day 2 and remaining analog receiver checks. | First C5VRX-to-HDMI image and M6 self-test recorded; TV/VCR, noise, RSSI, and receiver/mixer checks remain. See dated bench reports and measurement sheets. |
| 60 | Run the bench quality loop from [Bench guide](BENCH.md). Owner. | Plan exists; paired-line mixer statistics are not yet instrumented. |
| 68 | Direct C5-to-M4 digital-video bench test. | Initial hardware image was unstable; level and line-start changes were simulated/built, with later bitstreams not yet recorded as board-verified. See [Digital input results and pin correction](bench/DIGITAL_B_RESULTAT_2026-10-27.md). |
| 69 | Validate digital B health and capture/field dump before two-channel test. | RTL/model and probe exist; B dump and pairing on hardware remain open. |
| 70 | Orange Pi 5 / RTL8852BE capture probe. | Level 2 achieved; receiver exploration paused at owner’s request. Probe retained under `tools/opi5/`. See [result](bench/OPI5_RTL8852BE_RESULTAT_2026-10-27.md). |
| 71 | Validate digital-bus pair alignment on hardware. | Simulated/built and merged to Core `main` (`2b90f96`); load and compare the bitstream at the next bench session. Noise-driven lost fields remain outside this task. |

### Software / research follow-up

- Core #22 (task 34) retains the starting channel on equal SCAN scores; RSSI tie-break needs bench data.
- Core formal finding on `VINTERP` above `V_ACTIVE/2` source lines is documented in Core `gateware/formal/README.md` §7; correction is optional follow-up.
- Core quick-test list should be regenerated after new tests are added, based on the next full run.
- Task 39 root acceptance is an external review item.
- Task 45 (double-height OSD) requires owner decision; it is open.
- Rev A routing belongs to the owner. Rev B implementation must wait for bench evidence.

### IQ and capture investigations (tasks 72–84)

All entries below are bounded software/model investigations. They do not establish physical calibration or hardware acceptance. Preserve their reports, raw data, and hashes.

| Task | Result and status |
|---|---|
| 72 / [Core #29](https://github.com/LAP87/OpenVRX-Core/issues/29) | Reproduced six paired-sample/noise failures; broad-pulse fragmentation prevents field start. Disabled proposal retained 87,480 words across original and extra seeds. Model-only; no RTL or main merge. Core `ed65b29`, [PR #30](https://github.com/LAP87/OpenVRX-Core/pull/30). |
| 73 / [Core #27](https://github.com/LAP87/OpenVRX-Core/issues/27) | Color model corrected; target missed at 23/31/62 and met at 13/25/50, where luma scale was weak. No color/RTL/hardware acceptance. Core `6d02d65`, [PR #31](https://github.com/LAP87/OpenVRX-Core/pull/31). |
| 74 / [Core #28](https://github.com/LAP87/OpenVRX-Core/issues/28) | First PLL-FM model: SNR improved 1.53–4.77 dB, but sync target failed at 8/12 dB. Open; no RTL or merge. Core `81a448c`, draft [PR #32](https://github.com/LAP87/OpenVRX-Core/pull/32); see [partial report](IQ_PLL_PARTIAL_2026-11-05.md). |
| 75 | Recovered 972 complete clean rows across both field phases; noisy cases did not meet the frozen structure and pixel budgets. Source timing/row identity remained unverified. Core `031bba0`, draft [PR #33](https://github.com/LAP87/OpenVRX-Core/pull/33). |
| 76 | Passive row accounting found the first 243 starts one index early: source row 20 has no start, row 21 is labeled 0; later fields align. No Core edit or hardware acceptance. See [row report](CAPTURE_STARTUP_ROW_2026-11-06.md). |
| 77 / [Core #34](https://github.com/LAP87/OpenVRX-Core/issues/34) | Native simulation matched all 351,252 model entries, but independently failed row identity on 243 first-field starts. This is a DUT counterexample, not a pass. See [native report](CAPTURE_STARTUP_NATIVE_2026-11-07.md). |
| 78 | Proposed post-EQ V-count calibration was not approved: external review got 0/3 yes because quota was exhausted. No retry or producer change. See [remaining software work](KVARVARANDE_MJUKVARUSPAR_2026-11-07.md). |
| 79 | Pixel provenance model checked 701,280 pixels and rejected eight corruptions; timing acceptance remains open. See [report](CAPTURE_PIXEL_PROVENANCE_2026-11-07.md). |
| 80 | Fixed noisy-profile diagnostics: 17 cases, six corruptions rejected; no new simulation or new quality claims. See [profiles](IQ_NOISY_PIXEL_PROFILES_2026-11-07.md). |
| 81 | Seed-2 gain telemetry: six corruptions rejected; phase-difference yielded 164 valid rows and zero within budget; PLL yielded zero rows despite 98.86% H-lock. Diagnostic only. See [report](IQ_GAIN_TELEMETRY_2026-11-07.md). |
| 82 | Passive vertical-state trace found two pulses reaching 600 but matching neither current nor pending line pulse; V arm stayed 0 through 1,050 active checks. See [report](IQ_VERTICAL_STATE_2026-11-07.md). |
| 83 | Predefined AVG16 field gate passed (723 rows, 3 V arms), but zero pixels passed and 377 row labels shifted. No default promotion. See [experiment](IQ_AVG16_EXPERIMENT_2026-11-07.md). |
| 84 | Native checks: six invocations succeeded; AVG16 still had 377 bad row labels and zero quality rows; V mask produced no words. No hardware acceptance. See [native fidelity](IQ_NATIVE_FIDELITY_2026-11-07.md). |

## Hardware measurement order

Use Core `gateware/BRINGUP.md` and [Hardware measurement sheets](MATPROTOKOLL.md), sheets 1–19. The board decides: BUF/LOW and display compatibility; 1080p; M2a timing/read point; TV versus VCR; RSSI warning threshold; HDMI range; decoder lock reporting; and mixer behavior with real receivers. Record the bitstream commit and setup with every result.

## Historical files

The [review of tasks 21–25](https://github.com/LAP87/OpenVRX/commit/17d91821547feed81be3e8ec77c550e31b5a916c#commitcomment-204744668) records the acceptance check for Core after `bf05ac0`.

Older plans and overnight notes remain linked here as an index. Their detailed chronology is historical; use this plan for current work.

| File | Coverage |
|---|---|
| [October 5 post-review plan](ARBETSPLAN_2026-10-05.md) | Initial review, phases 1–7, passes 1–11, board measurements |
| [October 12 work plan](ARBETSPLAN_2026-10-12.md) | Tasks 1–15 |
| [October 12 home bench plan](ARBETSPLAN_HEMMA_2026-10-12.md) | Home bench plan |
| [October 14 work plan](ARBETSPLAN_2026-10-14.md) | Tasks 21–29 |
| [October 13 overnight plan](NATTPASS_2026-10-13.md) | Tasks 16–20 |
| [October 6 overnight plan](NATTPASS_2026-10-06.md), [October 7 overnight plan](NATTPASS_2026-10-07.md), [October 7 full-chain noise campaign](NATTPASS_2026-10-07_LANG.md), [October 8 overnight plan](NATTPASS_2026-10-08.md) | Overnight passes, 6–8 October |
| [Gateware plan](GATEWARE_PLAN.md) | Gateware proposal dated 2026-10-01 |
