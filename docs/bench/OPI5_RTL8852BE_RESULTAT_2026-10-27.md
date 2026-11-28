# Task 70 results, 2026-10-27: RTL8852BE receives analog FPV video

Reached level **2, short raw captures work**, per [task brief](OPI5_RTL8852BE_2026-10-26.md) §7. Signal is identified I/Q; FM demodulation yields NTSC lines with image content from owner's VTX. No continuous stream and no HDMI picture. Hardware work 2026-10-26 16:33 through 2026-10-27 09:30, via SSH from work laptop.

![First demodulated lines](../img/opi5_2026-10-27/ntsc_rader_80mhz_085515.png)

Figure 1: capture `la-cap-1027-085515` (102 µs, 80 MHz block centered at 5775 MHz; transmitter was caught during sampling). Flat level; sync 2.8 MHz below it for 4.7 µs, color burst immediately after, next sync 63.6 µs later.

## Setup

- Orange Pi 5, 8 GB, owner's existing SD: Armbian 26.8.1 trixie, kernel `6.1.115-vendor-rk35xx`; damaged RAM hole `badram@171010000` active in `/proc/iomem`. Only change on card: SSH keys for `dietpi`/`root` in `authorized_keys`, written as seven verified 4 MiB blocks. Original is `/root/opi-sd.img` in work laptop's WSL.
- LCL RTL8852BE `[10ec:b852]`, PCIe Gen1 x1 through M.2 A/E→M. Antenna appears to be on path B (fields f2/f3), based on transmitter-on power.
- Driver `lwfinger/rtw8852be` `52f1fa3`, built on Pi with linux-headers-vendor-rk35xx 26.8.3, `CONFIG_PROC_DEBUG=y`, `EXTRA_CFLAGS += -DDBG_LA_MODE`, `CONFIG_WIFI_MONITOR=y` (patches `/root/openvrx-rtl8852be/logs/`); loaded with `rtw_la_mode_en=1` after removing `rtw89_8852be/8852b/pci/core`. Source stays outside repo.
- Never unload module: `rmmod 8852be` hung kernel on 2026-10-26 16:55 (RCU stall CPUs 6/7, sshd died, power-cycle required). Change build only via reboot, one load per boot.
- Monitor mode: `iw dev wlP4p65s0 set type monitor` before `ip link set up`, then `iw dev wlP4p65s0 set freq <MHz>`; `/proc/net/rtl8852be/wlP4p65s0/rf_info` reads channel. Radio covers 5500–5825 MHz in 20 MHz steps (channels 100–165) and 40/80 MHz blocks. 5725 is silently rejected; always read back.

## Capture path (phase B)

Commands to `/proc/net/rtl8852be/wlP4p65s0/odm/phl_cmd`, no trigger:

```text
bb lamode reset
bb lamode buf 0                  # 64 KiB = 8192 words; only option on 8852B cut B or later
bb lamode cmn 404 0 10205 0 0    # debug port 0x10205, rising edge, clock index 0 = 80 MHz
bb lamode tmac 1 0               # 1 s MAC timeout stops ring capture
bb lamode trig                   # poll row rpt=((0x3)) gives finish_ofst and round_up
bb lamode get <finish_ofst> <round_up>
bb lamode print 0                # 8192 “[BB]<16 hex>” rows to dmesg, 68 ms, no dropped rows
```

`set 1 1` is “not stop trig,” not fake trigger; it produces empty dump. Save output to Pi file with `dmesg -w`. DMA type 1 word format (`halbb_la_mode.h`): bits 47–0 are four signed 12-bit fields, `(f0,f1)` = I/Q path A and `(f2,f3)` = I/Q path B (noise correlation 0.18 across paths, 0 between I/Q); bits 63–48 are zero. Clock index 0 means 80 MHz, confirmed by line timing; capture lasts 102 µs. Ring-buffer join was checked with no phase jump.

Lower clock index 2 (20 MHz) decimates without filtering: strong signal outside ±10 MHz aliases into band. Such captures initially gave wrong carrier and must not be used until signal is in-channel.

No-transmitter noise: per-field standard deviation 35–45 LSB of ±2047; receiver-native peaks independent of LO at 5796.1, 5800, 5801.5, 5805 (DC), 5811.2, and 5830.5/5831.5 MHz.

![Noise reference, channel 161, 80 MHz](../img/opi5_2026-10-27/brus_kanal161_80mhz_084626.png)

Figure 2: no transmitter, channel 161 (5805), 20 MHz channel width and 80 MHz sampling, both paths. Passband is channel filter; peaks are receiver-native. `bb psd` reports 101 at all 512 points and is unusable as-is.

## Analog RF (phase C)

