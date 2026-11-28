# C5VRX ecosystem, 2026-10-24: existing work and implications

Reviewed after our Twotoz/C5VRX #256 issue (sample clock on GPIO2) was posted and the owner found three more repositories. The projects below are GPL-3.0 or unlicensed; they are reference material only and no code is copied.

## Projects

| Project | Design and findings |
|---|---|
| [zerowidth/C5VRX PR #3, “P4USB”](https://github.com/zerowidth/C5VRX/pull/3) | ESP32-C5 is radio/IQ source only; ESP32-P4 demodulates, decodes, streams USB camera. C5 emits 7+7 IQ bits on PARLIO lanes; modem bus runs at 80 MS/s (“top 7 bits of I and Q”, unused LSB lanes pulled high). Startup wire self-test; P4 controls C5 EN/BOOT and relays UART. 16 kB lookup demodulator analyzed at 13.33 and 40 MS/s. Waveshare ESP32-C5-Zero board; GPIO26 selects antenna. At 25 mW, 15 m through two walls with RHCP, image described as clear as standalone SoloGood receiver/display. Sync lock improved from 10% to 97% of lines at C/N 3–5 dB; noise floor about −93 dBm in 19 MHz, NF ~8 dB. Wi-Fi bursts clipped 1–4% of samples and held gain 20 dB too low; 802.11p mode narrows filter from 19 to 12 MHz; external RHCP antenna was 4.5–8 dB better than board antenna. Open PR, 180 commits, not merged. |
| [Twotoz/C5VRX issue #47](https://github.com/Twotoz/C5VRX/issues/47) | Author is positive about ESP32-P4 + C5 modules (“a beast”). zerowidth says ready-made P4C5 modules do not expose enough C5 lines for raw IQ (only SDIO), prompting their discrete design. Open since 2026-09-21. |
| [Iamethan1755/vrx-bridge](https://github.com/Iamethan1755/vrx-bridge) | XIAO ESP32-S3 reads C5 video bus and streams MJPEG by Wi-Fi/USB. Same tap as our task 64, in software: samples D5–D9 (5 bits; D4 for buttons) at 20 MHz without clock; software sync slice, line PLL, vertical detect; grayscale 320×240/288 up to 30 fps; latency “on the order of 100 ms”. Uses C5VRX-5 v5.0.109 with three small changes. Output uses 22 of 64 levels (“16 remain”); no color yet. GPL-3.0. |
| [Twotoz/C5VRX-OpenPocket](https://github.com/Twotoz/C5VRX-OpenPocket) | Author's handheld concept: Waveshare ESP32-S3-LCD board plus RGB display and C5 receiver, RivetTX for transmit. C5 is said to provide “8-bit unsigned CVBS samples”; blocker is continuous C5 RF sampling, marked untested. Experimental, not yet a working FPV receiver; no license stated. |
| [ardchain/esp32-fpv-receiver](https://github.com/ardchain/esp32-fpv-receiver) | Build companion: wiring guide and web console for C5VRX on XIAO; firmware remains an unmodified submodule with 6-bit DAC; page says not bench-tested. |
| [Twotoz/C5VRX issues #201 and #222](https://github.com/Twotoz/C5VRX/issues/201) | Author's analysis of outdoor image cliff and hidden range loss. Suspects, in order: RF link/propagation, C5 front end and **4-bit IQ quantization**, U85Q phase tracking and Kp/LP switching, CVBS levels and goggle threshold. No hardware measurements in issue; simulated gains 0.4–3 dB. Explicitly no measured RF range gain or physical picture-cliff fix claimed. |

## What it means for OpenVRX

1. The strongest new path is one step before our task 64. zerowidth shows 7+7-bit IQ can leave C5 on PARLIO and an external demodulator can substantially outperform the built-in 4-bit path (97% sync at C/N 3–5 dB; image compared favorably to a finished receiver). This is receiver boundary C: 14 data wires plus clock into FPGA, with FM demodulation and composite decode in Verilog. It is DSP work aligned with existing work and bypasses 6-bit DAC output. XIAO lacks pins; ESP32-C5-Zero or WROOM-1U may work.
2. Task 64 remains the quick bench route and fallback: sync separation, line numbering, comb filter, and color demod after a custom FM demodulator.
3. vrx-bridge uses only 22 of 64 codes; synthetic model levels should be checked against real samples. On the next bench session, capture real data and calibrate `cvbs_capture_ref.py` window constants; gain table handles level itself.
4. A UART on a GPIO has precedent: vrx-bridge added a UART button reader on D4 in three commits; a status line in the opposite direction is comparable.
5. OpenPocket's reported 8-bit internal samples support question 1 in #256: lanes 6/7 likely carry real data if wired.
6. Candidate IQ bench board: Waveshare ESP32-C5-Zero (ESP32-C5-HF4, 4 MB flash, no PSRAM so GPIO15 free, antenna switch with IPEX-1 connector, GPIO26 antenna select per zerowidth; pin count checked in [Waveshare wiki](https://docs.waveshare.com/ESP32-C5-Zero) and schematic). Author's range investigations point to 4-bit IQ as a limit, so this path addresses a plausible bottleneck.

## Model results (task 67, 2026-10-24 evening)

Core `gateware/model/iq_demod_ref.py` (NumPy) models synthetic NTSC composite → FM at 2.8 MHz/V → 12 MHz channel → noise at specified C/N → AGC and 4- or 7-bit-per-axis quantization → phase-derivative demodulator → video filter. Metrics: luma SNR against clean video and fraction of lines whose sync edge is found within ±3 samples by fixed slicer. 60–90 grayscale-bar lines. These are results for the synthetic chain, not a lower bound for hardware.

| C/N | 4-bit IQ | 7-bit IQ | 4-bit IQ, 6-bit output |
|---:|---|---|---|
| 8 dB | 10.7 dB, 7% sync | 11.4 dB, 6% | 10.7 dB, 7% |
| 12 dB | 14.8 dB, 19% | 15.7 dB, 38% | 14.8 dB, 22% |
| 20 dB | 20.1 dB, 63% | 23.7 dB, 99% | 20.1 dB, 63% |
| 30 dB | 22.4 dB, 87% | 33.0 dB, 100% | 22.3 dB, 87% |

With 2.0 or 4.0 MHz/V deviation and 16 MHz channel, 4-bit IQ plateaus at 20–29 dB regardless of signal strength; 7-bit reaches 30–36 dB and locks all lines from 20 dB C/N; 6-bit output costs under 1 dB. In this model, 4-bit quantization limits more than the modeled 6-bit output, and 7 bits add about 10 dB SNR at strong signal. This does not identify the limiting stage in physical C5VRX/DAC/TVP hardware. Below 10 dB C/N both perform poorly in this simple model; limiter/phase tracking may matter more, as zerowidth's 97% sync at 3–5 dB suggests. `gateware/sim/test_iq_demod.py` locks these properties, including negative controls for 2-bit IQ and incorrect deviation.

### PLL comparison (task 74, 2026-11-05/06)

Frozen 40 MS/s, 60 lines, seed 1, deviation 2.8 MHz/V, 12 MHz channel, video LP 4.2 MHz; identical hash-bound IQ for each case. PLL: kp 3/8, ki 1/32, amplitude weight max 2, power IIR 1/256. Simulation uses original time axis and ±3 sync tolerance; no post-result tuning/time shift.

| Bits/axis | C/N | SNR phase diff / PLL | Sync hits phase diff / PLL |
|---:|---:|---:|---:|
| 4 | 4 dB | 5.62 / 9.33 dB | 0.000 / 0.000 |
| 4 | 8 dB | 10.59 / 12.93 dB | 0.034 / 0.017 |
| 4 | 12 dB | 14.78 / 16.31 dB | 0.186 / 0.085 |
| 7 | 4 dB | 5.15 / 9.92 dB | 0.000 / 0.000 |
| 7 | 8 dB | 11.34 / 13.68 dB | 0.068 / 0.034 |
| 7 | 12 dB | 15.65 / 17.44 dB | 0.305 / 0.068 |

SNR improves, but Core #28 sync target is missed at 8/12 dB. Twelve targeted model tests pass; a separate wrong-sign check degrades SNR and sync. Quick suite completed: 720 PASS, 43 prior receipts reused after gaming stop. Model and unchanged six-case table in [Core draft PR #32](https://github.com/LAP87/OpenVRX-Core/pull/32), commit `81a448c`; #28 remains open. [Limitations and test history](../docs/IQ_PLL_PARTIAL_2026-11-05.md). No FPGA/RF/sampling/range guarantee.

### IQ through existing composite decoder (task 75, 2026-11-06)

[Core draft PR #33](https://github.com/LAP87/OpenVRX-Core/pull/33), `031bba0`, runs the same IQ via phase difference or PLL and through original Capture. Two synthetic grayscale-bar frames, nominal 6-bit levels, no changed guards or predicates. Clean controls produce 972 complete valid lines and ~4.6–4.8 Y-code RMS error. Wrong loop sign produces 3 lines with 72.2-code error.

At 4, 8, 12 dB C/N, some lines retain the right structure, but none also meet preset pixel limit <16 Y codes. A lock or nonempty field alone therefore is not image acceptance. Prior slicer scores and missed #28 target remain. Gray bars do not verify source time or line identity: 974 active input lines vs 972 closed output, plus 360 unmarked words, need a separate time-coded check. Seventeen first model cases and independent binary reread; 10 targeted and 720 quick PASS. [Table, method, limits](https://github.com/LAP87/OpenVRX-Core/blob/031bba053943ee04ce303ae75b5e701746169c97/docs/IQ_CAPTURE_2026-11-06.md). No receiver/FPGA/hardware measurements.

## Suggested plan

Add task 67 as a simulated receiver-boundary-C path: Python model of FM demod from 7+7-bit IQ at 40 MS/s on synthetic FM video (NTSC composite → FPV transmitter deviation → noise), measure sync lock and luma SNR vs C/N against 6-bit composite path, then Verilog with negative control. No hardware until board choice is resolved. Sequence proposed: Monday task 64 on board, then task 67 simulation before task 65 (color), since task 67 determines which path color should target.
