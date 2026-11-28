# Documentation

For a first bench session, start with the [bench guide](BENCH.md). For a project decision or an open task, use the [work plan](ARBETSPLAN.md). The dated records below describe the configuration tested on that date. Some filenames retain their original Swedish spelling so existing links continue to work.

## Bench and measurements

| What you need | Where to find it |
|---|---|
| Parts and instruments | [Bring-up materials](MATERIAL_UPPSTART.md) · [Small parts and how to identify them](PLOCKLISTA_SMADELAR.md) · [Measurement sheets](MATPROTOKOLL.md) |
| Initial board checks | [M0 at home](bench/M0_HEMMA_2026-10-20.md) · [Motion defect](bench/M0_RORELSEFEL_2026-10-20.md) · [UART clock](bench/UART_KLOCKPROV_2026-10-20.md) · [SDRAM and flash](bench/MINNE_OCH_FLASH_HEMMA_2026-10-20.md) |
| Decoder and first camera picture | [October 21 bench](BANK_2026-10-21.md) · [First HDMI picture, October 22](BANK_2026-10-22.md) · [DAC and firmware checks, October 23](BANK_2026-10-23.md) |
| Direct digital input | [Wiring guide with the D4 correction](bench/GUIDE_DIGITAL_B_2026-10-26.md) · [October 27–28 results and test limits](bench/DIGITAL_B_RESULTAT_2026-10-27.md) · [Wiring diagram](bench/MANDAG_2026-10-26_KOPPLING.svg) |
| Standalone analog video | [AIO camera and Moneagle](bench/AIO_MONEAGLE_2026-10-09.md) · [Standalone SpeedyBee](bench/SPEEDYBEE_STANDALONE.md) · [Video transmitter on the bench](bench/VTX_UTAN_DRONARE.md) |
| Orange Pi 5 | [Bench utilities](../tools/opi5/README.md) · [RTL8852BE setup](bench/OPI5_RTL8852BE_2026-10-26.md) · [Results](bench/OPI5_RTL8852BE_RESULTAT_2026-10-27.md) · [Next checks](bench/OPI5_NASTA_PROV_2026-10-27.md) |

## Design and experiments

| Subject | Documents |
|---|---|
| Product and hardware choices | [Owner decisions](BESLUT_2026-10-12.md) · [Receiver design discussion](design/2026-10-19/COUNCIL.md) · [Receiver options](design/2026-10-21/MOTTAGARE_ALTERNATIV.md) · [Flight display and menus](UI_FLYGVY_2026-10-19.md) |
| FPGA and input architecture | [Gateware plan](GATEWARE_PLAN.md) · [Logic review](design/2026-10-21/LOGIKGRANSKNING.md) · [Design recommendations](design/2026-10-21/RAD.md) · [Direct digital inputs](design/2026-10-24/DIGITAL_INGANG.md) |
| Software and simulation | [Open investigations](KVARVARANDE_MJUKVARUSPAR_2026-11-07.md) · [IQ PLL model](IQ_PLL_PARTIAL_2026-11-05.md) · [Gain telemetry](IQ_GAIN_TELEMETRY_2026-11-07.md) · [Native IQ fidelity](IQ_NATIVE_FIDELITY_2026-11-07.md) |
| IQ and recovered video | [16-sample averaging](IQ_AVG16_EXPERIMENT_2026-11-07.md) · [Vertical state](IQ_VERTICAL_STATE_2026-11-07.md) · [Noisy pixel profiles](IQ_NOISY_PIXEL_PROFILES_2026-11-07.md) |
| First-field capture | [Row offset](CAPTURE_STARTUP_ROW_2026-11-06.md) · [Native RTL result](CAPTURE_STARTUP_NATIVE_2026-11-07.md) · [Pixel provenance](CAPTURE_PIXEL_PROVENANCE_2026-11-07.md) |
| Component and display research | [Research notes by subject](../research/README.md) · [Searchable component register](../research/komponentregister/README.md) |

## Reviews and historical evidence

- [October 5 adversarial review](reviews/2026-10-05/ADVERSARIAL_REVIEW.md), [October 6 handoff and frozen evidence](handoff/2026-10-06/README.md), and [October 6 integration review](reviews/2026-10-06/README.md).
- [October 7 overnight report](overnight/2026-10-07/FINAL_REPORT.md), [October 8–16 status and evidence](overnight/2026-10-08/STATUS.md), and [October 14 adversarial review](reviews/2026-10-14/ADVERSARIAL_REVIEW_2.md).
- [Pre-hardware release baseline](RELEASE_v0.1-prehw.md) and [November 27 publication cleanup](STADNING_2026-11-27.md). The [work plan](ARBETSPLAN.md) also indexes earlier task lists and overnight assignments.