- Camera on at 08:55 (owner did not know channel): path B power rose 13 dB. Transmitter was **above radio's highest channel**: channel 165 (LO 5825), 80 MHz sampling showed wide FM hump at +12 to +26 MHz in filter skirt, sync tip at 5840–5842 MHz. No hump at channel 161 (LO 5805), indicating real RF, not mirror. Given transmitter frequency convention, likely F6/5840.
- `la_fm.py` instantaneous-frequency demod after band limiting: at 80 MHz, sync 374–388 samples (4.7 µs), line interval 5084–5085 samples (63.55 µs), burst 3.58 MHz: **NTSC**. Figure 1 nearly blank (sync depth 2.8 MHz); figure 3 has picture/chroma. `la_lines.py` measured same sync/line timing in four captures.
- At 10:11 owner set transmitter to **F4 (5800)** and confirmed on Moneagle goggles. Channel 161 (LO 5805) held whole signal, 25 dB above noise in both paths. Four spectrum humps are video levels: sync −5.3, blanking +0.6, white +4.9 MHz relative to LO. Sync tip is 5799.7 MHz; this transmitter's channel number follows sync-tip frequency. Sync-to-white deviation ≈10 MHz. A 20 MHz sample capture (index 2, 410 µs) gave **6.4 clean lines** with sync, burst, back porch and bright picture section (fig. 4). Path A clips at ±2047; B does not. No AGC effect observed with nearby transmitter.
- Earlier 20 MHz values with transmitter out of channel (carrier “5820”, tone “5822”) were aliases and are withdrawn, retained in bench log as lesson. Clock index 1 (40 MHz) gave contradictory times in all tests; do not use.

![Channel 5825, transmitter in filter skirt, 80 MHz](../img/opi5_2026-10-27/kanal5825_80mhz_092838.png)

Figure 3: `la-ch5825-1027-092838`, 102 µs. Spectrum above: transmitter hump +12 to +26 MHz; narrow +5.5/+6.6 MHz peaks are receiver-native. Below: a complete line with sync, color burst, back porch and picture/chroma.

![F4 on channel 161, 20 MHz sampling, 410 µs](../img/opi5_2026-10-27/f4_kanal161_20mhz_101209.png)

Figure 4: `la-ch5805-1027-101209`, transmitter on F4. Spectrum shows video-level peaks; below are 6.4 lines, each with sync, burst, back porch and bright scene section.

## Continuity (phase D), 10:25–10:30

Driver does not auto-print (`is_la_print` unused) and does not fetch buffer in timeout path, so `max_num` does nothing. Each capture is driven from userspace: `reset`, `buf 0`, `cmn`, `tmac` or `mac`, `trig`, `get` on timeout, `print 0`, wait `Dump_End`. Script times each step and reads kernel stop timestamp (`la_remote.sh cad`, logs `opi5-cadence-*.txt`, captures `la-cad-*.txt`).

| Stop mode | Captures | `trig` | Script time/capture | Kernel stop-to-stop | Full buffers |
|---|---:|---:|---:|---:|---:|
| MAC timeout 1 s, no trigger | 8 | 1.10 s | 1.20–1.33 s | 1.39–1.51 s | 8/8 |
| MAC CCA trigger (`mac 0 1 0 0`), trigger time 404 µs | 20 | 0.14 s | 0.21–0.34 s, mean 0.23 | 0.40–0.62 s, mean 0.46 | 17/20 (three had 8,086–8,123 words) |

BB And0 trigger on bit 0 of debug port `0x2002` stops just as quickly (16/16). Trigger time 0 or 10 µs gives half-full buffers (126–5,611 words): only post-trigger time is saved, so trigger must cover buffer. Driver floor: 100 ms poll round, `get` 0.04–0.18 s and `print 0` 16 ms, about 0.2 s/capture; at most ~5 captures/s of 410 µs each. That's 2 ms signal/s and 32 lines/s out of 15,734; present gap ≥0.4 s. **No gap-free stream: LA is a measurement probe, not receiver.** A driver patch for binary proc reads and 1 ms polling might give 50–100 captures/s, still <4% coverage; 64 KiB buffer cannot grow on 8852B cut B.

## Not demonstrated

- No continuous stream; phase E not started and not justified by phase D.
- No ADC resolution/ENOB figure; “12 bits” is word field width. Path A clips with nearby transmitter; level control unexamined.
- Crash log from 16:55 lost when power was cut. Next time, use Alt+SysRq+B from Pi keyboard to preserve ramoops.

## Evidence and files

Raw files/logs/images are in `bench-logs/2026-10-26-digital-b/` on work laptop (outside repos); `NOTES.md` has full chronology; `SHA256SUMS-opi5.txt` hashes captures. Key files: `la-cap-1027-085515.txt` (fig. 1), SHA prefix `0b725f0594284811…`; `la-ch5825-1027-092838.txt` (fig. 3); `la-ch5805-1027-101209.txt` (fig. 4); `la-cap-1027-084626.txt` (fig. 2), SHA prefix `0011df0bd5db273c…`.

Hub scripts in [`tools/opi5/`](../../tools/opi5/README.md), owner decision Oct 27 11:10: `swap.sh` (guarded driver switch), `la.sh`/`la_remote.sh` (`chan`, `cap2`, `cap20`, `sweep`, `cad`, `dbg`), `fetch.sh`, `cal.sh`, `cadence.sh`, `find.sh`, `la_decode.py` (word format), `la_fm.py` (spectrum/FM), `la_lines.py` (sample line timing), `la_join.py` (join check), `sd/` (Windows raw-card read). Tested from that location 11:19 (`cal.sh 2 5805`, capture/demodulation).

Rollback: reboot restores `rtw89`; `/boot` unchanged. Installed on Pi: linux-headers-vendor-rk35xx 26.8.3, make, git, flex, bison, libssl-dev.

## Next task

Pause receiver development: no further justified attempts in current scope. Phase D cadence establishes LA path as measurement probe; driver patch cannot change 410 µs buffer size. Owner decided Oct 27 to keep probe as tool for a few-second VTX spectrum/channel/deviation/level measurement (`tools/opi5/`, see [Bench guide](../BENCH.md)), which provides more than RX5808 path.
