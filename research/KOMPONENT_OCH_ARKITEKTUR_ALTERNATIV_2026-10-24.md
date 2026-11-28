# OpenVRX component and architecture options (2026-10-24)

Original AI-generated candidate list dated 2026-10-24, fact-checked and rewritten 2026-10-25; original is in Git, hub commit `fee21c0`. This is **not a verified design or purchasing list**. Several key specifications were wrong. Manufacturer statements, project simulation, and unsupported items are distinguished below.

Monday bench work: [frozen C5 build, wiring, and run order](../docs/bench/MANDAG_2026-10-26.md). Output choice is expanded in [external scaler vs Primer 25K](HDMI_SKALNING_PRIMER_25K_2026-10-25.md).

## 1. Corrections that affect decisions

| Earlier assumption | Reviewed status / consequence |
|---|---|
| SKY65377-11 is a 5.8 GHz LNA | **Wrong band.** Skyworks calls it a **450 MHz transmit/receive FEM**. Remove from 5.8 GHz path. [Manufacturer datasheet](https://www.skyworksinc.com/-/media/F08B6516C8B74C59A2F1D107028739C1.pdf). |
| ADF4351 can be an ADL5380 LO at 5.8 GHz | **Not directly:** ADF4351 ends at 4.4 GHz. ADF4356 reaches 6.8 GHz and is a candidate, pending phase-noise, drive-level, and filter review. [ADF4351](https://www.analog.com/en/products/ADF4351.html), [ADF4356](https://www.analog.com/en/products/adf4356.html). |
| ESP32-C5-WROOM already gives full 8-bit CVBS | More pins are only an opportunity; not a finished demodulator. Upstream says **six real output bits**; higher precision requires new LUT/demod programs. [Developer response](https://github.com/Twotoz/C5VRX/issues/256#issuecomment-6390572931). |
| LT8912B is limited to 1080p30 | **Wrong for the IC itself:** vendor specifies 1080p60, up to four DSI lanes at 1.5 Gbit/s, continuous clock. A specific P4 combination still needs testing for lane count/RGB format. [Datasheet](https://www.lontiumsemi.com/UploadFiles/2022-03/LT8912B_Brief_R1.3.pdf). |
| ADV7513/LT8618 are ready-made upscalers for Nano | They transmit an already-created stream over HDMI. FPGA must create 1080p and meet pixel/memory timing. [ADV7513](https://www.analog.com/en/products/adv7513.html). |
| PS176 provides HDMI→USB-C DP Alt Mode | **Wrong direction:** PS176 takes DisplayPort in and HDMI out; adapter cannot simply be reversed. [Parade PS176](https://www.paradetech.com/products/ps176/). |
| Primer 25K has 25,000 LUT and requires DDR3 | It has **23,040 LUT4**; external memory is optional and Sipeed offers **SDR-SDRAM**. HDMI uses separate PMOD_DVI, not an onboard port. [Board](https://en.wiki.sipeed.com/hardware/en/tang/tang-primer-25k/primer-25k.html), [modules](https://wiki.sipeed.com/hardware/en/tang/tang-PMOD/FPGA_PMOD). |
| LFE5U-25/45 has 3.2 Gbit/s SERDES | **Wrong variant:** LFE5U has no such SERDES; it is on LFE5UM/UM5G. A SERDES bit rate alone does not verify TMDS, DP, or D-PHY. [Lattice family table](https://www.latticesemi.com/Products/FPGAandCPLD/ECP5). |
| P4 has H.264 encode/decode and its own Wi-Fi/BT | Vendor specifies **H.264 encoder**, JPEG codec, PPA. P4 has no Wi-Fi radio; wireless needs a separate IC. [P4 datasheet](https://documentation.espressif.com/esp32-p4_datasheet_en.html), [Olimex board](https://www.olimex.com/Products/IoT/ESP32-P4/ESP32-P4-PC/open-source-hardware). |
| P4 necessarily adds at least 1–2 frames | Not a hardware rule supported by the datasheet. Latency depends on DMA/buffer design, sync policy, and software. No measurement of our P4 mixer exists. |
| TPS62840 can take 2S Li-ion directly | **Wrong:** max input is 6.5 V; full 2S Li-ion is 8.4 V. [TI TPS62840](https://www.ti.com/product/TPS62840). |
| LT3045 eliminates all switching noise | No regulator does. ADI's noise/PSRR figures have defined conditions; layout, dropout, load, and heat remain. [ADI LT3045](https://www.analog.com/en/products/lt3045.html). |
| Every XR needs a frame buffer and every scaler adds one frame | Too categorical. Correct stable output timing must be ensured, but line buffers/genlock may work. Test each glasses/bridge/scaler mode and format. See [latency note](HDMI_SKALNING_PRIMER_25K_2026-10-25.md). |

Claims such as “−98 dBm”, “4–6 dB better”, or “never blue screens” are not carried forward without source, modulation, bandwidth, image criterion, and test conditions. Video SNR, RF C/N, and dBm sensitivity are different metrics.

## 2. Receiver paths ranked for the next step

| Path | Available evidence | Remaining work | Role |
|---|---|---|---|
| **C5 digital composite → Nano** | M4 `DIGIN=1`, six bits, model, saved built bitstream; private C5 clock build from `388d2d1` | Monday clock/grayscale trial, real samples, color decode | First practical route; bypasses DAC and TVP for that channel |
| **C5 raw IQ → FPGA** | Core `iq_demod_ref.py`, synthetic FM/noise model | RF interface, phase tracking/limiting, real samples, RTL, resources, new bench | Next quality investigation; not yet a finished receiver |
| **C5/RX5808 → TVP5150 → Nano** | One C5/DAC/TVP camera image shown on HDMI per 22 Oct bench note | RX5808 and two-channel diversity hardware | Reference/fallback; no need to remove it now |
| **ADL5380 + LO + dual ADC → FPGA** | Documented building blocks below | Complete RF/analog/digital design and measurements | Longer-term RichWave-independent receiver, not cheap drop-in module |
| **AD9361/AD9364 → FPGA/SoC** | Integrated SDR ICs with ADC and frequency synthesis | Board, RF input, clocks/control, FM demod, cost budget | Reference architecture; no reason to buy costly SDR for Monday trial |

C5 uses diagnostic functions of the Wi-Fi IC, not a vendor-guaranteed analog-FPV interface. [C5VRX](https://github.com/Twotoz/C5VRX) is external GPL firmware; its code is not copied into OpenVRX's CERN-OHL sources.

## 3. AD path: required blocks

```text
antenna → band filter/LNA → RF balun → ADL5380 → I/Q filters + ADC drivers
                                         ↑                  ↓
                                 5.8 GHz LO/PLL       two synchronous ADC channels
                                                              ↓
                                                FPGA: FM → composite → color/mixer
```

- **ADL5380** RF and LO range 400 MHz–6 GHz, differential analog I/Q output, 5 V supply. ADI listed it in production/recommended for new designs on 25 Oct. It is a quadrature downconverter, **not a complete FM video receiver**. Published NF/linearity highlights at 900/1900 MHz must not be relabeled as 5.8 GHz. [Product/datasheet](https://www.analog.com/en/products/adl5380.html).
- **ADF4356** synthesizer to 6.8 GHz; ADI recommends for new designs. Candidate LO where ADF4351 is insufficient; needs reference, loop filter, supply, and correct LO level. No component combination approved here. [Product](https://www.analog.com/en/products/adf4356.html).
- **AD9231** new finding: dual 12-bit ADC variants at 20/40/65/80 MS/s, differential inputs and test pattern. ADI status Production. Candidate for synchronous I/Q capture; analog drive/common mode, anti-alias filter, bus pins, and clock jitter need design. One dual ADC handles I/Q for **one** RF receiver, not two diversity receivers. [Product](https://www.analog.com/en/products/ad9231.html).
- **AD9361** integrates 2×RX/2×TX, 12-bit path, RX 70 MHz–6 GHz, programmable bandwidth up to 56 MHz. Two channels do not automatically solve antenna phase, calibration, or coherent combining. [Product](https://www.analog.com/en/products/ad9361.html).

JLC assembly could reduce labor, but the ADL5380 unit price is not a complete receiver cost. Budget PLL/reference, two ADC channels, RF/baseband filters, drivers, power rails, connectors, and RF board layout before evaluating “under SEK 1,000.” No current purchase cart was checked.

### RF filters and gain

**QPF4528** is a genuine 4.9–5.925 GHz FEM with PA, switch, and bypassable LNA. Qorvo status Production, about 15 dB RX gain and 2 dB NF. Earlier catalog values 14 dB/1.8 dB are superseded by vendor values. It is not merely an LNA; PA section is unnecessary for a receiver. Review control states, max input, and filtering. [Qorvo](https://www.qorvo.com/products/p/QPF4528).

An external LNA may help when system NF is limiting, but may overload C5 or amplify interferers. A gain improvement in dB needs cascade calculation and measurement. **SKY65377-11 is not used in 5.8 GHz design.** Tai-Saw TA1248A's earlier claimed 5.8 GHz band/rejection was not verified from vendor datasheet; removed as a design value.

## 4. Decoders and processors

| Candidate | Current assessment |
|---|---|
| TVP5150AM1 | Existing analog reference. Digital C5 composite might replace this conversion for a channel, but FPGA must decode sync/color. |
| ADV7180 / ADV728x | Possible CVBS decoder alternatives. Exact suffix determines parallel vs MIPI output. No demonstrated snow-FPV quality gain over our TVP. |
| ADV7280-M / ADV7282-M + P4 | MIPI route is interesting, but connector name alone does not prove compatibility. ADI warns of variable field lengths and buffer overflow in search mode. I2P is line interpolation, not automatically a frame buffer. [ADI AN-1337](https://ez.analog.com/cfs-file/__key/communityserver-discussions-components-files/331/AN_2D00_1337.pdf), [ADI application response](https://ez.analog.com/video/f/q-a/9323/adv7280-deinterlacing-question). |
| ESP32-P4 | MIPI CSI/DSI, PPA, JPEG and H.264 encoder. Olimex P4-PC has HDMI bridge; could support UI/recording or non-FPGA receiver. No guarantee for dual C5 buses, line mixing, or latency without implementation. |
| RP2350 | HSTX/PIO useful, but no verified replacement for current two-channel mixer. Overclocked 720p examples do not guarantee standard mode under all loads. [Raspberry Pi docs](https://www.raspberrypi.com/documentation/microcontrollers/microcontroller-chips.html). |
| Allwinner T113/V853 | Possible SoC paths, insufficiently reviewed for latency, TVD/display setup, or board recommendation. Earlier 30–80 ms claims lacked a defined pipeline and are withdrawn. |
| TP2825, TW9912, “Skyzone RX5G” | Earlier exact characteristics, use in named goggles, and claimed snow benefits lack adequate primary evidence. No purchase/BOM choices based on them. |

## 5. FPGA and video output

| Platform/IC | Supported capability | Limitation for this project |
|---|---|---|
| Nano 20K / GW2AR-18 | Existing 720p path and in-package SDRAM | Direct 1080p60 needs 1.485 Gbit/s per TMDS pair, above previously documented 1.2 Gbit/s ceiling. |
| Primer 25K / GW5A-25 | 23,040 LUT, 1,008 kbit BSRAM, PMOD_DVI and separate SDRAM. Datasheet OSER10 ceiling 2 Gbit/s fits 1080p60. | No finished OpenVRX port or measured 1080p/XR acceptance; memory controller, Fmax, pin budget remain. |
| ECP5 | Good open toolchain; selected UM/UM5G variants have fast SERDES | U variant does not. TMDS, DP, MIPI have distinct electrical/protocol requirements; a bit rate is not sufficient proof. |
| Efinix Trion | T20 and selected packages have hard MIPI blocks per [Efinix](https://www.efinixinc.com/products-trion.html) | Earlier “Trion T20/Ti35” mixed families; verify exact device/package. No porting done. |
| ADV7513 | Documented 165 MHz HDMI transmitter with AVI infoframes | Not a scaler. ADI says purchase requires HDMI adopter status; investigate before product BOM. |
| TFP410 | TI lists Active, 165 MHz DVI transmitter, 24-bit SDR or 12-bit DDR input. [TI](https://www.ti.com/product/TFP410). | No scaler/infoframes; still needs fast parallel video from FPGA. |
| LT8912B | Vendor brief specifies 1080p60 HDMI | DSI bridge, not direct parallel video to current Nano pinout. |
| LT8618SX/SXB | Parallel-video-to-HDMI possible architecture | Init sequence provenance/license remains a project obstacle; omitted M5c code is not approved by this note. |
| HDMI→USB-C | Needed if glasses require DP Alt Mode | Confirm direction, power, exact goggles model. PS176 is wrong direction. |

## 6. Display requirements without blanket guarantees

1080p60 standard timing is a reasonable shared test target for current XR paths, not a guarantee for every XREAL/VITURE/Rokid model. EDID, adapter, firmware, power, and full/limited RGB must be tested together. The old list mixed goggles with different/no HDMI inputs; do not use a generic product matrix. Each actual display gets a test row: exact model/input, EDID/timing, signal-loss behavior, reacquisition time, measured latency. “Needs stable timing” does not mean a given product must have a full-frame buffer.

## 7. Decision sequence

1. **Now:** frozen C5 + Nano, six bits and clock, grayscale. No new parts to answer whether direct path gives an image.
2. **After bench:** use real samples in model, verify digital health and color decode; test one receiver before two-channel BOM.
3. **When 1080p is needed:** choose between proven low-latency external scaler and complete Primer kit per [latency/porting note](HDMI_SKALNING_PRIMER_25K_2026-10-25.md).
4. **Parallel future path:** raw IQ from C5. Investigate separate ADL5380 RF board only after total budget and measurement setup are known.

These lifecycle checks do not replace full BOM review before layout/order. Candidate status is not schematic approval; simulation is not measured RF or flight performance.
