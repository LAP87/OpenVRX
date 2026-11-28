# Hardware measurement protocol

One sheet per measurement in the earlier plan, plus later checks for TV/VCR, lock status, genlock clipping, comparison with a finished receiver, and goggles. Parts: [Bring-up materials](MATERIAL_UPPSTART.md). Wiring and troubleshooting: Core `gateware/BRINGUP.md`.

Written 2026-10-12 against Core `main` `3d4ed8f`; sheets 17–19 added 2026-10-13 against `bf05ac0`. The sheets below are plans unless a result is explicitly dated. Record results under `docs/bench/` with the date.

## Shared procedure

Before each measurement, build the bitstream and verify its manifest:

```bash
gateware/build.sh <top>
.venv/bin/python gateware/tools/build_manifest.py verify gateware/build/<top>.build.json --root .
```

Record date, Tang revision (3923 required), top, Core commit, manifest SHA-256, seed, camera/transmitter (NTSC/PAL, channel), display model/firmware, distance, and antennas.

For M6, use Core `gateware/tools/snowlog.py` with a separate label per condition. CSV fields include time, label, snow/noise per channel, mixer decisions, channel/frequency/mode/filter, drops, lost-lock flags, and RSSI fields. Older CSV files are not extended with the newer RSSI columns; start a new file. Change one variable at a time and compare the same camera image because snow depends on content.

```bash
python gateware/tools/snowlog.py /dev/ttyUSB1 --label <condition> --seconds 30 --out <file>.csv
python gateware/tools/snowlog.py --summary <file>.csv
```

Measure latency with Core `tests/latency/`: film a randomly blinking LED in the camera image and the display together at 240 fps, at least 30 blinks per condition. Example: `python tests/latency/analyze_latency.py clip.mp4 --capture-fps 240 --led x,y,w,h --screen name=x,y,w,h`. Resolution is ±2 ms; report median and standard deviation.

---

## 1. M0: output on three displays

Setup: Tang Nano 20K, USB-C, HDMI; test three displays/TVs one at a time. Bitstream: `m0_testpattern`. Record image, time to image, reported resolution/refresh, color bars, full 4:3 frame, and bouncing-square bounds. Pass: image and reported 720p60 on at least two of three. If no display works, check HDMI levels/timing and confirm `tools/tmds_fuses.py` reports “same.” Resolves M0’s HDMI-level question in the work plan.

## 2. M2a: memory test at 180°, 225°, 270°

Setup: Tang and USB-C only. Build `m2a_memtest` with `SDRAM_PHASE=8`, `10` (default), and `12`. Record UART `rs=0..7` and `err=` over at least one minute per phase; hold S2 to confirm `err=00000001`. Pass if `rs=5` is clean and points one step (0.96 ns) either side are also clean. If none pass, choose the cleanest point and state that the result applies only to that build. Set `PSDA_SEL` in `rtl/clocks_sdram.v` to the selected phase.

**Measured 2026-10-21** (Fable; Tang rev 3923 via usbipd/WSL; no camera/display; Core `main` `8dff8d1`, `IOREG=0`, seed 0):

| Phase | Bitstream SHA-256 prefix | Read time | `rs=4` | `rs=5` | `rs=6` |
|---|---|---:|---|---|---|
| 10 (225°, default) | `994158ea6d03a66c` | 12 s, 47 rows | `00400000`, every word | `00000000`, every pass | `00380000 pos=FFFFFFF0` (word 7 correct) |
| 9 (202.5°) | `61f9cbd0615211ed` | 12 s, 46 rows | `00400000`, every word | `00000000`, every pass | `00380000 pos=FFFFFFF0` (word 7 correct) |
| 11 (247.5°) | `9dcfab13724e5585` | 12 + 25 + 40 s; 133 + 70 + 213 rows | `00400000`, every word | `00000000`, every pass | `00380000 pos=FFFFFFF0` (word 7 correct) |

`rs=4` reads the preceding word, `rs=6` the following word; `rs=5` is correct. Default phase 225° and point 5 have at least one step (0.96 ns) of margin on either side; no `PSDA_SEL` change. Runs were shorter than the planned minute and should be extended next time. Builds with `IOREG=1` produced unreadable logs on the board; I/O-cell registers with CE/SET/RESET did not behave as in simulation. See [IOREG analysis](bench/IOREG_ANALYS_2026-10-21.md) and Core `gateware/README.md`. S2 held produced `err=00000001` repeatedly and returned to zero when released; S1 reset the pass counter. USB/WSL serial arrives in bursts up to 30 s late; do not use arrival time as board timing. **Sheet 2 passes** for phase, read point, and error counter.

## 3. M3: probe both decoders

