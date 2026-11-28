# Gateware plan: two TVP5150AM1s → mixer → field store → 1080p60

> Historical draft, 2026-10-01. It predates the implemented 720p architecture. Current status and limits are in Core `gateware/README.md`, [Work plan](ARBETSPLAN.md), and [pre-hardware baseline](RELEASE_v0.1-prehw.md).

Target was Gowin GW2AR-18 (Tang Nano 20K prototype, then rev A). References at drafting: TI TVP5150AM1 datasheet SLES209E, Gowin DS226, Sipeed design, and an external VHDL scaler. The project later adopted CERN-OHL-S-2.0; no GPL-derived source was copied. See [licence decision](BESLUT_2026-10-12.md).

## Early architecture proposal

The external reference was useful for BT.601/656 handling and register discovery, but its Xilinx MMCM genlock and lack of frame store were unsuitable for Gowin. The proposed replacement was:

- Each TVP clock domain: BT.656 receiver with EAV/SAV, F/V/H, line counter, word check, and actual sample-counted line length; line metrics for sync errors, 1716 NTSC / 1728 PAL timing, luma high-frequency energy `sum(|Y[n]-Y[n-1]|)`, and mean luma.
- Per-channel four-line BSRAM ring, then paired line selection/mixing. Choose lower error score (lock, weak signal, sync errors, length error, HF energy), with hysteresis; blend when quality is close. This metric was a hypothesis to validate with data.
- Field writer/reader in SDRAM with triple buffering; bob deinterlace first, then optional motion-adaptive; scaler from 720×480/576 to 1440×1080, centered in 1920×1080; OSD; 148.5 MHz 1080p60 timing and BT.1120 to LT8618SX.

The proposed SDRAM load was roughly 21 MB/s writes plus 21–50 MB/s reads; 32-bit SDR SDRAM at ~100 MHz provides 400 MB/s raw but refresh/arbitration costs matter. The proposal called for a read-priority arbiter. Early estimate: about 230 kbit BSRAM (46 blocks, 828 kbit available), fewer than 16 multipliers (48 available), LUT count unknown (20,736 available), and two PLLs.

## Review notes and unresolved assumptions

Review confirmed 1080p60 timing (2200×1125×60 = 148.5 MHz), TVP register addresses, 89h bit 6 meaning, and 59.94→60 frame repeat about every 16.7 s. The original write-bandwidth estimate was corrected. Design requirements added:

1. SDRAM arbiter budget must include row changes and refresh.
2. TVP register 0Dh default 47h; verify embedded-sync 8-bit BT.656 bits rather than assuming the external reference’s 40h (separate sync pins).
3. Carry EAV field identity through clock crossing and SDRAM for deinterlacing.
4. Size asynchronous FIFOs for phase, lock changes, and damaged lines; measure them.

The 148.5 MHz PLL ratio is 27×11/2, not a fractional ratio, though VCO limits still need checking.

## Early Tang Nano pin budget

Tang Nano 20K has 34 free header I/Os; its HDMI pins are separate. M1 with one TVP needs 9–11 pins; M4 with two TVPs plus I²C/reset needs 22. Two TVPs plus 16-bit BT.1120 exceeded the 34-pin budget (39). One TVP plus BT.1120 fit (29), while two TVPs plus 8-bit DDR BT.656 was estimated at 31 but needed an adapter board and was unverified at 1080p60.

The draft therefore proposed M1–M4 on onboard 720p HDMI and testing 1080p with one TVP + LT8618SX before a full dual-decoder custom board. The project’s later measured/implemented direction is documented elsewhere; these options are historical.

## Mixer validation method proposed

Before judging the algorithm, align recordings from two same-channel receivers per frame, detect dropped/duplicated images, and use a visible timing marker. Compare mix against A-only/B-only on identical content (noisy-line share, noise level, visual review). USB captures are only an offline prototype; exact field/line identity requires simultaneous raw BT.656 from both decoders in FPGA M4. Prototype candidate rules in Python, then port winner to RTL using the same vectors.

## Milestones in the 2026-10-01 draft

| Milestone | Draft delivery | Later record |
|---|---|---|
| M0 | Open-toolchain 720p pattern on Tang HDMI | Built/simulated 2026-10-01 |
| M1 | One TVP capture to BSRAM and 720p | Built/simulated 2026-10-01; no I²C needed for passive tap |
| M2 | SDRAM buffer, free-running output, latency measure | Built/simulated 2026-10-01/02, including M2s |
| M3 | Capture data and prototype mixer in Python | Two-receiver capture was a planned experiment |
| M4 | Two channels and line mixer | Built/simulated 2026-10-02 (`top/m4_dual_mix.v`) |
| M5 | LT8618SX / 1080p60 BT.1120 to XR glasses | One-TV Puck path built/simulated 2026-10-02 (`m5c_moneagle_1080p.v`) |
| M6 | OSD and motion-adaptive deinterlacing | Proposed; current implementation differs; see Core README |

## M4 implementation recorded 2026-10-02

Capture pipeline: `chan_capture` (`bt656_rx`, word packer, line marker/metrics) per TVP clock → async FIFO → `mix_chan` (four-line BSRAM ring in SDRAM domain) → `line_mixer` → existing M2 `fb_backend` (SDRAM triple buffer, 720p60).

The initial integer rule matched Python prototype: blend if `|hfA-hfB|×256 < 38×max`; switch only if other is >64/256 better, retaining hysteresis. A line with invalid sync or length outside 1716/1728 ±2 loses to a good line. Pair on `(field,line)`. Unpaired-line, queue, and timeout behavior is described in the contemporaneous Core history; this policy was later revised and should not be treated as current specification.

Verification at that point: `line_mixer_ref.py` was bit-exact oracle; `sim/test_mixer.py` compared every choice and all 17,640 words under different source clocks (37.00/37.07 ns), 3.3 µs phase offset, random per-line noise, damaged sync, and missing line. Additional test silenced current channel A.

Known gaps at the time: real TVP lock/weak/lost-lock behavior was unmeasured; only H/V lock affected bad-line status; blend averaged all four Cb/Y/Cr/Y bytes with round-up. TVP init was 00h=00h, 03h=0Dh, 0Dh=47h in this draft; current validated settings/status are in Core README and AGENTS.md.
