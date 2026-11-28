# Research notes

This index records each note's date, subject, status, and the decision or task it informs. The notes are retained as historical research; later decisions are recorded in [Owner decisions, October 12](../docs/BESLUT_2026-10-12.md), and tasks in the work plans under `docs/`. This register includes follow-up entries through 2026-11-02.

“Cleaned 2026-10-12” means store listings, shop links, and undated prices were removed under purchasing task 8b; other content was retained. Statuses mean: **current**, **partly superseded** (details stated), **superseded by**, or **historical** (kept for reference, no open action).

## Notes

| File | Date | Subject | Status | Informs |
|---|---|---|---|---|
| [C5VRX projects, November 2](C5VRX_EKOSYSTEM_2026-11-02.md) | 2026-11-02 | Follow-up on Twotoz PR #297/v5.0.573 (clock pin D10, bit 2 to D3, 7/8-bit mode removed); zubon2003/c5-fpga-hdmi (4+4-bit IQ at 80 MHz into Tang Primer 25K, PLL demodulation, color, 720p with SDRAM field store; GPL-3); JulienChagnon/OpenVRX (PC decoding via FX2; same name as this hub), ESPsoup, ESP-VRX color; implications for lines 66–69 | Current | Tasks 65–69, naming question |
| [C5VRX projects, October 24](C5VRX_EKOSYSTEM_2026-10-24.md) | 2026-10-24 | C5VRX ecosystem: zerowidths 7+7-bit IQ tap to ESP32-P4 (97% sync lock at C/N 3–5 dB), vrx-bridge (same bus tap as task 64 in software; 22 of 64 codes used), OpenPocket, author's range-related issues; proposes receiver boundary C (IQ into FPGA) as task 67 | Current | Tasks 64–67, decision 9, Twotoz/C5VRX#256 |
| [ESP32-C5 eight-bit hardware](C5VRX_8BIT_HARDVARA_2026-10-24.md) | 2026-10-24 | ESP32-C5 boards with an 8-bit video bus, sample clock, and wider IQ: pin budget, custom board with WROOM-1U module, DevKitC-1 for bench work, firmware pin tables | Current | Task 66 (rev B direction), C5VRX GitHub issue |
| [Video decoders for an FPGA board](DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md) | 2026-09-30; cleaned 2026-10-12 | Decoder choices for rev A, FPV precedents, 50 ms latency target | Partly superseded: GPL projects are not code sources (decision 3, 2026-10-12: never use GPL code) | Rev A decoder/input stage; latency target |
| [Divimath band-pass filter](BANDPASSFILTER_DIVIMATH.md) | 2026-10-01; cleaned 2026-10-12 | 5–6 GHz SMA band-pass filter: specifications and attenuation | Historical: the planned experiment is no longer in any plan; filter question remains in RF note, action 6 | RF_DIVERSITY, section 5 |
| [Moneagle teardown](MONEAGLE_TEARDOWN.md) | 2026-10-01 | Moneagle internals from a 2020 teardown; BT.656 tap | Partly superseded: the tap was replaced by custom decoder modules (`docs/handoff/2026-10-06/AUDIT.md`, section 7, item 5) | M1/M2 with Moneagle; MATPROTOKOLL sheet 5 |
| [Analog receivers with mixers](MOTTAGARE_ALTERNATIV.md) | 2026-10-01; cleaned 2026-10-12 | Analog receivers with mixers, HDMI-input goggles, dated prices | Historical: purchasing research from early October | DEKODER_OCH_SYNK section 1; MATPROTOKOLL sheet 15 |
| [XR glasses compatibility](XR_GLASOGON_KOMPATIBILITET.md) | 2026-10-01; cleaned 2026-10-12 | XR glasses and analog FPV: 720p, 50 Hz, reported latency | Superseded by [HDMI goggles and XR displays](GOGGLES_OCH_XR_2026-10-12.md) and [1080p output options](UTGANG_1080P_2026-10.md) | Decision 6; 2026-10-05 review |
| [Alternative receiver and display paths](ALTERNATIVA_VAGAR_2026-10-02.md) | 2026-10-02; cleaned 2026-10-12 | End-to-end paths from receiver to eyes; replaceable blocks | Partly superseded: HDMI block and 1080p experiment by UTGANG_1080P and decision 6 (1080p later; M0 starts at 720p60) | Rev A decoder board; task 12 |
| [C5VRX and OpenDrone](C5VRX_OCH_OPENDRONE_2026-10-03.md) | 2026-10-03 | ESP32-C5 as analog receiver (C5VRX); OpenDrone hardware | Partly superseded: licensing section (decision 3) | Decision 3; 5.8 GHz antenna rule in AGENTS.md |
| [CVBS2HDMI and OpenDrone](CVBS2HDMI_2026-10-04.md) | 2026-10-04 | otanl/CVBS2HDMI on Tang Nano 20K; our code checked against its pitfalls | Historical: actions completed 2026-10-04 | `signed` and LVDS-bank rules in AGENTS.md |
| [Decoder sync and recovery](DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md) | 2026-10-05; cleaned 2026-10-12 | Decoding weak signals, concealing bad lines, flywheel timebase | Current (flywheel remains open) | Phase 7 and next steps 3, 4, 6 in ARBETSPLAN_2026-10-05; MATPROTOKOLL sheet 13 |
| [RF diversity and self-interference](RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md) | 2026-10-05; addendum 2026-10-17 | RX5808, line-by-line diversity and quality, self-interference, antenna height; addendum on Bardwell's RX5808 module criticism and ESP32-C5 receiver | Partly superseded: per-line RSSI over SPI ADC by decision 7 (I2C ADC at field rate on rev A; line rate first on rev B); expensive receiver ICs (section 1, Alternatives) by MOTTAGARKRETSAR_2026-10 | Noise metric; next steps 5 and 9; MATPROTOKOLL sheet 11; Puck lifecycle risk in `design/rev_a/LIFECYCLE.md` |
| [Output timing and latency](UTGANG_OCH_LATENS_2026-10-05.md) | 2026-10-05 | Buffering, `LOW` timing, deinterlacing/scaling, 1080p transmitters | Partly superseded: section 3 by UTGANG_1080P; variable-line placement settled by task 11 (after vsync by default); 1080p experiment by decision 6 | Phase 5; tasks 9, 11, 12 |
| [HDMI goggles and XR displays](GOGGLES_OCH_XR_2026-10-12.md) | 2026-10-12 | HDMI-input screens and glasses: signal rules, five-step test plan | Partly superseded: “DVI-only output” and “line placement unresolved” (tasks 10 and 11, Core 9164d12 and 46a1e4f); purchase proposal unanswered | Tasks 7, 10–12; MATPROTOKOLL sheet 16; home plan items 3 and 5–9 |
| [RX5808 diversity designs](RX5808_PRO_DIVERSITY_2026-10-13.md) | 2026-10-13 | rx5808-pro-diversity and FENIX: RSSI calibration, scanning, line-rate switching | Current | Decision 7; tasks 13–15 |
| [1080p output options](UTGANG_1080P_2026-10.md) | 2026-10-13 | Three routes to 1080p60 and what must be measured for each | Current | Decision 6; task 12 |
| [External HDMI scaler and Primer 25K](HDMI_SKALNING_PRIMER_25K_2026-10-25.md) | 2026-10-25 | Streaming scaler vs Tang Primer 25K: what buffering/latency claims mean, kit requirements, pin/memory budget, and measurement method | Current | Display/FPGA choice after bench tests |
| [Receiver ICs in commercial products](MOTTAGARKRETSAR_2026-10.md) | 2026-10-17 | Receiver ICs in HDZero, SteadyView, rapidFIRE, Fusion, Fat Shark Scout, supported by FCC filings, vendor documents, source, and photos; RichWaves receiver list | Current | Task 30; rev B receiver choice |
| [5.8 GHz software-defined reception](SDR_5G8_MOTTAGNING_2026-10-19.md) | 2026-10-19 | AD9361/AD9364 SDR boards for a PC test of analog 5.8 GHz video: platforms, bandwidth, software; prices dated | Current | Owner's 2026-10-19 AD-chip question; council item P5 (pending) |
| [3.3 and 5.8 GHz receiver options](MOTTAGARE_3G3_5G8_2026-10-18.md) | 2026-10-18 | 5.8/3.3 GHz receiver ICs and modules, control/RSSI evidence, dated rankings, Swedish/EU transmitter rule snapshot | Current research; verify rules before use | Receiver alternatives; 3.3 GHz feasibility |
| [October 21 receiver survey](MOTTAGARE_ALTERNATIV_2026-10-21.md) | 2026-10-21 | RX5808, finished AV receivers/monitors, SDR price and stock snapshot; project status | Historical market snapshot | Receiver purchasing research |
| [Component and architecture options](KOMPONENT_OCH_ARKITEKTUR_ALTERNATIV_2026-10-24.md) | 2026-10-24 | Component and architecture catalog: RF, decoders, FPGA/SoC, HDMI, XR, power | Current | Rev B architecture; display and receiver choices |

