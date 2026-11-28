# External HDMI scaler or Tang Primer 25K? (review, 2026-10-25)

No new boards or scalers have been bought or tested. An external scaler does **not** necessarily add a full frame. Conversely, a Primer module does not automatically provide a low-latency 1080p receiver. Scaling algorithm, buffering policy, and display processing determine latency. Monday's C5 experiment uses the existing Nano 20K and ordinary HDMI display; see [bench plan and wiring](../docs/bench/MANDAG_2026-10-26.md).

## Four functions often conflated

| Block | Function | Needs frame memory? |
|---|---|---|
| DVI/connector module | Connects FPGA TMDS signals to cable | No additional scaling buffer; Sipeed PMOD_DVI is not specified as a scaler. |
| HDMI transmitter (e.g. ADV7513/LT8618) | Encodes/serializes finished video as TMDS | Not itself a 720p→1080p scaler. FPGA must provide correct image/timing. |
| Scaler | Computes new pixel positions (e.g. 1280×720→1920×1080) | Can stream with a few lines if input/output timing tracks, or buffer full frames. |
| Frame-rate converter/frame synchronizer | Produces free-running 60 Hz from another/variable input rate | Requires buffering; may repeat/drop frames. Latency depends on implementation/mode. |

720p60→1080p60 is 1.5× each dimension, not integer doubling. Line-streaming is possible, but a product called a line doubler is not automatically suitable for this format pair.

## What the latency evidence says

At 60 Hz, one frame is 16.67 ms; at 59.94 Hz, 16.68 ms. These are conversions, not measurements of our chain.

| Route/mode | Supported statement | Does not prove |
|---|---|---|
| Nano direct to a display accepting 720p | No external scaler box | Display may scale/buffer; receiver's total latency is separate. |
| Streaming external scaler, e.g. Marseille mClassic | Manufacturer campaign claims about **0.2 ms average processing latency** | Not independent measurement of our firmware/LOW/color range/XR chain. It selects output based on sink; confirm 1080p60. |
| OSSC Pro, frame lock | Project manual: about **1 frame (~16.7 ms at 60 Hz)** | Not a general scaler value or all modes. |
| OSSC Pro, no frame lock | Manual: **1–2 frames (~16.7–33.3 ms at 60 Hz)** | Not a cheap HDMI box measurement. |
| OSSC Pro line multiplier | Manual: up to 2 lines in Pure LM, 60 in Adaptive LM | First verify exact 720p→1080p/timing support. Do not transfer these to scaler mode. |
| Unspecified HDMI 720p→1080p box | Unknown until model/manual/measurement | “Upscaler”, “4K”, or “zero lag” label is not latency evidence. |
| Primer 25K + PMOD_DVI + own 1080p pipeline | Connector module adds no scaling frame by itself | No finished OpenVRX port or total-latency measurement; BUF, deinterlace, and scaling can still add delay. |

