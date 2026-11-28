# Lessons from rx5808-pro-diversity and FENIX (2026-10-13)

Two open Arduino/ESP32 RX5808 diversity projects, both MIT-licensed. Their C++/Arduino/ESP32 code is not being incorporated; these findings inform tasks 13–15 in `docs/ARBETSPLAN_2026-10-12.md`.

- **sheaivey/rx5808-pro-diversity** (754 stars; last activity 2024-02): two RX5808 modules, RSSI via Arduino ADC, 4066 analog switch for composite video, OLED menu with auto scan, band scanner, RSSI graph, per-module RSSI min/max calibration, and last-channel persistence. Its `docs/rx5808-spi-mod.md` is the best SPI-mode description found and can be linked from BRINGUP.
- **JyeSmith/FENIX-rx5808-pro-diversity** (110 stars; last activity 2021-03): similar code on ESP32 in a goggle module with touchpad. Switches antennas line-by-line at 15 kHz using a TS5A3159 SPDT switch and RSSI sampled every line. It scans 72 channels, sweeps in 1 MHz increments across a peak to find the transmitter's true center, uses a 100 kΩ RSSI pulldown, and calibrates at first boot against a nearby 25 mW transmitter. It notes that an RX5808 variant with two extra solder tabs has a wider RSSI range and lower minimum.

Implications for OpenVRX:

1. Per-line switching before decoding works in practice (decoder tolerates it). This supports our post-decode, line-by-line pairing while avoiding switch transients and the need for equal receiver delay.
2. Field-rate RSSI (50–60 Hz) is sufficient for early mixer warnings, scanning, and logging: use an I2C ADC on rev A. Line-rate sampling needs at least 15–30 kSPS, so use an SPI ADC or FPGA with built-in ADC on rev B.
3. Calibrate and store RSSI separately for each receiver; uncalibrated values are not meaningful.
4. Auto-scan can be implemented without RSSI using decoder lock and per-channel noise counts.
