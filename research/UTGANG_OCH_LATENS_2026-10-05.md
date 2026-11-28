# Output and latency after the mixer (2026-10-05)

Scope: buffering, deinterlacing/scaling, and output to XR glasses, goggles, and TVs. Based on the 2026-10-05 review (V-1 to V-3), `XR_GLASOGON_KOMPATIBILITET.md`, `ALTERNATIVA_VAGAR_2026-10-02.md`, and Core `gateware/README.md` (“Low-latency mode”), without repeating them. Core code read at `92a2025`; nothing tested on hardware.

Evidence tags: **[D]** opened primary source; **[S]** simulated against unchanged RTL; **[K]** project code; **[R]** calculation; **[F]** forum/user report; **[I]** search snippet only; **[H]** hypothesis.

## Summary and recommended work

- **LOW does not generate 750/751 lines with interlaced input.** Trigger is on line 1 of each field; first picture lines are alternately 263/262 source lines apart (NTSC; PAL 313/312). `genlock_timing.v` simulated output: NTSC 752, 750, 752, 749 lines; PAL 751, 749. Delay every other field trigger by half a source line to get 751, 751, 751, 750 and PAL constant 750 [S].
- **BUF may reduce latency by roughly one field without changing timebase** by displaying field being written once writer is sufficiently ahead (section 5). This resembles video frame synchronizer decision-point logic. RetroTINK-5X reports 0.25–1.25 frames in buffered mode.
- **XR glasses need 1080p output.** XREAL Air EDID search extract showed 1920×1080 at 60/90/120 Hz only [I]. No evidence for 720p, 50 Hz, or VRR. HDMI-to-USB-C adapters/glasses handling of changing line count is undocumented; test it.
- **GW5A-25 direct 1080p60 is within datasheet** (10:1 serializer 2,000 Mbit/s [D]) but not demonstrated with open toolchain. ADV7513 and TFP410 are documented fallback transmitters.

| Priority | Action | Expected benefit / effort |
|---:|---|---|
| 1 | BUF: display in-progress field when writer is sufficiently ahead | Top-of-image latency NTSC 16.6–33 ms → 0.1–17 ms; PAL→60 Hz 20–40 ms → 2.6–23 ms [R]; standard timing/all receivers. Low-medium: move buffer selection to SDRAM domain; threshold/model/test. Mixer must emit ordered lines. |
| 2 | LOW: even frame period and correct field position | Line count varies by 1 instead of 3 NTSC and 0 instead of 2 PAL; fixes bob half-line error. Low: per-field trigger delay and field bit to `fb_display`. |
| 3 | Test bitstream: M0 + `genlock_timing`, synthetic trigger and selectable line sequence | Answers V-2 for TV/capture/HDZero goggles before more LOW work; hours when board available. Cannot test XR goggles this way because they need 1080p. |
| 4 | Bob with vertical interpolation and horizontal linear interpolation at 720p | Even PAL/1080p line heights, no duplicated pixels. Low; +1 source line (64 µs) in LOW. |
| 5 | 1080p60: trial direct TMDS on Tang Primer 25K; fallback ADV7513, then TFP410; drop LT8618SXB | Required for XR; medium/high port/new board work. |
| 6 | LOW flywheel: nominal 59.94/50 Hz, accept triggers only in window, max ±1 line/frame; BUF fallback during interference | Receiver sees standard timing and no short frames; medium. |
| 7 | Defer motion-adaptive deinterlace, direct FPGA DisplayPort, VRR | Little or unsupported benefit. |

## 1. Displays and adapters

| Sink | Accepted modes/evidence | Sink latency |
|---|---|---|
| XREAL Air | EDID extract: 1920×1080 at 60/90/120 Hz (148.5/222.75/297 MHz), CEA 1080p60 blanking (2200×1125); no established timings visible [I]. More extension block modes unknown. | Not published |
| XREAL One/One Pro | 1920×1080, up to 120 Hz [D] | 3 ms motion-to-photon [D], applies to internal display anchoring, not input pipeline |
| VITURE | Manufacturer USB-C adapter outputs 1920×1200, 1920×1080, 3840×1080, all 60 Hz [D] | Not published |
| Rokid | No verified data | — |
| HDZero Goggle | HDMI active picture exactly 1920×1080 or 1280×720. Firmware classifies measured refresh: 720p <57 Hz=50, 57–80=60, >80=100; 1080p 45–57=50, 57–70=60 [D]. | Goggle 2: HDMI input <1 ms, analog camera-to-display <2 ms (vendor) [D] |
| Walksnail Goggles X | HDMI input, formats unspecified [D] | — |
| Fat Shark/Skyzone/DJI | No verified accepted modes; DJI Goggles RE specs list none [D] | — |

