# Adversarial review, October 5

The 52 baseline tests passed in 5 min 6 s. With realistic vertical blanking and a failed receiver, the mixer nevertheless discarded about half the healthy lines. Results below describe Core `dec88d6` and the rev A design at the time. The [October 6 handoff](../../handoff/2026-10-06/README.md) and [follow-up review](../2026-10-06/README.md) record results for different revisions.

The review inspected RTL, testbenches, models, constraints and schematic outputs across the three repositories. M0, M4 and M6 built with all reported clocks above the 75 MHz build requirement. M4 used 7,034 LUT4 and M6 used 10,330. The simulation used Icarus Verilog 12 on Ubuntu 24.04. Pin and component findings include schematic and datasheet review. The rev A generator and physical hardware were outside this run. [Reproduction guide and raw results](repro/README.md).

## Mixer and capture

| ID | Finding and evidence |
|---|---|
| M-1 | `alive` expires after 1.01 ms. NTSC vertical blanking takes about 1.27 ms, resetting `cur` every field. The reference model lacked this timeout. Extending blanking from two to 20 lines exposed the discrepancy. |
| M-2 | With B dead, the output included 458 healthy and 432 noise lines and discarded 484 healthy lines. Reversing the receivers yielded 468, 422 and 472. Extending `TIMEOUT` to 262,144 recovered 942 or 940 healthy lines with zero noise in these two cases. |
| M-3 | An unpaired line bypasses the `bad` check. Even with the longer timeout, an unlocked receiver selected at the outset could retain control. Health must be checked on unpaired lines too. |
| M-4 | With B two or five lines late it contributed 166 of 172 lines regardless of health. At five lines the buffer inferred 160 field starts in 2.9 actual fields. At twelve it emitted the last seven B lines in each field. A field needs monotonically increasing output line numbers. |
| M-5 | Line numbering resets on F transitions. A TVP5150AM1 may hold F at 1 on noninterlaced input. Use vertical blanking to identify fields and review decoder register 0x15. |
| M-6 | The existing mixer test used ten active and two blank lines per field. Overflow lacked external visibility. Cover realistic fields, preservation of healthy lines and monotonic output under skew. |
| M-7 | A flat picture can win the noise metric and tearing can escape it. Whether blending improves a real RF picture requires a paired hardware measurement. |

## Memory, timing and output

- **V-1.** In the single-receiver low-latency simulation, the last two lines arrived 1.33 ms late.
- **V-2.** Genlock lacked a minimum output-frame length. Sink acceptance of the 750/751-line timing and 720p on the target display chain needed measurement.
- **V-3.** Triple-buffer ownership held with input slower than output (as for 59.94 or 50 Hz in and 60 Hz out) across tested offsets of −172 to +136 ns. With input 0.04% faster, publishing 10.6 ns before or 20.2 ns after frame start let the writer overwrite the displayed buffer for 65,976 pixel clocks. The test passed at offsets of ±51 ns and beyond.
- **R-1.** OpenVRX used a 64.8 MHz SDRAM clock, 180° phase, bursts of eight and 1/1/4 timing for tRCD/tRP/tRC. The cited reference used 27 MHz, 225°, single words and 1/1/4. NESTang used 64.8 MHz, 225°, single words and 2/2/6. The local model returned data a cycle late. The review proposed a hardware memory test and phase sweep.

## Pins and bring-up

| ID | Observation on this revision |
|---|---|
| P-1 | RESETB on pin 25 also touches HDMI CEC. M4/M6 produced different IOB settings on the TMDS clock pair from M0. Actual electrical behaviour needed a bench check. |
| P-2 / P-3 | On board revision 3921, pin 75/SCL is the BL616 boot strap. An SCL pull-up can prevent USB startup. S1/S2 share FPGA MODE0/MODE1, so holding a button at power-up can prevent flash configuration. |
| P-4 | Pull testing YOUT7 also biases the I²C address strap. With the module’s 10 kΩ resistor it could select 0xBA at reset. Board resistors on pins 26, 79 and 49 also affect the observations. |
| U-1 / U-2 | M4 omitted receiver configuration and drove RX DATA/SEL from status LEDs. The M3 write occurred once, about 0.3 µs after FPGA configuration. Results depended on power order and retained tuning. |
| U-3 / U-4 | Decoder init was never retried and `dev_err` was sticky. Status bit 5 denotes 50 Hz. The guide’s example `st 402E` is PAL with a weak signal. |

## Rev A and documentation

B-1 through B-7 covered PTC derating (0.5 A rated against 0.45 A load), RESETB sharing, the commercial 0–70 °C decoder versus the −40 to +85 °C industrial part, PLL supply damping, ESD clamp voltage above the AIP rating, the vendor patch and single-byte I²C writer, and only one ground return per header for nine 27 MHz signals. These were design findings pending physical measurements.

D-1 through D-7 covered shop links against the repository policy, contradictory GPL reuse guidance and existing Apache notices, conflicting milestone orders, missing referenced files/build inputs, self-interference near the 479 MHz receiver IF, a Unix-only `termios` import, and latency wording. The **0.1–0.8 ms** estimate starts when a line is ready in the FPGA. Decoder and display latency must be measured separately. Two candidate IF interferers were 18 × 27 MHz = 486 MHz and 34 × 14.318 MHz ≈ 486.8 MHz. The IF filter bandwidth had not been verified.

Checks that held included BT.656 reception, FIFO properties at configuration, TMDS encoding, YCbCr conversion, I²C bus sequencing, UART rate, RX5808 channel words, SSD1306 control and connector mapping. Mid-run reset was outside the FIFO proof. Alternating 12-/11-line fields did not show stale bottom-edge content in E6. The proposed order was mixer health and monotonicity, field detection, RESETB relocation, SDRAM phase testing, receiver/decoder startup and finally sink timing. [Full dated review with original references](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/docs/reviews/2026-10-05/ADVERSARIAL_REVIEW.md).
