# Receiver section: paths for now and for the product (2026-10-21)

Owner's question (2026-10-21): what realistic options exist for the analog receiver section now and in the product, and what should happen first? At the time: Tang Nano 20K and TVP5150_CP803A module work (clock, I2C at 5D, free-running NTSC timing; [bench](../../BANK_2026-10-21.md)); camera/transmitter on A1 5865 MHz; Moneagle AV jack is an input; XIAO ESP32-C5 with C5VRX but no resistor DAC; two RX5808 ordered but not shipped. Sources were reviewed 2026-10-21; nothing here was measured by us. Prices/availability are in [research note](../../../research/MOTTAGARE_ALTERNATIV_2026-10-21.md).

Evidence tags used in source material: **[T]** manufacturer, **[K]** project code/docs, **[A]** user report, **[R]** reasoning. “Unverified” means no supporting evidence.

## Recommendation

1. **Now: try the XIAO first, but diagnose “dies after a while” before soldering DAC.** Flash C5VRX-5 `c5vrx5-v5.0.363` (2026-10-21) as *Full firmware*. Let first calibration finish with transmitter off (up to eight minutes); keep web terminal open: firmware emits `STATUS` every two seconds. LED is not informative. Then build the DAC (resistors already in bench list) and continue BANK steps 4–5.
2. **In parallel: order three SPI RX5808 modules from a second source** (task 32). Needed for two independent streams (bench sheets 6–8) and product reference. A ready-made RX5808 diversity board is an alternate source of two modules.
3. **If XIAO gives no picture after a day:** tap CVBS inside Moneagle (wire from its receiver module to our TVP module). This opens the only reference display; owner approval is required.
4. **Product:** RX5808/RTC6715 remains reference and rev A receiver. C5VRX is candidate against requirement A, but needs two boards and a control path from the core. Defer AD9361 (council P5). Premium modules are references, not mixer sources, because they expose an already mixed output.

## 1. Video into our TVP now (days)

Ranked by time to first HDMI picture through our own TVP. “Streams” means independent CVBS inputs for line mixer (requirement A in Puck `design/MOTTAGARGRANS.md`).

| # | Path | Time | Missing | Independent streams | Product fit / risk |
|---:|---|---|---|---:|---|
| 1 | **XIAO ESP32-C5 + C5VRX** | Hours | Seven resistors, 5.8 GHz antenna (Moneagle antenna per BANK), reliable uptime | 1 per board | Medium; only requirement-A candidate at hand and planned C5 comparison. “Dies” unresolved; image/range not demonstrated by us. |
| 2 | **CVBS tap inside Moneagle** → our TVP | Hours | Open Moneagle; wire + ground at coupling capacitor before its TVP ([teardown](../../../research/MONEAGLE_TEARDOWN.md), item 3) | 1, Moneagle diversity-selected | Low, bench source only. Teardown is a different 2020 unit; can affect Moneagle picture; it is our only reference screen. |
| 3 | **M1/M2 listening to Moneagle TVP** (BT.656 into Tang) | Hours to a day | Ten fine wires on TQFP-32; verify IO_DVDD=3.3 V (Core README “M1 — connect Moneagle”) | 1 | Low; bypasses our already working TVP. Moneagle SoC owns I2C (FPGA may only listen); sync mode may need M1; fine-pitch soldering. |
| 4 | **SPI RX5808 from another supplier** | Days to weeks, unverified | SPI mod if absent ([mod description][spimod]), 5 V, antenna | 1/module; 2 with two | High, product rev A and reference. Module revisions differ (SPI, two extra tabs, SAW filter; [RF note][rfdiv] §1); listings not checked against modules. |
| 5 | **Ready RX5808 diversity board** (rx5808-pro-diversity/OLED type) | Days to weeks | None for one stream; for two, tap each module before analog switch | 1 from AV, 2 at module video pads [R] | High as source of two RX5808. Layout unknown until opened; switch noise from 4066 ([project][rxpd]). |
| 6 | **Finished receiver with AV out** (RC832 type; RC832-HD also HDMI) | Days | 6–24 V supply, AV lead | 1 | Reference for bench sheet 15, not mixer source. Sheet 15 says RC832HD was “on the way” 2026-10-12; if arrived, fastest option. 1 Vpp/75 Ω is reseller spec, unverified. |
| 7 | **Monitor with separate AV out per receiver** (FlySight Black Pearl RX1/RX2/DIV AV OUT) | Days if obtainable | 7–28 V | 2, reseller claim unverified | Two-stream reference; old product. No manufacturer docs found; most cheap diversity monitors (e.g. LCD5802D) have only one AV out. |
| 8 | **Computer SDR** (HackRF One + fpv-sdr/fpvdec) | Days plus software | Board, computer, tools ([SDR note][sdr]) | 0 (IQ, no CVBS) | Low for TVP; addresses council P5 wide-radio question. 20 MS/s is limit for one FPV channel; no published threshold measurement ([3G3/5G8 note][rx3358] §1.2). |

