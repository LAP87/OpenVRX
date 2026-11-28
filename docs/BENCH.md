# Bench from the computer

This guide covers the Windows/WSL bench loop: flash, read logs, control M6, access the C5VRX console, capture HDMI, and measure image quality. The tools are `tools/bench.ps1` on Windows and `tools/bench/` in WSL. Hardware measurements are dated; other procedures were written and tested without a board.

## From parts to first image

1. Check [Bring-up materials](MATERIAL_UPPSTART.md): Tang Nano 20K revision 3923 (3921 does not match the pin plan), one or two TVP5150AM1 modules, video source, and cables. The source is an SPI RX5808 receiver or a XIAO ESP32-C5 running C5VRX with a resistor DAC; wiring is in [First camera picture, October 22](BANK_2026-10-22.md). The material note’s “Bench rig” section lists computer-controlled equipment.
2. Follow Core `gateware/BRINGUP.md` §§0–1: board revision, startup buttons, module IO_DVDD, J5/J6 pins, separate I²C SDA per decoder, and RESETB.
3. Set up WSL and USB forwarding as below; run `tools\bench.ps1 up`.
4. Build in Core with `gateware/build.sh <top>` and its manifest, or use an archived bitstream from the branch `bench/bitstreams-2026-10-20`. `bench.py flash` verifies the manifest. M6 built from Core `e71a268` on 2026-10-23 was byte-identical to the `cd90e6e` build (SHA-256 `130d2234…1673`). A manual-only CI draft exists on Core branch `ci/github-actions-draft`; enabling it requires owner approval.
5. Bring-up order (Core `gateware/BRINGUP.md` §2):

| Stage | Bitstream | Pass condition | Observe with |
|---|---|---|---|
| M0 | `m0_testpattern` | Test pattern visible | Display or grabber with `quality.py calibrate` |
| M2a | `m2a_memtest` | Repeated `rs=5 err=00000000` | Serial log |
| M3 | `m3_probe` | `sclk` ≈27 MHz, I²C `5C`/`5D`, `len 1716-1716`, video `st ..0E` | `bench.py log m3`, `bench.py status` |
| M4 | `m4_dual_mix` | Camera image on HDMI, LED 1 | Display or grabber |
| M6 | `m6_puck_proto` (`DEVCMD=1` for bench use) | Log line reports self-test `2` and commands | `bench.py log m6`, `m6ctl.py`, `fielddump.py` |

The first camera image reached M4 HDMI with C5VRX on 2026-10-22. Two RX5808 receivers and the mixer have not been tested together.

## Set up Windows and WSL

One-time setup: Ubuntu 24.04 under WSL, Core’s toolchain (`requirements.txt`, Icarus Verilog 12, `openfpgaloader`, and udev rules), and `usbipd-win` 5.x. In an elevated PowerShell, bind the Tang (`0403:6010`):

```powershell
usbipd list
usbipd bind --busid <id> --force
```

`--force` gives the device to WSL; Windows retains it only after `usbipd unbind`. From a PowerShell window in the hub repo, start the WSL guard and attach the Tang:

```powershell
tools\bench.ps1 up
tools\bench.ps1 flash /root/openvrx-review/OpenVRX-Core/gateware/build/m6_puck_proto.fs
tools\bench.ps1 log m6 --seconds 20
tools\bench.ps1 status --json
```

