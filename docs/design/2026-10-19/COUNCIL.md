# OpenVRX: next product step and receiver choices

Design council, 2026-10-19. Owner priorities: better analog picture/reception for flight and an open receiver for HDMI, goggles and ground station. Tools are not a separate product track.

**Recommendation:** develop a compact HDMI flight puck with a replaceable RF section. A goggles/ground-station dock can reuse its core. Keep RX5808 as first reference without locking the product to RichWave. ESP32-C5 and Analog Devices offer real alternatives; no comparable test has shown either gives a better flight picture than RX5808.

Useful work remains without hardware: a clearer two-button interface and a defined receiver boundary. More full suites or RF simulations without real measurements are not the next product step.

![Product and UI concepts](CONCEPTS.png)

## Council scope and evidence

Three agent reviewers covered product/UX, roadmap and RF, coordinated by root. They gave independent positions and answered challenges about existing functions, truthful status, bandwidth, licensing and measurable picture improvement. Four advisory voices are reported. This is a new owner-requested council, not a rerun of earlier credit-stopped councils and not approval of their production fixes.

Revisions read/fetched: hub `5f7a7c54d67fabd47e7c11986c5d5b5bf33f3b00`, Core `8dff8d1b4d5f1987a23c3f332f730119fccbd909`, Puck `84a79d61c4ebb46981329be39fafcd7447c32150`. Puck's actual gitlink points to this Core. Historical primary checkouts were preserved. No tests, simulations, FPGA builds, installations, purchases or hardware actions were run; no manufacturer messages were sent. Automation remains paused.