Product relevance ranking: 4, 5, 1, 7, 6, 8, 2, 3.

## 2. XIAO ESP32-C5 / C5VRX: documented behavior

Read C5VRX [README at `59dcfce`][c5readme] and issue tracker on 2026-10-21. C5VRX is GPL-3.0-only, separate firmware on owner's board; no code is copied into our repos (decision 3).

| Topic | Documented fact / implication |
|---|---|
| First boot | Start “best with the VTX off, for a few minutes (at most eight)”; screen shows CALIBRATING/progress. With transmitter on, filter calibrates on a quiet channel. Result is saved; later starts skip measured steps. A new firmware calibration generation triggers one full recalibration. Calibration runs only on startup or via CALIBRATE. |
| During calibration | Menu keys refused as `COMMAND <key> refused=busy` while status screen is active. |
| Default channel | A1/5865 MHz if none saved, matching owner's transmitter. |
| USB serial console | 115200, one byte without Enter: `T` status, `D` range/health, `R` FIELD_DIAG each second, `I` IQ snapshot, `o` menu, `c`/`b` next channel/band, `n`/`x` menu next/select, `s` scan, `F` recalibrate, `v` AUTO/NTSC/PAL, `g` OUTPUT 0.5–5.0×, `G` GAIN, `U` FLYWHEEL, `Z` DAC test, backtick USB download mode, `h` help. No command selects arbitrary frequency. |
| Heartbeat | Firmware emits short `STATUS` row every two seconds for web terminal. |
| LEDs | README does not mention an LED; C5VRX-5 code search says it does not control one (older generations did). Seeed wiki lists red charge LED and yellow user LED (GPIO27) but not charger LED behavior without battery. Behavior unverified. |
| Level into our module | DAC network source impedance ≈122 Ω; with 200 Ω load, full scale ≈2.0 V open or ≈1.0 V with module's 75 Ω termination in parallel. Start at OUTPUT 1.0× and keep 200 Ω. This is reasoning from resistor values; measure on bench. |

**Why XIAO may appear to “die.”** No cause was confirmed for owner's board. Documented possibilities, ordered by ease to rule out:

| Possibility | Evidence | Check |
|---|---|---|
| Board alive but USB console silent after flash route (backtick → ROM → flash → watchdog reset); after switching modes it twice booted to ROM loader | C5VRX [FINDINGS][c5find], #221 section: console sometimes silent while picture continues; RESET tap recovers; cause open | Tap RESET after flashing; check for `STATUS`. |
| Task watchdog `task_wdt: IDLE (CPU 0)` “roughly every few minutes” in builds before #221 | C5VRX [PR #221][c5pr221], merged 2026-10-18 | Flash release after 2026-10-18; read console when silent. |
| First calibration, up to eight minutes; keys refused | README | Wait; `refused=busy` means it is alive. |
| Failed video-path restart latches live OFF while USB remains active | README | Check mode in `T`. |
| Laptop port power, Windows USB power saving or moving port into WSL via `usbipd` | Reasoning only, no project evidence | Try another port/data charger; inspect `usbipd list`. |
| Heat | No evidence found in README/issues | Unverified. |

## 3. Product RF section (months)

Key question for line mixer: does the path supply **two independent video streams from two antennas**? See Puck `design/MOTTAGARGRANS.md`, “What the core assumes about the picture.”

