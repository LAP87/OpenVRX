# First picture: analog AIO camera → Moneagle

Reported by the project owner on 2026-10-09. This was an observed bench result; Codex did not perform or measure the test.

## Setup and result

- Analog AIO camera with VTX, package marked **S2-OSD**.
- Camera/VTX powered at **4.2 V from a bench supply**.
- **Eachine Moneagle** was powered on and displayed the camera picture immediately.
- No manual channel search or channel change was needed.
- Switching between **PAL and NTSC was not tested**.

This confirms a working picture path from camera through its transmitter to the Moneagle receiver and display in the tested setup. It does not establish whether the monitor used a preselected channel or automatic search. Active band, channel, frequency and video standard were not recorded.

## Remaining checks

For the next short bench test, record band/channel and active video standard, test PAL and NTSC, and confirm the picture returns after restart. Current draw, range, transmitter power and latency were not measured. The manual's 25 mW value is a specification, not a measurement.

No Tang Nano, separate RX5808 or TVP5150 module was part of this test. It therefore does not verify OpenVRX-Core or the FPGA video path.
