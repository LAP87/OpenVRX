# Alternative paths: keep the design flexible (2026-10-02)

The owner requested a broad review before drawing rev A. Each option is a receiver-to-eyes chain or replaceable block. Source links are below; prices are search snapshots from 2026-10-02 and should be rechecked before purchase.

## End-to-end paths from 5.8 GHz to the display

| Path | Chain | Mixing | Approximate cost | Learning / risk |
|---|---|---|---|---|
| **A. Buy the chain** | Receiver with AV out → CVBS-to-HDMI box (1080p60) → HDMI-to-USB-C → XR glasses | Only if receiver provides it | About experiment 2 in `bom/EXPERIMENT1_INKOPSLISTA.md` | Fastest way to see video in glasses; converter latency unknown, measure on rig. No custom work. |
| **B. Buy mixing, build video path** | SteadyView X ground-station kit AV out (~$180–240) → our FPGA (one TVP, M2/M5) → XR | Skyzone's | $180–240 + FPGA | Proven mixing; we implement scaling, OSD, low latency. Expensive module, reusable in ordinary goggles. |
| **C. Build mixing (current path)** | Two receivers → two TVP5150AM1 → FPGA mixer → HDMI | Our mixer (M4 simulated) | See component blocks below | Most learning and risk; mixer must be proven on real signal. |
| **D. No XR glasses** | A/B/C → HDMI → micro-OLED + driver, or CVBS straight to driver | Any | ECX335 1080p $238 + HDMI driver $95 **per eye** plus optics; ECX334 1024×768 with CVBS driver $99.59 + panel | Custom optics/mechanics (3D printer). Driver's accepted formats (720p? 50 Hz?) unpublished; if 720p works, Tang Nano 20K HDMI may suffice. Expensive for two eyes. |
| **E. SBC/SoC + USB capture** | Receiver → USB-UVC → phone/SBC → display | No | Low | Convenient but typically adds 1–3 frames latency; rejected as main path against ~50 ms target. |

Paths A/B are **benchmarks**, not competitors to C: same latency rig and flight can show whether our own mixer is worthwhile.

## Replaceable blocks inside path C

### HDMI output (1080p60 required by glasses)

| Option | Documentation | Price/availability snapshot | Notes |
|---|---|---|---|
| **LT8618SXB** (current rev A concept) | No datasheet in our materials; init inferred from M5Stack code (`research/LT8618SX_INIT.md`) | ~$5 | Cheap, but address/reset/clock-edge details are guesses; no breakout found. |
| **ADV7513** (ADI) | Complete programming and hardware guides; “Recommended for new designs” | LCSC C408901, $26.71 single, LQFP-64 (hand-solderable) | Same transmitter as Terasic DE10-Nano (MiSTer), proven with FPGA at scale. Accepts YCbCr 4:2:2 with embedded sync (ITU-656 style), 165 MHz. |
| **IT66121FN** (ITE) | Linux driver `ite-it66121.c` and leaked datasheets | ~$1–4, QFN64 | Cheapest; driver supports RGB input only → 24 pins. |
| **No transmitter: FPGA generates TMDS** | Gowin DS1103 | — | Needs fast serializer: **GW5A-25 10:1 serializer up to 2,000 Mbit/s** (DS1103 table 3-33) versus 1,485 for 1080p60. Current GW2AR-18 (Tang Nano 20K) supports only 1,200. |

### FPGA options

| FPGA | Memory | Direct 1080p60 | Package | Open toolchain |
|---|---|---|---|---|
| **GW2AR-18** (Tang Nano 20K, current rev A) | 64 Mbit SDRAM **in package** | No (1,200 Mbit/s); needs external transmitter | QFN-88 | All overnight work built |
| **GW5A-25** (Tang Primer 25K) | No internal memory; external SDR SDRAM, e.g. Winbond W9825G6KH (LCSC C62246, ~$5, TSOP-54) | **Yes, within spec** | LQ100/LQ144, 0.5 mm (hand-solderable, ~$30–34); Primer module uses MG121 BGA | Apicula 0.32 supports GW5A-25, LQFP100/144, PLLA, OSER10 + TLVDS; includes 640×480 Primer video example. Built GW5A-25 LQ144 OSER10 + LVDS bitstream overnight (requires `--vopt sspi_as_gpio` and `gowin_pack --sspi_as_gpio`); not run on board. |

