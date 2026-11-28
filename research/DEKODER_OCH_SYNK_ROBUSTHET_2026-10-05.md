# Decoder stage and sync robustness (2026-10-05)

Research only; no measurements. Continues `DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md`, `CVBS2HDMI_2026-10-04.md`, `ALTERNATIVA_VAGAR_2026-10-02.md`, `MOTTAGARE_ALTERNATIV.md`, and review 2026-10-05 (M-1–M-7, V-1, V-2). Lifecycle status checked on vendor pages 2026-10-05.

Evidence labels: **[D]** datasheet/vendor product page; **[K]** code; **[P]** patent; **[T]** vendor statement without technical detail; **[F]** forum/user report; **[H]** hypothesis/reasoning requiring measurement.

## Assessment and priorities

The weakness appears less about decoder choice than FPGA trusting decoder line/field numbering. TI says TVP5150AM1 may output partial fields and corrupt streams during signal loss/noise [F, TI employee]. No other decoder has demonstrated better behavior on FPV signal; only FPV report found for ADV7282A was negative [F]. Decoder IC adds about two lines (~0.13 ms) [D, TW99xx]; latency is dominated by frame buffering, not decoder.

| Priority | Action | Expected value / effort |
|---:|---|---|
| 1 | FPGA flywheel timebase: place lines by arrival time, use channel phase offset as quality metric, trigger genlock from timebase (section 5) | High: addresses failure classes M-2 to M-5/V-2 and sees tearing HF energy misses (M-7); medium effort: model, RTL, randomized tests, no new hardware |
| 2 | Configure decoder over I2C: force video standard and TV/VCR mode; read sticky lost-lock and line counts | Detects brief dropouts and mode mismatch; low hardware cost |
| 3 | Hide bad lines with line/field memory | Better dropout image; choose policy based on motion artifacts and BUF/LOW latency |
| 4 | Test TW9990 on evaluation board before considering replacement | Datasheet suggests better lock/status observability, but no evidence it performs better on FPV |
| 5 | Consider direct ADC hybrid as measurement tool | Gives independent sync/noise captures; not a proven replacement for decoder |

## Decoder and receiver evidence

Commercial receiver internals and patents do not establish their algorithms. Patents US 9,813,659 B1 / US 10,499,003 B2 (Drone Racing League, priority 2016-05-11) describe a common sync reference before mixing. HDZero code has one RTC6715 analog receiver; rapidFIRE/Fusion/SteadyView/ClearView/SpeedyBee/Wildfire implementation remains undocumented. Reported rapidFIRE lock time is adjustable; ClearView claims 5–30 s acquisition. These are vendor/forum statements, not measurements of our system.

### TVP5150AM1 configuration opportunities

Per TI SLES209E:

- Register `0x28`: force NTSC (`0010`) or PAL (`0100`) rather than default autoswitch. Two noisy decoders could otherwise choose differently.
- Register `0x02` bits 5:4: set same TV/VCR mode on both. In auto mode, one decoder may select VCR filtering while the other does not, making HF quality comparison inconsistent [H]. Test which mode retains lock best.
- `0x88` bit 4 is sticky “lost lock since status register #1 was last read”; poll to see dropouts shorter than 20 ms. Poll more frequently if useful, but datasheet does not state internal update rate.
- `0x84/0x85`: measured line count per picture; reveals 240p/288p and nonstandard totals.
- Lock pins: rev A routes pins 23–26 to test points and pin 27 only to a resistor (`Puck: design/rev_a/dekoderkort.py:318-326`). Selector logic in datasheet fig. 3-12. Linux driver uses INTREQ for lock changes [K].
- Time processor partly uses internal microcode (§3.7). Datasheet says latest patch release is highly recommended (§3.21.44); whether TI still supplies patch is unverified.

**Most promising alternative: TW9990.** Datasheet, not measurement, supports real-time lock pin, weak-signal and non-interlaced-source flags, configurable lock times, documented delay, no firmware patch, and datasheet updated 2023. XTI takes external 27 MHz clock, so one oscillator could drive both [H]. Missing evidence: better lock than TVP5150AM1 on FPV signal. Test on evaluation board with same weak signal before layout.