`up` keeps WSL awake and runs hidden USB auto-attach. `flash` checks the manifest. `log` writes timestamped JSONL under `bench-logs\` (outside Git) and prints a summary. `status` waits for two parsed lines (one per decoder in M3), up to 25 seconds. The exact Core checkout used by the machine is currently `/root/openvrx-review/OpenVRX-Core` with `.venv`; `bench.ps1` calls its Python.

## Commands

| Command | Runs in | Purpose |
|---|---|---|
| `bench.ps1 up` | Windows | Start WSL guard, auto-attach Tang, list devices |
| `bench.ps1 attach [-Xiao]` | Windows | Attach Tang; attach XIAO only with `-Xiao` |
| `bench.ps1 state` | Windows | Show `usbipd` binding, connection, and bus ID |
| `bench.ps1 <args>` | Windows | Forward remaining arguments to WSL `bench.py` via `wsl.exe -e` |
| `bench.py devices [--json] [--detect]` | WSL | List VID:PID, tty paths, Tang log port; optionally run `openFPGALoader --detect` |
| `bench.py flash <top-or-file> [--build-dir D] [--flash] [--root]` | WSL | Verify manifest; load SRAM, or SPI flash with `--flash`; record `bench-logs/state.json` |
| `bench.py log m3\|m6 [--seconds N] [--out file] [--json]` | WSL | Timestamp and parse lines to JSONL; summarize |
| `bench.py status [--json]` | WSL | Report latest parsed line, self-test, addresses, lock flags, loaded bitstream |
| `bench.py cmd <char>` | WSL | Send an M6 `DEVCMD=1` command and wait for confirmation; `?` requests status |
| `bench.py dump D\|F` | WSL | Decode field dump to PNG/JSON (`D`: decoder A; `F`: mixer output) |

The bitstream SHA-256 is checked against a sibling `<prefix>.build.json`. If the build artifacts are present, Core `build_manifest.py verify` checks them too. Archived `.fs` plus manifest returns `verified: bitstream`; `--root` also compares source hashes against the Core checkout (`OPENVRX_CORE`). A missing manifest is rejected unless `--no-verify` is explicitly used.

Log records contain UTC arrival time, raw text, and parsed record (or `null`). M6 uses Core `gateware/tools/snowlog.py`; M3 uses `tools/bench/m3probe.py`. Malformed rows are `null` and counted as damaged. Parser and baud rate come from `state.json`, otherwise defaults are M3/M6 and `--baud`. USB-over-WSL can deliver buffered bursts up to 30 seconds late, so arrival timestamps order records but do not measure FPGA timing; collect at least 20 seconds before interpreting a log.

Environment overrides: `OPENVRX_CORE` (Core checkout; default `../OpenVRX-Core`), `OPENVRX_BUILD` (additional bitstream search path), `OPENVRX_BENCH_LOGS` (default `../bench-logs`). Offline tests: `python -m unittest discover -s tools/bench -p 'test_*.py'` in WSL with Core’s venv Python. M3 parser tests reject lost or changed bytes.

## C5VRX serial console

`tools/bench/c5.py` in WSL keeps the XIAO serial port open, logs to `../bench-logs/c5vrx/`, and accepts commands over a Unix socket. Bind the XIAO once with `usbipd bind --busid <id>`, then attach it:

```powershell
tools\bench.ps1 attach -Xiao
```

```bash
python tools/bench/c5.py daemon &
python tools/bench/c5.py status
python tools/bench/c5.py channel A2
python tools/bench/c5.py level 1.5
python tools/bench/c5.py calibrate
```

The daemon opens `/dev/serial/by-id/usb-Espressif*` once, leaves DTR/RTS alone, reconnects if the device returns, and writes `full.log` plus a shorter log without `FIELD_TRACE`/`FIELD_DIAG` (but retains `FIELD_DIAG_EVENT`). `status` sends `T`; the response ends after 0.8 s without a new response line. `parse <log>` parses a saved console log; `send` and `tail` send raw keys/show recent lines. `reboot --i-know` and `download --i-know` deliberately set DTR/RTS and require the daemon to be stopped.

The parser is strict for `CONTROL`, `RX_LEVEL`, `HB`, `OUTPUT`, `FIRMWARE`, `FILTER`, `FILTER_CAL`, and `FIELD_DIAG_EVENT`. It was tested against three saved logs and a pseudo-terminal simulator with negative controls. On 2026-10-27 the daemon received no bytes over usbipd, while Chrome’s web console worked immediately afterward; cause unknown. AF_UNIX sockets cannot live on `/mnt/c` (DrvFs “Operation not supported”), so put the socket in `/tmp` when logs are on the Windows drive. The web console rejects keys `U`, `m`, `K`, `k`, `j`, `P`, `O`, `H`; `b`/`c` require a `C5VRX5 version=` line.

| DTR/RTS finding | Evidence |
|---|---|
| Chrome on Windows opened with `{ baudRate }` and sent `hT`, then periodic `T`; it worked repeatedly. | Observed 2026-10-23 |
| .NET `System.IO.Ports` toggled lines one at a time on open/close; after one open the board went silent until power-cycled. | Observed |
| Win32 `tools/c5port.ps1`, setting both lines together, worked once after Chrome disconnected; later opens failed. USB arrival time did not change, and the port survives chip reset, so this is inconclusive. | Observed |
| The classic auto-reset interpretation (RTS resets, DTR selects boot, equal levels do nothing) is assumed, not checked on this C5. Linux `cdc_acm` setting/releasing both together is also assumed; no protocol analyzer used. | Assumptions |
| Chrome’s line behavior and why it worked when scripts did not remain unknown. | Open question |

The daemon’s reset/download sequences follow that unverified interpretation. They have not been tested; only use them with someone at the bench who can disconnect power.

## HDMI capture and image metrics

With a UVC HDMI grabber connected (equipment B3), capture on Windows and measure in WSL:

```powershell
tools\bench.ps1 cameras
tools\bench.ps1 capture -Device "<name>" -Frames 10 -Interval 1
tools\bench.ps1 quality -Device "<name>" -Frames 30 -Interval 0.5
```

`capture` calls `ffmpeg.exe` (1280×720 DirectShow) and saves PNGs under `bench-logs\capture-<time>\`. `quality` also writes `report.json` and `sheet.png`. The work PC had ffmpeg 9.0.1 (Chocolatey) on 2026-10-23; owner decision B2 governs the tool. Device listing was tested; capture was tested only up to ffmpeg’s device lookup because the grabber was not available.

`tools/bench/quality.py measure <images-or-dir> [--color-window x,y,w,h] --out report.json --sheet sheet.png` measures the 4:3 image area (x=160–1119). It reports luma mean/std (BT.601 studio range), per-line high-frequency “snow” energy, black frames (`y_mean < 20`, `y_std < 3`), repeated source lines, mean Cb/Cr and hue/saturation in the color window, plus variation across non-black frames. Grabber compression and color conversion mean image “snow” is not numerically equal to the FPGA log’s snow value. `quality.py calibrate <m0.png>` compares M0’s eight color bars within default tolerance 12. Synthetic-image tests cover noise, drift, black, repeated rows, M0 bars, PNG filters, and negative controls.

## Measurement runs (task 60; not yet run)

Use M6 `DEVCMD=1`; tools `m6ctl.py`, `fielddump.py`, and `snowlog.py` are in Core `gateware/tools/`. Change one variable at a time and keep the camera image constant: snow depends on image content. Save raw runs under dated `bench-logs/`; commit only summaries/excerpts under `docs/bench/`.

**(a) TV versus VCR:** same camera/channel/distance; alternate each mode three times for 60 seconds to separate source drift from filter effects. Record `hue_std`, decoder `L` counts, and 88h color-lock bit; decide measurement sheet 12.

```bash
for f in T V T V T V; do
  python gateware/tools/m6ctl.py "$f"
  python gateware/tools/snowlog.py /dev/ttyUSB1 --label filt_"$f" --seconds 60 --out filt.csv
  python gateware/tools/m6ctl.py '?'
