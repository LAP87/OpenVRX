# Logic review of the video and control chain, 2026-10-21

One of two council reviewers. Reviewed Core `7354865` (branch `ui/flight-view` with `main` `f626a6f` merged) and hub `bc29e58`. Read the complete `gateware/rtl/` chain (`bt656_rx` → `chan_capture` → `async_fifo` → `mix_chan` → `line_mixer` → `fb_backend`/`fb_sdram`/`fb_display`/`genlock_timing` → `tmds_link`), `tvp_ctrl`, `i2c_master`, `rx5808_*`, `puck_ui`, `ssd1306_text`, `flash_store`, `rssi_adc`, `chan_scan`, M3/M4/M6 tops, constraints and `build.sh`, plus the linked bench notes [handoff](../../bench/HANDOFF_CLAUDE_2026-10-20.md), [IOREG analysis](../../bench/IOREG_ANALYS_2026-10-21.md) and [bench report](../../BANK_2026-10-21.md).

Everything below is code review except F7, which was run in Icarus 12 (WSL). Nothing was built, committed or tested on the board. Severity: **A** blocks first picture or its bench criterion; **B** blocks flight use; **C** is later work.

| ID | Finding | Severity | Location |
|---|---|---|---|
| F1 | SDRAM read window is build-dependent; M2a's accepted read point does not automatically apply to M4/M6 | A for BUF; LOW bypasses it | `sdram_burst.v:180` |
| F2 | LED 0 means “both locked”; the M4 criterion cannot be met with one decoder | A, criterion | `m4_dual_mix.v:69–70`, `m6_puck_proto.v:166–167` |
| F3 | Address 5D may result from FPGA pull-up during configuration, not the module strap | A | `tvp_ctrl.v:146,203,220` |
| F4 | Unknown/stale decoder status counts as locked; free-running lines can win HF selection | B | `m4_dual_mix.v:89–90`, `m6_puck_proto.v:176–177` |
| F5 | YOUT is captured on SCLK rising edge through unconstrained routing; M3 wiring success does not transfer to M4/M6 | A if timing margin is small (unknown) | `mixer2.v:49–50` |
| F6 | `LEN_TOL = 2` assumes decoder line length 1716/1728 ±2 even with a real source | B | `mix_chan.v:93–95,114` |
| F7 | `xy_bad_cnt`/`xy_corr_cnt` are 8-bit and wrap; executed test: 256 bad codes gives 0 | C | `bt656_rx.v:140,155,161,176` |
| F8 | M3 field count tracks F-bit transitions, so it reads 0 for a progressive source | C; account for this in existing M3 logs | `bt656_probe.v:70` |
| F9 | `flash_store` waits forever on flash busy and leaves WP# high | C | `flash_store.v:220–231` |
| F10 | M6 log goes silent when mixer receives no lines | C, bench aid | `puck_ui.v:553` |
| F11 | DVI-standard build sends full-range RGB using CE timing, without InfoFrame | C | `m4_dual_mix.v:112`, `tmds_link.v:52–55` |
| F12 | Decoder pins lack pulls; absent module leaves a clock input floating | C | `m4_dual_mix.cst:15,36`, etc. |
| F13 | M6 OSD mirror counter has no reset; Icarus sees X, top-level OSD is untested | C | `m6_puck_proto.v:193–201` |
| F14 | `nolock` is combinational from multiple registers before synchronizer | C | `mix_chan.v:98` |
| F15 | I2C has no bus recovery; OLED uses 397 kHz without checking SDA rise time | C | `i2c_master.v:113–118`, `ssd1306_text.v:23` |

## Recommended actions

### First picture and hardware acceptance