Connect both TVP modules per BRINGUP §1, receivers on F4, camera on. Bitstream `m3_probe`; if bits look wrong, also try `PULL=UP` and `PULL=DOWN`. Log at least one minute per decoder: `sclk`, `tog`, `hi`, `len`, `ln`, `xe`, `i2c`, `st`, `ri`, `fld`. Pass if both have ~27 MHz SCLK, all eight `tog` bits, length 1716 (PAL 1728), `i2c OK`, lock bits set, and stable `ri`. Troubleshoot using BRINGUP §4. This checks wiring, camera field mode, and whether register 03h reads back as 0Dh (otherwise the decoder reinitializes each poll and `ri` goes to FF).

## 4. M3: disconnect video from one decoder

As in sheet 3, unplug decoder B’s video for 10 s, reconnect, repeat five times. Log whether B keeps producing rows, their length and `st`, and how often 88h bit 4 is set. No expected pass result; determine whether TVP5150 keeps emitting rows without signal and how the mixer should treat a silent receiver.

## 5. M2: one-decoder BUF image

Use one decoder and a camera with an HDMI display. Bitstream `m2_moneagle_color` (Moneagle decoder; Core README M1/M2) or `m4_dual_mix` with one decoder. Record image/color, replaced or repeated lines, and pan judder. Pass: stable, complete image without bad lines under good signal. Use the SDRAM phase from sheet 2. Resolves real-SDRAM field-store behavior.

**Measured 2026-10-22** (owner and Fable; rev 3923 via usbipd/WSL; XIAO ESP32-C5/C5VRX 5.0.363 and six-bit resistor DAC into CP803A module; S2-OSD camera, transmitter A1 several metres away; work HDMI display): `m4_dual_mix_tvp5d.fs` (Core `50273d3`, BUF, default phase) produced the first camera image through the full chain. It was very noisy and a red object shifted purple/green/gray. Night build M4 (`cd90e6e`, DQ input as a plain register) showed the same noise, so SDRAM read was not the cause; M6 self-test reported `2` each line (read point 5 works in that build). M3 showed `st ..0E` intermittently and steady `len 1716-1716`; C5VRX logs showed 5–11 s sync loss and C/N 5–20 dB, consistent with the source causing the noise/hue shift. LOW went black during loss and showed image between. This source cannot establish the pass condition; **tested, not judged**. Repeat with RX5808. See [bench record](BANK_2026-10-22.md).

## 6. M4: remove one receiver antenna at a time

With both decoders/receivers and same camera, remove A’s antenna for 10 s, restore, then repeat on B. Use M4 or M6. Log `snowlog.py` labels `ab`, `a_off`, `b_off`; M6 `use_a`, `use_b`, `use_mix`, `dropped`; M4 LEDs 1/2 and video. Film the display to measure switch time. Pass: image remains, switch happens within a few lines, no `!` (`dropped`). Resolves mixer takeover and switch latency.

## 7. M4: rewrite current channel while video is active

As in sheet 6, with video on, select the same channel again using NEXT or change band/channel away and back. Use M6; film and log condition `rewrite`. Pass: no visible glitch. Resolves whether RX5808 channel writes can be allowed while a decoder is locked (currently they are suppressed).

## 8. M4: still scene with horizontal edges

Aim a camera confirmed interlaced by M3 `fld` at a still scene with horizontal edges (e.g. a grid). Use M4 and film the screen close up. Pass: edges stay still. A half-line vertical oscillation indicates field phase reversed. Resolves placement of the lower field (`field_phase.v`).

## 9. M6: BUF on HDMI display

Full setup, HDMI display, choose `BUF`. Use `m6_puck_proto`; film for tearing while panning. Measure latency as above, then compare a build with top-level `RT_EN=0` (complete fields only). Pass: no tearing and latency below the `RT_EN=0` build. Resolves whether read-ahead buffering avoids tearing without unacceptable delay.

## 10. M6: LOW on display, goggles, and bridge

Full setup, `LOW`; test HDMI display, HDMI-in goggles, and bridge if available. Record image, whether it accepts 750/751 NTSC lines or 720p50 PAL, response to relock (channel change/camera restart), time to image, and latency. Pass: stable-signal image stays up; relock causes at most a brief image interruption. Decide whether the display accepts 750/751 lines and what it does during relock. Expand device coverage via sheet 16.

## 11. M6: self-interference with HDMI connected/disconnected

Full setup and weak signal (distance or attenuation). Use labels `hdmi_on`/`hdmi_off` with HDMI cable inserted/removed, then move decoder board near/far from receivers; repeat each 30 s condition three times. Compare `snow_*`, `noise_*` and their repeat variation. Resolves self-interference, including IF-band effects (Puck concept EMI table).

## 12. TV versus VCR filter

Same camera/channel/distance; test good then weak signal as in sheet 11. Log labels `tv_good`, `vcr_good`, `tv_weak`, `vcr_weak`; `filter` should show T/V; log `lost_a/b`; film color edges and motion. No preselected winner. Resolves which fixed filter setting gives better lock/image. `filter` reports the requested setting, not a register readback; wait several seconds after switching. Both options remain available in the menu pending measurement.