720p/50 Hz absent from XREAL EDID extract; three project user reports say 720p gave no image. Thus PAL in LOW (720p50/1080p50) is not currently an XR mode. HDZero Goggle fits current 720p output: firmware uses total lines only for refresh classification, so ±3 lines do not change class; class change restarts display (`it66021.c`, `hardware-goggle.c`) [D]. Whether its FPGA tolerates variable line counts is unknown [H].

Teardown of HDMI→USB-C AR adapter identified Lontium LT6711A [F]: HDMI 2.0 receiver + DP 1.2 transmitter (1.62/2.7/5.4 Gbit/s, up to 4 lanes), USB-C logic and MCU with flash firmware [I]; melonHD designer says firmware is under NDA [F]. Feature list mentions no frame memory, so it likely cannot retime or change frame rate; input timing passes through [H]. DisplayPort sends timing attributes (MSA) once per frame, including total lines. Sink may ignore them only if DPCD 007h advertises `DP_MSA_TIMING_PAR_IGNORED`, equivalent to Adaptive-Sync support [D]. Variable-line source contradicts its own attributes; LT6711A firmware and glasses response undocumented [H].

XREAL forum says adapters that replace glasses EDID with their own can misalign image [I/F], suggesting glasses position image relative to sync. `genlock_timing.v` currently puts varying lines at end of back porch between VSYNC and first active line [K]; keep VSYNC-to-picture interval fixed and put variation before VSYNC. Fixed-line 59.94 Hz is expected from NTSC-locked output; DP link carries pixel clock as a ratio and may tolerate 0.1% [H], but acceptance unverified.

## 2. How other video processors handle lock

| Product | Locked mode | Free-running mode / display behavior |
|---|---|---|
| OSSC Pro [D] | Pure line multiplier ≤2 lines; Adaptive LM ≤60 lines, adjusts blanking to standard output; frame-locked scaler ~1 frame | Unlocked scaler 1–2 frames, own clock at source rate or fixed 50/60/100/120 Hz. Manufacturer ranks pure LM variable compatibility, adaptive/locked very high, free scaler full. Framelock may propagate input interruption to output. |
| RetroTINK-5X/4K | Frame Lock ~0.25 frame (5X) [D]; Gen Lock follows input rate with regenerated steadier clock [D] | Triple Buffer 0.25–1.25 frames (5X); designed to keep output during input mode changes [D] |
| GBS-Control | FrameTime Lock adjusts external Si5351 clock [D] | No free mode. Wiki says disable if display unstable/black; forum says timing adjustment blacked some sinks, clock generator worked better [I/F]. |
| MiSTer ascal | `vsync_adjust=2`: one buffer, scaler output fine-adjusts PLL [D] | `=0`: triple buffer; `=1`: output rate follows source. `vrr_mode` can signal FreeSync/VESA VRR [D]. |
| HDZero Goggle analog | Display set 720p50 PAL / 720p60 NTSC [D] | Own display |
| PixelFX Morph | Not verified | — |

Transferable lessons: user-selectable free mode exists in all; BUF/LOW matches. Lock can adjust output clock (RetroTINK Gen Lock, GBS clock, MiSTer) or fill lines to standard count (OSSC adaptive). Directly following input is OSSC's lowest-compatibility mode. Loose lock tolerates disturbances; hard lock propagates them. Analog FPV loses sync often, so in LOW each event makes a short/long HDMI frame (V-2), and a sink may blank 1–2 s (Core README).

### Current LOW simulation and correction

Icarus Verilog 12.0, unchanged `genlock_timing.v`, `lock=1`, trigger alternates 263×4,719 and 262×4,719 pixel clocks (PAL 313/312×4,752, `h_alt=1`). Line count = pixel clocks between `frame_start` divided by line length; testbench not in repo.

| Trigger rule | NTSC at 74.25 MHz | PAL 720p50 |
|---|---|---|
| Current: line 1 of each field | 752,750,752,749 | 751,749 |
| Delay alternate field trigger by half source line | 751,751,751,750 | 750 |
| Same, pixel clock 74.25/1.001 MHz [R, line model] | 750; ±50 ppm gives 749 or 751 about once per 27 frames | — |