ADV7842 (ADI, Recommended for New Designs) reportedly can free-run decoded image [F], but is HDMI receiver and sold only to HDMI adopters [D], so not relevant.

| Replacement | I2C | BT.656 receiver | Other |
|---|---|---|---|
| TVP5151 | Same Linux driver as TVP5150AM1 [K] | Unchanged | 27 MHz crystal |
| TW9900/TW9990 | New register map; status `01h`, `31h` | Essentially unchanged: 8-bit BT.656, line-locked clock | MPOUT pin |
| ISL79988 | New register map | New: 54 MHz, channel ID in EAV/SAV, per-line header | One clock domain/FIFO less; 9 pins vs 18. Outputs complete lines in completion order, making arrival timing coarser [H] |
| ADV family | New register map | Essentially unchanged | Avoid: NRND |

## Direct digitization and sync recovery

CVBS2HDMI (MIT) was the only complete open HDL color decoder found. Other open tools are software: `ld-decode` and `vhs-decode` (TBC, dropout correction, PAL comb filter).

Robustness lessons from CVBS2HDMI lab log [K] and ADV7180 datasheet [D]:

- **Sync separator:** low-pass to remove chroma before thresholding; pulse width distinguishes H/V. Detection and position need different thresholds: high threshold finds sync but gives poor position; low gives accurate position but misses pulses. ADV7180 uses coarse threshold crossing then adaptive interpolation.
- **DC restoration:** digital from black level. Analog clamping disturbed sync (prior note).
- **Horizontal flywheel:** learn line period; force line starts only once locked. CVBS2HDMI rules: never learn period from counter whose forced starts also reset it; do not run flywheel during acquisition. False lock is possible if a picture edge crosses threshold at same place each line.
- **Vertical:** low level longer than one line may be vertical sync; Renesas core uses a detection window [D].
- **Free-run:** CVBS2HDMI showed 60/60 noise images with `FREE_RUN` versus 1/60 without; reacquired lock after 104–105 lines.
- **Color:** NCO at color-subcarrier frequency, burst phase measured per line with CORDIC. NTSC only.

Resource notes: CVBS2HDMI log reports 58% of GW2A-18 LUTs for design built without DSP/ALU and, for zoom ring, 76% LUT4 plus 44 of 46 BSRAM [K]. M6 already uses 10,330 of 20,736 LUT4; two custom decoders do not fit beside mixer without redesign.

Own decoder could save at most decoder's ~2-line delay (0.13 ms); CVBS2HDMI latency mostly comes from absence of frame buffer, already provided by LOW mode. Downsides: PAL unsupported; 7-sample Y/C average has zero at 3.6 MHz and luma is −3 dB around 1.6 MHz (calculation: 0.443×25.2 MHz/7), while comb filter keeps luma past chroma subcarrier; 8-bit ADC vs decoder's 9–10 bits; no gain control before ADC (their board has termination/AC coupling only); ADC read eye needs calibration [K].

**Hybrid: ADC beside decoders, initially as measurement tool.** FPGA can observe sync before decoder, independent of its lock/firmware; measure noise at known sync tip/black level independent of picture content, complementing M-7. ADV7180 has ST_NOISE register [D], but mixer benefit is unmeasured [H]. Capture/replay raw CVBS as CVBS2HDMI “tape” for real test vectors. AD9280 (ADI, Production) needs 8 data pins + clock per channel; no room on Nano 20K beside two decoders (M6 uses all pins). CVBS2HDMI ADC board can capture one channel standalone. One-pin timing reference per channel is possible with LMH1981 (TI, Active, 50% threshold), but it gives no noise metric and behavior under FPV noise is unproven.

## Time-base correction and concealment