The live plan reported 797 passing tests and a later successful M6 build with HDMI and VINTERP simultaneously. Those are incoming reports, not a new root-reviewed run in this council. Earlier placement stop on `bf05` source and accepted packages retain exact revisions and limitations. See [plan at reviewed revision](https://github.com/LAP87/OpenVRX/blob/5f7a7c54d67fabd47e7c11986c5d5b5bf33f3b00/docs/ARBETSPLAN.md) and [Core status](https://github.com/LAP87/OpenVRX-Core/blob/8dff8d1b4d5f1987a23c3f332f730119fccbd909/README.md).

## What remains open

| Question | Work without hardware | Requires real product/bench |
|---|---|---|
| Flight UI | Test clear button flows, channel hold, invalid RSSI and what settings mean | Readability, button access and OSD not distracting in flight |
| Save state and requested/applied setting | Specify UI acknowledgements. `flash_ready` means startup read completed, not latest change saved. | Flash/reboot/failure behavior; timer alone must never show `SAVED`. |
| Enclosed Rev A | Make OLED and RX5808 SPI accessible in sandwich; connector gap documented | Dimensions/fit, temperature, wiring, routing |
| Replaceable RF section | Define CVBS, load, power, control, RSSI/status per receiver profile; label unknowns | Electrical levels, interference, selectivity and picture tests for each module |
| VINTERP input boundary | Set supported range and behavior for malformed/oversized picture | No generic fault shown for normal 240/288-line fields. At 720-line input evidence covers at most 360 source rows; larger sources are separate. |
| Latest source acceptance | Reconcile changed sources against existing raw receipts before production change; reuse valid results | Only identified evidence gaps justify targeted runs. |

SCAN, cancel on any key, return to starting channel, RSSI calibration, flash settings and HDMI FULL/LTD already exist; do not reimplement them as new ideas. The live plan's open SCAN tie-score line is stale: later plan records the fix, and RTL retains starting channel on tie. Puck README says submodule pins `ff2efce`, but actual gitlink is `8dff8d1`; stale prose, not a bad gitlink. Thus plan's “nothing left without board” is too categorical. Small doc fixes can accompany next product change rather than a standalone documentation project.

Sources: [`puck_ui.v`](https://github.com/LAP87/OpenVRX-Core/blob/8dff8d1b4d5f1987a23c3f332f730119fccbd909/gateware/rtl/puck_ui.v), [M6 top](https://github.com/LAP87/OpenVRX-Core/blob/8dff8d1b4d5f1987a23c3f332f730119fccbd909/gateware/top/m6_puck_proto.v), [formal limits, item 7](https://github.com/LAP87/OpenVRX-Core/blob/8dff8d1b4d5f1987a23c3f332f730119fccbd909/gateware/formal/README.md), [Rev A layout open items](https://github.com/LAP87/OpenVRX-Puck/blob/84a79d61c4ebb46981329be39fafcd7447c32150/design/rev_a/LAYOUT.md).

## Product niches and physical design

1. **Compact analog HDMI flight puck:** two receiver paths, open video flow, simple preflight panel. Antenna connectors on free edge; HDMI/power with strain relief; protected buttons; stand or clip. Begin with one defined HDMI display setup and existing power source. Charging, DVR, digital HDMI input and 1080p/XR are not needed to evaluate the core product. HDMI connector does not imply USB-C video or compatibility with all goggles.
2. **Modular receiver dock, later goggles sidecar:** same video core with accessible replaceable RF module. Start on desk/stand; side mount only after choosing model, weight budget and connectors. Could give legacy CVBS modules an open display. A premium diversity module's single already-mixed CVBS output cannot replace two separate paths into OpenVRX mixer.

These are two forms of one platform, not two new mainboards. Usefulness/demand are hypotheses; no customer or competitor study was done. RF shielding, digital separation and airflow are goals, not measured picture gains.

## UI/UX improvements

- **Clean flight view:** channel/frequency and essential receiver status, short OSD after button press. Proposed manual `CH HOLD` prevents accidental channel change/SCAN; it is new, needs clear unlock and knows nothing about arming/actual flight. `LOCK` keeps meaning decoder lock.
- **Intentional preflight SCAN:** show search changes received channel; retain existing cancel/return. A locked channel does not prove correct pilot's VTX; user must inspect picture.
- **Truthful status:** separate RSSI, decoder lock, mixer use and picture metrics. Relative RSSI is not quality rating or range promise. Invalid/uncalibrated data is unknown. TV/VCR is decoder request, not display selection.
- **HDMI:** FULL/LTD exists in HDMI build. DVI ignores setting; show it unavailable. `SAVED`, save error and verified applied decoder setting require real signals; do not invent them in mockup.

Sketch uses four rows up to 21 characters and two buttons; values are examples. Proposal does not change defaults.

## Can RX5808 improve?

Potential routes must be tested against the same RF signal and picture criteria, not product dBm claims.

| Priority | Experiment | Risk |
|---:|---|---|
| 1 | Antenna/polarization/placement, pre-receiver loss and correct CVBS load | Directionality/body shadow may make stronger antenna worse in some directions. |
| 2 | Supply/decoupling/ground return and isolation from HDMI, FPGA, SDRAM, DC/DC | New grounds/shields can add interference; compare sources on/off. |
| 3 | Correct channel center and match actual FM deviation/video | M6 currently tunes both receivers together; independent AFC/calibrated frequency is not implemented. |
| 4 | RF filter and, if needed, LNA with level budget/bypass | Filter loss hurts weak signal; gain risks compression, blocking and intermodulation. More gain is not automatically better. |
| 5 | IF/filter redesign or new RF board | Too narrow filter harms color/detail/FM linearity; require documented module and measured limitation first. |

Current tuner writes synthesizer register 1 for both receivers. Source also stops repeated writes when either decoder locks because disturbance from writes has not been measured. Do not treat automatic in-flight retuning as a free software improvement. See [`rx5808_tune.v`](https://github.com/LAP87/OpenVRX-Core/blob/8dff8d1b4d5f1987a23c3f332f730119fccbd909/gateware/rtl/rx5808_tune.v).

After demodulation to CVBS, RF phase required for coherent combining is gone. OpenVRX line choice/blending can select between image faults, but is not RF-MRC and has no established general dB gain. A different chip does not fix poor power, antenna or self-interference automatically.

## Alternatives to RichWave

| Candidate | Evidence | Council view |
|---|---|---|
| **ESP32-C5 / C5VRX** | Espressif radio used by open project for analog FM → CVBS via resistor DAC | Most interesting compact research path. No comparable better flight picture/range shown. Radio modes, band coverage, CVBS load and license need separate gates. |
| **Analog Devices AD9361 / AD9364** | Receive to 6 GHz, bandwidth up to 56 MHz; digital IQ, not CVBS. AD9361 has two RX channels, AD9364 one. | Real non-RichWave chips, but need own FM/video chain and resource/power/latency budgets. New architecture, not RX5808 swap. |
| **ADL5380 + LO/ADC/DSP** | IQ demodulator covers 400 MHz–6 GHz | Possible building block; nearly all video receiver work remains. Lower priority. |
| **MM238RW / FS58R3MW and unknown modules** | Module name/interface does not identify shielded chip | Possible comparison target, not verified RichWave-free. |

Primary sources read 2026-10-19: [AD9361](https://www.analog.com/en/products/ad9361.html), [AD9364](https://www.analog.com/en/products/ad9364.html), [ADL5380](https://www.analog.com/en/products/adl5380.html), [Espressif C5 datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.html). Do not transfer AD9361's published 800 MHz NF example to 5.8 GHz. SDR board tuning range does not guarantee a good 5.8 GHz input network.

C5VRX reviewed revision `37fb77052d31f61c8a2fc8996bd72fc876a56c01` describes 40 MS/s IQ and 6-bit CVBS DAC, more controls than older research notes, and filter/profile ideas explicitly not board-tested. IQLaneFusion is not demonstrated to improve picture/range. See [pinned README](https://github.com/Twotoz/C5VRX/blob/37fb77052d31f61c8a2fc8996bd72fc876a56c01/README.md), [issue 201](https://github.com/Twotoz/C5VRX/issues/201).

C5VRX is GPL-3.0-only; current OpenVRX code policy does not allow GPL import. No code was copied. A separate receiver firmware delivering CVBS could be considered with an explicit licensing/distribution decision; council does not settle every case. [Pinned license](https://github.com/Twotoz/C5VRX/blob/37fb77052d31f61c8a2fc8996bd72fc876a56c01/LICENSE).

RichWave public list includes RTC6715 at 5.8 GHz. It does not establish that every better receiver uses it or that no alternatives exist. Premium products remain partly unidentified; a listing without EOL marker is not verified Active status. [RichWave list](https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8).

## Council decisions

| Proposal | Roadmap | Product/UX | RF | Root | Outcome |
|---|---|---|---|---|---|
| P1 Tools as standalone product | No | No | No | No | Drop per owner. |
| P2 Narrow flight UI prototype | Yes | Yes | Yes | Yes | First recommendation; reuse current functions. |
| P3 Receiver boundary/replaceable RF | Yes | Yes | Yes | Yes | Specify first; no guessed pins/levels. |
| P4 Optimize/compare RX5808 before replacement | Yes | Yes | Yes | Yes | Later bench test; fill actual gaps in existing sheets. |
| P5 Full non-RichWave SDR fork | Wait | Wait | Wait | Wait | Candidates are real; full development waits for unmet requirement. |
| P6 New RF/FPGA board immediately | No | No | No | No | Premature before baseline/interface. |

Four advisory voices actually submitted. “Yes” means agreement on scoped proposal, not production/circuit/hardware acceptance. Old council stops, defaults and ownership are unchanged.

## Next bounded work

**First: assessable flight UI.** Up to two hours, private prototype/spec with current 4×21 chars and OK/NEXT. Show channel selection, manual hold, SCAN/cancel, invalid calibration, DVI with inactive FULL/LTD and unknown save status. Intended `private/notes/puck_flight_ui_prototype/`. Complete when three real user tasks work and every status comes from an existing signal or clear new contract. Stop if it merely redraws clear behavior. No RTL/new test suite.

**Then: receiver boundary.** Up to 90 minutes for gaps in existing material; intended `private/notes/receiver_interface/`. Map RX5808 and one alternative for CVBS load/level, supply, shared/separate control, RSSI validity and tune/status. CVBS before decoder and BT.656 after decoder are distinct boundaries. Stop at unknown levels; invent no universal connector/BOM.

**Then bench comparison:** reuse current sheets and fill only gaps: same VTX/deviation, moving image, RF level, blocker, multipath, self-interference and end-to-end latency. Only then compare RX5808 optimization with C5/premium reference. No simulation replaces the test.

Oversized/invalid VINTERP inputs and C5 license/architecture get separate tasks only if product requirements arise. Council did not start this work. Recurring automation remains paused; package closes with report, votes and saved checkpoint.
