# Home work plan (2026-10-12)

> Historical snapshot from 2026-10-17. Current status is in [Work plan](ARBETSPLAN.md).

Available at home: Tang Nano 20K, S2-OSD AIO camera/transmitter, Eachine Moneagle, computer, and one HDMI display/TV. These tasks do not depend on each other; incomplete work can remain open. Agent-owned software tasks are listed separately.

## Bench tasks (owner)

1. **M0 on HDMI display:** flash `m0_testpattern` via `gateware/build.sh`/`openFPGALoader` or archived image. Check image, time to image, display-reported mode (expected 720p60); try a second display if available. Record model/result in `docs/bench/`.
2. **M2a memory test:** Tang + USB only. Run phases 180°, 225°, 270° per Core README/BRINGUP. Read UART (`/dev/ttyUSB1` is usually BL616’s second port); record clean phases/read points. No camera needed.
3. **Read home display EDIDs:** use Monitor Asset Manager/AW EDID Editor on Windows or `edid-decode` on Linux. Save `docs/bench/edid/<display>.txt`; supports goggles compatibility research.
4. **Moneagle latency baseline:** camera → transmitter → Moneagle, film with phone high-speed mode following Core `tests/latency/`. Record PAL/NTSC and channel; compare glass-to-glass latency with project.
5. **Purchase decision:** research proposes a narrow test set (HDZero BoxPro, Walksnail Goggles X, XREAL One plus powered HDMI-to-USB-C adapter) and a full set. Choose one; check if industrial-temperature decoder can be purchased in small quantities (agents may not do purchasing checks). Materials list was task 6.

## Software tasks (no board required)

6. Add AVI infoframe to `dvi_tx_gowin.v`: VIC 4 720p60, VIC 19 720p50, RGB/range flag; retain DVI parameter. Simulate packet/TMDS decode, build M0/M4/M6, preserve HDMI pin check.
7. Parameterize where LOW’s variable 750/751st line sits (before/after vsync) in `genlock_timing.v`; formal and LL tests for both placements.
8. Document 1080p options for glasses: external 720p→1080p60 scaler, external HDMI transmitter on rev B, or larger FPGA; include needed measurements; build nothing.
9. Add goggles measurement sheet: five-stage EDID/mode matrix/latency plan to [Hardware measurement sheets](MATPROTOKOLL.md), task 7.

## Records

Put bench results in `docs/bench/` and implementation/document changes in the dated work plan. The original process expected pushes to `main` for end-of-day review; this is historical workflow, not current guidance.
