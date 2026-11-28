# Component and research register

This snapshot records 313 parts, projects and interfaces as of October 8, 2026. All 114 placements in the Puck rev A bill of materials are accounted for, including test points, mounting holes and do-not-populate items.

The receiver design runs from RX5808/RTC6715 through TVP5150AM1 to the GW2AR-18 FPGA and DVI/HDMI. The rev A BOM covers the decoder board. The FPGA, receivers and OLED are external. “Core target” describes the gateware design, “BOM rev A” identifies schematic placements, and “in development” identifies tools or interfaces in use. Physical test results are recorded in the [bench notes](../../docs/BENCH.md).

### Inventory on October 8

The owner had an unopened Eachine Moneagle and an analog camera/VTX package labelled `S2-OSD`. Its leaflet says `5.8G 40CH AIO FPV CAMERA`. The board revision, chip markings, leaflet specifications and pinout still needed checking. The Tang Nano 20K was due October 9. Unreported ownership is recorded separately. `design_qty` counts schematic placements.

### Updating the register

Edit [components.csv](components.csv) and [sources.csv](sources.csv), then run `python3 research/komponentregister/render.py` from the hub. Use `--check` to validate the CSVs against this view. Check names, part numbers and aliases before assigning a new ID. Reuse the existing ID for new evidence. IDs beginning C identify hardware, B generic BOM groups, P projects and tools, and I interfaces. Aliases can denote related parts with different pinouts or footprints.

Keep the original source date, revision and hash. Cite inventory changes to the owner, BOM changes to an export, and hardware results to a measurement. Map each reference designator once, verify quantities and footprints, and recheck lifecycle before ordering. Lifecycle checks do not establish availability.

OpenOSD-X and OpenPixelOSD draw graphics onto analog video before reception. Testing them in Core means checking those pixels through decoding, mixing and scaling. Rendering MSP DisplayPort commands in Core would need a separate data path (SRC23–24). Parts listed for a future analog transmitter are research candidates outside the decoder BOM.

## Index

| Group | Records |
|---|---:|
| Core and bench hardware | 11 |
| Puck rev A BOM | 30 |
| Alternative video decoders | 29 |
| FPGA, memory and video output | 22 |
| RF and measurement | 20 |
| Power, control and single-board computers | 22 |
| Video transmitter candidates | 8 |
| Other parts in OpenVTX research | 50 |
| Transmitter-side OSD hardware | 7 |
| Comparison products and reference hardware | 67 |
| Projects and tools | 31 |
| Interfaces and signals | 16 |

## Core and bench hardware

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C001 | Tang Nano 20K | fpga_devboard / development_board | Core target; Ordered | Board on order, delivery expected October 9. Revision unknown on October 8. [SRC02], [SRC03], SRC20, SRC28 |
| C002 | GW2AR-18 (GW2AR-LV18QN88C8/I7 (designation in concept notes);GW2AR (family name)) | fpga / ic | Core target | Target FPGA family on the Tang Nano 20K. [SRC02], [SRC06] |
| C003 | TVP5150AM1 | video_decoder / ic | Core target | Core controls this decoder family. The exact rev A part number has its own BOM record. [SRC02], [SRC04], [SRC05] |
| C004 | RX5808 | analog_receiver / module | Core target | Two modules are planned. Core implements SPI control. [SRC02], [SRC03], [SRC11] |
| C005 | RTC6715 | rf_receiver / ic | Core target | Basis of the RX5808 controller. Check the chip marking on the actual module. [SRC11] |
| C006 | SSD1306 | oled_controller / ic | Core target | Core drives a 128×32 I²C OLED. [SRC02], [SRC03] |
| C007 | Eachine Moneagle | fpv_monitor / complete_product | Reference; On hand | Owner has the unopened unit. Its revision and fitted chips are unknown. [SRC15], SRC20 |
| C008 | Analog camera with VTX, model unknown | analog_camera_vtx / module | Planned; On hand | Received October 8. Box: “S2-OSD”. Leaflet: “5.8G 40CH AIO FPV CAMERA”. The PCB and model are unidentified. The leaflet claims 5.8 GHz, 25 mW, 40 A/B/E/F/R channels, NTSC/PAL, 800 TVL and 1/4-inch CMOS. Its wiring note gives 1S/3.7–5 V and its specification table gives 3–5.5 V. Listed wire colours: red positive, black GND, yellow camera OUT to FC video IN, white FC video OUT to VTX IN. Standalone loop, pinout and supply limits await verification. SRC20, SRC28 |
| C009 | TVP5150AM1 breakout module | video_decoder_module / module | Planned | External breakout used for bring-up. Rev A is a separate decoder board. [SRC02], [SRC03] |
| C010 | OLED 128×32 with SSD1306 | ui_display / module | Planned | OLED module for the M6 menu. Its controller has a separate record. [SRC02], [SRC03] |
| C011 | EM638325-6 | sdram / ic | Reference | SDRAM model uses these datasheet timings. Confirm which memory is packaged with the GW2AR. [SRC02] |

