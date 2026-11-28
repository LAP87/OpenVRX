# Digital video input from C5VRX: six data wires and a clock instead of DAC and TVP

For the Oct 26 run, see [frozen firmware, verified files and wiring](../../bench/MANDAG_2026-10-26.md). That test used `388d2d1` plus private GPIO2 clock patch. This Oct 24 design note predates the Oct 28 measured wiring correction. Its original J5-3 table entry is unsafe: the position called J5-3 was found to be GND on the board; D4/bit 0 must go to the Tang pad printed **76**, with power off and continuity verified first. See [measured results and current next steps](../../bench/DIGITAL_B_RESULTAT_2026-10-27.md) and the [corrected guide](../../bench/GUIDE_DIGITAL_B_2026-10-26.md). This note's M6 B-log/field-dump and immediate A/B-diversity criteria do not apply to the built M4 top; health gate and measurement tap require separate work (plan task 69).

Prepared 2026-10-24 (Fable), tasks 63–66. Owner asked whether small C5VRX changes could produce a perfect picture. Separate the receiver's own output ceiling from loss in our path. At the time, the path used a six-bit resistor DAC on a breadboard and TVP5150 that lost color lock. This document proposes direct FPGA sampling.

## C5VRX source facts

Read from C5VRX-5 commit `388d2d1` on 2026-10-24. GPL-3.0; no code copied into this repository.

| Item | Fact and source |
|---|---|
| Video output | PARLIO TX; 40 MHz clock, 8-bit width; pins `{23,24,11,12,8,9,-1,-1}` = XIAO D4–D9, LSB first; data changes on falling edge; clock output disabled (`clk_out_gpio_num=-1`). `main/transport.c`, `prepare_tx()` |
| Signal | FM-demodulated composite (sync, burst and luma with color carrier), six of eight lanes used. `main/transport.c`, demodulator programs `u85q*.bsasm` |
| Receiver resolution | 4-bit I + 4-bit Q (“ultrafine Q4/I4”) from Wi-Fi chip diagnostic bus, 40 MS/s into PARLIO RX; pads GPIO 1,0,25,7,10 (=D0,D1,D2,D3,D10) and 5,3,4 (rear JTAG pads). `main/rf.c`, `main/transport.c` |
| Spare pad at that revision | GPIO2/MTMS, rear pad. Sync-wheel output probe mirrors DATA4 there and refuses if occupied (`mirror_occupied`). `main/sync_output_probe.c` |
| Levels | OUTPUT 0–9; 9 is “low swing,” halves noise/clipping but requires sensitive sync. `main/control.c`, `main/menu.c` |
| Self-interference | DAC and PARLIO clock near antenna input raise noise floor; measured with console key N. `main/calibration.c` |
| Console | ESP-IDF standard console over USB-JTAG, no DTR/RTS handling and no UART. `sdkconfig.defaults`, `main/` |
| Black box | Per-second C/N, dBm level, sync-window fraction, dropout category, gain, DC servo, AFC, H/V lock percent, longest H dropout; CSV via web page. `main/flightlog_format.h`, `web/flight-log.js` |

Seeed XIAO ESP32-C5 pin map: D0=GPIO1, D1=GPIO0, D2=GPIO25, D3=GPIO7, D4=GPIO23, D5=GPIO24, D6=GPIO11, D7=GPIO12, D8=GPIO8, D9=GPIO9, D10=GPIO10; MTMS/MTDI/MTCK/MTDO are rear pads ([Seeed reference](https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/)). At that revision C5VRX occupies all 11 edge pins; proposed clock used MTMS. Later firmware routing differs; use current bench guide/results, not this old table, for wiring.

## Private firmware change (outside our repositories)

