# Orange Pi: next test, Tuesday October 27

Prepared Oct 26 from Claude's saved bench logs and review of frozen Realtek source. **First goal: one complete, identified raw capture. HDMI comes later.** Continues [task 70](OPI5_RTL8852BE_2026-10-26.md); no new hardware test or driver build is reported here.

## Starting state

Logs in `bench-logs/2026-10-26-digital-b/` show Orange Pi on Armbian 26.8.1, kernel `6.1.115-vendor-rk35xx`; reservation for damaged RAM region active (not a new memory health check). RTL8852BE `10ec:b852` found by kernel `rtw89`; vendor driver built/loaded and LA/PSD help readable. PSD returned `PSD_SET_FAIL`; channel stayed 36 despite requests. Later module swap returned `insmod: Device or resource busy`; SSH then stopped responding. No crash dump establishes cause. Evening SSH timed out at banner exchange; no recovery/swap followed.

There is no accepted Orange Pi raw capture, FM demodulation or live HDMI video. Earlier C5/DAC/TVP/Tang camera image is a different path. Tang channel text does not prove C5/Realtek receive frequency.

## Frozen-source findings

All source review applies to `lwfinger/rtw8852be` **`52f1fa3aa5171301c8b009756a1cf7a53a9d91d0`**. After reboot compare local patches and loaded module with it. GPL source stays outside OpenVRX repos.