GW5A-25 also has an onboard ADC for direct receiver RSSI; GW2AR does not.

### Decoder

Keep TI **TVP5150AM1** (active, used in Moneagle, supported by all current gateware). Alternatives checked: Techpoint **TP9950** (active, low-cost, BT.656 output, but only forum-leaked datasheet); Renesas **TW2864** (two channels time-multiplexed onto 54 MHz port, saving pins; much of TW286x family obsolete); ADI **ADV718x/728x** (NRND).

## Recommendation at the time

1. **Rev A should be a decoder board, not a complete goggles board.** Two CVBS inputs → 2× TVP5150AM1 → pin header. This block is common to every path C variant and usable with one channel for B. Connect it to a chosen development board: Tang Nano 20K (21 signals fit among 28 free) or Tang Primer 25K. Defer FPGA/HDMI choice until real testing; integrated board becomes rev B.
2. **Test 1080p60 to glasses cheaply before choosing a transmitter:** Tang Primer 25K + Dock ($29) + PMOD DVI + SDRAM module ($10). This answers whether XREAL accepts our 1080p60 without LT8618SX breakout. Requires porting PLL and SDRAM parts (16-bit external SDRAM instead of GW2AR's 32-bit in-package RAM).
3. If GW5A + direct TMDS works, rev B can omit HDMI transmitter (fewer parts, no undocumented IC); otherwise prefer **ADV7513** over LT8618SX.
4. Path A (purchased CVBS-to-HDMI box) remains the fastest way to view FPV in glasses and yields latency reference.

Nothing here had been bought or ordered; cost decisions belong to the owner.

## Sources

- ADV7513: LCSC C408901, [ADI product page](https://www.analog.com/en/products/adv7513.html), [Programming Guide](https://www.analog.com/media/en/technical-documentation/user-guides/ADV7513_Programming_Guide.pdf), [Hardware User's Guide](https://www.analog.com/media/en/technical-documentation/user-guides/adv7513_hardware_user_guide.pdf)
- IT66121: [Linux driver (LWN)](https://lwn.net/Articles/852360/)
- GW5A: Gowin DS1103-1.1E (saved under `raw/alt/gw5a_ds1103e.pdf/.txt`, from cdn.gowinsemi.com.cn); [Sipeed Tang Primer 25K wiki](https://wiki.sipeed.com/hardware/en/tang/tang-primer-25k/primer-25k.html); [CNX Software price reference](https://www.cnx-software.com/2024/01/03/sipeed-tang-primer-25k-board-23040-logic-cells-fpga-prototyping-development/); [thisiseth/tang-primer-25k-spi-io (1080p DVI)](https://github.com/thisiseth/tang-primer-25k-spi-io); YosysHQ/apicula `examples/gw5a/`; GW5A-LV25MG121N LCSC C45617374
- SDRAM: W9825G6KH-6, LCSC C62246
- Decoders: [TP9950 spec (TI E2E attachment)](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/TP9950Aspec12282018.pdf), [TW2864 datasheet](https://www.renesas.com/en/document/dst/tw2864-datasheet), [TW2866 obsolete status](https://www.renesas.com/en/products/analog-products/audio-video/video-decodersencoders/tw2866-4-channel-video-decoder-and-audio-codec-plus-video-encoder-security-applications)
- Micro-OLED: Sony ECX335S (0.71-inch, 1920×1080), 0.71-inch HDMI driver and 0.39-inch CVBS driver (marketplace search results; links removed)
- SteadyView X: [Skyzone product page](https://www.skyzonefpv.com/products/skyzone-steadyview-x-5-8ghz-ips-screen-receiver-module)
