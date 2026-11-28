# Council, 2026-10-21: after the first days on the board

Two reviewers (Opus 5.5), each with a separate brief, synthesized by Fable as chair. Their reports are [logic review](LOGIKGRANSKNING.md) (15 findings in the video/control chain, code review plus one Icarus run) and [receiver alternatives](MOTTAGARE_ALTERNATIV.md) (receiver paths now and for the product; dated prices in `research/MOTTAGARE_ALTERNATIV_2026-10-21.md`). The council advises; the owner decides.

## What the board had shown

M0 test picture; M2a accepted (read point 5 clean with margin when I/O-cell registers are disabled); S1/S2; UART path; and a TVP module producing clock, I2C at address 5D and free-running NTSC timing ([bench report](../../BANK_2026-10-21.md)). Two fault classes escaped simulation: a counter wraps after 778 frames (no simulation ran that long), and I/O-cell registers with CE/SET/RESET misbehave with this toolchain. No video signal had reached the decoder yet.

## Recommendations

1. **Get the first picture through LOW, not BUF.** Logic-review F1: SDRAM read timing depends on the build while the DQ register has clock enable and no I/O timing constraints; M2a's accepted read point applies only to its build, not M4/M6. LOW avoids SDRAM. M4 lacks a LOW build option; add one to `build.sh` (task 53). M6 already exposes `LAT LOW` in its menu.
2. **Make M2a evidence apply across tops** (task 49): capture DQ in a plain flip-flop every clock and qualify in the next stage; build with only `--vopt ireg_in_iob`, gated by `iob_regs.py --strict`. Apply the same principle to decoder YOUT inputs (F5). Retain the intent of decision 2 without the toolchain hazard. Recheck the M2a sweep on hardware and show an SDRAM self-test in `fb_backend` for every build.
3. **Address 5D may come from the FPGA pull-up** (F3): without a RESETB wire, the decoder may latch its address while the FPGA configures. With Tang unpowered, measure module YOUT7, connect RESETB, and have `tvp_ctrl` try both addresses itself (task 50) before running M4 with two modules.
4. **Unknown decoder status must not count as locked** (F4): under the current rule, a free-running decoder can win line selection with a flat picture just when diversity should help. The change is small (task 51), but measure first: M6's meter page with an open video input can quantify how flat free-run is.
5. **Receiver path:** XIAO/C5VRX is the quickest way to a picture and provides the planned C5VRX comparison. Run with its web terminal open (heartbeat is a `STATUS` row every two seconds; LED is not informative) and let first calibration finish with the transmitter off. Order RX5808 from a second source in parallel (task 32): it is the reference and rev A product receiver. Check whether the RC832HD from board note 15 arrived; its AV output gives one stream directly. Premium modules output an already-mixed stream and serve only as references. Defer the AD9361 path.
6. **Collect smaller findings** F2 and F6–F15 under task 52. Update the M4 one-decoder bench criterion now to “picture on HDMI and LED 1,” not “LED 0 to 1 Hz.”

## Owner decisions / open questions

- The owner took no position on I/O-cell registers on 2026-10-21; leave them disabled until task 49 is done.
- The Moneagle may be opened for a backup CVBS tap (owner, 2026-10-21).
- Who takes tasks 49–52: the Opus overnight run is in [October 21 overnight plan](../../NATTPASS_2026-10-21.md); Fable takes task 53 and the bench work.
