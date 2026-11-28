# Tang Nano 20K at home: flash boot confirmed, memory test unresolved

**Later that evening:** the original test-pattern square stuck at the left edge after a while. Flash now contains a corrected private bench build, confirmed after a power cycle. See [motion fault and current bitstream](M0_RORELSEFEL_2026-10-20.md). The unresolved memory result is unchanged.

On 2026-10-20 the board displayed color bars and a moving square on the owner's HDMI screen. The same M0 bitstream was then written to flash with the owner's explicit approval. Programmer write and readback verification ended rc0. The owner removed and restored USB power without pressing buttons and confirmed: “Yes, the same test pattern comes back.”

This is an actual boot and picture result on this board. The display model and reported mode were not recorded. The test pattern does not prove radio reception, SDRAM operation or the complete video chain.

## Bitstream in flash at the time of this report

- M0 from previously accepted standard Core build `bf05ac0feed58c3295949a6f3b4ee55c886cd1e2`, seed 0, IOREG 0, DVI standard (`HDMI=0`); no new M0 build.
- SHA256 `13c180ff4b9fff7dd6a6085216fb6e3f8e107615c886521193b784ac7fa7d466`, 839,054 bytes. Seven artifact hashes and 50 source inputs were checked before the first SRAM load.
- openFPGALoader 1.1.1, `-b tangnano20k --ftdi-serial 2025030317 -f --verify`. Previous boot image was replaced. This was programmer readback verification, not a separate complete flash dump.
- Earlier SRAM observation is in the [M0 report](M0_HEMMA_2026-10-20.md); this report adds persistent programming and confirmed power-cycle boot.

## M2a: built and loaded, but no valid memory log

One standard build from unchanged Core `8dff8d1b4d5f1987a23c3f332f730119fccbd909`, tree `ff3ad9fc5cb54dc58a93d3a410e1e88ea6cbfe40`, finished rc0 in 73.011 s. Top `m2a_memtest`, seed 0, IOREG 1, default phase 10/16 (225°), VINTERP 0, HDMI 0 and MSPI 0. The build requirement was 75 MHz; final routed timing report listed 81.84 MHz for `sd_clk`. The source's nominal SDRAM clock is 64.8 MHz, not a measured frequency.

All 212 Git-blob/archive-bound source files were unchanged after the attempt. The 51 manifest inputs and seven artifact hashes were checked. M2a bitstream SHA256 `0a58ea6c343733af65df18a32135bac38916215a297763140ae110efa86819b6`. SRAM load completed rc0. This was one build and one load, with no retries or RTL/phase changes to obtain a pass.

The first USB-UART read at 115200 8N1 collected 6,232 bytes in 20 seconds, but no complete valid M2a rows. Original bytes and reader are preserved. Two bounded receiver diagnostics tried eight other baud settings against the same running FPGA design, with no reload and no UART payload sent. They also produced no valid rows and do not establish a cause.

Sipeed's [board documentation](https://wiki.sipeed.com/hardware/en/tang/tang-nano-20k/nano-20k.html) notes the debugger UART can produce garbled characters; that does not establish the cause on this board. No BL616 firmware, driver or clock generator was changed.

**SDRAM result is unresolved.** There is no substantiated `rs=5 err=00000000`, and S2 fault injection was not done because the log could not be interpreted. Actual source switches among read points 4, 5 and 6. We conclude neither that memory works nor that it fails.

## Next bench connection at work

The board now boots the confirmed test pattern. Keep M2a logs for a separate UART diagnosis (for example, an independent serial adapter and verified signal path) before using a memory result for M4. TVP module and other equipment are at work; RX5808 had not arrived. No TVP, RF, dual-video or new menu feature was tested here.

Private originals, contracts, build manifest, programming logs, nine UART captures, owner observations and root review are in `private/notes/bench_home_2026-10-20/`. Automation was not resumed by this manual bench work.