## Puck rev A BOM

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| B001 | Capacitor, 0.1u | capacitor / generic_part | BOM rev A | Qty 12 (C8 C10 C12 C13 C19 C20 C23 C25 C27 C28 C34 C35). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B002 | Capacitor, 10u | capacitor / generic_part | BOM rev A | Qty 6 (C2 C3 C5 C7 C17 C32). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B003 | Capacitor, 1n C0G | capacitor / generic_part | BOM rev A | Qty 2 (C18 C33). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B004 | Capacitor, 1u | capacitor / generic_part | BOM rev A | Qty 10 (C4 C6 C9 C14 C15 C16 C24 C29 C30 C31). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B005 | Capacitor, 22u | capacitor / generic_part | BOM rev A | Qty 1 (C1). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B006 | Capacitor, 33p C0G | capacitor / generic_part | BOM rev A | Qty 4 (C21 C22 C36 C37). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B007 | Capacitor, 4.7u | capacitor / generic_part | BOM rev A | Qty 2 (C11 C26). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B008 | 1×20 pin header, PinHeader_1x20 | connector / generic_part | BOM rev A | Qty 2 (J2 J3). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| C012 | ESD9B5.0ST5G | esd_protection / discrete | BOM rev A; Reported active 2026-10-04 | Qty 2 (D1 D2). ESD protection for the two analog inputs. [SRC04], [SRC05], [SRC26] |
| B009 | PTC fuse, 0.75A hold PTC | ptc_fuse / generic_part | BOM rev A | Qty 2 (F1 F2). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| C013 | BLM18KG601SN1D | ferrite_bead / discrete | BOM rev A; Reported active 2026-10-04 | Qty 4 (FB1 FB2 FB3 FB4). Ferrite beads on supply rails. [SRC04], [SRC05], [SRC26] |
| B010 | Solder jumper, SolderJumper_2_Bridged | solder_jumper / generic_part | BOM rev A | Qty 1 (JP2). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B011 | Solder jumper, SolderJumper_2_Open | solder_jumper / generic_part | BOM rev A | Qty 1 (JP1). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B012 | Anti-alias filter inductor, 0.47uH | inductor / generic_part | BOM rev A | Qty 2 (L1 L2). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| C014 | AP2112K-1.8TRG1 | ldo_regulator / ic | BOM rev A; Reported active 2026-10-04 | Qty 2 (U2 U3). Separate analog and digital 1.8 V rails. [SRC04], [SRC05], [SRC26] |
| C015 | AP7361C-33E-13 | ldo_regulator / ic | BOM rev A; Reported active 2026-10-04 | Qty 1 (U1). Rev A 3.3 V supply. [SRC04], [SRC05], [SRC26] |
| B013 | M2 mounting hole, MountingHole_M2 | mounting_hole / generic_part | BOM rev A | Qty 4 (H1 H2 H3 H4). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B014 | 5 V supply connector, PWR_IN | connector / generic_part | BOM rev A | Qty 1 (J1). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B015 | Resistor, 100k | resistor / generic_part | BOM rev A | Qty 2 (R6 R22). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B016 | Resistor, 10k | resistor / generic_part | BOM rev A | Qty 6 (R7 R8 R17 R23 R24 R33). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B017 | Resistor, 33 | resistor / generic_part | BOM rev A | Qty 18 (R9 R10 R11 R12 R13 R14 R15 R16 R19 R25 R26 R27 R28 R29 R30 R31 R32 R35). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B018 | Resistor, 37.4 | resistor / generic_part | BOM rev A | Qty 4 (R4 R5 R20 R21). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B019 | Resistor, 4.7k | resistor / generic_part | BOM rev A | Qty 3 (R1 R2 R3). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B020 | Resistor, DNP 10k | resistor / generic_part | BOM DNP | Qty 2 (R18 R34). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B021 | Test point, TestPoint | test_point / generic_part | BOM rev A | Qty 12 (TP1 TP2 TP3 TP4 TP5 TP6 TP8 TP9 TP10 TP11 TP12 TP13). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B022 | Test point, TestPoint_GND | test_point / generic_part | BOM rev A | Qty 2 (TP7 TP14). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| C016 | TVP5150AM1IPBSR | video_decoder / ic | BOM rev A; Active 2026-10-06 | Qty 2 (U4 U5). Industrial grade, −40 to +85 °C, fitted at U4 and U5. See the TVP5150AM1 family record for Core. [SRC04], [SRC05], [SRC26], [Manufacturer/source](https://www.ti.com/quality-reliability-packaging-download/es-mx/report?opn=TVP5150AM1IPBSR) |
| B023 | Receiver A connector, VIDEO_IN_A | connector / generic_part | BOM rev A | Qty 1 (J4). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| B024 | Receiver B connector, VIDEO_IN_B | connector / generic_part | BOM rev A | Qty 1 (J5). Generic schematic/BOM item. Manufacturer part number remains open. [SRC04], [SRC26] |
| C017 | X32251431818MSB4SI | crystal / discrete | BOM rev A | Qty 2 (Y1 Y2). 14.31818 MHz, one crystal per decoder. Formal manufacturer lifecycle status is unknown. [SRC04], [SRC05], [SRC26], [Manufacturer/source](https://www.yxcxtal.com/product/ysx321sl.html) |

## Alternative video decoders

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C018 | TVP5150AM1PBSR | video_decoder / ic | Reference; Reported active 2026-10-04 | Commercial variant in earlier notes. The BOM specifies IPBSR. [SRC05], [SRC08] |
| C019 | TVP5150AM1PBS | video_decoder / ic | Reference | Separate historical order code. PBSR and IPBSR have different order codes. [SRC08] |
| C020 | TVP5150 | video_decoder / ic | Unselected; Reported NRND 2026-09-30 | Original device. AM1 has a separate part number. [SRC08] |
| C021 | TVP5151 | video_decoder / ic | Research; Reported active 2026-10-05 | Alternative decoder outside the rev A BOM. [SRC08], [SRC09] |
| C022 | TVP5156 | video_decoder / ic | Research | Alternative decoder outside the rev A BOM. [SRC08], [SRC09] |
| C023 | ADV7180 (ADV7180BCPZ;ADV718x (family name)) | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7180.html) |
| C024 | ADV7181 | video_decoder / ic | Research | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7181.html) |
| C025 | ADV7181B | video_decoder / ic | Research | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7181b.html) |
| C026 | ADV7182 | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7182.html) |
| C027 | ADV7182A (ADV7182AWBCPZ-RL) | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7182a.html) |
| C028 | ADV7280 (ADV7280BCPZ;ADV728x (family name)) | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7280.html) |
| C029 | ADV7280A | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7280a.html) |
| C030 | ADV7282 | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7282.html) |
| C031 | ADV7282A | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7282a.html) |
| C032 | ADV7282-M (ADV7282M) | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder candidate. ADV7282-M uses CSI/MIPI. The parallel candidates use BT.656. [SRC08], [SRC09] |
| C033 | ADV7283 | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7283.html) |
| C034 | MAX9526 | video_decoder / ic | Research; Reported NRND 2026-10-05 | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/max9526.html) |
| C035 | ADV7842 | video_decoder / ic | Research | Decoder from earlier research. Rev A uses another part. [SRC08], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/adv7842.html) |
| C036 | TW9900 (TW99xx (family name)) | video_decoder / ic | Research; Reported active 2026-10-05 | Parallel decoder candidate awaiting a local FPV test. [SRC09], [SRC10] |
| C037 | TW9990 | video_decoder / ic | Research; Reported active 2026-10-05 | Parallel decoder candidate awaiting a local FPV test. [SRC09], [SRC10] |
| C038 | TW9910 | video_decoder / ic | Research; Reported active 2026-10-05 | Parallel decoder candidate awaiting a local FPV test. [SRC09], [SRC10] |
| C039 | TW9912 | video_decoder / ic | Research; Reported active 2026-10-05 | Parallel decoder candidate awaiting a local FPV test. [SRC09], [SRC10] |
| C040 | ISL79987 | video_decoder / ic | Research; Reported active 2026-10-05 | Multichannel alternative with different bus and line timing. [SRC09], [SRC10] |
| C041 | ISL79988 | video_decoder / ic | Research; Reported active 2026-10-05 | Multichannel alternative with different bus and line timing. [SRC09], [SRC10] |
| C042 | TW2864 (TW286x (family name)) | video_decoder / ic | Research | Multichannel alternative with different bus and line timing. [SRC09], [SRC10] |
| C043 | TW2866 | video_decoder / ic | Research | Multichannel alternative with different bus and line timing. [SRC09], [SRC10] |
| C044 | GM7150BC | video_decoder / ic | Research | Candidate name only. Verify documentation and compatibility. [SRC09], [SRC10] |
| C045 | TP9950 | video_decoder / ic | Research | Candidate name only. Verify documentation and compatibility. [SRC09], [SRC10] |
| C046 | TP2825 | video_decoder / ic | Research | Candidate name only. Verify documentation and compatibility. [SRC09], [SRC10] |

