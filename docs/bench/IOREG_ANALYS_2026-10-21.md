# Task 47: how M2a's UART differs from readable controls

These are facts from routed netlists (`build/<top>.pnr.json`, read with Core `gateware/tools/iob_regs.py`), not hardware measurements.

| Build | IOREG | Registers in I/O cells | With CE, SET or RESET | UART output flip-flop |
|---|---:|---:|---:|---|
| `m2u_uart27`, `m2u_uart64` | 0 | 0 | 0 | Logic (DFFSE: CE + SET) |
| `m2u_uart64_ioreg1` | 1 | 1 | 1 | I/O cell: IOLOGICO with CE, CLK, D0, SET |
| `m2a_memtest` | 1 | 50 | 49 | I/O cell: IOLOGICO with CE, CLK, D0, SET |
| `m2a_memtest_ioreg0` | 0 | 0 | 0 | Logic |
| `m4_dual_mix` | 1 | 69 | 52 | — |
| `m6_puck_proto` | 1 | 75 | 56 | — |

IOREG=1 passes nextpnr `--vopt ireg_in_iob oreg_in_iob ioreg_in_iob` (decision 2, 2026-10-12). It moves every flip-flop next to a pad into the I/O cell, not just SDRAM data inputs. In M2a this includes UART `txd` (synchronous SET from reset, bit-rate clock enable), SDRAM address and command outputs (CE, SET or RESET), and 32 DQ input registers (CE). Only `key_i` is a plain flip-flop in an I/O cell (CLK, D, Q).

On the 2026-10-20 bench, `m2u_uart27` and `m2u_uart64` (IOREG=0) each produced 39/39 exact rows. M2a (IOREG=1) produced 82-byte rows at the expected cadence, but with distorted bits that no baud, polarity or bit-order interpretation recovered. See [UART clock test](UART_KLOCKPROV_2026-10-20.md) and [raw captures](2026-10-20/uart/). The only UART-path difference between the readable controls and M2a is the `txd` flip-flop's location and its CE/SET controls.

**Hypothesis:** the I/O-cell registers as programmed by Apicula 0.32 / nextpnr 0.11.1 mishandle CE and/or SET. If true, not only UART rows but also SDRAM address/command signals and DQ capture in all IOREG=1 builds may be affected; their memory results would not establish correct operation.

The decisive board tests were to load these bitstreams from Core branch `bench/bitstreams-2026-10-20`:

| Bitstream | If readable | If garbled |
|---|---|---|
| `m2u_uart64_ioreg1.fs` | CE/SET work in the I/O cell; M2a has another fault | Supports the hypothesis |
| `m2a_memtest_ioreg0.fs` | Memory test can be read without I/O-cell registers | Fault is in M2a's reporting logic |

If supported, the remedy belongs in the build flow, not RTL: allow IOREG=1 to pack only flip-flops without CE/SET/RESET (`iob_regs.py --strict` as a `build.sh` gate), and rewrite DQ capture in `sdram_burst.v` so the pad-adjacent register is a plain flip-flop (capture every clock, qualify in the next stage). Decision 2 (I/O-cell registers) remains useful but would require that rewrite. Neither change was made before the test.