done
python gateware/tools/snowlog.py --summary filt.csv
```

Also capture 30 grabber frames per mode and measure a colored object (`quality.py measure --color-window`).

**(b) Color path:** calibrate M0 bars through the grabber first. Then send a known CVBS pattern through TVP to M6. `fielddump.py D` reports decoder Cb/Cr; blue should have high Cb/low Cr and red the reverse. Compare the same bars in `fielddump.py F` and the HDMI capture to locate any channel swap.

**(c) Signal loss:** switch the transmitter off for 5 seconds with the camera fixed, in LOW and BUF (`m6ctl.py L` / `B`). Log 40 seconds and capture every frame (`-Interval 0`). Use FPGA row counts, not usbipd arrival time. Expected from simulation: LOW goes black without genlock; BUF holds the last field. Measure recovery. Owner decision B6 (hold last field in LOW or go black) depends on these images.

**(d) Mixer thresholds:** with two RX5808 on one channel, gradually attenuate/shield one receiver. Log `snow_a`, `snow_b`, `use_a`, `use_b`, `use_mix` for 60 seconds per step. Compare `|snow_a-snow_b|/max` against blend/switch decisions and grabber snow. `m6ctl.py a`/`b` provide single-receiver baselines. This tests the current blend/switch thresholds (38 and 64); do not infer quality from logs alone.

**(e) Pairing window:** compare RX5808 on decoder A with XIAO on B, receiving the same transmitter. C5VRX rebuilds line timing, so matching line numbers may arrive more than 15.8 µs apart. The current dump has no timestamps and the log no paired-line counts; instrumentation is still needed before this measurement. Proposed counters: paired lines, unmatched lines, and mean/max clock distance between same-numbered A/B lines.

## If the log goes silent

USB-over-WSL delivered buffered bursts on 2026-10-21. On 2026-10-23 the first M6 read returned 93 buffered rows (92 parsed, one truncated), then no bytes for over seven minutes. Flash/JTAG continued to work. Detach/reattach, `usbreset`, FTDI reset/flush, baud-rate changes, and changing bitstreams did not restore UART. A Tang power cycle did. The BL616 bridge appears to stop forwarding FPGA UART until power loss; the cause is unknown.

On 2026-10-27 silence recurred after 7.7 KB at 921,600 baud, after a probe sent before the reader opened, and during a dump with earlier data unread. Keep a reader open before loading a talkative image, never leave its output unread, use 115,200 baud, and load a quiet image after capture. Power-cycle both Tang and XIAO: the XIAO connected to J5 can back-power Tang through I/O protection diodes. Tang alone may not reset the BL616. `wsl --shutdown` and reattach did not help.

## Orange Pi capture probe (task 70)

The Orange Pi 5 with RTL8852BE monitor mode can save 64 KiB raw I/Q per capture (410 µs at 20 MHz). `tools/opi5/` scripts collect over SSH and analyze spectrum, carrier, FM demodulation, line sync/burst, channel, and deviation. This is a measurement probe, not a receiver: captures are at least 0.4 s apart. Setup and limitations: [`tools/opi5/README.md`](../tools/opi5/README.md); results: [2026-10-27 bench report](bench/OPI5_RTL8852BE_RESULTAT_2026-10-27.md). The owner paused receiver exploration; the probe remains available.

## Digital bus: M7 probe (tasks 68–69)

Core `top/m7_digin_probe.v` (`gateware/build.sh m7_digin_probe`) captures 65,536 samples (1.6 ms, about 26 NTSC lines) from J5, beginning at a wide vertical pulse, then sends hex at 115,200 baud. It emits a `CAP` statistics row from a live `cvbs_capture`: capture length, current lock, lock changes, line markers, bad/short/long rows, words, and `x=` rows outside mixer length 1,716 ±2. `DIGIN <n> CLK <t>` gives the bus clock (`t × 65,536 Hz`). The bridge can lock if unread data remains; open the reader before loading the probe, then load a quiet M4 image after capture.

```bash
python tools/bench/uart_raw.py /dev/ttyUSB1 60 ../bench-logs/<date>/digin-probe.txt &
sleep 1; python tools/bench/bench.py flash m7_digin_probe --build-dir <Core>/gateware/build
wait
python tools/bench/bench.py flash m4_dual_mix_digin --build-dir <Core>/gateware/build
python tools/bench/digin_decode.py ../bench-logs/<date>/digin-probe.txt
python tools/bench/digin_model.py <Core> ../bench-logs/<date>/digin-probe.txt [sync blanking]
```

2026-10-27 measurement: 40.0 MHz bus; lines 2,530–2,544 samples; sync pulse 182 samples; C5VRX sync peak 22–24, blanking 30–32, video 40–56, white 62 at `OUTPUT 1.0x`. Sync peak varied by ±8 codes and samples arrived in pairs. The initial capture threshold of 12 and expected sync 4 explain why `6b845e8` found no rows; `digin/levels` later swept the threshold. M3’s `sclk` can check B’s divider (>33.5 MHz) and `tog 3F` confirms all six data bits toggle.

### Per-bit pair skew (`pair_skew.py`; C5VRX#256, D3 question)

```bash
python tools/bench/pair_skew.py [--json] <probe-dump-or-.hex>
python -m unittest discover -s tools/bench -p 'test_pair_skew.py'
```

It determines pair parity and counts per-bit mismatches in the first versus second sample. `late-rise` means the first sample still has the previous zero while the second is set; `late-fall` is the reverse. Neighbor pairs are not checked, so a one-clock-early edge looks the same. A directional result requires at least 0.5% of pairs, four events, and a 4:1 directional ratio; otherwise output is `too-few` or `asymmetric`. Exit 1 means no complete capture. JSON is suitable for the protocol issue. On Core fixture `gateware/vectors/digin_bench_2026-10-28_1251.hex` (2026-11-03), 3,557/32,768 pairs had bit 2 set only in sample two (`late-rise`); all six other bits were clean, and all 3,557 code errors were bit 2. This matched earlier GPIO11 captures. Next bench check: rerun on D3/GPIO7 with C5VRX v5.0.573 and report the JSON to Twotoz/C5VRX#256.

## Hardware work recorded

| Date | Check | Result |
|---|---|---|
| 2026-10-23 | `bench.ps1 devices --detect` in PowerShell 5.1/7 | Tang at `0403:6010`; `if01` is log port; GW2A(R)-18(C) found over JTAG |
| 2026-10-23 | `bench.ps1 attach`, then `usbipd detach --hardware-id 0403:6010` | Auto-attach restored it within 6 s; physical unplug/replug not tested |
| 2026-10-23 | Flash M6 `e71a268` with `--root` | Full artifact/source manifest verified and SRAM loaded; a different checkout correctly rejected it because current source hashes differed |
| 2026-10-23 | `bench.ps1 log m6 --seconds 25` | 93 rows (92 parsed, first truncated); included self-test `2`. Rows likely predated load; continuous logging was not established. See “If the log goes silent.” |
