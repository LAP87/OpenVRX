# SpeedyBee 5.8 GHz Goggles Receiver outside goggles

Status 2026-10-01: assembled from sources, **not tested on a physical module**. Sources are in `research/raw/exp1/`.

## Module requirements

| Item | Value | Source |
|---|---|---|
| Power | 5 V, 450 mA | SpeedyBee manual (EN, 2023-09-04) |
| Connector | 9 pins, 2.54 mm pitch (Fat Shark module bay) | TBS Fusion manual gives same bay as “2.5mm pin header, 9 Pins”; SpeedyBee says Fat Shark Dominator compatible |
| Controls | Own 128×64 OLED + 5-way button on module | SpeedyBee manual |
| Antennas | 2× SMA female (external thread, socket); combo includes RHCP patch + RHCP lollipop | Manual, n-Factory |
| Firmware | USB connector on module | Manual |

Thus the module needs **no goggles control**: channel, band, scan, RSSI OSD, audio and calibration are handled by its own button. An intofpv user ran it in Skyzone goggles through AV input with separate supply (Y-cable), supporting standalone operation.

## Pinout (verify before use)

Oscar Liang's Fat Shark module-bay diagram, described as universal (`research/raw/exp1/fatshark_module_pinout_oscarliang.jpg`):

| Pin | Function |
|---:|---|
| 1 | +5 V input |
| 2 | RSSI (NC in his build) |
| 3 | GND |
| 4 | Audio |
| 5 | Audio |
| 6 | **Video (CVBS)** |
| 7 | Channel select 3 (NC) |
| 8 | Channel select 2 (NC) |
| 9 | Channel select 1 (NC) |

The image shows a different module than SpeedyBee; a Reddit thread reports conflicting pinouts. Therefore:

### Five-minute multimeter checks before first power

1. Unpowered: find pin continuous with SMA outer shells → GND (diagram says pin 3).
2. Find adjacent pin not shorted to GND but connected to a substantial trace/capacitor → candidate +5 V (diagram says pin 1).
3. Video usually has low resistance to GND through output stage/75 Ω, but not a short. Measure and record all nine pins to GND.
4. If any measurement differs from table, stop and photograph board; compare against SpeedyBee images before powering.
5. First power from bench supply or USB with current limit around 0.6 A if possible. OLED should light.

## Experiment 1 hookup

```text
PD power bank ── USB-A 5 V ──► pin 1 (+5 V), pin 3 (GND)       SpeedyBee
                                                     pin 6 (video) ──► RCA plug ──► Moneagle AV-in (step 1)
                                                                                     └──► CVBS→HDMI module (step 2)
```

- Video is 75 Ω CVBS. Use short leads; shielded cable if longer than about 20 cm. Share ground between receiver module and display/converter.
- Audio is not needed; leave pins 4/5 unconnected.
- 3D-print a holder with 1×9 socket (owner's printer) so cables do not carry the module's weight.

## Observe

- **Weak signal behavior:** Oscar Liang inserted a DVR between receiver and monitor to get “snowy screen” instead of “blue screen.” Moneagle and converters may show blue screen; record behavior and recovery time.
- **Calibration:** manual describes two-step calibration (no antennas/VTX on A1, then 25 mW VTX at 1 m). Only do this if picture is poor.
- **Antennas:** intofpv user says diversity works best with matching antennas on both inputs; combo has patch + lollipop. Try both pairings if time allows.