| Finding | Implication | Pinned source |
|---|---|---|
| PSD waits for `(value & 0x80000f00) == 0`; logged `0xeaeaeaea` masks to `0x80000a00`, not idle. | Explains why this value fails check, not its origin or the hang. Do not bypass. | [`halbb_stop_ic_trx`, 492–539](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_api.c#L492-L539) |
| `halbb_la_main` starts MAC capture without PSD `halbb_stop_ic_trx`. | PSD success is not a shown prerequisite for LA; test LA separately after base system/channel checks. LA remains untested. | [`halbb_la_main`](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_la_mode.c#L722-L811) |
| Fetch uses dump markers, but `halbb_la_buffer_print` prints 64-bit values. | Explicitly print all and compare count with `smp_number`; markers alone are insufficient. | [fetch](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_la_mode.c#L98-L164), [print](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_la_mode.c#L1335-L1422) |
| Partial print reads upper and lower halves from `idx+1`; full print uses distinct words. | Use `bb lamode print 0`; decode outside driver. Do not use `print 1` as I/Q ground truth. No patch needed for first test. | Same print function, lines 1399–1403 |
| `cfg80211_rtw_set_monitor_channel` queues a job then returns 0 without checking result. | Read back actual channel after `iw`; success is not proof of raw I/Q. | [channel path](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/os_dep/linux/ioctl_cfg80211.c#L6520-L6562) |

PSD also sets `psd_in_progress=1` before idle check but fails to clear it on that error return; normal completion clears it ([`halbb_psd`](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_psd.c#L227-L365)). Separate source finding, **not established cause of hang**. Do not change this and module swap at once.

## Capacity and frequency

64 KiB is at most **8,192 records × 64 bits**. Assumes one record per selected LA clock and full buffer; I/Q samples per record and actual rate unknown.

| Clock | Capture duration | Nominal NTSC lines |
|---:|---:|---:|
| 160 MHz | 51.2 µs | 0.81 |
| 80 MHz | 102.4 µs | 1.61 |
| 40 MHz | 204.8 µs | 3.22 |
| 20 MHz | 409.6 µs | 6.44 |
| 10 MHz | 819.2 µs | 12.89 |
| 5 MHz | 1,638.4 µs | 25.78 |

`time=records/clock`; NTSC line = 63.5556 µs (525 lines, 30000/1001 fps). Clock choices are in [LA header](https://github.com/lwfinger/rtw8852be/blob/52f1fa3aa5171301c8b009756a1cf7a53a9d91d0/phl/hal_g6/phy/bb/halbb_la_mode.h#L107-L140). Verify chip cut/allocation; do not assume another board's 128 KiB. **Do not lower clock merely to get more lines:** aliasing or lost FM content may result. First identify tap/format/bandwidth. 40 MHz conditionally gives just over three line periods, not a frame. Use actual same clock in analysis.

F4 VTX nominal 5800 MHz; Wi-Fi channel 161 is 5805 MHz. If filter centers on 5805 with 20 MHz total passband, VTX center lies 5 MHz from lower edge; wide FM may be clipped. Hypothesis to verify against actual center/filter/tap/bandwidth, not reason to change region or transmit on new frequencies.

## Next-morning procedure

### Restore base state

Photograph TV fault before power-cycle. Reboot locally and connect by existing work-laptop WSL alias `opi5`; re-identify if address/host key changed. Save outputs to **new files** before overwriting anything:

```bash
date -Is
uptime
uname -a
lsmod
lspci -nnk
ip -br addr
iw dev
journalctl --list-boots
ls -la /sys/fs/pstore /var/lib/systemd/pstore
journalctl -k -b -1 --no-pager
dmesg --color=never
```

Missing pstore/journal is missing evidence, not proof no crash. Check RAM reservation and current memory/PCIe/storage errors before RF work.

### One controlled module swap

Inspect source revision/patches/build log/module hash/`modinfo`/vermagic/PCI driver owner. Ensure Wi-Fi does not carry SSH; use Ethernet. Stream kernel log to laptop. At most one justified swap, checking every step. **If removal errors or module remains, stop before `insmod`, monitor mode, channel setting and PSD.** No forced unload or script continuation after failure. SSH timeout does not prove kernel job stopped. Do not rebuild just to repeat; first verify existing monitor variant. Successful build does not prove it is loaded.

### Channel and first LA capture

1. Verify actual driver/interface/monitor support/channel. Set a justified channel and read it back; stop if wrong. No concurrent radio changes.
2. Read `bb lamode show` and loaded module help; save buffer, `cmn`/DMA/trigger settings and clock **enum**. Source formula `80 >> enum` misreports 160 MHz at enum 7; printed text alone is not time base.
3. Identify `src_sel` and DMA format before packet decoding. If unknown, label **unknown LA data**, not I/Q. `2s_12b` proves neither two time samples, two receivers nor ADC resolution.
4. First capture with VTX off and explicit trigger not requiring Wi-Fi packet. Help's “Fake Trig” changes `not_stop_trig`; it does not mean synthetic I/Q. Determine setting first.
5. One manual capture. Save report, actual `smp_number`, status/offset/wrap/loss. After successful fetch, use `bb lamode print 0` while logging kernel. Count records; markers without data/dropped log rows mean incomplete capture.
6. If successful, repeat same settings with VTX on; note time and verify actual VTX channel. No calibration/channel change between off/on.

PSD is excluded from first LA test. If LA hangs too, preserve evidence and choose next step from its log, rather than reload same chain.

## What the data must establish

After identifying packing: sign-decode I/Q, check clipping/constant words, spectrum and on/off difference. FM discriminator may use phase of `z[n] * conj(z[n-1])`; verify I/Q order, time base and frequency offset. A peak near line-sync is a clue, not picture evidence. Find recurring sync at plausible spacing and verify it follows our VTX. Do not accept noise/internal debug as video; short capture may leave the question open.

**Good day outcome:** stable Pi, verified channel, two complete format-identified VTX off/on captures, and either a justified FM/sync finding or clear blocker. HDMI picture is not promised. No kernel/hardware change or larger rebuild to hide ambiguity.

## Work-agent handoff

Continue task 70. Start with crash evidence and actual base state after local reboot. Preserve today's failure/sources/logs. Verify existing module before rebuilding. Separate module swap, channel, LA trigger and complete data print. Stop on failure; no forced unload and no PSD prerequisite for LA. Goal: two complete format-identified VTX off/on captures, not HDMI. Do not change C5/Tang or other projects. Report highest demonstrated level and save raw data/settings/hashes. Read task-70 limits; this is not an automatic command script.
