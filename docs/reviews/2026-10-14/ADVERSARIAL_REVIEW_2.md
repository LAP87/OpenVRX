# Second adversarial review, October 14

Six independent checks examined Core `072dbde` and hub `23e0657`. The reviewed blocks matched Core `bf05ac0`. Two faults were fixed and merged with regression tests and negative controls. Four issues remained at the time. No physical board was tested. [Review scripts and recorded results](repro/README.md).

## Fixed in Core

**RS-1 — a weak but healthy receiver could never take over.** With A unlocked and out of step with B, an RSSI warning made B ineligible to take over. The RTL displayed 69 of A’s 72 bad lines and none of B’s 72 clean lines. Disabling the warning displayed 65 clean B lines, with takeover at decision 19. In phase, B won all 72 pairs. The `fix/weak-receiver-takeover` change separated the preference for a strong *paired* line from the availability of a healthy receiver.

**FL-1 — an interrupted sector erase could load an unwritten record.** A partially erased old record could pass its marker and CRC-8 and appear newer than the latest good record. The next save then erased the sector containing the good record. The test independently flipped zero bits towards one with probability *p*, starting before the 513th save. Across 4,000 images per setting, false loads ranged from 0% at *p* = 0.9 to 23.62% at 0.10. All 3,198 false loads selected the wrong sector for the next erase. These are model frequencies. Bit behaviour on an interrupted XT25F64F erase was unknown. One failing image also reproduced in RTL.

Core `fix/flash-unidirectional-check` stored the count of zero bits in record byte 13 and validated the band and mode ranges. This changed the on-flash format. Older records are ignored. In the regression, all 150 partial-erase images loaded sequence 512. RTL also recovered sequence 512 on two images that fooled the old check.

## Open at the time of review

| Finding | Evidence | Follow-up |
|---|---|---|
| RS-2. RSSI warning lacks a margin between receivers | With both receivers calibrated and 20,000 readings per case, A warned 100% at 19% versus 21%, 87.7% at 15% versus 20 ± 2%, 98.3% at 12% versus 22 ± 4%, and 0% at 18% versus 19%. | Determine a margin or separate release threshold on the bench. [Core #21](https://github.com/LAP87/OpenVRX-Core/issues/21) |
| SC-1. Clean channels tie in table order | A1 won over starting channel F4 when both were clean. Clean R8 won over noisy F4, and noisy F4 was kept if alone. The scan terminates within 200 ms after settling. A flat, locked source can also score zero noise. | Give the starting channel or measured RSSI a tie-break. [Core #22](https://github.com/LAP87/OpenVRX-Core/issues/22) |
| HD-1. AVI range can disagree with the pixels or sink | The HDMI output advertised full range without reading sink QS. Setting `RGB_FULL=0` changed the flag but left 487 of 1,600 decoded pixels outside 16–235. Independent decoding verified packet checksum, BCH, channel mapping, preambles, guard bands and VIC 4/19 for 720p60/50. DVI had no data islands. | Measure the ramp and read sink EDID. See [measurement sheet 16](../../MATPROTOKOLL.md) and [Core #23](https://github.com/LAP87/OpenVRX-Core/issues/23). |
| VI-1. The formal harness omits the second read port | All 8,640 simulated output lines matched for 240, 242, 243, 244, 287 and 288 source lines and both field parities. Top and bottom rows used the intended edge samples. The formal harness and margin checks covered only port A. | Extend the property to `VINTERP=1` and `lb_raddr_b`. [Core #24](https://github.com/LAP87/OpenVRX-Core/issues/24) |

RS-2, SC-1 and HD-1 had strict expected-failure tests. VI-1 identified a coverage gap. Both tested `WAIT_BEFORE_VSYNC` placements met the formal frame-length and vsync checks. The 16-line LOW ring limitation with waiting before vsync remained documented. Full-range display behaviour and the interrupted-erase distribution required physical measurements. [Complete dated review and detailed tables](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/docs/reviews/2026-10-14/ADVERSARIAL_REVIEW_2.md).
