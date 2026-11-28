# Development packages D00–D11

This October 6 plan starts from accepted D00. It is a historical dependency list. The [living work plan](../../ARBETSPLAN.md) records subsequent progress.

| ID | Depends on | Package and acceptance criteria |
|---|---|---|
| D00 | — | Establish the inherited/accepted snapshots. Correct mixer recovery and line order, validate the Puck pin functions, and regenerate the export. [Results](RESULTAT.md) |
| D01 | D00 | Implement timing-aware SDRAM simulation and independent UART memory test (`sdram_burst`, `clocks_sdram`, `sdram_model`, `m2a_memtest`). Detect bad CL2 burst position, early ACT/PRE/REF and bad sample phase. Report DQ errors, first failing address, expected and actual words. |
| D02 | D01 | Prove field-store ownership across clocks in `fb_sdram`, `fb_display` and `fb_backend`. Sweep relative phases with a source slightly faster than output. Define bob/parity and the number of active lines. |
| D03 | D00, after D02 | In `genlock_timing` and the LOW path, bound the minimum and maximum frame length from reset through NTSC/PAL switches and signal loss. Reuse the 56/168-cycle failure as a negative control. |
| D04 | D00 | In `i2c_master`, `tvp_ctrl`, `rx_tune` and `puck_ui`, make stuck SCL terminate, invalidate on NACK and verify reinitialization after TVP power loss. Define retuning when only one RX is healthy and both share DATA/SEL/CLK. |
| D05 | D02–04 | Test M4/M6 with two independent video clocks, outages/restarts, status changes and buffering. Compare output fields, lines and pixels against the source. |
| D06 | D04–05 | Expose dropped lines, overflow and channel status in M6 and `snowlog.py`. Continue logging across damaged or partial UART rows. Document recovery and sampling intervals. |
| D07 | D00 and delivered boards | Record actual Tang revision, IO_DVDD, addresses and supplies. Check stable M0 HDMI and M3 clocks, data and lock for each decoder. |
| D08 | D01–07 | Pass the physical memory test, then M4(A), M4(A+B) and M6. Check colour, A/B/MIX, retune, loss/recovery, OLED and UART against a recorded bitstream and wiring revision. |
| D09 | D08 | Compare A/B/MIX under the same RF conditions. Measure picture alignment, glass-to-glass latency and emissions with HDMI/FPGA/SDRAM on and off. Include the 479 MHz IF question. |
| D10 | D08–09 | Choose a reproducible 1080p/XR path with redistributable initialization code. Test the actual display at 50/60 Hz and measure relock and latency. |
| D11 | D09, D10 before final enclosure | Complete the Puck electrical, power and mechanical design and verify its layout and board-level operation. |

For D01, write and read walking-one, walking-zero and address patterns across banks/rows before using a camera. Derive timing constraints from the actual memory and retain each failing trace. Choose the I/O phase on the board. For D02, a fourth buffer or a corrected three-buffer handshake requires an ownership proof either way. Reproduce each affected test and build on the exact source revision. [Core SDRAM issue](https://github.com/LAP87/OpenVRX-Core/issues/7) · [Dated audit](AUDIT.md)
