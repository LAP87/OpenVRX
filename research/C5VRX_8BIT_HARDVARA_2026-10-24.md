# ESP32-C5 hardware for an 8-bit digital C5VRX path (2026-10-24)

The owner asked whether C5VRX could be a realistic receiver now that RX5808 is hard to source. C5VRX's author has mentioned that an 8-bit output would improve resolution. XIAO ESP32-C5 has almost no free pins; this note assesses alternate hardware and firmware cost. No vendors/prices, per decision 4.

## Pin budget

C5VRX-5 on XIAO uses 14 of 15 accessible GPIOs: eight IQ-loop pins (diagnostic bus from Wi-Fi IC into PARLIO RX: GPIO 1, 0, 25, 7, 10, 5, 3, 4) and six video pins (PARLIO TX, GPIO 23, 24, 11, 12, 8, 9 = D4–D9). PARLIO TX is set for eight lanes, but lanes 6/7 have no pins. The final pad, MTMS/GPIO2, carries sample clock.

| Need | Pins | Reason |
|---|---:|---|
| Current IQ loop (4+4 bits) | 8 | Required by current demodulator |
| Wider IQ loop (5+5 or 6+6) | 10–12 | Author's own future item (`AGENTS.md`: “Wider I5/Q5 or I6/Q6”); current demodulator noise floor is the real limit |
| 8-bit video bus | 8 | Luma and color-subcarrier resolution |
| Sample clock out | 1 | Digital path, tasks 63–64 |
| UART status | 1 | Useful, optional |

Total: 18 with current IQ; 20–22 with wider IQ.

## ESP32-C5 module pins and candidate boards

Espressif ESP32-C5-WROOM-1/-1U datasheet v1.3 (2026-09-03) exposes 22 GPIO (0–15, 23–28). GPIO13/14 are USB console/flashing; GPIO15 is PSRAM chip-select on PSRAM variants. That leaves 19 free pins with PSRAM or 20 without. Strapping pins are 26–28 (boot), 25 and 3 (SDIO edges), 7 (JTAG source), and 2 (MTMS). They can be outputs after boot if reset levels are respected; C5VRX already uses 25, 7, 3, 4, 5 this way. On the FPGA side they are inputs, which do not drive during ESP reset. WROOM-1U has an antenna connector compatible with U.FL, I-PEX MHF I, and Amphenol AMC, with ANT1 active. WROOM-1 uses a PCB antenna for 2.4/5 GHz; 5.8 GHz performance is unknown. Radio is the same as XIAO (same IC, no external LNA); only pin budget improves.

| Board | GPIO available | Antenna | Assessment |
|---|---|---|---|
| Seeed XIAO ESP32-C5 (current) | 11 edge + 4 rear JTAG pads | U.FL | Fully allocated; 6-bit video and clock on MTMS are the limit ([pin map](https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/)) |
| WROOM-1U on custom board | 22 (GPIO15 only without PSRAM) | Connector, U.FL-compatible | Rev B candidate: two modules for diversity, buses directly to FPGA; firmware needs board pin table |
| WROOM-1 on custom board | 22 | PCB antenna | Similar but 5.8 GHz performance unknown; not recommended for FPV |
| ESP32-C5-DevKitC-1 | All except flash bus, on headers | Sold with WROOM-1 PCB antenna; 1U version unconfirmed | Bench board for pin-table and 8-bit trial before rev B. J1/J3 changed after manufacturing number PW-2025-04-0446; check label. [Guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html) |
| ESP32-C5-MINI series | Offered by Espressif | 1U connector variant exists | Pinout not checked here |

The budget fits: current IQ (8) + video (8) + clock (1) + UART (1) = 18 of 19 pins. Wider IQ (10) + 8-bit video + clock = 19, no UART. This only works on a carrier that exposes all module pins.

## Firmware and project implications

C5VRX-5 hardcodes pin assignments in `main/transport.c` (`s_dac_gpio`) and `main/rf.c` (`s_iq_pins`). Earlier C5VRX-3 used Kconfig pin tables (`legacy/c5vrx3/main/board_config.h`) and had `CONFIG_C5VRX_DAC_BITS == 8`; a board configuration is a moderate change with precedent in the author's own tree. The key question is whether the current demodulator output table contains meaningful 8-bit data, so lanes 6/7 would carry information when wired; this was raised in the GitHub issue. Wider IQ is the author's development path; our contribution is to avoid constraining pins.

Possible rev B: two ESP32-C5-WROOM-1U modules + FPGA + HDMI. No RX5808 or TVP5150; each module outputs 8-bit video plus clock directly to FPGA, for 18 input signals total across two channels, matching today's two TVP decoders. Keep TVP path as an option for analog modules, but it need not drive the board. Reception quality would be C5VRX/author's work; OpenVRX handles sync, color, mixing, and output, measured on our rig. Provide 3.3 V supply sized for Wi-Fi radio current peaks.

Open decisions: owner to choose the rev B direction (task 66) and whether to put a DevKitC-1 on the bench for pin-table tests; C5VRX author to answer whether 8-bit output data is available, add board config in C5VRX-5, and assess interest in module variant.
