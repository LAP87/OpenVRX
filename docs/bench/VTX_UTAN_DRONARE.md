# Run an analog AIO camera/transmitter without a drone or flight controller

An AIO (“all-in-one”) such as the S2 camera in `bom/MONEAGLE_SPRINT_INKOP.md` combines a camera and 5.8 GHz transmitter on one small board. It needs **no flight controller**: when powered, it transmits the camera picture. On a drone the FC supplies power and may add OSD or change channels through SmartAudio; neither is needed on the bench.

## S2 camera bench setup (seller specifications)

1. **Connect the antenna first.** Attach it before power; a transmitter without an antenna can be damaged by reflected output power. The S2 has a fixed trefoil antenna; check that it is secure.
2. **Power: 3.6–5.5 V, about 0.4 A.** One option is a cut USB cable: identify +/− with a multimeter (usually red +5 V, black GND), insulate data wires and connect to the AIO red/black leads. Verify polarity before connecting; reverse polarity can destroy the board. Use a USB charger or power bank.
3. **Select channel by button:** short press cycles channels 1–8; long press (>1.5 s) selects band A/B/E/F/R; very long press (>3 s) selects NTSC/PAL. **Blue LED on means NTSC** (recommended below).
4. **Moneagle:** power up and run Search/auto-search, or select the same band/channel manually. The picture should appear.
5. Keep transmitter and receiver at least **1 m apart** on the bench. Too close can overload the receiver and make the image worse despite a strong signal.

## Sweden: permitted band and power

PTS regulation **PTSFS 2025:1, Chapter 3, Section 204** permits 5.725–5.875 GHz without a licence for “unspecified application” at up to **25 mW EIRP** (which includes antenna gain).

- S2 has fixed 25 mW output, the lowest option on inexpensive AIOs.
- Choose channels with margin inside the band: 5,740–5,860 MHz. Suggested channels: **F4 = 5,800 MHz** or **R4 = 5,769 MHz**.
- Avoid R1/R2 (5,658/5,695 MHz), R7/R8 and F8 (5,880 MHz and above), which are outside the band.

## Heat

Without airflow an AIO gets hot (S2: about 380 mA × 3.7 V ≈ 1.4 W in a tiny package). Leave it exposed, use a small fan or heatsink for long bench sessions, and unplug between tests. Turn it off if it becomes too hot to hold.

## NTSC or PAL?

Select **NTSC** (blue LED). Moneagle and FPGA support both, but XR goggles target 60 Hz and NTSC (59.94 Hz) avoids frame-rate conversion. M1 gateware displays 240 lines; NTSC has 243–244 active lines per field. PAL has 288 and is cropped.

## Project uses

- **M1 (Moneagle → HDMI):** aim the AIO at a moving scene, receive on Moneagle, and feed the Moneagle TVP5150 output into the FPGA → HDMI display.
- **Latency rig:** aim the AIO at the random-blinking LED (`tests/latency/`) and film both LED and display.
- **Later mixer capture:** use the same AIO with two receivers.