## FPGA, memory and video output

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C047 | GW5A-25 (GW5A-LV25LQ144;GW5A-LV25MG121N;GW5A (family name)) | fpga / ic | Research | Candidate for a future FPGA port and direct 1080p output. [SRC10], [SRC12] |
| C048 | Tang Primer 25K | fpga_devboard / development_board | Research | Alternative development board. No order reported. [SRC10] |
| C049 | W9825G6KH-6 (W9825G6KH) | sdram / ic | Research | External SDRAM candidate for GW5A. [SRC10] |
| C050 | XC7A35T (Artix-7) | fpga / ic | Research | FPGA from an earlier scaler reference. A port is undecided. [SRC08] |
| C051 | ADV7513 | hdmi_transmitter / ic | Research | Documented external HDMI transmitter candidate. [SRC10], [SRC12] |
| C052 | TFP410 | dvi_transmitter / ic | Research | Fallback DVI transmitter with a different interface from BT.1120. [SRC12] |
| C053 | LT8618SXB (LT8618SX (family name)) | hdmi_transmitter / ic | Research | Earlier 1080p concept. The provenance of its initialization sequence is unresolved. The public Core omits the controller. [SRC06], [SRC12] |
| C054 | IT66121FN (IT66121) | hdmi_transmitter / ic | Research | Alternative with a Linux driver. Local integration is pending. [SRC10], [SRC12] |
| C055 | IT6610 | hdmi_transmitter / ic | Research | Related device in the Linux driver. Check compatibility separately. [SRC12] |
| C056 | IT66122 | hdmi_transmitter / ic | Research | Related device in the Linux driver. Check compatibility separately. [SRC12] |
| C057 | SiI9022A | hdmi_transmitter / ic | Research | Manufacturer status unverified in the cited material. [SRC12] |
| C058 | TDA19988 | hdmi_transmitter / ic | Research | Historical option. The cited note reports discontinuation. [SRC12] |
| C059 | CH7035 | video_bridge / ic | Research | Candidate name only. Confirm its function and documentation. [SRC12] |
| C060 | LT6711A | hdmi_dp_bridge / ic | Research | HDMI to DisplayPort/USB-C bridge. Check firmware and usage rights. [SRC12] |
| C061 | ANX7688 | hdmi_dp_bridge / ic | Research | Bridge candidate that requires firmware. [SRC12] |
| C062 | Si5351A (Si5351 (family name)) | clock_generator / ic | Research | Clock generator in the scaler references. Core has no implementation. [SRC12] |
| C063 | ECX334 | micro_oled / display | Research | Panel reference. Select the driver board, interface and optics separately. [SRC10] |
| C064 | ECX335S (ECX335 (family name)) | micro_oled / display | Research | Panel candidate for custom goggles. Optics have yet to be tested. [SRC10] |
| C065 | PMOD DVI | dvi_module / module | Research | Module concept for a Tang Primer test. Exact model unknown. [SRC10] |
| C066 | HDMI to USB-C adapter (Guermok (brand named in the XR note)) | hdmi_dp_bridge / module | Research | XR adapter candidate. Check signal direction, power and EDID on the selected model. [SRC14], [SRC12] |
| C067 | CVBS to HDMI converter | video_converter / module | Research | Off-the-shelf comparison path. Exact model and measured latency unknown. [SRC10], [SRC14] |
| C239 | GW2A-18 | fpga / ic | Reference | FPGA family in CVBS2HDMI. Core targets GW2AR-18. A port is undecided. [SRC09], [SRC16] |

