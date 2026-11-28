# Video decoders for a custom FPGA board: research (2026-09-30)

Research for rev A; nothing ordered. Raw data: `research/raw/decoders/`. Forum statements are user reports, not measurements unless stated.

## Key precedent: FPGA-FPV-scaler

**rrk1/FPGA-FPV-scaler** (GitHub, GPL-3.0, last updated 2017) used TI **TVP5150AM1** → Xilinx Artix-7 XC7A35T dev board → 720p HDMI/DVI for analog FPV goggles (Avegant Glyph). Per README and author's [rcgroups thread](https://www.rcgroups.com/forums/showthread.php?t=2993411): FIFO crosses 27 MHz decoder domain to HDMI clock; HDMI side slowly locks to analog VSYNC (“flywheel timebase corrector”) to prevent analog disturbances glitching HDMI. Bob deinterlace + nearest-neighbor scale, line buffer, no frame buffer. Author claimed “<<2ms” (not independent measurement). About a quarter of FPGA used; diversity, stereo, and custom panel control suggested as extensions.

Author-listed limitations: input lock takes about 20 s; interference can overflow/underflow FIFO and garble output; BT.656 line length is not always 720 pixels on noisy signal; no automatic PAL/NTSC; some HDMI sinks need +5 V on cable (author used ~200 Ω series resistor); decoder module lacked reset pin, so extra wire was added. Repository has `scaler.zip` source/bitstream but no PCB; dev board plus module.

Other FPV projects: **kllsd/rx5808_x2_otg** (GPL-3.0, 2024) uses two RX5808 + MS2107 USB capture + CH32X035 MCU to USB/UVC phone/PC, no mixing mentioned; warns USB cables >30 cm. **ChisBread/RX5808-Div** (GPL-3.0, 2022) uses two RX5808 + ESP32 with LCD/OSD, no mixing mentioned. **marqs85/de2-vd** (OSSC author, GPL-3.0, 2017) DE2-115 digitizer reports under two input scanlines; warns its nonstandard 720p may not work on all displays, relevant to XR. No open project found with true image mixing between two receivers; that remains original work.

## Decoder findings

### TVP5150/TVP5150AM1

TI E2E/StackExchange pitfalls (extracts checked against source files):

- Status register #1 at `0x88`: bit 0 TV/VCR, 1 H-lock, 2 V-lock, 3 color-carrier lock, 4 sticky “lost lock since last read”, 5 50/60 Hz. Corrected 2026-10-01 against TI SLES209E; earlier StackExchange bit mapping was wrong. Status #2 `0x89`, bit 6, is **weak signal**. Both may feed mixer quality logic.
- TI recommends divide-by-two input attenuation (“R75 75 Ω could be replaced with two 37.4 Ω resistors”) and 0.1 µF coupling capacitor instead of 0.47 µF. Out-of-range input can cause false colors.
- Crystal needs correct load capacitors, ≤50 ppm, and 100 kΩ in parallel (TI recommendation). External anti-alias filter recommended.
- Noise/false colors may result from wrong sampling edge or Cb/Cr swap. One StackExchange case with output `0x80/0x10` and no lock bits remained unresolved.

### ADV7180

ADI forum answer (2011): 1.0 V ADC range; frequent out-of-range input can destabilize clamp and strong lights may make image drop. User theory that clamp current is weaker than ADV7181B was not confirmed. ADV7180 outputs HS, VS, Field only, no DE; FPGA/CPLD logic must derive active video, and HS movement is limited. Toradex report of blue image/unreliable I2C suspected ground/coupling interference between analog/digital; advice was short cables and series resistors on parallel bus, but root cause was not confirmed.

## Part numbers and price snapshot (LCSC, 2026-09-30)

- TVP5150AM1PBS (C3824301): $3.74 at 30+ or $19.32 at 5+.
- TVP5150AM1PBSR (C10013): $10.82 at 5+.
- ADV7180BCPZ (C11164): $1.69.
- ADV7280BCPZ (C579437): about $16.70 at 100+.
- No TW9912 listing found.

## Rev A assessment at the time (not a decision)

1. Prefer TVP5150AM1; ADV7180 as fallback, given FPV precedent and TI input guidance.
2. Input stage options: 75 Ω termination or 2×37.4 Ω divider, 0.1 µF, ESD, CVBS test point, and 0 Ω links for changing configuration without respin.
3. TI reset, I2C pull-ups, and **14.31818 MHz crystal** plus test points. Correction from 2026-10-01 Astra review: earlier note said 27 MHz; TVP5150AM1 takes 14.31818 MHz reference and generates 27 MHz SCLK itself.
4. FPGA must tolerate bad lines (do not assume 720 pixels/line) and read lock status per decoder. Faster lock than rrk1's 20 s was a stated goal.
5. Put two decoders in rev A to test mixing later without new board.
6. HDMI: current-limited +5 V, standard timing rather than “almost 720p”; XR glasses may be picky.