Sources: [Marseille mClassic campaign](https://www.indiegogo.com/en/projects/marseilleinc/mclassic-the-first-plug-play-graphics-processor), [OSSC Pro manual](https://junkerhq.net/xrgb/index.php?title=OSSC_Pro#Basic_setup_.26_usage), [Sipeed PMOD_DVI](https://wiki.sipeed.com/hardware/en/tang/tang-PMOD/FPGA_PMOD#pmod_dvi). Read 2026-10-25; manufacturer numbers are not project measurements.

Practical implication: versus a scaler that needs a frame, a streaming Primer solution could save ~16.7 ms at 60 Hz. Versus a good streaming scaler, the scaling-stage gain may be under 1 ms. Neither FPGA model name nor a product image establishes this. The earlier `UTGANG_1080P_2026-10.md` treated an extra full frame in an external scaler as nearly certain; that is one possible architecture, not a general requirement. A streaming unit might also preserve much of LOW's benefit if it accepts the timing.

## What a Primer 25K kit needs

Sipeed's docs describe a System-on-Module plus Dock. Dock has three PMODs and a 40-pin expansion connector, but no fixed HDMI connector. Display output uses **PMOD_DVI**. FPGA code defines the format; “DVI” in the module name neither limits output to 720p nor adds scaling.

For a complete OpenVRX trial: (1) Tang Primer 25K SoM with GW5A-LV25MG121; (2) Primer 25K Dock with programmer/connectors; (3) Sipeed PMOD_DVI with its differential pairs and constraints; (4) Tang-compatible 40-pin SDRAM module if retaining BUF/field store; Sipeed documents 32 MB ×2, 16-bit, 143 MHz, optional. A random MiSTer module does not share the pinout; (5) HDMI and USB data cables. Verify whether exact kit includes items 3–4. See [board overview](https://en.wiki.sipeed.com/hardware/en/tang/tang-primer-25k/primer-25k.html) and [memory module docs](https://wiki.sipeed.com/hardware/en/tang/tang-PMOD/FPGA_PMOD#tang_sdram). This is a function checklist, not purchase decision or validation of an Amazon bundle.

### Logic and memory

Sipeed specifies **23,040 LUT4 and 1,008 kbit BSRAM**, not literally 25,000 LUT. Compared with Nano's 20,736 LUT4, logic grows only ~11%; this is not an order-of-magnitude larger FPGA for two full IQ demodulators. One 720×240 NTSC field in 16-bit YCbCr 4:2:2 is 345,600 bytes. Primer BSRAM is ~126 KiB before other buffers, not even enough for that field. Four such fields need ~1.32 MiB; PAL 720×288 needs ~1.58 MiB for four. External memory is required for current BUF contract. **DDR3 is not mandatory:** Sipeed's optional memory is SDR-SDRAM, with a different controller/width from Nano's in-package memory.

### 1080p is plausible, not yet our hardware result

Gowin [DS1103, table 3-31 for 25K](https://cdn.gowinsemi.com.cn/DS1103E.pdf) rates OSER10 to 2,000 Mbit/s. 1080p60 needs 148.5 MHz pixel clock, 1,485 Mbit/s per TMDS data pair, and 742.5 MHz DDR serializer clock. The rated ceiling fits, but does not prove timing closure, PMOD signal integrity, or XR compatibility with our board/toolchain. Sipeed's [HDMI example](https://github.com/sipeed/TangPrimer-25K-example/tree/main/hdmi/svo) shows PLL/TMDS/PMOD connections. A source mode table listing 1920×1080 is not hardware evidence for OpenVRX 1080p60. Review example code license before any reuse; nothing copied here.

### Pin budget may be tighter than LUTs

Three ordinary PMODs expose 24 signal pins; DVI uses eight pins for four differential pairs, leaving 16. Two 6-bit C5 buses plus clocks need 14, a rough first budget only: two suitable clock inputs, control, UART/UI, and shared functions remain unresolved. The 40-pin connector is occupied by SDRAM. Two raw 14-bit IQ buses plus clocks need 30 signals, which do not fit the 16 PMOD pins; that path may need a different carrier, serial transport, or narrower bus. **Do not buy a Primer kit assuming all future buses fit.**

## Development choices after the digital test

| Option | Benefit | Work/decision required |
|---|---|---|
| Keep Nano; use verified external scaler for 1080p | Retains receiver pipeline and SDRAM | Exact HDMI-input scaler, supported format pair, measured added latency, 50/60 Hz, LOW compatibility, power. AV-to-HDMI box is wrong product class. |
| Port to Primer for native 1080p | No external scaler; control output buffer/scaling in same FPGA | M0 at real 1080p60; port SDRAM; 148.5 MHz path or two pixels/clock; line-buffer margins; receiver bus and constraints. |
| Nano + parallel HDMI transmitter | Keep FPGA family, move serialization to IC | Still requires FPGA to generate 1080p video; more pins and fast parallel bus. **Transmitter does not provide standalone upscaling.** |

Recommendation: do Monday's Nano test. Primer is interesting for portable final hardware with native 1080p; buy only a complete checked kit for development. A proven low-latency scaler could be less work for a quick XR trial. No measurement justifies switching FPGA merely to avoid an assumed extra frame.

## Measuring incremental delay

Define chains first:

```text
A: camera → RF → same C5 → same Nano/BUF → display
B: camera → RF → same C5 → same Nano/BUF → scaler → same display
C: camera → RF → same C5 → Primer/equivalent mode → same display
```

Keep everything before HDMI identical in A/B. For C, specify deinterlace, frame rate, crop, BUF/LOW contract; otherwise it is a different imaging system.

- Film a randomly blinking LED and its displayed image simultaneously, at the same vertical display position. Random transitions distribute source/display phase better than a periodic blink.
- Save at least 100 transitions per case, both on/off, plus raw video and analysis settings. Report min/median/p95/max and actual camera frame rate.
- 240 fps gives 4.17 ms between camera frames, enough to see a full-frame difference but not prove 0.2 or 0.5 ms. Sub-ms comparison needs photodiodes and a known timing reference/video test setup, or suitable HDMI latency tester.
- Display likely changes input mode between A (720p) and B (1080p), so B−A includes display-processing difference. Call it “chain incremental latency.” Isolate scaler only after calibrating both display modes or directly measure video signals. Capture preview/USB timestamps are not flight-latency ground truth.
- Start with stable BUF/NTSC, then separate cases for LOW, PAL/50 Hz, unplug/relock, and HDMI-to-USB-C adapter. Report reacquisition time separately from latency when locked.

Set acceptance as product requirements, not asserted measurements: a reasonable first flight-path target is ≤2 ms added by scaling; 16–33 ms is a different product trade-off. XR bridge/glasses add latency even with Primer. Primer's HDMI connector is not USB-C DisplayPort Alt Mode.
