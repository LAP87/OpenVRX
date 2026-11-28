# Bench bring-up materials

This list covers M0, M2a, M3, M4, and M6 in Core `gateware/BRINGUP.md`, beyond a computer/toolchain. No vendors or prices. Written 2026-10-12 from Core `main` `3d4ed8f`; unverified on hardware at the time. Order: M0 pattern, M2a memory test, M3 wiring probe, M4 mixer, M6 menu/log. See [bench procedures](BENCH.md) and [small parts](PLOCKLISTA_SMADELAR.md).

## Board, decoder, receiver, and source

| Item | Qty | First use | Notes |
|---|---:|---|---|
| Tang Nano 20K **rev 3923** (marked underside) | 1 | M0 | Required pin map. Rev 3921 is incompatible (pin 75 is BL616 BOOT); rev 3850 unverified. |
| USB-C data cable | 1 | M0 | Flashing and UART. |
| HDMI display accepting 720p60 and cable | 1, preferably 2–3 | M0 | Measurement calls for three displays. |
| TVP5150AM1 module, common red board | 2, preferably 3 | M3 | Third is soldering-damage spare. |
| TXS0108E level shifter if TVP pin 10 IO_DVDD is 1.8 V | 2 per module | M3 | Without it Tang may show `tog 00 hi 00`. Measure first; may not be needed. |
| Thin RESETB wire from TVP pin 8 to J6-18 | 1/module | M3 | Red module has no reset pin. |
| I²C pull-ups, 2.2–4.7 kΩ to 3.3 V | 3 | M3 | SCL and separate SDA_A/SDA_B; only if modules lack them (`i2c NA`). |
| Jumper wires, headers, common ground | ~30 conductors | M3 | Decoder data, I²C, RESETB, grounds, three RX5808 SPI wires; use J5/J6 tables in BRINGUP. |
| RX5808 receiver modified for SPI mode | 2 | M3 | Otherwise channel is set by module pins. |
| 5.8 GHz antenna | 1/receiver | M3 | No/weak picture without it. |
| Video cable, receiver to its TVP | 2 | M3 | One per channel. |
| Separate 5 V receiver supply, common ground with Tang | 1 | M3 | Required receiver power. |
| TVP supply per module label | 1 | M3 | Unpowered module gives `no SCLK`. |
| Analog camera + 5.8 GHz transmitter, NTSC/F4 (5800 MHz) | 1 | M3 | BRINGUP suggests LST-S4; owner has S2-OSD AIO. |
| Camera/transmitter supply | 1 | M3 | S2-OSD produced video at 4.2 V on bench supply. |

## M6, instruments, and bench rig

| Item | Qty | First use | Notes |
|---|---:|---|---|
| SSD1306 128×32 I²C OLED, address 3C, 3.3 V | 1 | M6 | Without it menu remains only in HDMI OSD. |
| Extra buttons | 0 | M6 | Tang S1=OK, S2=NEXT; release at power-up. Older overnight note incorrectly assumed two extra buttons. |
| Multimeter | 1 | M3 | Measure TVP IO_DVDD and supply rails. |
| Oscilloscope | 1 | M3 | SCLK/I²C edges and supply dips; probe alone leaves them uncertain. |
| Logic analyzer | 1 | M3 | Inspect I²C/SPI; probe covers most checks. |
| Soldering equipment | 1 | M3 | Reset wire and RX5808 SPI modification. |
| Phone/camera with high-speed video | 1 | M6 | Glass-to-glass latency measurement. |
| Driver-free UVC HDMI-to-USB grabber, 720p60/1080p60 | 1 | M0/M4/M6 | Allows software quality measurement (task 57, [Bench guide](BENCH.md)). |
| USB hub with independently controlled port power | 1 | Immediately | Remote power cycling; verify it switches power, not only data (task 62). |
| ADS1115 I²C ADC, 16-bit, address 48h, 3.3 V | 1 | M6/RX5808 | Bench RSSI before rev A; otherwise log shows `-----` and sheet 17 cannot run. |
| Labeled USB-C data cables | 3 | M0 | Tang, XIAO, spare. |
| Short HDMI cable (~0.5 m) | 1 | M0 | Place grabber beside board. |
| Optional NTSC/PAL CVBS bars source | 1 | M3/M4 | Known color source for Cb/Cr order and TV/VCR, independent of camera/radio. |

The receiver wiring and measurements are in Core `gateware/BRINGUP.md` §§0–1. Use a common ground. M2a needs only Tang + USB-C; M0 also needs HDMI; M3/M4 need decoder/receiver/source setup; M6 adds the OLED.

## Inventory reported at home (2026-10-15)

| Item | Qty | Coverage / note |
|---|---:|---|
| Tang Nano 20K | 1 | Revision must be 3923. |
| S2-OSD analog AIO camera + 5.8 GHz TX | 1 | Moneagle showed image at 4.2 V on 2026-10-09; video standard/channel not recorded. |
| Eachine Moneagle with two RP-SMA antennas | 1 | Reference receiver; SMA male to RP-SMA female adapters needed for receiver pigtails. |
| SSD1306 128×32 I²C OLED | 1 | Supported panel, 3C/3.3 V. |
| SSD1306 128×64 OLED | 1 | Spare; driver initializes 32 rows (`A8h 1Fh`); 64 rows need `ssd1306_text.v` change. |
| SMA-female to IPX pigtail, 100 mm | 3 | RX5808. Cut IPX end and solder coax to antenna/ground pads, strip 1–2 mm center. Cable marked 2.4 GHz, estimated 0.5–1 dB loss over 10 cm at 5.8 GHz. |
| SMA male–RP-SMA female adapters | 2 | For Moneagle antennas. |
| SMA female–RP-SMA male adapters | 2 | Spare. |
| 5 V DC/DC module | 1 | Receiver supply; filter or bench supply during noise checks. Puck plan uses linear supply. |
| 3.3 V DC/DC module | 2 | TVP modules marked 3.3 V. |
| Pushbuttons with caps | 20 | Own buttons if Tang S1/S2 are inaccessible; needs pin-file change. |
| Rotary encoder with push | 1 | No gateware support; possible future UI. |
| 170-point breadboard | 1 | Partly covers wiring. |

Still needed for M3+: 2 (preferably 3) TVP modules, two SPI-modded RX5808s, small parts, level shifters if modules are 1.8 V, and missing instruments. USB-C data, display/cable, multimeter, solder gear were assumed available; correct the inventory if not.

## Ordered 2026-10-22 (owner)

| Item | Qty | Purpose / note |
|---|---:|---|
| RX5808 | Several | M3/M4 and rev A; earlier order had not shipped. Add SPI mod if absent. |
| Red CP803A-type TVP5150 module | 1 | Decoder B. First module uses I²C address 5D; if new module matches, use `TVP_ADDR=5D` and separate SDA. |
| Seeed XIAO ESP32-C5 | 1 | Second C5VRX receiver for two independent mixer streams. |

At work since 2026-10-21: Tang rev 3923, working CP803A module, XIAO with C5VRX, breadboard and wires. DAC resistors arrived 2026-10-22.