| Practice | Function | Project analogue |
|---|---|---|
| Line TBC | Buffers irregular input timing, reads at steady timing | Decoder line-locked clock + FIFO to system clock; ADI calls its version “mini-TBC” [D] |
| Frame TBC/synchronizer | Stores ≥1 frame; writes input sync, reads independent reference; freezes last good frame on loss (Evertz) [D] | BUF: SDRAM triple buffer, free output clock |
| VTR dropout compensator | Detects FM carrier amplitude dropout; substitutes signal delayed by 1H [P] | Line mixer + concealment. RSSI analogous detector; RX5808 RSSI bandwidth unmeasured [H] |
| `ld-dropout-correct` | Replaces dropout from other field by default; within-field optional (`--intra`) [K] | — |

Bad-line concealment trade-offs (artifacts are geometric hypotheses, not measured): previous line in same field: no extra latency, stair-stepping diagonals and streaks if consecutive losses; average lines above/below: one-line wait (~64 µs), local blur; same line prior field: field memory but opposite parity shifts half-line vertically and content is 17–20 ms old, causing double edges/bands in motion; same line two fields back: no vertical shift, but 33–40 ms old; median of above/below/prior field: field memory + one-line wait, typical deinterlacer method (de Haan/Bellers 1998, not opened), becomes temporal replacement when neighbors bad.

FPV image almost always moves, so previous-field content is displaced. Conceal isolated lines within current field; prior-field replacement suits long dropouts where line repeat would form a flat band.

- **BUF:** one valid bit per line per buffer (3×288 bits). Writer skips bad lines and clears bit. Reader substitutes line above or same line from most recently shown buffer. Merely skipping writes leaves 2–3 fields-old content, sometimes wrong parity.
- **LOW:** no field store (16-line ring); use prior line or average with one-line added latency.

## Flywheel proposal: benefits and failure modes

Proposal: FPGA line/field counters lock slowly to timing from healthier decoder. Place each line by arrival time; conceal bad/missing lines. Core commit `57cd08d` currently numbers lines from vertical lock and pairs same-number lines within `T_PAIR=1,024` cycles (15.8 µs). That compares channels; flywheel supplies reference when one channel is absent or field phase wrong.

**Benefits:** both receivers share source timing from same VTX (rrk1); decoder numbering fails under interference. TI says TVP outputs partial fields/frames on connect/disconnect and corrupt streams with signal loss/noise [F]. Earlier precedent: windowed sync recovery/flywheel (BBC patent US 5,495,294), common sync before mixing (DRL patent), frame synchronizers, rrk1 HDMI-side flywheel. ADV7180 has line-length measurement/prediction [D]. CVBS2HDMI free-run resulted 60/60 visible noise images vs 1/60 [K]. Phase offset directly measures tearing; HF energy cannot see it (M-7) [H]. Genlock should trigger from timebase, not each field start (V-2) [H].

**Risks:** arrival time is meaningful only while decoder H-PLL is locked; BT.656 line timing comes from PLL, not directly from input sync. When unlocked, TVP free-runs (“Even when lock is lost the TVP will generate free running syncs”, TI E2E search snippet); ADV7180 also produces stable HS/VS unrelated to input [D]. A free-running channel drifts through window and may occasionally land inside by chance—require N consecutive lines. PLL jitters on weak signal (“27M output ... huge jitter... fading”, rrk1) [F], unmeasured, so wide window may reduce discrimination. Missing/extra lines occur (ADV7282A FPV had unstable EAV/SAV [F]); counter must tolerate both. CVBS2HDMI caught 3/5 errors by requiring found+forced line starts to sum to line rate [K]. Slow lock can mean slow reacquisition after camera restart, OSD handover, channel change (ClearView 5–30 s; rrk1 20 s). False lock possible if timebase locks to decoder already wrong (CVBS2HDMI). Nonstandard cameras require learned line/field lengths (rapidFIRE changelog [F]). Prior-field concealment causes motion artifacts and only exists in BUF. Different decoder pipeline delay (TV vs VCR mode) would corrupt phase metric [H]. More RTL/model verification; model and RTL diverged once (M-1).