## RF and measurement

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C068 | TLV3201 | comparator / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.ti.com/product/TLV3201) |
| C069 | ADC124S021 | adc / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.ti.com/product/ADC124S021) |
| C070 | OPA356 | video_opamp / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.ti.com/product/OPA356) |
| C071 | LMH1980 | sync_separator / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.ti.com/product/LMH1980) |
| C072 | LMH1981 | sync_separator / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [SRC09], [Manufacturer/source](https://www.ti.com/product/LMH1981) |
| C073 | AD8307 | log_detector / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.analog.com/en/products/ad8307.html) |
| C074 | AD9280 | adc / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [SRC09], [Manufacturer/source](https://www.analog.com/en/products/ad9280.html) |
| C075 | QPL9503 | rf_lna / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.qorvo.com/products/p/QPL9503) |
| C076 | HMC717A | rf_lna / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.analog.com/en/products/hmc717a.html) |
| C077 | LT3045 | ldo_regulator / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.analog.com/en/products/lt3045.html) |
| C078 | TA0421A | saw_filter / discrete | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11], [Manufacturer/source](https://www.taisaw.com/assets/PDF/TA0421A%20_Rev.2.0_.pdf) |
| C079 | TEA6101 | antenna_diversity / ic | Research | Receiver, RF or supply-filtering candidate for evaluation outside the rev A BOM. [SRC11] |
| C080 | NDF4010 | saw_filter / module | Reference | Filter marking in an external RC832 report. Manufacturer and datasheet unknown. [SRC11] |
| C081 | HDF429 | saw_filter / module | Reference | Filter marking in an external RX5808 report. Verify on the actual modules. [SRC11] |
| C082 | MM208R V1.3 (RX5808 module revision (external report)) | analog_receiver / module | Reference | External module reference. Local ownership unconfirmed. [SRC11] |
| C083 | MM238R | analog_receiver / module | Reference | A forum report identifies this module in RapidFire. [SRC11] |
| C084 | LLAMRX58DA | analog_receiver / module | Reference | LongLink two-channel receiver in the RF study. [SRC11] |
| C085 | Divimath SMA band-pass filter 5–6 GHz | rf_bandpass / module | Reference | Off-the-shelf filter reference. Measure out-of-band attenuation. [SRC18] |
| C086 | LiteVNA | vna / measurement_tool | Reference | Instrument reference. Check model, frequency range and calibration. [SRC07] |
| C087 | tinySA Ultra | spectrum_analyzer / measurement_tool | Reference | Instrument named by OpenVTX. Verify useful range and suitability. [SRC25] |

## Power, control and single-board computers

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C088 | ESP32-C5 | wireless_mcu / ic | Research | C5VRX radio experiment. Receiver substitution awaits validation. [SRC17], [SRC11] |
| C089 | XIAO ESP32-C5 | wireless_devboard / development_board | Research | Development board for the C5VRX experiment. [SRC17] |
| C090 | ESP32 | wireless_mcu / ic | Research | Family name in backpack/UI references. Exact variant unknown. [SRC07], [SRC08] |
| C091 | ESP32-C3 | wireless_mcu / ic | Research | Backpack/configuration candidate. [SRC07] |
| C092 | BQ25792 | battery_charger / ic | Research | Charger candidate. The concept includes separate PD control. [SRC07] |
| C093 | IP2368 | bidirectional_power / ic | Research | Bidirectional USB-C power candidate. Confirm variant and battery configuration. [SRC07] |
| C094 | IP2368 module | bidirectional_power / module | Research | Off-the-shelf module option. Boards with the same IC can be configured differently. [SRC07] |
| C095 | AMS1117 | ldo_regulator / ic | Research | Pin-order reference used in the schematic. AP7361C has a different pinout. [SRC26] |
| C096 | MS2107 | usb_video_capture / ic | Research | USB capture IC used by rx5808_x2_otg. [SRC08] |
| C097 | CH32X035 | mcu / ic | Research | MCU used by rx5808_x2_otg. [SRC08] |
| C098 | T113-S3 | soc / ic | Research | Separate single-board computer experiment with analog video. [SRC08] |
| C099 | MangoPi MQ-Dual | sbc / development_board | Research | Board reference for the T113-S3 experiment. [SRC08] |
| C100 | T507 | soc / ic | Research | Earlier SBC candidate. Available evidence does not establish analog input support. [SRC08] |
| C101 | T507-H | soc / ic | Research | Separate variant in the earlier SBC study. [SRC08] |
| C102 | RK3588 | soc / ic | Research | HDMI/SBC reference. Latency has not been measured locally. [SRC08] |
| C103 | Orange Pi 5 Plus | sbc / development_board | Research | RK3588 board from the earlier comparison. [SRC08] |
| C104 | IMX477 | image_sensor / ic | Research | Camera sensor in an external Raspberry Pi latency comparison. [SRC08] |
| C105 | 18650 cell | battery_cell / generic_part | Research | Cell format for the 2S concept. Chemistry and exact model unknown. [SRC07] |
| C106 | 21700 cell | battery_cell / generic_part | Research | Alternative cell format for the 2S concept. Exact model unknown. [SRC07] |
| C107 | 2S BMS | battery_protection / module | Research | The battery concept requires a protection module. Part selection is open. [SRC07] |
| C108 | SPI flash | configuration_memory / generic_part | Research | Possible future custom FPGA board. Exact order code undecided. [SRC06] |
| C240 | A20 | soc / ic | Reference | SoC in sunxi-tv-decoder. OpenVRX did not select this earlier SBC option. [SRC08] |

## Video transmitter candidates

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C109 | LMX2571 | rf_pll_vco / ic | Research; Active 2026-10-06 | PLL/synthesizer with FSK/FM capability, specified for 10–1344 MHz output. CVBS bandwidth and the complete 5.8 GHz chain are unverified. SRC21, [SRC25], [Manufacturer/source](https://www.ti.com/product/LMX2571) |
| C110 | LMX2572 (LMX2572RHAR) | rf_pll_vco / ic | Research; Active 2026-10-06 | PLL with integrated VCO, up to 6.4 GHz. Proposed video modulation is unverified. SRC21, [SRC25], [Manufacturer/source](https://www.ti.com/product/LMX2572) |
| C111 | HMC431 (HMC431LP4;HMC431LP4E) | rf_vco / ic | Research; Recommended for New Designs 2026-10-06 | Buffered VCO, 5.5–6.1 GHz. Variant and suitability remain open. SRC21, [SRC25], [Manufacturer/source](https://www.analog.com/en/products/hmc431.html) |
| C112 | HMC358 (HMC358MS8G;HMC358MS8GE) | rf_vco / ic | Research; Recommended for New Designs 2026-10-06 | Buffered VCO, 5.8–6.8 GHz. Channels below 5.8 GHz require a separate coverage check. SRC21, [SRC25], [Manufacturer/source](https://www.analog.com/en/products/hmc358.html) |
| C113 | HMC515 (HMC515LP5;HMC515LP5E) | rf_vco / ic | Research; Recommended for New Designs 2026-10-06 | 11.5–12.5 GHz VCO with a 5.75–6.25 GHz divide-by-two output. SRC21, [SRC25], [Manufacturer/source](https://www.analog.com/en/products/hmc515.html) |
| C114 | SBB5082S | rf_gain_block / ic | Research; Discontinued 2026-10-06 | 50–6000 MHz gain block. Discord described it as a PA. Qorvo lists it as a gain block discontinued on 2017-02-27. Successor undecided. SRC21, [SRC25], [Manufacturer/source](https://www.qorvo.com/products/p/SBB5082S) |
| C115 | MAX2871 (MAX2871ETJ+T) | rf_pll_vco / ic | Research; Production 2026-10-06 | PLL with integrated VCOs. CVBS injection on TUNE is an unverified proposal from OpenVTX. SRC22, [SRC25], [Manufacturer/source](https://www.analog.com/en/products/max2871.html) |
| C116 | RTC6705 (RTC6705A (separate variant)) | analog_rf_transmitter / ic | Research | Earlier analog VTX IC investigated for replacement by OpenVTX. RTC6715 is the receiver IC. SRC22, [SRC25] |

## Other parts in OpenVTX research

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C117 | MAX2870 (MAX2870ETJ+T) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C118 | LMX2582 (LMX2582RHAR) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C119 | ADF4355 (ADF4355BCPZ) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C120 | ADF4356 | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C121 | ADF4371 | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C122 | HMC833 (HMC833LP6GE) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C123 | ADF4351 (ADF4351BCPZ;ADF4351BCPZ-RL7) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C124 | ADF4350 (ADF4350BCPZ-RL7) | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C125 | LMX2487 (LMX2487SQ) | rf_pll / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C126 | LMX2326 | rf_pll / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C127 | ADF4113 | rf_pll / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C128 | STW81200T | rf_pll_vco / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C129 | HMC433E | rf_prescaler / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C130 | HMC575 | rf_frequency_doubler / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C131 | MB15E03SL (MB15E03 (family name)) | rf_pll / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C132 | YSGM556006 | rf_vco_module / module | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C133 | YSGMTC5800 | rf_vco_module / module | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C134 | YSGM515906 | rf_vco_module / module | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C135 | BFP840 | rf_transistor / discrete | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C136 | BFR193 | rf_transistor / discrete | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C137 | SMV varactor | rf_varactor / generic_part | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C138 | CY2-143+ | rf_frequency_doubler / module | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C139 | TRF37A73IDSGR (TRF37A73) | rf_gain_block / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C140 | TRF37C73IDSGT (TRF37C73) | rf_gain_block / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C141 | GRF2505 | rf_lna_driver / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C142 | QPL9547 (QPL9547TR7) | rf_gain_block / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C143 | QPA9501 (QPA9501TR13) | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C144 | SKY65017-70LF | rf_gain_block / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C145 | SKY85712-21 | rf_frontend / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C146 | SKY85405-11 | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C147 | SKY85717-11 | rf_frontend / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C148 | SKY85743-21 | rf_frontend / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C149 | SKY85747-11 | rf_frontend / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C150 | SE5004L-R | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C151 | RFPA5542 | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C152 | SKY65135 | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C153 | SE2623L | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C154 | RTC76401 | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C155 | RTC76402S | rf_pa / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C156 | RFBPF1608060K98Q1C | rf_bandpass / discrete | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C157 | 5515BP15B200 | rf_bandpass / discrete | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C158 | 5515BP15B0725001E | rf_bandpass / discrete | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C159 | RT9080 (RT9080-class (source designation)) | ldo_regulator / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C160 | RTC6701 | analog_rf_transmitter / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C161 | RTC6711 | rf_receiver / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C162 | RTC6712 | rf_receiver / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C163 | RTC67033 | analog_rf_ic / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C164 | RTC67133 | rf_receiver / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC11], [SRC25] |
| C165 | RTC6706S | analog_rf_ic / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC25] |
| C166 | RTC6716S | rf_receiver / ic | Reference | Name and classification from external research. Design fit and current manufacturer status remain unverified. [SRC11], [SRC25] |

## Transmitter-side OSD hardware

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C167 | STM32G431 (STM32G431KBT;STM32G431CBUx) | osd_mcu / ic | Research | Analog OSD MCU family. OpenOSD-X names STM32G431KBT and OpenPixelOSD names STM32G431CBUx. [SRC23], [SRC24] |
| C168 | STM32G474 | osd_mcu / ic | Research | OpenPixelOSD uses a G474 and external crystal for colour. Local integration is pending. [SRC24] |
| C169 | STM32G473 | osd_mcu / ic | Research | Alternative MCU listed for development in the OpenOSD-X README. [SRC23] |
| C170 | MAX7456 | analog_osd_ic / ic | Research | Conventional analog OSD IC used as the OpenOSD-X SD-mode comparison. [SRC23] |
| C171 | ST Nucleo STM32G4 | mcu_devboard / development_board | Research | Board family for OSD bench tests. Exact board unknown. [SRC23] |
| C172 | WeAct STM32G4 board | mcu_devboard / development_board | Research | Development board reference. Exact model unknown. [SRC23] |
| C173 | ST-LINK | debug_probe / measurement_tool | Research | Programming tool mentioned by OpenOSD-X. Exact version unknown. [SRC23] |

## Comparison products and reference hardware

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| C174 | Skyzone SteadyView X ground station | analog_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC19] |
| C175 | Skyzone SteadyView X STVX module | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13] |
| C176 | Skyzone SteadyView V3.3 OEM | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13] |
| C177 | SpeedyBee 5.8GHz Goggles Receiver | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC19] |
| C178 | TBS Fusion | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC11] |
| C179 | ImmersionRC RapidFire | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC11] |
| C180 | ClearView Goggle Receiver | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13] |
| C181 | Foxeer Wildfire | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13] |
| C182 | Eachine Pro58 | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13] |
| C183 | RC832 | analog_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C184 | RC832-HD | analog_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C185 | RXVID3V2 | analog_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C186 | FuriousFPV Dock-King | receiver_dock / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C187 | True-D | analog_receiver / module | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C188 | TBS Groundstation | analog_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C189 | Walksnail Avatar VRX | digital_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C190 | HDZero VRX | digital_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C191 | Divimath dual-band analog VTX | analog_transmitter / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC27] |
| C192 | HDZero Goggle 2 | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC11], [SRC12] |
| C193 | HDZero BoxPro | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC11] |
| C194 | HDZero Goggle | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C195 | Walksnail Goggles X | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C196 | Fat Shark Dominator HD2 | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC13], [SRC08] |
| C197 | Fat Shark Scout | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C198 | Skyzone Cobra X V2 | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C199 | Skyzone SKY04O Pro | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C200 | Skyzone SKY04X Pro | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C201 | Avegant Glyph | display_headset / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C202 | Topsky F7X | fpv_goggles / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C203 | Desview P5II | monitor / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C204 | Skyzone M5 | fpv_monitor / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC14] |
| C205 | RMRC 5802 | fpv_monitor / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C206 | Flysight Black Pearl | fpv_monitor / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C207 | VITURE Pro XR | xr_glasses / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC14] |
| C208 | VITURE Pro Mobile Dock | display_dock / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C209 | Rokid glasses, model unknown | xr_glasses / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C210 | Caddx Ascent VRX | digital_receiver / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC14] |
| C211 | XREAL XBX | unidentified_xr_device / complete_product | Reference | Designation in an XR user report. Exact product and type unknown. [SRC14] |
| C212 | Raspberry Pi 4 | sbc / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08], [SRC11] |
| C213 | HackRF | sdr / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C214 | bladeRF | sdr / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C215 | USRP | sdr / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C216 | PlutoSDR | sdr / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC08] |
| C217 | LST-R022_V1.3 | pcb_identification / board_marking | Reference | Tentative SoC marking from an external Moneagle teardown. Unverified in the owner's unit. [SRC15] |
| C218 | DKN375A1-2013 | unidentified_soc / ic | Reference | Tentative SoC marking from an external Moneagle teardown. Unverified in the owner's unit. [SRC15] |
| C219 | TrueRC X²-AIR | antenna / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C220 | Lumenier AXII Patch | antenna / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC07] |
| C221 | Jumper Bumblebee | radio_controller / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC18] |
| C222 | OSSC Pro | video_scaler / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C223 | RetroTINK-5X | video_scaler / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C224 | RetroTINK-4K | video_scaler / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C225 | PixelFX Morph | video_scaler / complete_product | Reference | External comparison or candidate. Performance and compatibility await a local test. [SRC12] |
| C226 | XREAL Air | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C227 | XREAL Air 2 | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C228 | XREAL Air 2 Pro | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C229 | XREAL Air 2 Ultra | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C230 | XREAL One | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C231 | XREAL One Pro | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C232 | XREAL 1S | xr_glasses / complete_product | Reference | XR candidate. Measure EDID and latency on our display chain. [SRC14], [SRC12] |
| C233 | 5.8 GHz patch antenna | antenna / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C234 | 5.8 GHz lollipop antenna | antenna / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C235 | SMA pigtail / bulkhead connector | rf_connector / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C236 | 5.8 GHz two-way RF splitter | rf_splitter / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C237 | 5.8 GHz RF attenuator | rf_attenuator / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C238 | RF shield can | rf_shield / generic_part | Planned | Generic bench or Puck requirement. Exact part and configuration undecided. [SRC07], [SRC11] |
| C241 | LST-S2 | analog_camera_vtx / module | Reference | AIO camera model in Moneagle research. The identity of the ordered camera is unknown. [SRC15] |
| C242 | LST-S4 | analog_camera_vtx / module | Reference | AIO camera model in Moneagle research. The identity of the ordered camera is unknown. [SRC15] |

