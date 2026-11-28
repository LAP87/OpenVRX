# Eachine Moneagle: internal hardware (2026-10-01)

No published schematic was found. Evidence is a 2020 Japanese teardown with photos ([drone4, part 2](https://drone4.blog.fc2.com/blog-entry-1687.html)) and manufacturer pages. Teardown images are stored in `research/raw/moneagle/drone4_imgs/` for research and must not be republished; the blog prohibits republication.

| Part | What the photos/manual show | Confidence |
|---|---|---|
| Main board | **LST-R022_V1.3**, date code 2031 (about week 31, 2020). Blog read “I_ST-R002”; close-up reads LST-R022. | High |
| Video decoder | **TI TVP5150AM1**, 32-pin QFP marked “5150AM1 / 79T / CCN9” | High |
| DVR/display SoC | 64-pin LQFP appears to read “DKN375A1-2013”; unidentified due to blurred photo and no search results | Low |
| Memory | Winbond chip beside SoC; model unreadable | Medium |
| Receiver | Shielded castellated module near SMA; manual says “Built-in Dual module and dual system” / “Dual diversity receiver”; mixing vs switching unknown | Medium |
| Panel | 5-inch IPS, 800×480, 40-pin FPC; likely parallel RGB for this size, unverified | Medium |
| Debug | Two 3-pin footprints marked **STK-DBG** and **SSD-DBG**, likely UART or programming; function unknown | Label high, function unknown |
| Other | 1S 4000 mAh battery, DC 5–23 V input, microSD DVR, speaker connector, several ICs under conductive shielding tape | High |
| AV connector | Manual says “AV video input, Audio output”: **no video output** | High |

“LST” matches Lst Co., Ltd, a Chinese FPV manufacturer (LST monitors and LST-S2/S4 AIO cameras). DMKR currently lists a “Moneagle” with “AV Input, HDMI input”, probably a newer revision than the owner's Eachine unit; this is unverified.

## Evidence limits and possible use

Findings apply only to the unit disassembled by drone4 in 2020 (LST-R022_V1.3). The owner's unit has not been inspected; its board revision and decoder may differ. It is unknown whether its TVP5150 is configured for embedded BT.656 sync or separate sync pins, or whether tapping the bus would affect the Moneagle's own display.

If confirmed, this could be a ready-made TVP5150AM1 development platform matching the rev A decoder. Its 8-bit BT.656 data + 27 MHz clock could be passively monitored by an FPGA (e.g. Tang Nano) to develop frame buffering, deinterlacing, and HDMI output using live FPV video before our board exists. This also makes the owner's HDMI-output idea feasible by tapping TVP5150 BT.656 → FPGA → HDMI, rather than the panel bus: ten wires (D0–D7, PCLK, GND), short run, series resistors at the tap. The simplest analog video tap is CVBS between receiver module and TVP input (through a coupling capacitor) into an external AV-to-HDMI converter.

Tap rules if pursued: never drive TVP5150 I2C from FPGA; Moneagle SoC owns it. Listen only. Use about 47–100 Ω series resistance close to the tap, short ribbon, common ground. Even passive wires/input capacitance load the 27 MHz bus, so verify the Moneagle's display remains unaffected.

## Inspection checklist for the owner's unit

Disassemble as in drone4: four rear corner screws, carefully release top/bottom clips, watch internal ribbon cables. Photograph sharply, top-down, with a ruler if possible: both sides of board (battery is soldered; do not lift by wires); the 64-pin IC from several angles; TVP5150 plus nearby parts/crystal (confirm 14.31818 MHz); Winbond marking; under one edge of gray shielding tape (replace it afterward); receiver shield/castellations and both SMA paths; panel FPC marking and both ends of white ribbons; STK-DBG/SSD-DBG.

With power removed, use a meter to find GND on debug pads. Powered, check other pads for voltage (3.3 V suggests UART). Check continuity from receiver video out to TVP5150AM1 AIP1A (pin 1 per TI datasheet; verify in WP5). Photos can identify the SoC, support a partial block diagram, and locate tap points.