| Decoder state | Line timing | Numbering | Evidence |
|---|---|---|---|
| H/V locked | Tracks input, with PLL jitter | Correct | [D] |
| H locked, V unlocked/wrong field phase | Tracks input | Wrong | [H], undocumented |
| H unlocked | Crystal free-run; phase drifts | Wrong/partial fields at transitions | [F] TI; [D] ADI |
| No source | TVP5150AM1: black with sync | — | [F] TI |

Conditions for proposal [H]: learn line period and field length from consecutive H-locked lines (no nominal assumptions); system clock 64.8 MHz means NTSC line 4,118.4 cycles, PAL 4,147.2 (0.2 pixel/cycle). Mark channel in-phase only after N consecutive lines within window; out-of-phase means bad regardless of HF energy. Use fast acquisition/slow tracking, reacquire immediately if healthy channel stably differs. With no healthy channel, free-run and show noise or last field, never black (“static is acceptable, but the monitor should not blank”, user report). Model with real field geometry and randomized tests before RTL (M-6).

Measure on board first: progressively attenuate TVP input; compare per-line SAV arrival against clean decoder, lock pins and `0x88`; quantify PLL jitter, window width, lock-pin response, behavior after H-lock loss. Measure TV/VCR pipeline delay via pulse in/BT.656 out. Check if lines marked blanking (V=1) still contain picture when V lock is wrong.

## Unverified items and source notes

Unverified: methods in rapidFIRE/Fusion/SteadyView/ClearView/SpeedyBee/Wildfire; ImmersionRC site was down; ClearView article and rcgroups behind bot controls. Most TI E2E pages were read only as search snippets (free-run sync, jitter, patch file). ADV7180 datasheet rev A (2006) was read via mirror; current rev K and UG-637 unavailable. ADV728x sharing CIL/COL registers not checked; lock/interrupt bits confirmed in ADI FAQ. TW9910 datasheet not read. GM7150BC lifecycle inaccessible at CorPro; datasheet v1.7 May 2018 read via distributor mirror. All [H] items need testing.

Core sources: [TVP5150AM1 SLES209E](https://www.ti.com/lit/ds/symlink/tvp5150am1.pdf), [TI output problem](https://e2e.ti.com/support/data-converters-group/data-converters/f/data-converters-forum/535193/tvp5150am1-output-problem), [Linux driver](https://github.com/torvalds/linux/blob/master/drivers/media/i2c/tvp5150.c); [ADV7180 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/ADV7180.pdf), [ADI lock interrupt FAQ](https://ez.analog.com/video/a/documents/do8903/how-to-program-an-interrupt-to-tell-if-the-adv7182-adv728x-has-locked-or-lost-locked), [ADI lock bits FAQ](https://ez.analog.com/video/a/documents/do8904/how-to-tell-if-the-adv7180-adv7182-adv728x-has-locked-to-a-video-source); [TW9990 datasheet](https://www.renesas.com/en/document/dst/tw9990-datasheet), [ISL79987/88 datasheet](https://www.renesas.com/en/document/dst/isl79987-isl79988-datasheet), [LMH1981](https://www.ti.com/product/LMH1981); [CVBS2HDMI](https://github.com/otanl/CVBS2HDMI), [lab log](https://github.com/otanl/CVBS2HDMI/blob/master/CLAUDE.md), [BBC US 5,495,294](https://patents.google.com/patent/US5495294A/en), [Matsushita US 4,245,262](https://patents.google.com/patent/US4245262A/en), [Evertz 7847FSE](https://evertz.com/products/7847FSE), [ld-decode tools](https://github.com/oyvindln/vhs-decode/wiki/ld-decode-tools), de Haan/Bellers, “Deinterlacing: an overview”, Proc. IEEE 86(9), 1998, pp. 1839–1857, [doi](https://doi.org/10.1109/5.705528).

The [original source list](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/research/DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md) preserves the full set of references for this dated survey.
