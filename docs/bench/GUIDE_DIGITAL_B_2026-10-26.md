# Guide: C5VRX directly into the FPGA (digital channel B), step by step

Written 2026-10-26 (Fable) at the owner's request: what to test, build and wire. This is the short form of the [run sheet](MANDAG_2026-10-26.md); use it when the bench is available. The 2026-10-28 measured wiring correction is prominent below and documented in the [results](DIGITAL_B_RESULTAT_2026-10-27.md).

> **Critical wiring correction:** On 2026-10-28, the contact position previously described as “J5-3” was measured as **GND on this board**. D4 was held against ground for two days; XIAO GPIO23 was damaged. Use the **pad number printed on the Tang board: pad 76 for D4/bit 0**, never a guessed connector position. With power off, verify continuity and pin identity before driving D4. Leave damaged D4 disconnected for the five-bit test. Use a replacement XIAO for six-bit tests. See results item 6 and the follow-up measurements there.

## What is being tested

Current path: C5VRX → six resistors (DAC) → TVP5150 → Tang → HDMI. The digital path skips DAC and TVP: C5VRX's six data bits (D4–D9) and a 40 MHz clock (MTMS pad, GPIO2) go directly into Tang J5; FPGA `cvbs_capture` separates sync and luma. The question is how clean the picture is directly from C5VRX, without our analog path. This step is monochrome (color is task 65). It also checks Twotoz PR #257 (clock as a build option) so it can be merged.

**Prepared in advance.** Two firmware bundles: `bench-logs\c5vrx-clkout-2026-10-24\` (frozen test `388d2d1` plus clock patch; sync wheel disabled with `U`) and `bench-logs\c5vrx-pr257-clock-2026-10-26\` (Twotoz PR #257 with clock option enabled; no sync wheel). Two bitstreams: `6b845e8` (frozen build; heartbeat blinks at 4 Hz even when B works) and `2fdc82e` (task 69: B has its own lock; heartbeat changes to 1 Hz when B locks). Tang is in WSL; Fable loads bitstreams.

**Equipment:** XIAO ESP32-C5 with antenna and USB cable; Tang Nano 20K on bench board with HDMI display and USB; camera and transmitter on the C5 channel; seven short wires (preferably under 5 cm, up to 10 cm); soldering iron and fine wire for MTMS pad; multimeter; magnifier or phone camera for the pad.

## Procedure

1. **Flash the C5.** Since 2026-10-31 (v5.0.573, Twotoz PR #297 after our confirmation in #256), no custom build is needed: in Chrome open c5vrx.com, C5VRX-5 tab, choose **Full firmware** v5.0.573 or later. Start with transmitter off, wait for calibration, then choose CALIBRATE in the menu. Set EXPERIMENTAL → **Clock Pin D10** on; it is saved and takes effect at next start. `T` reports requested and active clock modes. *Older route (private 10-24/10-26 builds, clock on MTMS pad, bit 2 on D6) is recorded in `DIGITAL_B_RESULTAT_2026-10-27.md`.*
2. **With v5.0.573 no soldering is needed:** clock is on header pad D10. (The older route required a wire on the rear MTMS pad.)
3. **With both boards unpowered, connect six data wires and ground.** Wires may be tapped from the breadboard rows where XIAO pins already sit; DAC resistors can remain installed.

   | XIAO | Tang pad printed on board | Signal |
   |---|---:|---|
   | D10 | 80 | 40 MHz clock (Clock Pin D10 enabled) |
   | D4 | 76 | bit 0 |
   | D5 | 42 | bit 1 |
   | D3 | 41 | bit 2 (moved from D6 in v5.0.573; leave D6 disconnected) |
   | D7 | 48 | bit 3 |
   | D8 | 49 | bit 4 |
   | D9 | 86 | bit 5 |
   | GND | GND | ground |

   **Use printed pad numbers, not a counted connector position.** The contact position previously called J5-3 measured 0 Ω to GND on the 2026-10-28 board, and D4 was connected there for two days. Power off and verify continuity and signal identity before driving D4. This pin map is also in Core `gateware/BRINGUP.md`. Do not connect the TVP module to these pins at the same time (it belongs at A/J6). Connect signals and ground only; do not connect 5 V or 3.3 V between boards.
4. **Make channel A quiet for the first test.** Unplug the TVP module's power, or remove the module. Disconnecting only the RCA cable is insufficient: an unconnected TVP5150 free-runs and produces a flat blue field; the mixer chooses the channel with least high-frequency line energy, so that flat field can beat B (gray picture with black edges in monochrome). With `2fdc82e`, A can stay connected for a later first A/B test.
5. **Power both boards separately over USB.** Ask Fable to load `6b845e8/m4_dual_mix_digin.fs`. During the first three seconds LEDs 1 and 2 indicate SDRAM self-test; afterward LED 2 means lines from B. Turn on the camera.
6. **Observe:** LED 2 on; grayscale HDMI picture with black edges (4:3 in 720p); move a hand in front of the camera to confirm live video rather than a frozen framebuffer. Observe for five minutes for rolling, freezes, black dropouts or shifts. Save phone photos to `bench-logs\2026-10-26-digital-b\`.
7. **Recovery:** turn transmitter off for 5 s and back on, three times. Record time until live picture returns.
8. **Second step:** same wiring, flash PR #257 bundle (step 1 alternate) and repeat step 6. If it works, Fable drafts a note for Twotoz to send at the owner's direction.
9. **Third step:** use bitstream `2fdc82e`; LED 0 should change from 4 Hz to 1 Hz when B locks. Reconnect TVP A and use the camera on both: this is the first diversity test.

## If it does not work

| Symptom | First checks |
|---|---|
| LED 2 off | Clock continuity D10 → pad 80; `T` reports Clock Pin D10 active (takes effect after restart); ground; bit order D4, D5, D3, D7, D8, D9 = bits 0–5; C5 receives camera (`cn_db` in `T`). Verify D4 is on printed pad 76 and not on a connector position assumed to be J5-3. |
| LED 2 on but picture is corrupt or absent | Bit order, wire length, and whether A is truly quiet. |
| Nothing, including self-test | Tang power and HDMI cable; ask Fable to reload bitstream. |

**Reset:** Tang bitstream is in SRAM only; unplug USB and the board boots its flash image. Restore C5 with “Full firmware” in the web flasher. Only persistent test setting is Clock Pin D10 in C5; turn it off, restart and move bit-2 wire back to D6 only if returning to the old wiring.

**Fable's part:** Tang in WSL, bitstreams, M6 log before/after, bench protocol and draft for Twotoz.
