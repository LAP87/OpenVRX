# Receivers currently available: price and stock snapshot (2026-10-21)

Background for [Analog receivers with mixers](../docs/design/2026-10-21/MOTTAGARE_ALTERNATIV.md). Checked 2026-10-21 using a US search tool; EU sellers may be missing. In line with purchasing rules, sellers and listing links are omitted; search by model. Evidence tags: **[S]** search snippet/listing text (not an opened manufacturer page), **[T]** manufacturer, **[K]** project code/docs, **[R]** our reasoning. Nothing was ordered.

## RX5808 (SPI modules)

| Listing | Observed price | Availability | Evidence |
|---|---:|---|---|
| China-stock listing | ~€37 | Not stated | [S] |
| China-stock DIYMORE-branded listing | $50.99 | Not stated | [S] |
| Two SPI-mode listings | $21.56 and $48.70 | Not stated | [S] |
| US-stock listing | $26.99 | “Last items in stock”; page updated 2026-09-13 | [S] |
| Four-pack, SPI, China stock | ~$79 for four | Not stated | [S] |
| “Repurposed” modules desoldered from new FPV equipment, cleaned/tested at 5 V, “SPI Mod: Yes” | $17.99 | Sold out | [S], seller page |
| Wholesale listings, minimum 1–2 units | ~$5–45 | Not stated | [S] |

Earlier notes reported €9–13 listings in December 2025 (`MOTTAGARE_3G3_5G8_2026-10-18.md`) and Bardwell's “around $40” in 2026 (RF note addendum). Most current listings are $20–50/module. A much cheaper listing from a seller who does not ship could be stale or erroneous, consistent with the owner's suspicion, but this is unverified. A single seller's desoldered modules suggests possible scarcity but does not establish a market shortage. Listings specify different bands (5725–5865 MHz / 8 channels vs 5645–5945 MHz). Inspect SPI revision and SAW-filter marking on incoming modules (`RF_DIVERSITY...`, section 1).

## Finished receivers and monitors with AV output

| Unit | Price snapshot | Relevant details | Evidence |
|---|---:|---|---|
| Skyzone RC832S, 48 channels | $79.99 | Two AV outputs; channel memory; older 32-channel RC832 still sold | [S] |
| Skyzone RC832-HD | Not captured | 3.5 mm AV out, nominal 1.0 Vpp/75 Ω; mini-HDMI upscaled to 720p/1080p; 6–24 V; reseller claims AV path ~20 ms vs HDMI ~40 ms | [S] |
| Realacc RX5808-PRO-PLUS-OSD goggles module | €49 | One receiver, not two | [S] |
| DIY RX5808 diversity board with OLED | Not captured | Two RX5808, automatic switching, AV out; based on rx5808-pro-diversity | [S] |
| FlySight Black Pearl 7-inch | Not captured | **RX1 AV OUT, RX2 AV OUT, DIV AV OUT**; claims simultaneous reception of two channels; 7–28 V; reseller listed in stock; PAL default | [S] |
| Eachine LCD5802D 7-inch | Not captured | One AV output and one input; switches to stronger receiver, therefore one stream | [S] |

## SDR for PC testing

| Board | Price snapshot | Evidence |
|---|---|---|
| HackRF One | €299 promotional (€339 regular) and €321.90 incl. VAT from two European sellers, both listed in stock | [S] |
| AntSDR E200 (AD9361) | See `SDR_5G8_MOTTAGNING_2026-10-19.md` (2026-10-19 prices) | [T] |

## Manufacturer/project status

- RichWave's 2026-10-21 Analog Wireless Audio/Video table lists RTC6701, RTC6711, RTC6705, **RTC6715**, RTC67033, RTC67133, RTC6706S, RTC6716S, and PA ICs RTC75401–RTC76408. None has New, NRND, or EOL status. Unchanged from 2026-10-17. [Manufacturer table](https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8)
- C5VRX `main` was at `59dcfce` (11:42 UTC) on 2026-10-21; latest release `c5vrx5-v5.0.363` (10:29 UTC), after 5.0.332 and 5.0.322 earlier that week; 356 stars. [Release page](https://github.com/Twotoz/C5VRX/releases). PR #230 (2026-10-20) reports image loss around −92 dBm stationary and −88 to −90 dBm while walking, noise floor −96.7 dBm in 12.9 MHz, and ~6 dB noise figure. FINDINGS/PR #226 calibrates against the Wi-Fi radio's own RSSI, not an external source. No attenuator comparison against RX5808 is published.
- Seeed XIAO ESP32-C5 wiki lists dual-band 2.4/5 GHz Wi-Fi, U.FL connector, red charge LED, and yellow user LED (GPIO27), but no power consumption or antenna-band specification. [Seeed wiki](https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/)

Unverified: delivery times to Sweden; whether the RC832-HD mentioned in sheet 15 (2026-10-12) arrived; manufacturer documentation for Black Pearl output levels and continued production; prices for RC832-HD, Black Pearl, and DIY diversity boards.