## Later source review and changed latency priority

Blocked sources were later read through owner's Chromium/OpenCLI. rrk1 reported severe 27 MHz jitter when input fades, monitor blanking for seconds after radio dropouts, and suggested sudden H-sync shift as fade indicator. The same VTX's receivers should share source timing, but each decoder locks/phases independently; no forum participant had implemented mixing. A later user added automatic PAL/NTSC via TVP field-rate register and estimated ~0.15 ms scaling from two line buffers. rrk1's design worked with Avegant Glyph/Fat Shark HD2; Topsky F7X and a Chinese HDMI recorder rejected its 720p50/720p60. pthalin/video_scaler (GPL-3.0, 2018) is a cleaned VHDL/Artix-7 rewrite with constraints, a more accessible codebase than rrk1's zip.

Reported Raspberry Pi + ADV7282-M CSI chain was ~130 ms using `gst-launch-1.0 v4l2src ! glimagesink`, method unspecified. Pi developers attributed delay to GL texture/compositing, kmssink waiting for output vsync, and CPU conversion. ADV7282 itself buffers at most 3 lines; no optimized lower latency was reported. This supports FPGA path over SBC for low latency, not a measured decoder latency.

intofpv latency reports (same user, 240 fps phone): Skyzone Cobra X HDMI 37±4 ms; analog full path 23±6 ms to first bright pixel / 35±6 ms to first bright field; Fat Shark Scout 40±5 / 55±6 ms; Walksnail VRX through Cobra HDMI 71/83 ms; Desview P5II “around 60 ms” (not fully calculated). Skyzone reportedly attributed HDMI delay to FPGA rotating image 90° for portrait panels. Landscape-scan display avoids or accepts half-frame delay. VITURE POC used digital HD, not analog: 1080p60 “average latency 60ms” (not formal measurement); 720p failed because absent from EDID; HDMI→USB-C via VITURE Pro dock, USB-C PD constrained power. Thus CVBS-to-HDMI must provide 1080p60 to similar glasses or verify EDID.

Receiver user reports, not measurements: mstc saw RapidFire roll while SpeedyBee held image. SeismicCWave (metal fence multipath) reported SpeedyBee/RapidFire good but built-in Skyzone SteadyView in 04O Pro/04X Pro rolled/teared; version/mix mode unspecified. SpeedyBee worked via AV input and separate Y-cable power outside original bay. RapidFire latest official firmware reportedly 1.3.2 from 2020.

An owner-shared Reddit derivative of rrk1's scaler said bilinear scale buffers 2 lines (~0.15 ms; initial “1.5ms” corrected), HDMI clock follows 60 Hz video field via flywheel/DPLL, and pilot reported “I don't detect any latency” subjectively. PAL vertical scale incomplete (576/720 not integer ratio; NTSC 240→720 is 3×). ESP32 OLED controlled RX5808 channel. Comment warned line-buffer scaler may generate nonstandard HDMI and fail some displays. Source code not released.

Lifecycle check 2026-09-30: original TVP5150 is NRND; **TVP5150AM1 and TVP5151 ACTIVE**. ADV7180, ADV7280/82, ADV7182A all NRND per ADI pages. Rev A decoder choice was therefore explicitly TVP5150AM1 (or TVP5151), not original TVP5150; ADV7182A had a listing (C662245, $5.61 at 10+) but no FPV precedent.

Owner clarified non-racing use, target around ≤50 ms glass-to-glass (aspirational, adjustable after flight), making latency secondary. One frame (~17–20 ms) is acceptable if it enables free-running standard output, avoids ~20 s lock/HDMI blanking on loss, supports proper deinterlace, arbitrary scaling (PAL), and simpler OSD. Requires memory; a PAL 720×576 YUV 4:2:2 frame is ~0.8 MB. Mix two same-VTX receivers line-by-line before buffer. Cheap AV-to-HDMI + XR becomes attractive if measured 30–50 ms per box is acceptable; Raspberry Pi ~130 ms remains above target.

## ADI latency/interlace follow-up