Cause: `fb_backend.v` triggers when field line 1 completes. BT.656 model says picture starts lines 20/283 (525 total) and 23/336 (625) [K]. TVP5150AM1 changes F/V at EAV (line boundary, SLES209E §3.14) [D]; odd totals mean unequal intervals. TI engineer describes field bit sampled at line start as making one field appear a line longer [F]. Existing `sim/test_m2.py` missed this because every synthetic field was 14 lines [K]. Correction: measure both trigger intervals and delay trigger after shorter by half difference (858 decoder clocks NTSC, 864 PAL), no assumption about which field is which. Undelayed field should display half a source line lower (section 4), equalizing writer/read margin [R].

Fixed NTSC line count clock is 74.25/1.001 MHz = 27 MHz×250/91. GW2AR PLL divider 1–64, PFD ≥3 MHz, VCO 500–1,250 MHz (DS226) [D], so ratio cannot fit one PLL. Two cascaded (×25/7, ×10/13) meet limits [R], but both PLLs are used and jitter unassessed [H]. GW5A-25 has six PLLs [D]. Alternative programmable clock generator like GBS-C Si5351 (active per distributor, not verified at Skyworks [I]).

Flywheel: own nominal period, accept triggers only inside window around expected frame start, adjust phase max one line per frame. Known period lets changed line be placed before VSYNC. If phase outside 16-line ring, use SDRAM per section 5. LOW/BUF become one path with different timebase control: free at 60.00 Hz vs input-locked. Decoder's line-locked 27 MHz gives exact PAL 720p50 via ×11/4, but has large fade jitter (`REV_A_KONCEPT.md`, risk 4) and there are two decoders; not recommended.

## 3. 1080p60 from a small FPGA

### HDMI transmitters

| IC | Status / input | Documentation / package |
|---|---|---|
| ADV7513 | ADI page unavailable 2026-10-05; hub note 2026-10-02 said “Recommended for New Designs”. RGB or YCbCr 4:4:4/4:2:2, 8/10/12 bits/component, 1×/2×/DDR clock, optional embedded sync [D/Linux binding] | ADI programming/hardware guides; Linux `adv7511` with `adi,adv7513`; LQFP-64 |
| TFP410 | ACTIVE per TI 2026-10-05. RGB 24-bit SDR or 12-bit DDR, DE/HS/VS, up to 165 MHz; setup/hold 1.3/1.3 ns SDR, 0.9/1.0 ns DDR [D] | Full datasheet SLDS145D; no I2C, straps BSEL/DSEL/EDGE; HTQFP-64, 0–70°C. DVI only, no audio/infoframes. |
| IT66121FN | Status unverified. Linux driver supports 24-bit RGB to 148.5 MHz or 12-bit DDR to 74.25 MHz [D] | Linux `ite-it66121.c`; circulating datasheet preliminary [I]; QFN-64 |
| LT8618SXB | Status unverified. RGB/BT.656/BT.1120, 148.5 MHz DDR per project concept | No full public datasheet/register map or Linux driver found 2026-10-05; QFN-64 |
| SiI9022A | Active per distributor, not checked with Lattice [I] | Not investigated |
| TDA19988 | EOL notice 2021 [I] | — |
| CH7035 | Not investigated | — |

ADV7513 accepts current `bt1120_tx.v` output: 16-bit YCbCr 4:2:2 with embedded sync at 148.5 MHz [K], matching Linux binding `yuv422`, clock `1x`, `adi,embedded-sync` [D]. Needs 17 signals + I2C; check Input ID in ADI hardware guide. TFP410 is easiest to start (no init) but needs RGB and 12-bit DDR at 148.5 MHz: 16 signals, setup/hold 0.9/1.0 ns against 3.37 ns half-period; PCB-level work, not header wires. LT8618SXB loses its advantage because init provenance is unclear while documented alternatives exist.

### Direct FPGA output

GW5A-25 DS1103-1.1E (2026-09-21, tables 1-1/3-33): OSER10 max 2,000 Mbit/s, LVDS out 2.0 Gbit/s, PLL VCO 700–1,400 MHz, six PLLs [D]. 1080p60 needs 1,485 Mbit/s and 742.5 MHz serializer clock. Gowin publishes no lifecycle status. `thisiseth/tang-primer-25k-spi-io` claims 1080p DVI on Primer using Gowin EDA, but does not state refresh; no open Apicula/nextpnr 1080p60 report found. Hub built an Apicula 0.32 bitstream but did not run it. Apicula 0.33 (2026-08-25) and 0.34 (2026-10-02) include GW5A clock divider and corrected HCLK fuses; run `tools/test_lvds_bank_inputs.py` after upgrades (AGENTS.md).

