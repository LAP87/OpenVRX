# Receiver ICs in high-end analog receivers (2026-10-17)

Task 30 in [Work plan](../docs/ARBETSPLAN.md). On 2026-10-17 Joshua Bardwell said in a video that good receivers use a different, more sensitive IC than RX5808, but could not recall the name (summary at end of `RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md`). Question: does rev B need a different IC, or a better environment around RTC6715? Everything was read on 2026-10-17; nothing measured.

Evidence labels: **[FCC]** filing; **[T]** manufacturer document; **[K]** source; **[F]** photo with readable marking; **[R]** inference. Forum claims are not evidence.

## Findings

| Device | Receiver IC | Evidence | LNA/filter before IC | IF filter | Vendor sensitivity | Same as RX5808/RTC6715? |
|---|---|---|---|---|---|---|
| HDZero Goggle 2 and BoxPro (Divimath), analog section | RTC6715, one receiver | [K] firmware names RTC6715 and writes regs 00h, 01h, 0Ah via FPGA | No evidence | No evidence | No analog-section figure found | **Yes** |
| Skyzone SteadyView module and SteadyView X | Unproven; controlled using RTC6715 frame/register map and returns reads | [K] ExpressLRS Backpack; [F] board under shield | Unproven | Unproven | −98 dBm ±1 dB, test conditions absent [T] | Interface yes; IC unproven |
| ImmersionRC rapidFIRE (now Orqa) | Unproven; two shielded receiver modules between boards, controlled by processor protocol | [T] v1.6 manual; [F] modules visible only from side; [K] Backpack protocol | Unproven | Unproven | “stable image at close to −100dBm”, conditions absent [T] | Unproven |
| TBS Fusion, including 2025 receiver boards | Unproven; shielded receiver boards controlled over CRSF | [T] manual 2025-11-13; [K] CRSF frame in Backpack | Unproven | Unproven | −96 dBm, conditions absent [T] | Unproven |
| Fat Shark Scout and Attitude module | Unproven | Nothing found | Unproven | Unproven | No figure found | Unproven |

Evidence points to the same IC where it is identifiable, with different surrounding circuitry, but does not settle rapidFIRE, Fusion, or Fat Shark:

- HDZero names RTC6715 in code. SteadyView is controlled with RTC6715 frame and register map (datasheet register names) and responds to register reads. A different IC with the same interface is possible but undocumented [R].
- RichWave lists no other 5.8 GHz receiver: RTC6715 is the only one; RTC6716S covers 1.2/6.5 GHz. No more-sensitive RichWave 5.8 GHz receiver is available from this catalog. None of the sources shows another-vendor IC.
- Vendors say sensitivity changes with board revision: Fusion boards before April 2020 were replaced by a “newer revision with higher sensitivity” [T]; rapidFIRE's second production run is “slightly better sensitivity” than first [T]. SteadyView X 5 GHz band also receives 5.8 GHz but is 1–2 dB less sensitive than the 5.8 GHz version [T], suggesting front-end adaptation around a receiver [R].
- Figures are not comparable. RTC6715 is specified at −85 dBm with 15 kHz tone, ±2.5 MHz deviation, 43 dB SNR; RX5808 at typical −90 dBm without conditions (RF note section 1). High-end products say −96, −98, and “near −100 dBm stable image” without test conditions. Apparent 6–15 dB difference may reflect definition as much as hardware [R].
- Bardwell's claim is neither supported nor disproved: no document, code, or readable photo identifies another IC.

For rev B, evidence does not identify an alternative receiver IC to select. Vendor claims instead point to circuitry around the IC: input filtering/possible LNA, IF filter, board, and supply. Compare a finished receiver on the bench using the same criterion (`MATPROTOKOLL.md`, sheet 15) [R].

## FCC search

