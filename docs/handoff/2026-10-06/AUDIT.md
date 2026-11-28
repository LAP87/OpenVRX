# Inherited receiver audit, October 5–6

This is the **pre-fix** snapshot. It was read alongside the ongoing 55-test Core run (55 passed in 574.41 s). M4/M6 were simulated and routed. In this checkout, one matched module-level check could pass even when the integrated line sequence was wrong. Later results are in [package D00](RESULTAT.md).

| Top | LUT4 | BSRAM | SDRAM / pixel maximum, MHz |
|---|---:|---:|---|
| M3 | 2,356 | 0 | — |
| M4 | 7,072 | 24 | 85.46 / 110.44 |
| M6 | 10,324 | 24 | 87.90 / 106.81 |

The final M4/M6 routing reports met 64.80 MHz SDRAM and 74.25 MHz pixel constraints. An intermediate M6 placement estimate had failed. Verified versions were Icarus 12.0, cocotb 2.1.0, pytest 9.1.1, Apicula 0.32 and SKiDL 2.3.0.

### Failures that set the work order

- **Line order and channel health.** With three fields, B delayed five lines and explicitly unlocked, the receiver still displayed 65 B lines. Line numbers went backwards 56 times within the same F, and the store would infer 59 field starts from three source fields. Constant F across three scaled pictures also made the reference line counter reach 70 without restarting. The M3 symptom was `fld 000`. [Reproductions](evidence/audit_before_changes/)
- **LOW timing.** A trigger in active video gave a frame of 56 clocks after three normal 168-clock periods. Natural locked operation in that test had a minimum of 154. The existing proof only bounded the maximum frame length. [Core #10](https://github.com/LAP87/OpenVRX-Core/issues/10)
- **SDRAM.** The earlier PLL reference used 225° (`PSDA_SEL=1010`), while OpenVRX used 180° (`1000`). Internal timing could not choose the physical DQ sampling point. A previous simulation also implicated the three-buffer handoff when the source ran slightly faster than output. The audit did not repeat the full phase sweep. [Core #7](https://github.com/LAP87/OpenVRX-Core/issues/7) · [Core #11](https://github.com/LAP87/OpenVRX-Core/issues/11)
- **Decoder recovery.** A missing I²C slave ended with NACK. Holding SCL low kept the master busy after 2,000 cycles. TVP initialization ran once and its error flag stayed set. With one receiver still locked, a late second RX5808 got no automatic retune over the shared serial bus. [Core #9](https://github.com/LAP87/OpenVRX-Core/issues/9)
- **Puck export.** The new script used J6-18 for RESETB. The tracked report still used J6-10 and listed a removed 10 kΩ resistor. Puck's older Core `dec88d6` drove channel state on the proposed reset pin. The export passed an ERC and a check that only compared pin numbers. The missing check was the signal's function. PTC sizing, ESD, grounding, PLL decoupling and component temperature grades needed independent review. [Puck #1](https://github.com/LAP87/OpenVRX-Puck/issues/1) · [Puck #2](https://github.com/LAP87/OpenVRX-Puck/issues/2) · [Puck #3](https://github.com/LAP87/OpenVRX-Puck/issues/3)
- **Display and latency.** No end-to-end 1080p/XR or dual-decoder RF result existed. The 0.1–0.8 ms estimate covered an internal path only. In `pair_delays`, LED edges 10 and 12 could reuse screen edge 16 with lag 6 and tolerance 2, yielding 24 and 16 ms from a single flash. This was a synthetic counterexample.

The audit preserved the inherited files and their hashes. [Original scripts](evidence/historical_scripts/) · [Frozen file identities](provenance.json) · [Subsequent work plan](WORKPLAN.md)