| Path | Two independent streams? | Interface boundary | Core control | Missing / caveats |
|---|---:|---|---|---|
| **2× RX5808 / RTC6715** (current rev A) | Yes | A | SPI exists; shared channel (`rx5808_tune.v`) | RichWave lists RTC6715 without status marker (2026-10-21); datasheet gated; module lifecycle unpublished. Ask RichWave before own RF board; compare module variants. |
| **Own RF board, 2× RTC6715** | Yes | A | Same SPI frame | Only justified by bench sheet 11 measurements ([RF note][rfdiv], action 9). |
| **2× ESP32-C5/C5VRX** | Yes, one per antenna [R] | A | USB console + button only; no arbitrary frequency command. Core needs UART per board or agreed control method. | ESP32-C5 in volume since 2025-04-30 [RF note]; C5VRX changes several times/day (release 5.0.363 on 10-21) [K]; GPL-3.0 product licensing decision required (council 10-19). Compare with RX5808 (section 4). Project reports ~−93 dBm and ~6 dB noise figure against Wi-Fi radio's own RSSI, not external source; also reports short outdoor range ([FINDINGS][c5find], PR #226; [issue 201][c5i201]). Two nearby C5 radios coexistence untested; project calls RX5808 comparison “the open measurement.” |
| **AD9361 (2 channels) / AD9364 (1)** | Yes with AD9361; RF phase before detector [R] | B (BT.656) or new IQ-to-FPGA | New control | Active per ADI pages read by council 2026-10-19, not rechecked here. FM demod/video decode, power, latency and resource budgets needed; new architecture, not module swap ([council](../2026-10-19/COUNCIL.md), [SDR note][sdr]). |
| **Premium module as sold** (Fusion, rapidFIRE, SteadyView X) | **No**; one already mixed output | A, one channel | Fusion serial protocol published; others proprietary | Reference for bench sheet 15, not mixer source ([3G3/5G8 note][rx3358]). |
| **Premium module opened**, tap each internal receiver before fusion | Possibly: rapidFIRE/Fusion have two receiver modules/boards ([receiver IC note][mk]) | A | Module's own processor | Not product path: undocumented schematics, unknown level/load [R]. |
| **FT VRX 5.8 / FLYTO MM238RW** (I2C/SPI modules) | Yes, with two modules | A | I2C/SPI; new gateware control | See [3G3/5G8 note][rx3358]; MM238RW datasheet missing, FT 5.8 GHz manual not read; need chip, RSSI docs. |

Product conclusion: only paths with two separate receivers ahead of core give line mixer a choice: RX5808/RTC6715, two C5s, FT/FLYTO modules, or AD9361. A finished diversity receiver does not.

## 4. Measurement that decides “better picture than RX5808”

Use only existing [Hardware measurement sheets](../../MATPROTOKOLL.md) definitions:

- **Sheet 11** (snow log at weak signal, “at distance or with attenuation”): `snowlog.py`, 30 s per condition, three repeats, `snow_*` and `noise_*`. Run M6 (`TVP_ADDR=5D` for CP803A modules) with RX5808 on A and candidate (e.g. C5VRX) on B, same transmitter and matching antennas side by side. Both decoders see same scene simultaneously, cancelling picture-content differences. Swap A/B and repeat to avoid decoder differences masquerading as receiver differences [R].
- **Sheet 13** (lock flag): `lost_a`/`lost_b` per condition in same run.
- **Sheet 15** (finished receiver comparison): latency and image under noise side by side, same conditions as sheet 11, for devices that cannot feed the puck.
- **Sheet 6** (one antenna disabled at a time) shows mixer actually uses candidate (`use_a`/`use_b`).

Candidate wins if it has lower `snow`/`noise` and fewer `lost` than RX5808 at same distance in both A/B placements, beyond repeat-to-repeat spread. Limits: M6 tunes only RX5808 over SPI, so candidate must be set manually to same channel; sheets specify distance/attenuation but not RF power in dBm; no calibrated attenuator is in material list. This is a gap in the sheets, not filled here.

## Unverified

- Whether owner's XIAO physically dies or only its USB console falls silent; which C5VRX version was flashed.
- RC832HD was not ordered as of 2026-10-21 (owner); path 6 needs purchase.
- FlySight Black Pearl separate RX1/RX2 outputs and RC832-HD video level (reseller specs only).
- Video pads on finished RX5808 diversity board and whether they can be tapped before switch.
- RTC6715 lifecycle at RichWave (table has no status markers); current AD9361/AD9364 status.
- Owner's Moneagle board and TVP configuration.

[spimod]: https://github.com/sheaivey/rx5808-pro-diversity/blob/master/docs/rx5808-spi-mod.md
[rxpd]: https://github.com/sheaivey/rx5808-pro-diversity
[rfdiv]: ../../../research/RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md
[rx3358]: ../../../research/MOTTAGARE_3G3_5G8_2026-10-18.md
[mk]: ../../../research/MOTTAGARKRETSAR_2026-10.md
[sdr]: ../../../research/SDR_5G8_MOTTAGNING_2026-10-19.md
[c5readme]: https://github.com/Twotoz/C5VRX/blob/59dcfceb59e230a94fda369f84a8e29edef74447/README.md
[c5find]: https://github.com/Twotoz/C5VRX/blob/59dcfceb59e230a94fda369f84a8e29edef74447/docs/FINDINGS.md
[c5pr221]: https://github.com/Twotoz/C5VRX/pull/221
[c5i201]: https://github.com/Twotoz/C5VRX/issues/201
[seeed]: https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/
[rw]: https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8