## 13. Decoder lock flag

Use conditions from sheets 11 and 4: good signal, weak signal, and one decoder without video. M6 plus `snowlog.py --summary` counts `lost_a`/`lost_b`. No preset pass. Determine whether TVP register 88h bit 4 adds information beyond H/V lock before using it in mixer decisions.

## 14. LOW genlock cut on a real HDMI display

Select `LOW` and restart the camera or change channel ten times to shift source phase. Record whether/for how long the image goes black, whether the display shows a new mode banner, and time to stable video. Pass if the display retains sync through the cut; since C1 the clipped image has its own vsync pulse. This requires real display validation.

## 15. Compare against a finished receiver with HDMI output

Use the same camera/transmitter/channel and receiver on the same channel. Compare with two same-model displays or one display sequentially. Test `m6_puck_proto` in BUF and LOW. Measure latency as above; film both screens side by side under the sheet 11 noise conditions. No expected winner; quantify relative latency/noise. RC832HD was mentioned but not ordered as of 2026-10-21. Moneagle can provide direct analog-screen latency reference but has no video output. See home-plan point 4.

## 16. Goggles and HDMI displays: five stages

See [HDMI goggles and XR displays](../research/GOGGLES_OCH_XR_2026-10-12.md). Test each device separately. For USB-C glasses, measure directly, then through the adapter.

| Stage | Procedure | Record | Establishes |
|---|---|---|---|
| 1. EDID | Read on PC: Linux `/sys/class/drm/card*-*/edid`, `edid-decode -c -n -p`; Windows CRU or Monitor Asset Manager | Raw dump in `docs/bench/edid/<device>.txt`, firmware, native/preferred timing, glasses adapter EDID | Advertised modes |
| 2. PC modes | Send P1–P7 via CRU or `xrandr --newmode/--addmode`: 720p60; true 59.94; 1650×751; 1650×757; 720p50; 1080p60; 1080p50 | Image, OSD, scaling, color errors, time to image per mode | Device limits independent of FPGA |
| 3. FPGA matrix | F1–F6: BUF NTSC/PAL, LOW NTSC/PAL, LOW no signal, LOW phase hop, BUF↔LOW and NTSC↔PAL. F7–F9 need test builds; F8 is work-plan task 11 and needs larger LOW ring; F9 task 10. | Image/OSD, black gaps per 10 min, acquisition time, vertical jump, 30-min stability | Which source modes device accepts |
| 4. Image quality | M0; when available grayscale 0–255 with levels 0,4,8,16,235,245,255 and one-pixel grid | Range clipping, 720p-to-1080p scaling, 4:3 panel area, PAL BUF pan judder | Color range; informs task 10 and AVI infoframe |
| 5. Latency | Direct analog display reference, then each device in BUF/LOW; film glasses through eyepiece; isolate bridge with HDMI splitter and two `--screen` rectangles | Median/stddev by device and mode | Whether LOW’s gain survives device buffering |

Pass per device: P1 and F1 display an image; other modes map capabilities. XR glasses are not expected to accept 720p (research report rule 6); rejection is a device result, not a puck failure.

## 17. RSSI: ADS1115 on rev A, calibration and warning

Use rev A with ADS1115; both receivers’ RSSI on connector pin 4; fixed transmitter channel. Measure each RSSI test point with a multimeter, transmitter off and nearby; input must stay within 0–3.3 V or adjust ADC range/wiring first. With M6, compare raw ADC code ×125 µV to meter voltage at three levels. Calibrate with `CAL` near/far, then shield/remove one antenna: that receiver should enter `rssi_state=W`, while mixer chooses the other (`use_a/use_b`). Pass if codes track within a few percent, both reach `OK`, and warning precedes visible snow on the weak receiver. Decide whether 20% threshold/3 readings and 400-code span fit real receivers and help the mixer (plan tasks 13–14).

## 18. SCAN without RSSI

Use one transmitter on a non-F4 channel; if available, a second on another channel. Start `SCAN` (home page, seventh field); record completion time/channel and repeat three times. Cancel once halfway with OK and verify start channel remains. Expected: find transmitter in 5–8 s; with two choose least noisy; with none show `NONE` and keep starting channel. Determine whether two noise windows per channel suffice or 5 MHz-adjacent channels fool it (plan task 15).

## 19. Settings retained in FPGA flash

Tang Nano 20K with `m6_puck_proto` in SPI flash, built with `--mspi_as_gpio` (manifest `mspi`). Change band, channel, mix mode, latency mode, filter; wait 5 s; power cycle and check. Repeat after RSSI calibration. Reprogram same image over USB and check again. Pass if settings survive power loss and USB programming still works (a previous design holding WP# high interfered). Resolves whether settings write on hardware and whether USB programming erases them (Core README M6, “Saved settings”).
