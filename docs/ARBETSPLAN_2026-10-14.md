# Work plan dated 2026-10-14: tasks 21–30

> Historical snapshot from 2026-10-17. The living plan is [Work plan](ARBETSPLAN.md).

At the start: Core `main` `072dbde` (757 tests passed on `2b67dea`; M0/M4/M6 builds with/without `HDMI=1` and `VINTERP=1`, I/O registers enabled); Puck `main` `f210a10` (126 parts, rev A layout note); hub `main`. Tasks 1–20 were complete except task 18 (KiCad installation). The earlier work plan has rules; [October 13 overnight plan](NATTPASS_2026-10-13.md) identifies protected commits.

New issues prompting this plan: M6 `HDMI=1` + `VINTERP=1` failed placement after 57 minutes though each option built alone; three unmerged Vibe branches overlapped or were superseded; RSSI, SCAN, flash, and HDMI packet logic lacked independent adversarial review.

| ID | Task | Historical completion/status |
|---|---|---|
| 21 | Make M6 build with both `HDMI=1` and `VINTERP=1`, or clearly reject the combination | Done: Core `c822606`, 2026-10-14. LUT placement issue resolved; mixer FIFOs moved to block RAM; both options build in M6. |
| 22 | Resolve three Vibe branches | Done: Core `b4a5db7`. Cocotb output fingerprint fix merged; redundant formal branch and superseded Puck pin branch removed. |
| 23 | Second adversarial review of RSSI, scan, flash, HDMI packets, interpolation, `WAIT_BEFORE_VSYNC` | Done: hub report/repro `4ded81a`; Core fixes `8a71a0a` (RS-1/FL-1) and strict xfails for #21–24. 767 pass + 3 xfail; M4/M6 built. |
| 24 | Quick and full suites | Done: Core `ff2efce`, 2026-10-17. Quick list selected by measured time: 702/771 tests, 235 s; full suite 907 s. Rules documented. |
| 25 | Pre-hardware baseline | Done: Core `ff2efce`, Puck `c80ed57` pointing to Core tag, hub `fc25a74`; M0/M3/M2a/M4/M6 built. See [release record](RELEASE_v0.1-prehw.md). |
| 26 | KiCad project for rev A (task 18) | Done: Puck `b589ab3`, 2026-10-14; owner approved; KiCad 9.0.9 in WSL, zero DRC errors; 245 unconnected pads are unrouted. |
| 27 | Research index | Done: hub `25b099e`, 2026-10-17; dated subject/status/decision links reviewed line by line. |
| 28 | Consolidate living plan | Done: hub `8bf8927`, 2026-10-17. `ARBETSPLAN.md` is current; dated plans are historical and link to it. |
| 29 | Clean branches in Core/Puck/hub | Done 2026-10-17. Fully merged remote branches removed; unique branches listed with owner/difference. Later cleanup is in [Publication cleanup, November 27](STADNING_2026-11-27.md). |
| 30 | Research receiver IC markings in premium products | Done: hub `0f6c1dc`, 2026-10-17. No FCC IDs for five products; HDZero source uses RTC6715; SteadyView uses RTC6715 interface; IC in rapidFIRE/Fusion/Scout unverified; RichWave has no different 5.8 GHz receiver. Sensitivity differences appear tied to board revision. See [research note](../research/MOTTAGARKRETSAR_2026-10.md). |

Task 23 was the largest; task 30 was research and could run separately. This file records history only; consult `ARBETSPLAN.md` for current work.