## Component register and raw material

| File | Date | Subject | Status | Informs |
|---|---|---|---|---|
| [Component register](komponentregister/README.md) | 2026-10-06, updated 2026-10-08 | Reading view of 313 entries (components, projects, interfaces) and rev A BOM positions | Partly superseded: BOM count is 114; rev A has 126 parts after decisions 5 and 7 | — |
| [Component data (CSV)](komponentregister/components.csv) | 2026-10-06, updated 2026-10-08 | Register: MPN, lifecycle, source, next review | Partly superseded as above (ADS1115 and second ESD clamp are missing) | — |
| [Source register (CSV)](komponentregister/sources.csv) | 2026-10-06, updated 2026-10-08 | 28 sources with version, read date, and SHA-256 | Current (each row applies to its recorded version) | — |
| [Register generator](komponentregister/render.py) | 2026-10-06, updated 2026-10-08 | Generates README.md from CSV files; `--check` verifies it | Current | — |
| [Goggles and XR source notes](raw/goggles_2026-10-12/) (four English files) | 2026-10-12 | Source material for GOGGLES_OCH_XR: adapters and signal rules, HDMI-input goggles, dated reviews/prices, XR glasses specs | Historical source material | GOGGLES_OCH_XR, rules 1–6, ranking |

## Statements changed by later decisions

