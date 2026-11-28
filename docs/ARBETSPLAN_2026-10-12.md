# Work plan dated 2026-10-12: remaining pre-board tasks

> Historical snapshot from 2026-10-17. The living plan is [Work plan](ARBETSPLAN.md).

Baseline: Core `main` `2dca245` plus test fix from 2026-10-12; 651 tests passed. Puck `main` points to Core. Earlier work is in [October 5 post-review plan](ARBETSPLAN_2026-10-05.md). This list was intended for software work before hardware; board measurements are listed at the end. Follow `AGENTS.md` and protect the LOW gate, mixer F boundary, and released fields until the cited Core commits have been read. One task at a time, branch from `main`, push commits; merge only with full suite and required builds.

## Tasks and historical status

| ID | Task | Recorded outcome |
|---|---|---|
| 1 | Parallel suite runner and build-directory audit | Done: Core `5314ed1`, 2026-10-12. One process per simulation, bounded concurrency, combined report/exit code; duplicate build dirs audited. |
| 2 | M6 seed-dependent routing | Done: Core `65ecf36`, 2026-10-12. Root cause addressed; M6 routes for seeds 0–3. |
| 2b | I/O-cell registers on SDRAM tops (owner approved) | Done: Core `ae993f8` / README `75e5e53`, 2026-10-12. Later board evidence changed default; see [decision record](BESLUT_2026-10-12.md) and task 47 in living plan. |
| 3 | Complete C3 fuzz campaign | Done: Core `812ed91`, 2026-10-12. Remaining 60 seeds run; seed 1345 extended or fixed; campaign totals in Core `gateware/sim/FUZZ_2026-10-07.md`. |
| 4 | Simulation checks for open formal points | Done: Core `47b66e5`, 2026-10-12. Assertions cover setup margin and prevent read before final line word; delayed-writer negative control. |
| 5 | Align plan and README status | Done: Core `3d4ed8f`, hub; task/pass status and 62-byte log described. |
| 6 | Bring-up material list | Done: hub `4777abd`, 2026-10-12; [Bring-up materials](MATERIAL_UPPSTART.md). |
| 7 | Milestone measurement protocol | Done: hub `be19bfa`, 2026-10-12; [Hardware measurement sheets](MATPROTOKOLL.md), including display/goggles, finished receiver, and TV/VCR measurements. |
| 8 | Documentation consistency audit | Done: Core `0503dac`, hub `d6cb62d`, 2026-10-12. |
| 8b | Apply purchasing rule | Done: hub `b6f4968`, Puck `1404485`, 2026-10-12. Store names/links and stock removed; identifiers and manufacturer links retained; dated research prices allowed. |
| 9 | Optional vertical interpolation (`VINTERP`, default off) | Done: Core `83476b1`, 2026-10-12. Model/tests/negative control; M4/M6 both builds; LUT/Fmax costs recorded. |
| 10 | HDMI mode with AVI infoframe | Done: Core `9164d12`, 2026-10-12. VIC 4/19, RGB/range flag and packet decoder tests; DVI remains default; M0/M4/M6 built. |
| 11 | Choose variable LOW line position | Done: Core `46a1e4f`, 2026-10-13. Parameterized before/after vsync, formal/LL checks pass; default after vsync because 16-line ring cannot cover later start. |
| 12 | Research 1080p path for XR glasses | Done: hub `e012835`, 2026-10-13. Three paths and required measurements documented; no decision/build. Owner decision 6 stands. |
| 13 | RSSI ADC on rev A (Puck) | Done: Puck `82444fa`, 2026-10-13. ADS1115 at 48h; receiver RSSI range not measured. |
| 14 | Core RSSI read/calibration/health/log | Done: Core `3bb863b`, 2026-10-13. Model/negative control; warning affects pairing/health, not line suppression; real thresholds remain bench work. |
| 15 | Auto-scan and saved settings | Done: Core `bf05ac0`, 2026-10-13. SCAN uses lock/noise; flash model and negative control; M6 builds. On-board write not tested. |

Task 9 was the largest of the first nine. Tasks 10–12 followed goggles research; 13–15 followed RX5808 diversity research. Task 3 was compute-heavy and could run alongside documentation, with heavy builds serialized.

## Requires the board

M0 display; M3 probe; M2a SDRAM phase; M2 image through field store; M4 two receivers; M6 menu/log. Later additions: TV/VCR filter, lock flag, LOW genlock cut on real HDMI display, and comparison with HDMI receiver. Current procedures are in [Hardware measurement sheets](MATPROTOKOLL.md).

## Excluded for a reason

- TI TVP5150 firmware patch requires private patch data; multibyte I²C support is available.
- Tang Nano 20K has no ADC; RSSI needs an external device.
- One-mode choice, IOB registers, licence, ESD clamp, and 1080p were owner decisions.
- Order rev A only after M4 works on modules.