## Projects and tools

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| P001 | OpenVRX-Core | gateware_project / software_project | In development | Project or tool under active development in this project. [SRC02], [Manufacturer/source](https://github.com/LAP87/OpenVRX-Core) |
| P002 | OpenVRX-Puck | hardware_project / project | In development | Project or tool under active development in this project. [SRC04], [Manufacturer/source](https://github.com/LAP87/OpenVRX-Puck) |
| P003 | OpenVRX | project_hub / project | In development | Project or tool under active development in this project. [SRC01], [Manufacturer/source](https://github.com/LAP87/OpenVRX) |
| P004 | OpenVRX-Goggles | hardware_concept / project | Planned | Reference project. Check specific code and licence before reuse. [SRC01] |
| P005 | OpenOSD-X | analog_osd_firmware / software_project | Reference | Reference project. Check specific code and licence before reuse. SRC22, [SRC23], [Manufacturer/source](https://github.com/OpenOSD-X/OpenOSD-X) |
| P006 | OpenPixelOSD | analog_osd_firmware / software_project | Reference | Reference project. Check specific code and licence before reuse. SRC22, [SRC24], [Manufacturer/source](https://github.com/cvetaevvitaliy/OpenPixelOSD) |
| P007 | OpenDrone-hw/OpenVTX | analog_vtx_project / project | Reference | Reference project. Check specific code and licence before reuse. SRC22, [SRC25], [Manufacturer/source](https://github.com/OpenDrone-hw/OpenVTX) |
| P008 | C5VRX | analog_receiver_firmware / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC17], [Manufacturer/source](https://github.com/Twotoz/C5VRX) |
| P009 | CVBS2HDMI | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC16], [Manufacturer/source](https://github.com/otanl/CVBS2HDMI) |
| P010 | FPGA-FPV-scaler | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/rrk1/FPGA-FPV-scaler) |
| P011 | video_scaler | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/pthalin/video_scaler) |
| P012 | rx5808_x2_otg | receiver_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/kllsd/rx5808_x2_otg) |
| P013 | RX5808-Div | receiver_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/ChisBread/RX5808-Div) |
| P014 | de2-vd | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/marqs85/de2-vd) |
| P015 | rx5808-pro-diversity | receiver_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC11], [Manufacturer/source](https://github.com/sheaivey/rx5808-pro-diversity) |
| P016 | ExpressLRS Backpack | receiver_control_firmware / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC07], [SRC11], [Manufacturer/source](https://github.com/ExpressLRS/Backpack) |
| P017 | HDZero Goggle firmware | video_firmware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC09], [SRC11], [SRC12], [Manufacturer/source](https://github.com/hd-zero/hdzero-goggle) |
| P018 | fpv-sdr | rf_analysis_software / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/hobisatelit/fpv-sdr) |
| P019 | GBS-Control | video_scaler_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC12] |
| P020 | MiSTer ascal | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC12], [Manufacturer/source](https://github.com/MiSTer-devel/Main_MiSTer) |
| P021 | FPGA_DisplayPort | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC12], [Manufacturer/source](https://github.com/hamsternz/FPGA_DisplayPort) |
| P022 | tang-primer-25k-spi-io | video_gateware_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC10], [Manufacturer/source](https://github.com/thisiseth/tang-primer-25k-spi-io) |
| P023 | vhs-decode | video_decode_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC09], [Manufacturer/source](https://github.com/oyvindln/vhs-decode) |
| P024 | sunxi-tv-decoder | video_driver_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC08], [Manufacturer/source](https://github.com/ihuguet/sunxi-tv-decoder) |
| P025 | OpenDrone | hardware_community / community | Reference | Reference project. Check specific code and licence before reuse. [SRC17], SRC22, [Manufacturer/source](https://github.com/OpenDrone-hw) |
| P026 | Apicula | fpga_toolchain / software_project | In development | Project or tool under active development in this project. [SRC01], [SRC02], [Manufacturer/source](https://github.com/YosysHQ/apicula) |
| P027 | Linux video bridge drivers | video_driver_reference / software_project | Reference | Reference project. Check specific code and licence before reuse. [SRC12], [Manufacturer/source](https://github.com/torvalds/linux) |
| P028 | Yosys | fpga_toolchain / software_project | In development | Project or tool under active development in this project. [SRC01] |
| P029 | nextpnr-himbaechel | fpga_toolchain / software_project | In development | Project or tool under active development in this project. [SRC01] |
| P030 | Icarus Verilog | simulation_tool / software_project | In development | Project or tool under active development in this project. [SRC01] |
| P031 | cocotb | simulation_tool / software_project | In development | Project or tool under active development in this project. [SRC01] |

## Interfaces and signals

| ID | Name and variants | Class / type | Status | Role and sources |
|---|---|---|---|---|
| I001 | CVBS | analog_video / interface | In development | Analog video with the transmitter-side OSD already drawn into the picture. [SRC01], [SRC23], [SRC24] |
| I002 | PAL | analog_video_format / video_format | In development | Input format awaiting tests with a camera and OSD. [SRC01], [SRC02] |
| I003 | NTSC | analog_video_format / video_format | In development | Input format awaiting tests with a camera and OSD. [SRC01], [SRC02] |
| I004 | BT.656 | digital_video_bus / interface | In development | Decoder-to-Core interface with embedded timing. [SRC01], [SRC02] |
| I005 | BT.1120 | digital_video_bus / interface | In development | Core implements the output block. External 1080p transmitter integration is pending. [SRC02] |
| I006 | DVI/HDMI | display_interface / interface | In development | Direct FPGA output. Compatibility with actual displays awaits testing. [SRC01], [SRC02] |
| I007 | TMDS | display_signalling / interface | In development | Signalling used by the present DVI output. [SRC02], [SRC12] |
| I008 | DisplayPort Alt Mode over USB-C | display_interface / interface | Planned | Proposed XR output. Bridge and firmware selection remain open. [SRC07], [SRC12] |
| I009 | USB-C PD | power_protocol / interface | Planned | Power delivery and charging use a separate protocol from video. [SRC07] |
| I010 | MSP DisplayPort | osd_command_protocol / interface | Reference | FC-to-transmitter OSD commands. Core would need a separate path to receive them. [SRC23] |
| I011 | SmartAudio | vtx_control_protocol / interface | Reference | Transmitter-side VTX control. Core support is unimplemented. [SRC25] |
| I012 | IRC Tramp | vtx_control_protocol / interface | Reference | Transmitter-side VTX control. Core support is unimplemented. [SRC25] |
| I013 | I2C | control_bus / interface | In development | Decoder and OLED control. [SRC02], [SRC04] |
| I014 | SPI | control_bus / interface | In development | RX5808 control. Other SPI devices need their own interface specification. [SRC02], [SRC11] |
| I015 | UART | diagnostic_bus / interface | In development | Measurement logging and bring-up. [SRC02], [SRC03] |
| I016 | RSSI | analog_measurement / signal | Planned | Analog level from the receiver. The M6 version covered by this register has no integrated RSSI measurement. [SRC11], [SRC02] |

## Sources

| ID | Source | Revision and date | Accessed |
|---|---|---|---|
| SRC01 | [OpenVRX overview](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/README.md) | 8544f23bac9c | 2026-10-06 |
| SRC02 | [Core milestones and hardware interfaces](https://github.com/LAP87/OpenVRX-Core/blob/6a61a17647fe47d483c7bac53a6437e869ed589d/gateware/README.md) | 6a61a17647fe | 2026-10-06 |
| SRC03 | [Core bench wiring](https://github.com/LAP87/OpenVRX-Core/blob/6a61a17647fe47d483c7bac53a6437e869ed589d/gateware/BRINGUP.md) | 6a61a17647fe | 2026-10-06 |
| SRC04 | [Puck rev A exported BOM](https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/out/dekoderkort_bom.csv) | f194c71b1996 | 2026-10-06 |
| SRC05 | [Puck component lifecycle](https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/LIFECYCLE.md). Baseline checked October 4. Industrial TVP variant checked separately October 6. | f194c71b1996; 2026-10-04;2026-10-06 | 2026-10-06 |
| SRC06 | [Puck rev A and rev B concepts](https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/REV_A_KONCEPT.md). Earlier integrated concept. Rev A became a separate decoder board. | f194c71b1996; 2026-10-02 | 2026-10-06 |
| SRC07 | [Puck design and power supply](https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/PUCK_2027_KONCEPT.md) | f194c71b1996; 2026-10-03 | 2026-10-06 |
| SRC08 | [Decoders and earlier reference projects](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md) | 8544f23bac9c; 2026-09-30 | 2026-10-06 |
| SRC09 | [Decoder and sync robustness](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md) | 8544f23bac9c; 2026-10-05 | 2026-10-06 |
| SRC10 | [FPGA and video path alternatives](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/ALTERNATIVA_VAGAR_2026-10-02.md) | 8544f23bac9c; 2026-10-02 | 2026-10-06 |
| SRC11 | [RF diversity and self-interference](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md) | 8544f23bac9c; 2026-10-05 | 2026-10-06 |
| SRC12 | [Video outputs and latency](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/UTGANG_OCH_LATENS_2026-10-05.md) | 8544f23bac9c; 2026-10-05 | 2026-10-06 |
| SRC13 | [Receiver modules and comparison units](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/MOTTAGARE_ALTERNATIV.md) | 8544f23bac9c; 2026-10-01 | 2026-10-06 |
| SRC14 | [XR glasses compatibility](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/XR_GLASOGON_KOMPATIBILITET.md) | 8544f23bac9c | 2026-10-06 |
| SRC15 | [External Moneagle teardown](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/MONEAGLE_TEARDOWN.md). Photos show another unit from 2020. The owner reported that their unit was unopened. | 8544f23bac9c; 2026-10-01 | 2026-10-06 |
| SRC16 | [CVBS2HDMI reference](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/CVBS2HDMI_2026-10-04.md) | 8544f23bac9c; 2026-10-04 | 2026-10-06 |
| SRC17 | [C5VRX and OpenDrone](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/C5VRX_OCH_OPENDRONE_2026-10-03.md) | 8544f23bac9c; 2026-10-03 | 2026-10-06 |
| SRC18 | [Divimath band-pass filter](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/BANDPASSFILTER_DIVIMATH.md) | 8544f23bac9c; 2026-10-01 | 2026-10-06 |
| SRC19 | [SpeedyBee bench reference](https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/docs/bench/SPEEDYBEE_STANDALONE.md) | 8544f23bac9c | 2026-10-06 |
| SRC20 | Owner's inventory and orders. October 6 inventory: unopened Moneagle in hand, Tang Nano 20K and analog camera with VTX on order. Order dates and camera model unknown. | Unpinned | 2026-10-06 |
| SRC21 | RF candidates quoted from OpenDrone Discord. The owner quoted LMX2571, HMC431/HMC358/HMC515, LMX2572 and SBB5082S from #vtx. Message date and link unavailable. The original ChatGPT suggestion was explicitly unverified. | Unpinned | 2026-10-06 |
| SRC22 | OSD proposals quoted from OpenDrone Discord. The owner quoted a discussion of OpenOSD-X, OpenPixelOSD, transmitter-side OSD and MAX2871. Message date and link unavailable. | Unpinned | 2026-10-06 |
| SRC23 | [OpenOSD-X README](https://github.com/OpenOSD-X/OpenOSD-X/blob/0fe8cb56a0942acde6039d2d37b3f7823f2f90ca/README.md) | 0fe8cb56a094 | 2026-10-06 |
| SRC24 | [OpenPixelOSD README](https://github.com/cvetaevvitaliy/OpenPixelOSD/blob/447a11c8e76b7e8b23ae61a8dbe2c5664585ee6c/README.md) | 447a11c8e76b | 2026-10-06 |
| SRC25 | [OpenVTX RTC6705 replacement](https://github.com/OpenDrone-hw/OpenVTX/blob/e9415b9973194807b669cee8a1131bee32234ec0/research/rtc6705-replacement.md). External research and calculations. The register records names. Individual entries identify any new primary-source checks of function, lifecycle or suitability. | e9415b997319; 2026-08-24 | 2026-10-06 |
| SRC26 | [Puck rev A schematic source](https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/dekoderkort.py) | f194c71b1996 | 2026-10-06 |
| SRC27 | [Divimath analog VTX product description](https://www.divimath.com/products/divimath-dual-band-analog-vtx). Manufacturer product description. No component list or local hardware test. | Unpinned | 2026-10-06 |
| SRC28 | Owner's delivery report and photo of camera/VTX label. October 8 owner report: camera/VTX received, Tang Nano due October 9. Photos show the box marked “S2-OSD” and a leaflet marked “5.8G 40CH AIO FPV CAMERA”. Only packaging was visible. Specifications and pinout are leaflet claims. Hardware identity and performance remain unverified. | Unpinned; 2026-10-08 | 2026-10-08 |

[SRC01]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/README.md
[SRC02]: https://github.com/LAP87/OpenVRX-Core/blob/6a61a17647fe47d483c7bac53a6437e869ed589d/gateware/README.md
[SRC03]: https://github.com/LAP87/OpenVRX-Core/blob/6a61a17647fe47d483c7bac53a6437e869ed589d/gateware/BRINGUP.md
[SRC04]: https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/out/dekoderkort_bom.csv
[SRC05]: https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/LIFECYCLE.md
[SRC06]: https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/REV_A_KONCEPT.md
[SRC07]: https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/PUCK_2027_KONCEPT.md
[SRC08]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md
[SRC09]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md
[SRC10]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/ALTERNATIVA_VAGAR_2026-10-02.md
[SRC11]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md
[SRC12]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/UTGANG_OCH_LATENS_2026-10-05.md
[SRC13]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/MOTTAGARE_ALTERNATIV.md
[SRC14]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/XR_GLASOGON_KOMPATIBILITET.md
[SRC15]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/MONEAGLE_TEARDOWN.md
[SRC16]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/CVBS2HDMI_2026-10-04.md
[SRC17]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/C5VRX_OCH_OPENDRONE_2026-10-03.md
[SRC18]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/research/BANDPASSFILTER_DIVIMATH.md
[SRC19]: https://github.com/LAP87/OpenVRX/blob/8544f23bac9c506f779d32182009ab8153e5f4d2/docs/bench/SPEEDYBEE_STANDALONE.md
[SRC23]: https://github.com/OpenOSD-X/OpenOSD-X/blob/0fe8cb56a0942acde6039d2d37b3f7823f2f90ca/README.md
[SRC24]: https://github.com/cvetaevvitaliy/OpenPixelOSD/blob/447a11c8e76b7e8b23ae61a8dbe2c5664585ee6c/README.md
[SRC25]: https://github.com/OpenDrone-hw/OpenVTX/blob/e9415b9973194807b669cee8a1131bee32234ec0/research/rtc6705-replacement.md
[SRC26]: https://github.com/LAP87/OpenVRX-Puck/blob/f194c71b19963bf77223c184ab81b3f3406b9f17/design/rev_a/dekoderkort.py
[SRC27]: https://www.divimath.com/products/divimath-dual-band-analog-vtx