- **F1:** Capture DQ in a plain flip-flop on every clock (`dq_in <= SDRAM_DQ`, no CE/reset), qualify on the following stage and adjust `RD_SAMPLE` by one clock. Build with only `--vopt ireg_in_iob`, gated by `iob_regs.py --strict`, so exactly the 32 plain DQ flip-flops enter I/O cells and timing is consistent across tops. Until then, use LOW for the first picture: it avoids SDRAM. M6 has `LAT LOW`; M4 lacks `LOW_LATENCY=1` build option (a `LOW=1` option in `build.sh` would suffice).
- **F2:** Change the bench criterion to “HDMI picture and LED 1” (lines from A), or change RTL to blink at 1 Hz when at least one decoder is locked and 2 Hz when both are.
- **F3:** Before M4 with two modules, address task 48 step 2: on NACK to the first init write, have `tvp_ctrl` try `DEV ^ 1` and retain the responding address per decoder. Test against `i2c_slave_model.v` at 5D with `DEV0=5C`; negative control with search disabled should yield `dev_err`. Wire RESETB so the address is latched from a known state.
- **F4:** Use `nolock = !(st_valid && H && V)` so unknown status is bad. A lone decoder can still display (consecutive bad lines are shown), while a decoder without I2C stays disabled. Reduce status-read latency by reading only 88h on alternating decoders each millisecond and 89h/03h less often, or use 400 kHz I2C. After bench measurement, treat lines below an HF floor (e.g. <16 per line) as suspect: real camera sensor noise should exceed it, generated flat video should not.
- **F5:** Capture YOUT with a plain register every clock (same strategy as F1) and qualify in the next step, placing it in I/O cells with `ireg_in_iob`. This makes delay consistent across builds. Add per-channel sync-error counts to M6 logs so each build reports its own capture quality.
- **F6:** After measuring a real source, either widen tolerance or report line length as a separate “suspect” metric that only affects paired selection, not line validity.

### Follow-up robustness

- **F7:** Saturate both counters at `FFh`; keep the test, using current RTL as negative control (it returns 0 at 256).
- **F8:** Count fields using `rec_line == 0`.
- **F9:** Add an `S_POLL` timeout (erase should take at most a few hundred ms; 1 s is sufficient), then report `err`, release WP# and return to `S_IDLE`. Consider sending `ABh` (exit deep power-down) before polling; whether Gowin configuration leaves flash in that state is unverified.
- **F10:** Emit a row when no window arrives for 250 ms; show snow metrics as `------` (as `stale` already does). Test that no input lines still yields at most one log row per 250 ms.
- **F11:** Document full-range RGB in BRINGUP, or make `HDMI=1` (InfoFrame with Q=full) default after it is seen on a real receiver.
- **F12:** Set `PULL_MODE=DOWN` on SCLK and YOUT0–6; keep YOUT7 at `NONE` for the address strap (BRINGUP section 3), or ground B's SCLK during bench work.
- **F13:** Initialize/reset the M6 OSD mirror and add a pixel check in the M6 top.
- **F14:** Register the multi-register `nolock` combination before the synchronizer.
- **F15:** Recover I2C by sending nine SCL pulses and STOP when SDA is low at idle. Use 100 kHz OLED clock unless bus pull-up ≤2.2 kΩ is measured.

## One present, clocked and initialized decoder with no lock

The review's scenario is a decoder that responds and is clocked/initialized but has no valid video lock. The current unknown/stale-status behavior may treat it as healthy; do not infer the expected diversity behavior from M3 wiring or free-running timing. Establish the actual status and flat-line/HF behavior on the bench before applying an HF threshold. A lone decoder remains eligible for display even when its line is marked bad; the mixer has a fallback for lines without partners.

## Reviewed and found sound

The review found no additional actionable issue in the remaining inspected logic beyond F1–F15. Findings are static source observations except the explicitly executed F7 counter-wrap check; they are not hardware failures or measured product behavior.

## Other notes

This review is one input to the 2026-10-21 council, not an implementation or acceptance report. The associated [council recommendations](RAD.md) distinguish proposed actions from owner decisions and hardware evidence.
