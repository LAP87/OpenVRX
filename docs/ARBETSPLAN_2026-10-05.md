# Work plan after the 2026-10-05 review

> Historical plan. The only current plan is [Work plan](ARBETSPLAN.md). Fine-grained logs and original wording remain in Git history. This file preserves the early review findings, milestones, and task IDs needed to trace later work.

## Initial status and work phases

| Phase | Scope | Recorded status |
|---|---|---|
| 0 | Issues and project plan (hub #3) | Done. |
| 1 | Line numbering from vertical blanking (Core #4) | Simulated and done. |
| 2 | Line mixer (Core #1/#2/#3/#5) | Simulated/built and done. |
| 3 | Startup and pins (Core #6/#8/#9/#12; Puck #1) | Core simulated/built; rev A RESETB moved to J6-18 (Puck `4a45f6a`). |
| 4 | SDRAM (Core #7) | Simulated/built; read phase/point required hardware memory test. |
| 5 | Video output (Core #10/#11/#15/#16) | Simulated/built. |
| 6 | Small items (Core #13/#14, hub #2, Puck #4) | Done except owner choices; Puck #2/#3 deferred to next schematic round. |
| 7 | Alternative paths (hub #1) | Three research notes completed. |
| 8 | Measurements when board available | Waiting for hardware. |

## Initial implementation record

The first implementation was organized into Core phases: line numbering (`92a2025`), mixer (`57cd08d`), startup/pins (`dc36058`), SDRAM (`db5ba3b`), output path (`dba75d9`, `9404d7d`, `5436a8f`), small fixes, and research (`e2ead95`). Most work was simulation and builds, not hardware. The original technical design and detailed requirements are in the historical source commit.

Key findings that continued to matter:

- Line numbering must follow SAV/EAV starts, not just count received lines. A damaged/missing sync code must not shift every later line in the field.
- Mixer pairs are matched by field and line; initial quality score used sync validity, line length, and luma HF energy. This was a hypothesis until real-receiver evidence.
- SDRAM phase/read point could only be settled by M2a on board.
- HDMI/1080p, receiver quality, RSSI range, TVP lock flags, and display compatibility needed hardware measurement.
- The first formal/RTL gaps and hardware questions were explicitly retained rather than treated as proven.

## Early findings and later task ledger

The following task IDs refer to the historical plan sequence. Current plan and outcomes are in [Work plan](ARBETSPLAN.md); dated plans cover tasks 1–29 and overnight work.

| Task range | Historical focus | Trace/status |
|---|---|---|
| 0 | Hub issues and plan | Completed. |
| 1–8 | Line numbering; mixer; startup/pins; SDRAM; output; small items; alternative research; board measurements | Implementation phases above; board measurements remained pending. |
| 9 | Optional `VINTERP` vertical interpolation in BUF, default off | Core `83476b1`; model/negative controls; M4/M6 both modes built; hardware image quality pending. |
| 10 | HDMI AVI infoframe build option (`HDMI=1`), retaining DVI default | Core `9164d12`; packet decoder and negative controls; M0/M4/M6 both modes built; no display validation at that time. |
| 11 | Place variable LOW line before/after vsync | Core `46a1e4f`; formal/LL checks; default after vsync because 16-line ring cannot cover later start. |
| 12 | Research 1080p options for XR glasses | Hub `e012835`; scaler, external HDMI TX, larger FPGA compared; no hardware choice. |
| 13 | Add RSSI ADC to rev A | Puck `82444fa`; ADS1115 at 48h, real receiver range unmeasured. |
| 14 | Core RSSI read/calibration/health/logging | Core `3bb863b`; simulation/model/negative controls; thresholds remain bench work. |
| 15 | SCAN and saved settings | Core `bf05ac0`; simulated/build complete; flash write not yet measured. |
| 16 | Re-run initial 200 C3 seeds after field-store fix | Core `df512fe`; campaign bookkeeping completed. |
| 17 | Rev A layout guide | Puck `aed469b`; dimensions, stackup, placement, routing, ground, thermal and mechanical constraints. |
| 18 | KiCad rev A starter project | Not done on 2026-10-13 because KiCad was absent and install approval had not been given. Later owner approved it; task 26/Puck `b589ab3`. |
| 19 | Document saved-setting startup/reset | Core `2b67dea`; first ordinary log row reports loaded values; no special startup line. |
| 20 | Codex acceptance gates | Core `072dbde` and hub acceptance comment; exact suite/build commit evidence listed. |
| 21 | M6 `HDMI=1` + `VINTERP=1` placement | Core `c822606`; FIFO LUT use moved to block RAM, combo builds. |
| 22 | Resolve three Vibe branches | Core `b4a5db7`; cocotb output fingerprint fix merged, redundant/superseded branches removed. |
| 23 | Adversarial review of RSSI/SCAN/flash/HDMI/interpolation | Hub `4ded81a`, Core `8a71a0a`; RS-1/FL-1 fixed and strict xfails retained for #21–24. |
| 24 | Quick/full suite workflow | Core `ff2efce`; 702/771 quick tests (~235 s), full suite 907 s. |
| 25 | Annotated pre-hardware tags | Core `ff2efce`, Puck `c80ed57`, hub `fc25a74`; see [RELEASE_v0.1-prehw.md](RELEASE_v0.1-prehw.md). |
| 26 | KiCad rev A project | Puck `b589ab3`; KiCad 9.0.9, zero DRC errors, 245 unconnected pads correspond to unrouted board. |
| 27 | Research register | Hub `25b099e`; notes indexed with date/topic/status/decision links. |
| 28 | Consolidate the living plan | Hub `8bf8927`; dated plans became history and point to `ARBETSPLAN.md`. |
| 29 | Clean remote branches | Completed 2026-10-17; later cleanup is in [Publication cleanup, November 27](STADNING_2026-11-27.md). |
| 30 | Identify receiver ICs in premium products | Hub `0f6c1dc`; HDZero source identifies RTC6715, SteadyView interface uses it, IC in Fusion/rapidFIRE/Scout unverified; see research note. |
| 49–52 | Logic-review follow-up: plain I/O registers, auto TVP address, unknown status bad, small findings | Merged by Core `e71a268`; 844 tests passed. On-board checks remained open. |
| 55–62 | Computer-operated bench, C5 console, image metrics, M6 UART commands/field dump, measurement plan, CI draft, rig inventory | Recorded in [October 23 overnight plan](NATTPASS_2026-10-23.md) and [Bench guide](BENCH.md). |

## C3 campaign and formal checks

Campaign history included a 260-seed C3 sweep. The final 60 seeds found the writer-entered-mid-line-after-LOW→BUF case counted as stored (seeds 1437/1445); field-store logic/model/regression fixed it. Seeds 1345, 1434, and 1444 passed after four clean recovery fields. Earlier campaign totals and source hashes are in Core `gateware/sim/FUZZ_2026-10-07.md`.

Formal margin checks were added for `frame_low`/`ll_low` before line 0 and for a row slot being written before read. At the time these were simulation assertions, not formal proofs. Recorded minimum margins were 22 µs, 1.3 µs, and 12.6 µs respectively; delayed-writer/late-signal negative controls were included.

## Hardware measurements that were planned

The original list covered: M0 on displays; M3 probe and signal loss; M2a SDRAM timing; M2 field-store image; M4 takeover/channel rewrite/interlaced field phase; M6 BUF/LOW latency, EMI, TV/VCR, lock flag, genlock cut, HDMI receiver comparison, goggles/EDID, RSSI, SCAN, and flash retention. Current procedures are in [Hardware measurement sheets](MATPROTOKOLL.md).

## Decisions requiring the owner

Owner questions from the first planning round were video modes, I/O-cell registers, licence, purchasing rules, second ESD clamp, and 1080p for XR glasses. Decisions and later updates are in [Owner decisions, October 12](BESLUT_2026-10-12.md) and the live plan. Agents do not decide these independently.

## Later pass records

- Tasks 21–30 and their completion details: [October 14 work plan](ARBETSPLAN_2026-10-14.md).
- Tasks 49–52: [October 21 overnight plan](NATTPASS_2026-10-21.md).
- Tasks 55–62: [October 23 overnight plan](NATTPASS_2026-10-23.md).
- Tasks 72–84: [Work plan](ARBETSPLAN.md) and the linked IQ/capture reports.