One line in `prepare_tx()`: `.clk_out_gpio_num = 2` behind compile flag `C5VRX_CLK_OUT_GPIO`; otherwise unchanged. Sync-wheel probe sees occupied pad and declines, so run with sync wheel disabled using console `U` (saved). FPGA performs sync extraction on raw demodulated signal. Built in WSL with ESP-IDF 6.0.2; `FIRMWARE` row marks tree dirty. Flash via web flasher “Local File” (app at `0x10000` per `partitions.csv`) or esptool. A UART status row (owner's item 1) is a separate later request, preferably upstream.

## Proposed FPGA work, tasks 64–66

1. **`cvbs_capture` (task 64): samples in, luma out.** 40 MHz domain from PIN80; plain I/O-cell input register, no CE (lesson from task 49). Track sync-tip and back-porch levels (min/mean followers); horizontal sync leading edge starts lines; serrations/equalizing pulses start fields. Keep current line numbering (restart in vertical blank, infer F from arrival via `field_phase.v`). Resample 40→13.5 MS/s (80:27) using linear interpolation; scale measured levels to Y 16–235; Cb=Cr=128. Emit same `chan_capture` word format (360 words/line) so `mix_chan`, mixer and field memory remain unchanged. Reference model `cvbs_capture_ref.py`: synthetic NTSC composite at 40 MS/s, six bits, configurable noise/level faults, word-for-word tests; negative controls wrong sync level, missing serration, short line. Build as M4 variant (`DIGIN=1`), A=TVP, B=digital.
2. **Color (task 65):** 40 MS/s gives 11.2 samples per color-subcarrier period. Measure burst phase per line (sine/cosine correlation with 3.579545 MHz NCO), separate chroma via 1H comb/notch, demodulate Cb/Cr, low-pass and decimate to 4:2:2. Add color bars to model; measure per-bar color error and phase noise. This checks whether C5VRX burst phase is stable against sync: stable phase yields stable color; wander becomes measurable.
3. **Comparison (task 60b/c with this path):** same camera image through TVP and direct digital paths; use `bench quality` and field dump to compare snow, color stability and dropouts. This answers owner's question.
4. **Rev B (task 66):** if digital route is viable, connect XIAO modules directly to board via this bus; TVP/crystal remain only for RX5808 or may be removed. Proposal only; no build.

## Ceiling and risks

- Receiver demodulator has 4-bit IQ; clean-link grain is set by it, not our FPGA. Goggles users report it is adequate for flight; step 3 measurement is needed for numbers.
- If PARLIO clock on MTMS is gated between DMA transfers (IDF `clk_gate_en` is off and stream is continuous), short gaps can be handled by FIFO. Otherwise recover clock from data in FPGA, more work.
- Tang PIN80 is clock input. Sample bus in that domain, cross to 27 MHz/SDRAM domain through existing FIFO, check timing margin in build.
- With sync wheel off, raw signal has unrepaired sync pulses; our sync extraction must tolerate gaps. Same requirement as RX5808 path; model with noise.
- Self-interference remains on XIAO.

## Owner decisions

| # | Question | Decision |
|---|---|---|
| C1 | Digital input next Core track before Rev A schematic round 2 | Yes; task 64 first, task 65 when 64 produces picture |
| C2 | Use decoder B pins for prototype digital input | Yes; RX5808 stays on A |
| C3 | Keep firmware build private/outside repos until license decision | Yes; put build notes/patch as text here, not repo code |
| C4 | Wire to XIAO MTMS pad | Owner solders fine wire to rear pad |

## Status at 2026-10-24

- **Firmware (63):** built with ESP-IDF 6.0.2 from `388d2d1` plus clock line; files/flash directions in `bench-logs/c5vrx-clkout-2026-10-24/`. Not flashed yet.
- **FPGA step 1 (64):** `cvbs_capture.v` on Core branch `digin/cvbs-capture` (`6b845e8`), bit-exact to model in three cases (clean frame, noise with missing sync and short line, no comb filter as negative control). M4 `DIGIN=1` built: 6,822 LUT4, 31 BSRAM, 40 MHz domain meets 84.5 MHz after three-stage luma pipeline. Bitstream `6b845e8/m4_dual_mix_digin.fs` on bench branch. Quick suite 720 green; full suite was to run before merge.
- Model: synthetic bars give line lengths 1715–1717 bytes (mixer tolerance ±2), all rows 360 words, line numbering 0–243 and 0–242 per field; missing sync marks one line bad and numbering continues; 300-sample phase jump relocks in four lines. Level follower within three codes of synthetic levels.
- Planned Monday test: power-cycle/flash XIAO, disable sync wheel, clock from MTMS, six data wires to J5 per then-current table, load `m4_dual_mix_digin.fs`; LED 2 and B picture expected with A absent, then compare with `bench quality` and B/A field dump. This mapping was later corrected; see warning above.

## Upstream and status, 2026-10-26 morning (Fable)

- Twotoz replied to #256 on Oct 24: GPIO2 clock implemented in PR #257 as build option/menuconfig (“C5VRX digital video tap”, `C5VRX_OUT_DAC6_CLOCK`). Eight-bit precision would require LUT rewrite (“worth exploring”). Burst is preserved from signal, not regenerated, so color lock is not promised. No DTR gate; likely USB serial-JTAG reset logic. PR README says open console with DTR/RTS false and no reset sequence. Twotoz will merge after clock confirmed against FPGA.
- Web flasher “PR #257” has clock disabled: Kconfig default is `C5VRX_OUT_DAC6`; CI compiles clock variant only as check and packages default. Private PR-head build `41d0935` with `CONFIG_C5VRX_OUT_DAC6_CLOCK=y` (ESP-IDF 6.0.2, clean source) is in `bench-logs/c5vrx-pr257-clock-2026-10-26/` with README, SHA256SUMS, `flash_args`; app adds `SAMPLE_CLOCK` to `T` row and has no sync-wheel text. Partition table is byte-identical to Oct 24 package, so app-only at 0x10000 works on existing C5VRX-5.
- **Upstream pin conflict:** `main` `19846fb` (Oct 25) moves IQ I-LSB from D10 to GPIO27 and Q-sign from D3 to GPIO2, freeing D10/D3 for rev B/C DAC bits 7/8. PR #257 predates it and cannot merge without another clock pin or moving Q-sign; Twotoz decides. Our MTMS wire applies to PR #257 and private build.
- **Rev B/C upstream** (`hardware/C5VRX_JACK_DIY_V2`, `_V3`): Fat Shark carrier for XIAO; R8 15 kΩ (D10, bit 7) and R9 33 kΩ (D3, bit 8) DNP behind solder bridges; rev C uses 1N5819 Schottky instead of bridge for power. “Wider output requires matching firmware”; not built/measured. PR #257 Kconfig has `C5VRX_OUT_DAC7_CLOCK` (D10+clock) and `C5VRX_OUT_DAC8` (D10/GPIO2, no clock); both block build until PR #259, while P64 remains six-bit.
- Other upstream notes: `docs/P64.md` (U80P64-R1 only demodulator since Oct 23, 64 phase states, LUT DAC bits 0–5); `docs/P64_LOWCN.md` weak-signal LUT search is simulation only; `docs/PR254_PHY_FINDINGS.md` 11p baseline has 0.2–0.4 dB lower noise variance, explicitly no measured sensitivity. Open PRs #274/#275: flash a running board from browser/CLI without BOOT button (JulienChagnon); #273 sensitivity lab with console `S`.
- **Digital B without TVP status (task 69):** `dec_bad.v` sets `nolock_b=1` when TVP B status absent; mixer marks B lines bad. `line_mixer.v` still shows a lone bad line when previous output line was also bad (“in a run of such lines only the first is left out”), so first B picture appears with first line in each run omitted; heartbeat 4 Hz. Real B health (from `cvbs_capture` lock) is task 69.
- Tang BL616 bridge silent again (0 bytes/25 s after M6 reflash; WSL USB reset ineffective); power-cycle in evening. Not needed for M4 (no UART). Tang attached in WSL (`1-1`), XIAO on Windows (COM5).
- **Task 69 completed Oct 26 morning:** `cvbs_capture.v` exposes flywheel lock; `mixer2.v` with `B_DIGITAL` uses `~lock` as channel B `ext_bad`, not TVP status, and exposes `b_lock`; M4 `DIGIN=1` counts B lock in heartbeat and RX5808 tuning. Model tracks lock; RTL changes 2–3 clocks after model sample. Negative controls: flat level never locks, missing sync unlocks after four flywheel lines, BT.656 mixer retains status input. Core branch `digin/b-lock` `2fdc82e`, full suite 889 green, merged as `c5e66c2`; bitstream `2fdc82e/m4_dual_mix_digin.fs` (6,864 LUT4, `mix.b_clk` 99.7 MHz). Remaining task 69 work: B measurement tap (field dump and pairing).
