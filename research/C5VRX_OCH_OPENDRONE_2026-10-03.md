# C5VRX and OpenDrone (lead, 2026-10-03)

## C5VRX: ESP32-C5 as an analog 5.8 GHz receiver

[Twotoz/C5VRX](https://github.com/Twotoz/C5VRX) was GPL-3.0-only, had 169 stars, and was active when checked on 2026-10-03. The README and fusion, image-quality, range, and license documents were saved under `raw/c5vrx/`.

C5VRX uses a Seeed Studio XIAO ESP32-C5 (5 GHz Wi-Fi radio with RISC-V CPU). In MODEM_DIAG mode it reads raw radio I/Q at 40 MS/s, demodulates FM video with the chip's BitScrambler hardware, then outputs 6-bit CVBS at 20 MS/s through PARLIO TX and a resistor ladder (8.2 kΩ to 240 Ω, with a 470 pF filter). The CPU does no per-pixel processing. Features include 48 channels, PAL/NTSC detection, “Direct Gain V5” gain control, channel scan, and web flashing. The project reported a clean static and moving bench image. It said range limits, overload near a VTX, and long runs still needed testing.

Why it matters:

1. **A low-cost modern receiver alternative to the roughly 2014-era RX5808/RTC6715.** One XIAO per channel may expose I/Q amplitude, phase coherence, clipping, and gain over a serial interface—measurements unavailable from the RX5808 and potentially useful to the mixer beyond our snow metric.
2. **A digital-video research path that bypasses TVP5150.** ESP32-C5 already has 6-bit digital samples before its resistor DAC. Sending them in parallel to the FPGA could remove DAC → cable → TVP5150 → ADC. The FPGA would then need to implement CVBS sync separation and color demodulation; this is substantial work, and 6 bits offer less precision than the TVP's 9-bit path.
3. **Potential I/Q fusion before demodulation.** C5VRX's own fusion document says its CPU cannot combine multiple 40 MS/s demodulators in real time. Its present “fusion” monitors signal and selects gain. Two ESP32-C5 I/Q streams into an FPGA could permit I/Q-level combining as in diversity receivers, but that is a distinct research project beyond the line mixer.

Caveats: young, fast-changing firmware; an undocumented ESP32-C5 diagnostic mode that may change with ESP-IDF; 6-bit DAC; bench-only evidence; and no range comparison against RX5808/RTC6715. A cheap experiment is one XIAO and a few resistors: flash C5VRX, connect CVBS to a Puck video input, and compare it directly with RX5808 on the same channel using the snow meter and mixer.

## OpenDrone

A Discord screenshot showed an open drone hardware community with channels for FC, AIO, ESC, RX, VTX, digital VTX, GPS, frames, KiCad libraries, and software (Betaflight, AM32, ExpressLRS). PRs for OpenFC-Lite/-Mini showed a move to CERN-OHL-S v2, a strongly reciprocal open-hardware license; a developer offered support to people designing improved flight controllers.

For this project it could be a place to present the Puck/decoder board and request KiCad design review, if the owner chooses. The owner said licensing does not matter for private use. If OpenDrone KiCad files are used in work later shared or sold, CERN-OHL-S applies to those derived hardware portions; C5VRX software was GPL-3.0. Current project decision 3 later rules out GPL code as a code source.