ADI EngineerZone ADV7282M answer (2023): decoder itself delays “20–100 Pixel clocks,” depending on features. Questioner said ~130 ms Pi 4 latency was mostly GStreamer/Pi, not chip (IMX477 Pi camera was 70–100 ms through same chain). Several decoders lock to input at different times; synchronizing analog video is difficult. Same-VTX helps but individual decoder lock phase still requires per-channel line counters/FIFO. ADV7282-M cannot alter timing (720 active pixels) and outputs YCrCb, not RGB.

ADI ADV7282-M Raspberry Pi vertical jitter (2021–22): built-in I2P line doubling made vertical jitter/text nearly unreadable. ADI recommended disabling I2P and deinterlacing downstream with field memory, adding significant latency. Under revised latency goal, field-buffer deinterlace is appropriate; simple bob makes OSD text jump. ADV728x fields may be too long/short, so a line-counter algorithm must prevent buffer overflow, same class of issue rrk1 saw on TVP5150AM1. ADI recommends careful PLL supply (PVDD 1.8 V isolated by ferrite, noise check around line frequency, C0G/NP0 PLL caps, datasheet power-up/reset sequence)—good layout practice for TVP too. 2D comb has Y/C artifacts; 3D comb needs SDRAM and multiple-frame delay, not applicable.

## SBC options

Criterion: built-in analog video input or proven short display path; earlier USB/CSI capture + Linux chain was reported ~130 ms. Raw research: `research/raw/sbc/`.

**Allwinner T113-S3** is the only candidate worth an experiment. Datasheet v1.9: 2-channel CVBS input, one CVBS decoder, 3D comb, 10-bit ADC, lock detection, 625-line support; parallel camera BT.656 up to 2×1080p30 time-multiplexed and display engine. Boards include MangoPi MQ-Dual. Two inputs but one decoder means switching between two receivers, not decoding/mixing both. Software risk: Allwinner forum user could not get CVBS in/out on MangoPi Dual; analog camera appears supported only in vendor Tina Linux/kernel 5.4, not mainline 6.x; unanswered. Open TVD driver found only for A20 (ihuguet/sunxi-tv-decoder, 2018). No latency data.

Excluded after checking: T507/T507-H boards list CVBS **output** and MIPI-CSI/DVP camera only; search claim of four CVBS inputs unverified. RK3588 HDMI-in on Orange Pi 5 Plus had only a 2-second file transcode report, not live viewing evidence; HDMI-in also needs a converter for analog source. hobisatelit/fpv-sdr (MIT, 2026) receives analog 5.8 GHz FPV by SDR (HackRF/BladeRF/USRP/Pluto) on a PC; lab/analysis tool, not goggles, but useful for software mixing study on real RF.

Conclusion: no SBC is proven for low-latency analog-to-display. T113-S3 is a cheap side experiment with built-in decoder/3D comb/direct LCD and clear software risk. Main paths remain receiver + converter/XR or custom FPGA board.

## Sources

- [TI TVP5150AM1 datasheet SLES209E](https://www.ti.com/lit/ds/symlink/tvp5150am1.pdf), [TVP5150AM1](https://www.ti.com/product/TVP5150AM1), [TVP5151](https://www.ti.com/product/TVP5151)
- [TI E2E TVP5150 output problem](https://e2e.ti.com/support/data-converters-group/data-converters/f/data-converters-forum/535193/tvp5150am1-output-problem), [Linux tvp5150 driver](https://github.com/torvalds/linux/blob/master/drivers/media/i2c/tvp5150.c)
- [rrk1 FPV scaler](https://github.com/rrk1/FPGA-FPV-scaler), [rcgroups thread](https://www.rcgroups.com/forums/showthread.php?t=2993411), [pthalin/video_scaler](https://github.com/pthalin/video_scaler)
- [ADI ADV7180 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/ADV7180.pdf), [ADI lifecycle pages](https://www.analog.com/en/products/adv7282a.html)
- [ADI ADV7282M delay/latency](https://ez.analog.com/video/f/q-a/573972/adv7282m-output-delay-latency), [vertical jitter](https://ez.analog.com/video/f/q-a/553218/adv7282-m-raspberry-pi-vertical-jitter)
- [TW9990](https://www.renesas.com/en/products/tw9990), [LMH1981](https://www.ti.com/product/LMH1981), [T113 CVBS discussion](https://bbs.aw-ol.com/topic/5473)
- [US 5,495,294](https://patents.google.com/patent/US5495294A/en), [US 4,245,262](https://patents.google.com/patent/US4245262A/en), [Evertz 7847FSE](https://evertz.com/products/7847FSE)
