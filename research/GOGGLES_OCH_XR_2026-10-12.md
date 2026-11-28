# Select test displays by HDMI receiver, not by brand (2026-10-12)

This note's proposed initial purchase was **HDZero BoxPro + Walksnail Goggles X + XREAL One + powered HDMI→USB-C adapter**, totaling EUR 1,307.68–1,340.69 (about SEK 14,640–15,010 at ECB rate 11.1965 on 2026-10-12), then potentially adding Skyzone Cobra X V4, VITURE Pro 2, RayNeo Air 4 Pro + RayNeo HDMI adapter, OLED HDZero goggles, and an external 720p→1080p60 scaler. This is a dated test plan, not a current purchasing decision; later decision 6 deferred 1080p until glasses are available. Prices are snapshots; VAT varies. Evidence tags: **[Vendor]**, **[Code]**, **[Measured]**, **[Teardown]**, **[Review]**, **[User]**, **[Snippet]**, **[Retailer]**, **[Project]**, **[Calculated]**. YouTube transcripts unavailable, Reddit blocked, freedesktop bot-blocked, search quota exhausted, vendor firmware not downloaded.

## Why these front ends

The three HDMI classes to test are HDZero (readable firmware), Walksnail (own HDMI receiver/firmware), and XR glasses through DP bridge. BoxPro was chosen as the least expensive route into HDZero HDMI chain: ITE IT66021 + FPGA, vendor 1 ms claim; same driver in Goggle/Goggle 2, where behavior can be traced in code. Walksnail Goggles X has its own HDMI chip/firmware; release 39.44.18 (2026-06-04) reportedly added 720p50/1080p50. Reports mention recessed port and pink tint tied by users to EDID/RGB negotiation—useful stress case for DVI source without AVI infoframe. XREAL One represents XR glasses with image processor (X1), perhaps able to scale input; EUR 399 at XREAL EU on 2026-10-12. Glasses need adapter with separate 5 V supply (XREAL says 5 V/1 A). Delock 63251 contains LT6711A; project Guermok adapter has 5 V input, IC unknown. HDMI cables may need mini-HDMI for HDZero/Skyzone/Fat Shark, narrow long mini-HDMI for recessed Goggles X, and micro-HDMI for Orqa.

The expanded set would add Cobra X V4 (cheapest HDMI goggles; V2 HDMI latency 37±4 ms, 2022, likely worst case), VITURE Pro 2 (only XR model already used in an FPV chain; user says 720p failed, 1080p60/120 worked, Marseille mClassic before dock rescued 720p; latency unmeasured), RayNeo Air 4 Pro (only XR maker with its own HDMI adapter, Vision 4000 processor), an OLED HDZero goggle to test 720p→1080p panel scaling, and scaler required to try XR from current 720p output.

| Set | Devices | Price observed 2026-10-12 |
|---|---|---:|
| Minimal | BoxPro + XREAL One | EUR 790.79 (~SEK 8,850) |
| Narrow | BoxPro + Goggles X + XREAL One + adapter | EUR 1,307.68–1,340.69 (EUR 1,280.28 if opened-return Goggles X) + adapter USD 40–74 [snippet] |
| Full | Narrow + Cobra X V4 + VITURE Pro 2 + RayNeo Air 4 Pro/adapter + OLED HDZero goggle + scaler | EUR 2,339.67–2,372.68 + HDZero goggle (USD 650 in Oct 2025 or USD 995 on 2026-10-12) + scaler unknown |