Other small FPGAs: ECP5 DDR outputs 800 Mbit/s fastest speed grade, 700/624 others (DS-02012-3.4), enough 720p60 but not 1080p60. Artix-7 1.25 Gbit/s LVDS per AMD DS180 (not opened). GW5A-25 is only open-tool candidate found with serializer spec above 1,485.

Direct DisplayPort is not viable: 1080p60 24-bit payload 3.56 Gbit/s; after 8b/10b, each lane carries 1.30 Gbit/s at 1.62 or 2.16 at 2.7. Needs four low-rate or two next-rate lanes plus AUX, link training, HPD, and USB-C alt-mode/5 V negotiation. Open `hamsternz/FPGA_DisplayPort` (MIT) supports Artix-7/Spartan-6 transceivers at 2.7; 1.62 and full link training/hotplug marked unfinished. GW5A has no transceivers; 2.0 Gbit/s LVDS only reaches lowest rate, electrical compliance unverified [H]. No rev B path. Direct USB-C likely needs closed-firmware bridge (LT6711A [F], ANX7688 firmware loaded by host [D]) or purchased adapter; lifecycle not verified.

## 4. Deinterlacing and scaling

Reported approaches: HDZero uses within-field “2D” deinterlacer with no analog input delay [D]. OSSC Pro bob displays fields successively, one offset half a source line; line-multiplier modes only bob, motion-adaptive is in frame-buffer scaler [D]. RetroTINK-5X claims motion-adaptive without extra delay [D]. Intel video suite: bob a few clocks, weave one field, motion-adaptive two lines [I].

Our `fb_display.v` maps output line to source with same Bresenham counter for both fields, no field input [K]. BT.656 geometry places line n of F=1 half source-line below F=0 [R], so fields misalign by half source line (1.25–1.5 output lines at 720p), making horizontal edges jump at 25–30 Hz. Correct source coordinate: for output line j, `u=(j+0.5)·L/V−0.25` for upper field, `−0.75` for lower (L field lines, V output lines). Without interpolation/nearest line, lower field shifts two output lines at 240→720; error falls 1.5→0.5 lines at no cost. Two-line vertical interpolation at 240→720 uses repeating phases 11/12, 3/12, 7/12 upper and 1/12,5/12,9/12 lower; fixed weights suffice. Line already in ring/buffer; LOW needs one-source-line reader delay (64 µs).

Scaling factors: 240→720 = 3× (only integer case); 288→720=2.5×; 240→1080=4.5×; 288→1080=3.75×. Nearest-line causes alternating output heights (2/3, 4/5, 3/4); interpolation removes it. Horizontally, 720p window uses source `x×3/4` without interpolation [K], duplicating every third source pixel. Linear phases 0, 3/4, 2/4, 1/4 use shifts/adds; 1080p is exact ×2. PAL active line is 52 µs (~702 of 720 samples at 13.5 MHz) [R]; filling full 720 may narrow image by up to 2.5%, optional. Motion-adaptive requires comparing same-parity fields/two saved fields, hence BUF only. In flight nearly all image moves and method falls back to bob; snow also looks like motion [H]. Defer; useful mainly for static scenes.

## 5. BUF option: display field being written

Current `fb_sdram.v` publishes field only when first word of next field arrives (lines 97–107), and `fb_display.v` switches buffer at frame start [K]. It always shows previous field; top-of-image delay is 1–2 field periods: 16.6–33 ms NTSC; 20–40 ms PAL→60 Hz [R].

Proposal: at output frame start choose field currently written if writer is at least N lines ahead; otherwise choose most recent complete field. NTSC at 60 Hz: reader consumes source line per 66.7 µs, writer writes per 63.6 µs; reader never catches up. N equals pipeline depth (FIFO, 8-word burst, and `fb_display` prefetches one output line [K]). PAL→60: reader takes 55.6 µs/source line vs writer 64 µs; gains 2.43 ms/field (~38 lines), plus pipeline. Own non-RTL time model (not in repo): 400,000 output frames, source 37 ppm from nominal to traverse phase, one-output-line prefetch and one-source-line pipeline. Reader never overtakes writer at N=3 NTSC, N=41 PAL [R].

