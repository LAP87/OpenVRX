# Orange Pi 5 and RTL8852BE measurement probe

The probe captures short 5.8 GHz I/Q traces for spectrum, carrier, FM and line-timing measurements. At 20 MS/s the driver captures 410 µs at a time. The fastest measured interval was 0.40–0.62 s across 20 captures. This October 27, 2026 bench result sets the limit on observing brief dropouts. [Measurements and controls](../../docs/bench/OPI5_RTL8852BE_RESULTAT_2026-10-27.md)

## Bench setup

- Tested on Orange Pi 5 with Armbian kernel `6.1.115-vendor-rk35xx`. Install matching kernel headers, `make`, `git`, `flex`, `bison`, `libssl-dev`, `python3` and `iw`. The scripts expect SSH key access as root and use the host alias `opi5`.
- Use an RTL8852BE on PCIe with an M.2 A/E-to-M adapter and an antenna on path B. The stock `rtw89` driver loads at boot.
- The bench used `lwfinger/rtw8852be` revision `52f1fa3aa5171301c8b009756a1cf7a53a9d91d0` at `/root/openvrx-rtl8852be/src/rtw8852be` on the Pi. Enable `CONFIG_PROC_DEBUG = y`, `EXTRA_CFLAGS += -DDBG_LA_MODE` and `CONFIG_WIFI_MONITOR = y` in its Makefile. The load command is `insmod 8852be.ko rtw_la_mode_en=1`.
- Load the vendor module once per boot. Unloading it hung the kernel in an RCU stall on October 26. Use `swap.sh reboot` before changing the vendor build. On the test rig, keyboard Alt+SysRq+B preserved the crash log in ramoops. Removing power erased it.

## Capture one trace

Run from the hub checkout on the host. Set the log directory to an existing or writable location. Replace the timestamp below with the name returned by the capture.

```bash
export OPI5_HOST=opi5 OPI5_LOGD=/path/to/bench-logs/opi5
tools/opi5/find.sh 192.168.1       # Locate the test Pi after DHCP changes.
tools/opi5/swap.sh prep            # Start the kernel log capture on the Pi.
tools/opi5/swap.sh unload          # Remove the stock rtw89 driver.
tools/opi5/swap.sh load            # Load the vendor module once.
tools/opi5/swap.sh monitor         # Set 5805 MHz and read the channel back.
tools/opi5/cal.sh 2 5805           # Capture path data at 20 MS/s on channel 161.
python3 tools/opi5/la_fm.py "$OPI5_LOGD/la-ch5805-<time>.txt" "$OPI5_LOGD/la-ch5805-<time>" 20e6 auto auto 5805
```

`la_fm.py` plots the spectrum, FM instantaneous frequency, and the first 70 µs (an NTSC line lasts about 63.6 µs). Giving the channel centre in MHz lets it subtract narrow spurs previously measured on this board. `la_lines.py` measures sync width, line spacing and burst period in samples. `la_decode.py` examines the words and plots the trace. `la_join.py` checks the ring-buffer seam.

## Logic analyzer and measurement limits

Each capture holds 8,192 64-bit words. Bits 47–0 hold four signed 12-bit fields. Fields 0/1 are path A I/Q and 2/3 are path B I/Q. Bits 63–48 carry debug-port bits 31–16 and read zero with port `0x10205`. Clock index 0 gives 80 MS/s and 102 µs. Index 2 gives 20 MS/s and 410 µs, about 6.4 NTSC lines. Decimation has no anti-aliasing filter. Keep the measured signal inside the selected bandwidth. Index 1 produced inconsistent timing.

The tested driver accepted 5500 through 5825 MHz on its 20 MHz channel grid (channels 100–165) and silently rejected 5725 MHz. Read back `cur_ch` in `rf_info`. With the transmitter off, the board showed spurs at 5796.1, 5800, 5801.5, 5805 (DC), 5811.2 and 5830.5/5831.5 MHz. For absolute frequency use the tested 20 MHz mode. The origin of 40 and 80 MHz captures was unresolved.

`cal.sh` drives `/proc/net/rtl8852be/<iface>/odm/phl_cmd`. The sequence is `bb lamode reset`, `buf 0` (the 64 KiB choice on 8852B cut B or later), `cmn <trigger_us> 0 <debug_port_hex> 0 <clock_index>`, then `trig`. For a one-second MAC timeout select `tmac 1 0`. For CCA select `tmac 0 0` and `mac 0 1 0 0`, with a 404 µs post-trigger interval. On timeout, take `finish_ofst` and `round_up` from the poll reporting `rpt=((0x3))`, issue `get <finish_ofst> <round_up>`, then `print 0`. The kernel log contains 8,192 lines of `[BB]<16 hex>`. The driver's `set 1 1` means “not stop trig”.

| Command | What it measures |
|---|---|
| `la.sh sweep` | Power by block from 5490 to 5835 MHz |
| `la.sh chan 5745 80 5775` | Wideband capture, subject to the frequency-origin limitation above |
| `cadence.sh 20 2 cca 404` | CCA-triggered cadence. Timeout mode measured 1.4–1.5 s between captures |
| `la.sh dbg 2002` | One capture on a different debug port |

## SD card recovery tools

The Windows `sd/` utilities were used when WSL could not mount the card reader. `sd_image.py` opens the selected physical drive read-only, retries failed reads in 4 KiB blocks and logs zero-filled sectors. `sd_patch.py` checks the target against the original image, writes only selected 4 MiB blocks, and reads them back. On October 26 the image had zero read errors and seven written blocks verified. These scripts require an elevated Windows Python process.