The following statements in the dated notes were superseded. Line numbers in this section refer to the [original research snapshot](https://github.com/LAP87/OpenVRX/tree/882b0c08c16b930cd6f80d19a871a5315fac581d/research).

- DEKODRAR, line 90, and C5VRX, line 23: GPL code as a starting point. Decision 3 requires CERN-OHL-S-2.0; never use GPL code.
- DEKODRAR, line 63: “standard timing.” Decision 1 keeps `LOW` with 750/751 lines.
- ALTERNATIVA_VAGAR, line 44, and UTGANG_OCH_LATENS, lines 18 and 20: 1080p to glasses first. Decision 6 defers this; M0 first targets 720p60.
- UTGANG_OCH_LATENS, line 40: variable line before vsync. Task 11 made placement selectable, with after-vsync as default.
- GOGGLES, line 70: line placement “unresolved.” Task 11 made it selectable (`WAIT_BEFORE_VSYNC`), enabling test build F8.
- GOGGLES, rule 4 (line 74) and test build F9: output without AVI infoframe. Task 10 added `HDMI=1`.
- RF_DIVERSITY, lines 22 and 138: per-line RSSI over SPI ADC. Decision 7.
- CVBS2HDMI, line 35: 1080p with frame buffer. Core outputs 720p (decision 6).
- komponentregister/README.md, lines 5 and 25: 114 positions and Tang Nano 20K “ordered.” Rev A has 126 parts, and the board is on hand.

References in the notes to `bom/`, `research/LT8618SX_INIT.md`, and `research/raw/` subfolders other than `goggles_2026-10-12` point to files not present in this repository.