Suggested two stages: buy narrow set first; PC tests and signal matrix should show whether scaler, another Skyzone, or more goggles are needed. If XREAL One accepts 720p60, XR path changes substantially. Earlier note says avoid DJI, Walksnail Goggles L, Fat Shark Recon HD, BetaFPV VR03/VR04 (no video input), Goovis G3 Max (EUR 1,099 and HDMI via adapter), and VITURE Beast (about EUR 255–265 more than Pro 2 with no added HDMI-test value). Later owner preference (2026-11-27) is **XREAL One Pro for flight** (57° FOV vs One's 50°, flat prism), with HDMI behavior assumed similar to One pending test. Orqa FPV.One Pilot was the strictest known sink (EUR 700); consider used. Used market snapshot was mostly DJI; one VITURE Pro + Neckband listing SEK 3,200 bid/3,800 buy-now.

## Dated device ranking by test value

Ranking weights independent receiver path/testability, then user coverage, EU price/availability, then image value. BoxPro ranks first even if less common because its driver is shared across three products and code is readable; XREAL One follows because XR is the largest unknown; Cobra X next. Prices below are 2026-10-12 unless noted. This is a research snapshot, not a buy list.

| Rank | Device | Price snapshot | Test value / mode evidence |
|---:|---|---:|---|
| 1 | HDZero BoxPro | EUR 391.79 (Czech FPV retailer) | IT66021 readable firmware, vendor 1 ms claim; same driver as Goggle/Goggle 2; 720p60 and 720p50 documented |
| 2 | Walksnail Goggles X | EUR 516.89–549.90 new; EUR 489.49 opened return | Own HDMI chip/firmware, color/connector issues; 720p60 likely, 720p50 vendor FW note |
| 3 | XREAL One | EUR 399 (regular 549) vendor | X1, XR test; no 720p60/50 documentation |
| 4 | Skyzone Cobra X V4 | EUR 309.79 / USD 292 vendor | Cheapest HDMI goggles; family coverage; V2 HDMI latency 37±4 ms; 720p60 user-test only, 50 unknown |
| 5 | VITURE Pro 2 | USD 299 / EUR 343.20 | Repeats 720p rejection, tests scaler; user says no 720p, 50 undocumented |
| 6 | RayNeo Air 4 Pro + HDMI adapter | EUR 379 bundle | Vendor adapter, Vision 4000, third XR family; modes unverified |
| 7 | HDZero Goggle 2 / used V1 | USD 995 / USD 650 (Oct 2025), no EU price | Tests HDZero 720p→1080p OLED; 720p60 docs, 50 code/test |
| 8 | XREAL 1S | EUR 499 | Current X1 model; no modes documented |
| 9 | Skyzone SKY04O Pro | USD 435 (regular 455) / GBP 425 | 1280×720 panel; vendor says “60FPS”; 50 unknown |
| 10 | Skyzone SKY04X Pro | USD 548 / EUR 599–799.90 | Common premium Skyzone; modes unstated |
| 11 | Rokid Max 2 / Lenovo Legion Glasses 2 | USD 249 / USD 249.99 article price (2026-04-12) | Additional XR ecosystems, no HDMI evidence |
| 12 | Fat Shark HDO+ | EUR 595.29 / GBP 499 | Family coverage; almost no HDMI evidence |
| 13 | Orqa FPV.One Pilot | EUR 700 | Strictest known sink; one supported mode in 2023 |
| 14 | XREAL One Pro | EUR 599 | Assume One HDMI behavior; preferred flight model per owner 2026-11-27 |
| 15 | VITURE Beast | USD 549 / EUR 599–608.90 | Like Pro 2, higher image quality, no HDMI benefit; avoid for test |
| 16 | Goovis G3 Max | EUR 1,099 (regular 1,500) | Expensive, HDMI requires adapter; avoid |

Prices for RayNeo models checked 2026-10-12. XR/HDMI operating modes are frequently undocumented; see sources below rather than inferring from native panel resolution.

## What the FPGA actually sends (source-code-derived)

In BUF mode output is always CEA 720p60: 74.25 MHz, 1650×750, 60.000 Hz, even with PAL camera, because frame store converts 50→60; PAL's 1980-pixel line is used only in LOW (`fb_backend.v`). LOW starts each output frame on incoming field: natural image is 749 lines; last back-porch line repeats until field arrives, so next line is active row 0 (`genlock_timing.v`). NTSC yields 750/751 lines, average 750.75 (~three quarters 751) [calculated]; PAL yields 720p50. No signal: timing continues at 757 lines (749 + up to 8 wait lines). Phase jump (three early fields in a row, e.g. camera startup) aborts image directly to VSYNC; next image at least 731 lines; two aborts at least 32 images apart, formally proven in `genlock_timing.v`. TMDS is DVI 1.0, no data islands/InfoFrames/audio (`tmds_encoder.v`); RGB is full range converted from limited-range BT.601 YCbCr (`ycbcr2rgb.v`). 4:3 picture is a centered 960×720 window in 1280×720 (`m0_testpattern.v`). HDMI DDC pins 52/53 are FPGA config pins, not ordinary GPIO; hotplug pin 26 is currently decoder input, so source cannot read EDID or detect sink connect (`BRINGUP.md`).

| Case | Pixel clock | Htotal×Vtotal | Refresh | VSYNC→active back porch |
|---|---:|---:|---:|---:|
| BUF, all camera standards (CEA VIC 4) | 74.25 MHz | 1650×750 | 60.000 Hz | 20 lines |
| LOW, stable NTSC | 74.25 MHz | 1650×750/751 | 60.000/59.920; mean 59.940 | 20/21 lines |
| LOW, PAL (VIC 19 timing) | 74.25 MHz | 1980×750 (±1 with camera drift) | 50.000 (49.93–50.07) | 20±1 lines |
| LOW, no input | 74.25 MHz | 1650 (1980)×757 | 59.445 (49.538) Hz | 27 lines |
| LOW phase jump | 74.25 MHz | one aborted frame, then ≥731 lines | one anomalous frame | down to 1 line |
| True 59.94 (not in RTL) | 74.1758 MHz | 1650×750 | 59.940 Hz | 20 lines |
| CEA 1080p60 (VIC 16; XR target) | 148.5 MHz | 2200×1125 | 60.000 Hz | 36 lines |

Rates calculated from pixel clock/totals; CEA values from Linux `v4l2-dv-timings.h`; conventional 59.94 clock 74.25/1.001 MHz from hdl-util/hdmi.

## Seven signal rules

1. **720p60 with exactly 1280×720 active area is baseline.** Every HDMI goggle tested for 720p60 showed it; Orqa FPV.One Pilot reportedly accepted only that mode in 2023 (“Unsupported HDMI input” otherwise); HDZero firmware blanks on other active dimensions (`hardware-goggle.c`). Use CEA timing (74.25 MHz; H 110/40/220, V 5/5/20, positive sync), center 4:3 in 1280×720, default unknown displays to BUF.
2. **Treat LOW as per-device optional mode.** HDMI standards treat 59.94 and 60 Hz as same format when pixel clock scales by 1.001, but project instead changes line total; no vendor/standard/user describes sink response when Vtotal changes per frame. TMDS clock stays 74.25 MHz, so link PLL is stable; risk is timing measurement logic. HDZero code measures total lines, bins refresh, restarts display only if class changes. For 1650-line total, 731–757 lines gives 61.6–59.4 Hz (720P60 class); 1980 totals give 51.3–49.5 (720P50). Stable cases classify correctly; aborted frame can misclassify if sampled. Confirm with F2–F8/P3–P4 tests.
3. **DVI without AVI infoframe risks color range.** Current output is full-range RGB; some sinks guess range/color space. Goggle X pink tint and HDZero overly bright 720p reports may be range/color-space issue; cause unconfirmed. Test gray ramp and add HDMI infoframe where hardware permits (later task 10 added `HDMI=1`).
4. **Do not assume sink accepts Vtotal variation or 50 Hz.** `LOW` ranges/interruptions need explicit test; PAL 50 Hz only has support evidence for HDZero and Walksnail release note. Later task 11 made line placement selectable, after-vsync default.
5. **EDID/HPD are unavailable on present board.** DDC config pins and HPD-to-decoder pin mean no automated negotiation/hotplug. Build PC source matrix and record actual EDID before blaming FPGA.
6. **Do not assume XR glasses scale.** Direct reports of 720p on XREAL/VITURE are negative; LT6711A adapter does not advertise scaler or frame memory. Need 1080p60 or a verified external scaler; this was an unknown on 2026-10-12, later deferred by decision 6 pending physical trial.
7. **Measure latency end-to-end with the same rig.** Only isolated reported HDMI latency found: Cobra X V2 37±4 ms (240 fps phone, user, 2022). Most other numbers are vendor claims or full-chain reports. Internal monitor processing and adapter/glasses latency are undocumented.

## Five-step test plan

1. **Build EDID library before FPGA connection.** Save raw EDID for PC, TVs, HDMI goggles, adapters/glasses; list supported VIC, refresh, RGB/YCC and range.
2. **Use a PC to separate sink limits from FPGA faults.** Test 720p60, 720p50, 1080p60/50 and DVI/HDMI output through each adapter; note image acquisition, blanking, color, and EDID. P6 is PC to XR bridge/glasses.
3. **Run FPGA matrix** with BUF and LOW, NTSC/PAL, stable/no input, phase jump and reconnect; record format, line totals, blank/relock. Test selected line position (`WAIT_BEFORE_VSYNC`) and `HDMI=1` once available. Keep exact firmware/hardware versions.
4. **Image test:** M0 gray ramp, full/limited range, RGB/YUV color bars, 4:3 geometry, sync-loss behavior, and repeated hours-long run. Record whether sink freezes, blacks, blues, or relocks.
5. **Measure latency using project rig** (camera → RF/receiver → FPGA → display; repeat with bridge/glasses). Use same source, display, vertical position and operating mode; report method and uncertainty. Do not substitute preview timestamps or vendor “zero latency.”

## Display and bridge evidence

HDZero is the only family with inspectable firmware. BoxPro uses IT66021 HDMI receiver + FPGA. Goggle 2 HDMI in vendor claim <1 ms; analog input <2 ms. HDMI firmware accepts active image exactly 1920×1080 or 1280×720 and bins measured refresh (720p <57 Hz=50, 57–80=60, >80=100; 1080p 45–57=50, 57–70=60). Its own FPGA's tolerance of line variation remains unproven. BoxPro/Goggle/Goggle 2 share driver; only Goggle 2 provides OLED 1080p panel. [BoxPro manual](https://www.hd-zero.com/_files/ugd/967e02_a9519d079ad64e1d8e6bcf0aadace29a.pdf); [HDZero source](https://github.com/hd-zero/hdzero-goggle/blob/adb901d9493a3f3d0ca3b052eaa693e51046dd3a/src/driver/hardware-goggle2.c).

Skyzone Cobra X V4 is only other tested HDMI goggles family; V2 37±4 ms HDMI latency, reportedly due to 90° FPGA image rotation for portrait panel. Skyzone/Fat Shark/Orqa generally have analog module bays; HDMI is fallback. DJI Goggles 3 spec lists no external input. Walksnail Goggles X has recessed HDMI port; firmware 39.44.18 release reportedly added 720p50/1080p50; user reports pink tint/EDID-RGB negotiation. Verify exact units/firmware.

XR manufacturer specs mostly list native panel resolution, not HDMI input modes. XREAL One series needs DP over USB-C and external power; XREAL docs recommend source connection through HDMI adapter. VITURE adapter outputs 1920×1200, 1920×1080, 3840×1080 at 60 Hz; no latency published. RayNeo is notable for vendor HDMI adapter. Rokid, Lenovo, ASUS, TCL specs list native resolution/refresh but not verified HDMI input behavior. Native 1080p panel does not establish 720p acceptance.

LT6711A/B: HDMI 2.0 receiver → DP1.2/eDP1.4 transmitter (four lanes 1.62/2.7/5.4 Gbit/s), USB-C/DP Alt Mode/PD3, test pattern/OSD, ~1 W at 4K60. Datasheet rev 1.1 does not mention scaler, frame memory, EDID, DVI, infoframes, MSA, VRR. Found in teardown of HDMI→USB-C AR adapter (Feb 2025) and Delock 63251; melonHD uses it with custom firmware (480p–2160p, PD 5–15 V), firmware reportedly under NDA. No latency published. Generic adapters are one-way, listings say 4K60/1080p60/120, need separate USB power; XREAL may need manual DP mode; some fail behind hubs. RayNeo HDMI adapter combines video + power/HDCP; listing says 4K30, 2K30, 1080p120, no 720p. VITURE HDMI adapter is HDMI 1.4b→USB-C DP/HDCP1.3, 1770 mAh battery, supplies 5 V/0.6 A; VITURE-only and model/firmware caveats. VITURE Pro Mobile Dock is HDMI 1.4, reseller says ~1080p60; Mobile Dock Mini $99 (date above). No bridge/dock has published latency.

CVBS→HDMI comparison dongles: MacroSilicon MS1858E converts CVBS/S-video to TMDS with comb filter, deinterlace, scaling, frame-rate conversion, SDRAM; output selected by pin, 720p60 or 1080p60. Datasheet gives no latency and no PAL/50 Hz. Retail copy claims delays from <3 sec to 0.5 sec; no measurement or teardown links units to MS1858. PAL through such a box emerges at 60 Hz, so cannot test 50 Hz. External Marseille mClassic reportedly made VITURE Pro 2 accept 720p; latency/price not measured here.

## Open questions and conclusion

Bench must determine: sink behavior when LOW Vtotal changes, a frame aborts or free-runs at 757 lines; whether variable lines belong before/after VSYNC (later task 11 made selectable); whether XREAL X1/RayNeo Vision 4000 accept 720p60 through bridge; adapter EDID passthrough vs own EDID; bridge/glasses latency; any 1080p50 acceptance. No 720p50 evidence for Skyzone/Fat Shark/Orqa/Eachine/Goovis; Goggles X evidence only vendor note. RGB interpretation without AVI unknown. Goggle X pink and HDZero bright image cause unresolved. Receiver ICs in Skyzone/Fat Shark/Orqa/Walksnail unknown. Tang Nano 20K HDMI pin 18 5 V, releasing DDC config pins, and PLL ability for 74.1758 MHz not checked. Product spec conflicts include BoxPro panel resolution, SKY04O panel, HDO+ connector, HDMI on SKY04L v2/Recon HD Box, Orqa current firmware behavior, Rokid Max 2 resolution.

Conclusion at the time: test interfaces, not brand count—HDZero IT66021/FPGA, Walksnail HDMI, Skyzone FPGA, and DP bridge + XR. Same interface-class unit adds little; new class adds value. Buy narrow set first; use PC matrix and M0 grayscale ramp before more purchases. XR is not reachable with pure 720p unless glasses accept it or verified scaler is added; otherwise need 1080p60 on another board. Make LOW optional and list only tested sinks, default BUF: if display buffers itself LOW gains nothing; if line variation loses lock, LOW is risky.

Sources: [HDZero BoxPro manual](https://www.hd-zero.com/_files/ugd/967e02_a9519d079ad64e1d8e6bcf0aadace29a.pdf), [HDZero source](https://github.com/hd-zero/hdzero-goggle/blob/adb901d9493a3f3d0ca3b052eaa693e51046dd3a/src/driver/hardware-goggle2.c), [Walksnail firmware report](https://intofpv.com/archive/index.php/thread-29930.html), [Goggles X review](https://oscarliang.com/walksnail-avatar-goggles-x/), [pink tint report](https://intofpv.com/archive/index.php/thread-27324.html), [XREAL One](https://eu.shop.xreal.com/products/xreal-one), [XREAL connection](https://tutorials.xreal.com/docs/glasses/one-series/first-use/connect-device), [Delock 63251](https://www.delock.com/produkt/63251/merkmale.html), [adapter teardown](https://everydaything.substack.com/p/an-hdmi-to-usbc-display-port-converter), [melonHD](https://bitbuilt.net/forums/threads/melonhd.6782/), [VITURE HDMI XR Adapter](https://www.viture.com/academy/adapters/hdmi-xr-adapter), [RayNeo HDMI adapter](https://www.rayneo.com/products/rayneo-hdmi-c), [IntoFPV VITURE test](https://intofpv.com/t-fpv-glasses-poc), [Cobra X latency report](https://intofpv.com/archive/index.php/thread-22188.html), [HDMI timings in Linux](https://raw.githubusercontent.com/torvalds/linux/master/include/uapi/linux/v4l2-dv-timings.h), [hdl-util/hdmi](https://raw.githubusercontent.com/hdl-util/hdmi/master/README.md). Four [collected source notes](raw/goggles_2026-10-12/) accompany this October 12 survey.

The [original source list](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/research/GOGGLES_OCH_XR_2026-10-12.md) preserves the full set of references for this dated survey.