| Top-of-image latency [R] | Current | Proposal |
|---|---:|---:|
| NTSC→60.00 Hz | 16.6–33.3 ms, mean 25 | 0.1–16.8 ms, mean 8.5 |
| PAL→60 Hz | 19.9–39.9 ms, mean 30 | 2.6–22.6 ms, mean 12.6 |

Support: Lynx Technik frame synchronizer makes decision exactly at frame start and has 12 µs decision-point adjustment, avoiding an extra frame when input arrives just after reference [D]. A patent excerpt says delay varies zero-to-one frame with input/reference phase [I]. RetroTINK-5X reports Frame Lock ~0.25 frame and Triple Buffering 0.25–1.25 [D]; a whole-frame-waiting mode cannot be faster than one frame, so author infers it may read currently written frame, implementation unpublished [H]. Counterexamples: OSSC Pro unlocked scaler 1–2 frames/locked ~1; MiSTer ascal triple buffer picks newest completed buffer at output vsync and single buffer only when locked; Intel Frame Buffer II one frame [I]. No hobby project found describing this method.

Pitfalls: latency varies as a sawtooth: NTSC vs 60.00 Hz ramps 16.7→0.1 ms over 16.7 s then jumps one field (one field higher in current BUF) [R]. Near-equal source/output rates can dither at threshold and switch between current/previous field, causing one-field jump; use hysteresis. Late/out-of-order rows (M-4/V-1) may be read before written; threshold must count lines committed to SDRAM and only select in-order source. Writer intentionally writes displayed buffer, changing invariant to “reader only reads lines already written in same field”; needs model test/negative control and selection in SDRAM domain. If source stops mid-field, lower half is old data; switch to last complete field when lines cease.

## Unverified and sources

Unverified: XREAL Air EDID beyond search extract; VITURE/Rokid EDID; LT6711A/other bridge/goggle handling of variable lines, 59.94 Hz, altered blanking; HDMI formats for Fat Shark/Skyzone/DJI/Walksnail; vendor status/inputs for ADV7513, IT66121, LT8618SXB, LT6711A, ANX7688, Si5351A; GW5A-25 1080p60 with Apicula/nextpnr; cascaded PLL jitter at 74.25/1.001 MHz; TVP5150 field-bit mapping for upper field. Geometry corrections deliberately allow measurement rather than presuming field identity.

Sources: [XREAL Air EDID issue](https://gitlab.freedesktop.org/drm/misc/kernel/-/issues/53) [I], [XREAL One specs](https://tutorials.xreal.com/docs/glasses/one-series/spec), [XREAL adapter forum](https://community.xreal.com/t/nreal-air-display-misaligned-with-hdmi-to-usb-c/1666); [VITURE adapter](https://www.viture.com/academy/adapters/usb-c-xr-charging-adapter); [HDZero driver](https://github.com/hd-zero/hdzero-goggle/blob/main/src/driver/it66021.c), [goggle hardware](https://github.com/hd-zero/hdzero-goggle/blob/main/src/driver/hardware-goggle.c); [LT6711A teardown](https://everydaything.substack.com/p/an-hdmi-to-usbc-display-port-converter), [melonHD discussion](https://bitbuilt.net/forums/threads/melonhd.6782/), [DisplayPort MSA Linux change](https://github.com/torvalds/linux/commit/24cfbec99647d241c3c31a72d247ee81f9061b5b); [OSSC Pro](https://junkerhq.net/xrgb/index.php?title=OSSC_Pro), [RetroTINK 4K](https://www.retrotink.com/blog/introducing-the-retrotink-4k), [GBS-Control Si5351](https://ramapcsx2.github.io/gbs-control/Wiki/Si5351-Clock-Generator-install-notes.html), [MiSTer.ini](https://github.com/MiSTer-devel/Main_MiSTer/blob/master/MiSTer.ini), [TVP5150AM1 SLES209E](https://www.ti.com/lit/ds/symlink/tvp5150am1.pdf), [Lynx frame synchronizer](https://support.lynx-technik.com/support/solutions/articles/1000333368-frame-synchronizer-decision-point-and-delay-optimization); [ADV7513](https://www.analog.com/en/products/adv7513.html), [TFP410](https://www.ti.com/product/TFP410), [GW5A DS1103](https://cdn.gowinsemi.com.cn/DS1103E.pdf), [hamsternz DisplayPort](https://github.com/hamsternz/FPGA_DisplayPort), [ECP5 DS](https://www.latticesemi.com/view_document?document_id=50461).

The [original source list](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/research/UTGANG_OCH_LATENS_2026-10-05.md) preserves the full set of references for this dated survey.