None of the five receiver products has an FCC ID [FCC]. Receive-only equipment in the US does not need FCC-ID certification (Part 15 B, manufacturer's own declaration), so teardown photos are scarce unless product also transmits.

| Maker | Grantee code | Filings found | Video receiver? |
|---|---|---|---|
| TBS (Blacksheep IP Holding) | [QOS](https://fccid.io/QOS) | 9: Crossfire control-link TX/RX (915 MHz, 2.4 GHz), Tango 2, 2012 video transmitter | No; Fusion has Wi-Fi per manual but no QOS filing found |
| Fat Shark (Shenzhen Fatshark) | [2ABYQ](https://fccid.io/2ABYQ) | 2: FSV2461 transmitter and FSV1251 camera, 2014 | No |
| Divimath (Shenzhen) | [2A2O6](https://fccid.io/2A2O6) | 1: HDZero HDZ3100 transmitter, 2021 | No |
| Divimath, Inc. (Fremont) | [2BS8S](https://fccid.io/2BS8S) | 1: “Divimath Long Range VTX” DVM3130, 2026-01-15, 5769 MHz, internal photos public | No; analog vs digital unverified |
| Skyzone | None ([search](https://fccid.io/search?q=Skyzone)) | — | — |
| ImmersionRC | None ([search](https://fccid.io/search?q=ImmersionRC)) | — | — |

## Device notes

### HDZero Goggle 2 / BoxPro

Firmware ([hdzero-goggle, MIT](https://github.com/hd-zero/hdzero-goggle/blob/7f5feac42c/src/driver/rtc6715.c)) has `rtc6715.c`, writes register 00h (08h), 01h (channel table), and 0Ah (10DF3h audio off / 10C13h on). FPGA I2C request becomes SPI to chip; Goggle 2 and BoxPro use separate FPGA register addresses. RSSI read by 12-bit ADC. BoxPro has chip enable `GPIO_RTC6715_ON` ([gpio.c](https://github.com/hd-zero/hdzero-goggle/blob/7f5feac42c/src/driver/gpio.c)). Analog video decoded by Techpoint TP2825 in both ([Goggle 2](https://github.com/hd-zero/hdzero-goggle/blob/7f5feac42c/src/driver/hardware-goggle2.c), [BoxPro](https://github.com/hd-zero/hdzero-goggle/blob/7f5feac42c/src/driver/hardware-boxpro.c)). Code mentions no analog LNA/filter. LNA entries in `dm6302.c` concern digital DM6302, and are commented out. One RTC6715 means no analog diversity.

### Skyzone SteadyView / SteadyView X

ExpressLRS Backpack ([header](https://github.com/ExpressLRS/Backpack/blob/d15ed3057e/src/steadyview.h), [implementation](https://github.com/ExpressLRS/Backpack/blob/d15ed3057e/src/steadyview.cpp); GPL-3.0, cited only) defines SteadyView registers 00h–0Ah and 0Fh with names from RTC6715 datasheet: Synthesizer A–D, VCO switch-cap, DFC, 6M/6M5 audio demod, receiver controls 1/2, power down, state. Frame is RX5808 25-bit, LSB-first. Backpack writes 00h/01h with LO=f−479 MHz, reads back values, which RTC6715 supports (datasheet pp. 6–11). Mix mode selected by pulse on clock wire, not a register.

Module has two boards: upper Skyzone “Fusion” image-processing board (V3.3 in Dec 2022 article), lower RX5G receiver board under shield ([photo](https://oscarliang.com/skyzone-steadyview-module-fusion-v3-3/)). A metal-can component between antenna connectors is unreadable. Vendor claims −98 dBm ±1 dB without conditions ([product](https://www.skyzonefpv.com/products/skyzone-steadyview-x-5-8ghz-ips-screen-receiver-module)); 5 GHz “X band” receives 5.8 GHz with “1 or 2 db” worse sensitivity; 7.5G version covers 6.5–8.5 GHz. That is outside RTC6715's 5725–5865 MHz, so Skyzone uses at least one different receiver part; identity is unsupported.

### ImmersionRC rapidFIRE (Orqa)

ImmersionRC has ceased; docs/firmware hosted by Orqa ([notice](https://www.immersionrc.com/fpv-products/rapidfire/)). Manual v1.6, Feb 2026 ([Orqa](https://orqafpv.freshdesk.com/support/solutions/articles/48001280674-rapidfire)): 5.3–6.0 GHz, “Best In Class (stable image at close to -100dBm)” without conditions (p.4), two receiver modules, three production runs. First discontinued; second (2019–22) “slightly better sensitivity”; third made in EU from Jan 2023 with same performance (p.24). Frequency range extends beyond RTC6715 datasheet; whether IC can tune there was not checked. Modules sit between two boards and are visible only from side ([photo](https://oscarliang.com/immersionrc-rapidfire-module/)). Controlled by processor using proprietary `'B','C','S'` + CRC8 protocol ([Backpack header](https://github.com/ExpressLRS/Backpack/blob/d15ed3057e/src/rapidfire.h)); protocol does not identify IC.

### TBS Fusion

Manual revision 2025-11-13 ([TBS manual](https://www.team-blacksheep.com/media/files/tbs-fusion-manual.pdf)): “RF Sensitivity: -96 dBm” without conditions (p.1). Boards bought before April 2020 replaced by “newer revision with higher sensitivity”; vendor photo shows both under shields (p.7). 2025 hologram-label board supports bands M/H/Y/T and says “No Audio on newer boards. Due to a global shortage of key filter components” (p.4). Fusion has 2.4 GHz Wi-Fi. Backpack commands via CRSF frequency frame ([source](https://github.com/ExpressLRS/Backpack/blob/d15ed3057e/src/tbs_fusion.cpp)), implying processor control.

### Fat Shark Scout / Attitude module

No FCC filing, readable-marking photo, or source code found. Scout manual revision D could not be extracted; sensitivity figure, if any, is unavailable.

## RichWave receiver list (manufacturer page, 2026-10-17)

[RichWave Wireless Video/Audio](https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8) table separates transmitters and receivers. No entry has New, NRND, or EOL status.

| IC | Function | Band | Package |
|---|---|---|---|
| RTC6711 | Receiver | 2.4 GHz FM/FSK | 48L QFN 7×7 |
| **RTC6715** | **Receiver** | **5.8 GHz FM** | 48L QFN 7×7 |
| RTC67133 | Receiver | 1.2/3.3 GHz FM | 48L QFN 7×7 |
| RTC6716S | Receiver | 1.2/6.5 GHz FM | 48L QFN 7×7 |

Same table's transmitters: RTC6701 (2.4 GHz), RTC6705 (5.8 GHz), RTC67033 (1.2/3.3 GHz), RTC6706S (1.2/6.5 GHz). Whether RTC6716S also covers 5.8 GHz and is pin-compatible with RTC6715 cannot be determined without its login-gated datasheet.

## Still unproven

ICs in rapidFIRE, Fusion revisions, SteadyView, Fat Shark Scout; any input LNA/filter and IF filter; conditions behind −96/−98/near−100 dBm claims; IC in Skyzone 7.5G version; whether Divimath DVM3130 is analog.
