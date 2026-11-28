# For Claude: start here after the home bench

**Same-evening update:** `m2u_uart27` and `m2u_uart64` each produced 39/39 exact rows at 115200 8N1 ([results and raw logs](UART_KLOCKPROV_2026-10-20.md)). Both have IOREG=0; the unreadable M2a test had IOREG=1. This is still not an SDRAM pass. `fix/m0-bounce` is now on Core `a169638`; the owner reports Claude is running the full suite before merge. Do not start a parallel integration run.

The owner asked Codex to sync results to GitHub on 2026-10-20. **M0 works on the physical board, including continued bouncing after a flash power cycle. M2a is not accepted: its UART log is unreadable.** Core `main` remains `8dff8d1`; the corrected M0 image on the board is a separate bench build, not a merged Core change.

## 1. Port the M0 fix into Core — task 46

The original 11-bit x counter wraps at the left edge: `1 - 3` becomes 2046. After frame 778 it alternates between 1 and 2046 while y continues moving. The fix clamps position to the edge before reversing direction; no pins, clocks or video selections changed.

Evidence is preserved in the repo:

- [Patch](2026-10-20/m0-motion/candidate.patch), [original](2026-10-20/m0-motion/original_m0.v) and [corrected bench source](2026-10-20/m0-motion/candidate_m0.v).
- [Testbench](2026-10-20/m0-motion/tb_motion.v), [original trace](2026-10-20/m0-motion/original.trace.gz), [candidate trace](2026-10-20/m0-motion/candidate.trace.gz) and [exported model checker](2026-10-20/m0-motion/check_trace.py).
- [Build manifest](2026-10-20/m0-motion/build.json), [selected original receipts and SHA256](2026-10-20/EVIDENCE.json), and [bench report](M0_RORELSEFEL_2026-10-20.md).

Read existing traces without rerunning the simulation, from the hub root:

```sh
python3 docs/bench/2026-10-20/m0-motion/check_trace.py original docs/bench/2026-10-20/m0-motion/original.trace.gz
python3 docs/bench/2026-10-20/m0-motion/check_trace.py candidate docs/bench/2026-10-20/m0-motion/candidate.trace.gz
```

The original check should confirm the **expected fault**, not healthy motion. The candidate matches the independent model over 5,000 frames and 5,000 hold checks, with at least six visits to each side. The first reader missed Icarus's extra `$finish` line and stopped after the original run. The original trace was preserved and read in a separate continuation; the original native return code was not separately saved. Candidate compile/run have saved rc0. No original run was repeated.

Port only the motion change onto a fresh branch from `origin/main`, add a durable regression test, and follow Core commit/merge rules. The exported testbench isolates motion with stubs and is the exact bench used against `bf05ac0`; when porting to a newer `main`, the DVI stub also needs the `rgb_full` port added since the base. The stub does not verify HDMI or PLL. The private bench test does not meet Core build/full-suite merge requirements.

The image on the board is `bf05ac0` plus the patch, SHA256 `dea73706130d512345e01d3ddc7b6d41d3e80b34144d3c568b33c26bcfc25fd3`, 842,822 bytes. The owner confirmed continued movement after SRAM load and bouncing after USB power removal/restoration. Both clocks passed the 75 MHz build requirement. The binary remains private; this does not imply acceptance of a general Core `main` or the receiver.

## 2. Resolve M2a logging before accepting SDRAM — task 47

M2a was built once from unchanged `8dff8d1`, seed 0, IOREG 1, default phase 10/16, HDMI/VINTERP 0. Build and SRAM load succeeded. At 115200 8N1, 6,232 bytes arrived in 20 seconds, but **no complete valid M2a row**. Eight other receiver settings on the same running design also produced no valid row. The FPGA was not reloaded between reads.

- [All nine raw captures, sizes and hashes](2026-10-20/EVIDENCE.json) are under `2026-10-20/uart/`, including the [first 115200 capture](2026-10-20/uart/baseline.raw).
- The [original reader](2026-10-20/uart/read_uart_original.py), [baud diagnostic](2026-10-20/uart/baud_diagnostic_original.py), [clock/baud diagnostic](2026-10-20/uart/clock_baud_diagnostic_original.py), [M2a build manifest](2026-10-20/uart/m2a-build.json) and [report](MINNE_OCH_FLASH_HEMMA_2026-10-20.md) are preserved. These historical helpers are not instructions to rerun the reads.

Start by reviewing `memtest_core.v`, `uart_tx.v`, `clocks_sdram.v` and the actual serial read settings. Separate what RTL should transmit from what USB delivers. The source selects `rs=4/5/6`; no substantiated `rs=5 err=0` exists. S2 fault injection was not attempted because the log could not be interpreted. There is neither a pass nor a fail for physical memory, and no established cause.

No BL616 firmware, clock generator or driver was changed. Do not repeat the baud sweep or rebuild with different SDRAM phases merely to obtain a green result without a new concrete hypothesis. An independent serial adapter or known UART pattern could separate transport from test logic as a separate experiment. Do not hold S1/S2 while powering the board.

## Board and other decisions

Tang Nano 20K rev 3923 and HDMI display are at home. TVP module and other equipment are at work; RX5808 had not arrived. The board now starts with the corrected M0 bench image. The next wiring step is in [Bench results, October 21](../BANK_2026-10-21.md), with the UART/memory gap above still open.

M0 does not prove TVP, RF, SDRAM, dual video paths or the new menu. The `ui/flight-view` branch remains a separate owner decision; no menu branch was merged or loaded during the bench test. Automation was not resumed. Primary and historical checkouts were preserved; no packages were installed.
