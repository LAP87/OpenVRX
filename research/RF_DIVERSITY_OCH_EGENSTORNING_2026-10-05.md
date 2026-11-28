# RF: receivers, diversity, per-line quality, and self-interference (2026-10-05)

RF-side analysis of robust analog video. Builds on `MOTTAGARE_ALTERNATIV.md`, `C5VRX_OCH_OPENDRONE_2026-10-03.md`, `BANDPASSFILTER_DIVIMATH.md`, Puck `design/PUCK_2027_KONCEPT.md` (antennas/EMI), and review 2026-10-05 (D-5, M-7), without repeating them. No hardware measurements. Lifecycle checked with manufacturers 2026-10-05. Evidence types are datasheet, source, forum/user report, calculation from stated formula, or unverified hypothesis.

## Summary and actions

No other analog 5.8 GHz video receiver IC was found beyond RichWave RTC6715 and newer RTC6716S (no open datasheet). RichWave still lists RTC6715 (no lifecycle tag); it is in HDZero Goggle 2. Keep two RX5808 modules in prototype. Biggest expected gains are outside IC: antenna height, self-interference in 470–490 MHz IF (decoder clock harmonics and TMDS energy), and image-independent per-line quality metric. Line selection captures most diversity benefit: calculated 10.2 dB of maximum 11.7 dB at 1% outage with equal branches. Patch+lollipop covers more directions but protects less against fading than equal antennas. RSSI alone is weakest; video-band noise/FM clicks warn earliest, sync errors are latest but only direct sign of tearing.

| # | Action | Expected benefit | Effort |
|---:|---|---|---|
| 1 | Raise antennas from ground, tripod/legs ~1.5 m; if worn, chest height with patch forward | Up to 23.5 dB at low flight height beyond two-ray breakpoint (calculated); avoid >10 dB body shadow | Mechanical |
| 2 | Measure self-interference in IF near receiver threshold; then shield can, filter receiver wires, bond HDMI shell to display | Unknown until measured; comparable measured cases show noise floor +20–25 dB and shielding recovers 10–12 dB | Low/medium |
| 3 | Separate 5 V per receiver after linear regulator; coax CVBS | May remove supply-borne pattern; amount unverified | Low |
| 4 | Image-independent per-line quality: count luma outside 16–235 in gateware, per-receiver sync separator, video-band noise detector | Covers mixer blind spots (M-7), warns before sync loss | No hardware to analog chain per receiver |
| 5 | Weighted row blend, weight ∝ 1/noise variance | Up to 3 dB less noise when rows equally good; never worse than best row (calculated); requires #4 | Gateware |
| 6 | Band-pass + LNA ahead of each RX5808 | Could lower module NF by ~2.5 dB; 2.5–7.5 dB if module NF 5–10 dB (unverified); reject 2.4 GHz transmitter | Medium, RF PCB |
| 7 | RSSI per line via ADC | Small benefit alone; needed for display/conditions on other metrics | IC + four pins |
| 8 | Compare two identical antennas vs patch+lollipop using snow log | 1% outage fading gain: 10 dB equal branches, 5 dB with 10 dB imbalance (calculated) | Measurement only |
| 9 | Custom RF board with 2× RTC6715, shared 8 MHz reference, known IF filter, BBOUT2/RSSI taps | Exposes hidden signals; justified only by results of #2/#4 | High |
| 10 | Combine before detector (I/Q into FPGA) | Theoretical +1.5 dB over selection at 1% outage and 3 dB lower FM threshold for equal branches | Research project |

## 1. RTC6715 and RX5808 facts

| | RTC6715 IC | RX5808 module |
|---|---|---|
| Reference | [RTC6715-DST-001](https://opendevices.ru/wp-content/uploads/2015/02/7058r.pdf), rev V0.2 Sept 2007, preliminary | Product Specification V1.0, 2010-09-02 |
| RF range | 5725–5865 MHz | 5705–5945 MHz |
| Sensitivity | Typical −85 dBm, 15 kHz tone, ±2.5 MHz deviation, 20 kHz LPF, SNR 43 dB; not a video figure | Typical −90 dBm, min −88; no test conditions stated |
| IF | 479–480 MHz; LO=RF−479 MHz in 2 MHz steps, so IF 480 on even/479 on odd channel frequencies (calculated) | Unspecified |
| IF filter | External: IFOUT pin 43 → filter → IFIN pin 20, 50 Ω at 480 MHz; bandwidth unspecified | Unspecified |
| Demodulator | Internal 480 MHz VCO (pin 41, reg 04h) | — |
| RSSI | 0.5–1.1 V for −91…+5 dBm, pin 18; response time unspecified | Pin 9, no data |
| Video | 1 Vpp into 75 Ω after clamp | 0.9–1.1 Vpp, 75 Ω, bandwidth 0–8 MHz |
| Audio carriers | 6.0/6.5 MHz | 6.5 MHz |
| Supply | 3.1–3.5 V, 146 mA | 3.5–5.5 V, 170 mA typical |
| Temperature | −40…+85°C | −10…+85°C |
| Startup channel | 5865 MHz | — |

Neither doc specifies NF, image rejection, maximum input, or RSSI response time. IF filter sits on module. Forum report: RC832 had 480 MHz NDF4010 SAW; one MM208R V1.3 batch used HDF429 (429 MHz, wrong) instead ([FPV community forum](https://fpv-community.de/threads/)). NDF4010 datasheet not found. Example class: Tai-Saw TA0421A, 480 MHz/50 Ω, ≥20 MHz 2 dB bandwidth (typ. 24.3 MHz), ≥40 dB attenuation at 45 MHz offset ([datasheet](https://www.taisaw.com/)). Not selected; read markings on purchased modules.

RSSI span 0.6 V over 96 dB gives ~6.25 mV/dB if linear (calculated; datasheet gives endpoints only). Bottom −91 dBm is 6 dB below datasheet sensitivity. Modules differ: rx5808-pro-diversity stores min/max per module ([source](https://github.com/sheaivey/rx5808-pro-diversity)); TBS Fusion has calibration routine ([manual](https://www.team-blacksheep.com/media/files/tbs-fusion-manual.pdf)). RichWave lists RTC6715 as 5.8 GHz receiver, 48L QFN 7×7, no lifecycle tag; datasheet gated by login ([product table](https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8)). IC used in HDZero Goggle 2/BoxPro (source) and a two-channel module shown 2026 ([LongLink LLAMRX58DA](https://)). Manufacturer status unverified; ask RichWave/distributor before custom RF board. RX5808 module has no published lifecycle.

Known changes: SPI mode is enabled through SPI_SE pin 7; remove a resistor on modules without SPI mode (datasheet pp. 3–4, 7; [SPI mod guide](https://github.com/sheaivey/rx5808-pro-diversity)). Disable audio demodulators by writing register 0Ah=`10DF3h` instead of default `10C13h`; same setting in rx5808-pro-diversity and HDZero. It disables 6/6.5 MHz oscillators; image benefit unverified.

Alternatives: RTC6716S RichWave 1.2/6.5 GHz, same package but pin compatibility/5.8 coverage unknown; RTC67133 1.2/3.3 (wrong band); no other maker IC found. C5VRX uses Wi-Fi radio I/Q at 40 MS/s, 4-bit each axis, 6-bit DAC (8-bit under test from 2026-10-04); volume chip since 2025-04-30, firmware v3.0.0 last changed 2026-10-04. No measured sensitivity/range; README says range, near-VTX overload, long runs need testing; undocumented diagnostic mode. HDZero analog uses one RTC6715 with RSSI ADC 10×/s, no diversity. SteadyView controlled using RTC6715 frame/register math in ExpressLRS Backpack, IC marking unverified. RapidFire has two modules; forum claims MM238R/RTC6715. TBS Fusion replaceable receiver boards; vendor −96 dBm without conditions, 2025 board has more bands/no audio; IC unverified.

## 2. Diversity for wideband FM video

Two independent Rayleigh-faded branches with equal mean power ([Adve, University of Toronto](https://www.comm.utoronto.ca/~adve/): equations 14,16,27,32,46):

| Method | Mean SNR gain | Gain at 1% outage | At 10% | Requirement |
|---|---:|---:|---:|---|
| Selection | +1.8 dB | 10.2 dB | 5.6 dB | Quality metric per branch |
| Equal-gain combining | +2.5 dB | Between selection/MRC; ~0.6 dB below MRC at 1% BER (section 6) | — | Same carrier phase |
| Max-ratio combining | +3.0 dB | 11.7 dB | 7.0 dB | Phase and amplitude weights |

Outage means SNR below threshold; 1%/10% gains calculated from stated equations. Branch correlation below 0.5 has little effect (section 8).

Pre-detector combining needs phase information. Two RX5808 have separate crystals/synthesizers, so phase drifts; needs shared reference, phase shifter, control loop at IF (RTC6715 exposes IF between IFOUT/IFIN) or I/Q. After detection both signals are same video and can be selected/blended without phase control. Cost: post-detector selection cannot lower FM threshold. Below ~10 dB carrier/noise, demodulator adds clicks above smooth noise ([NASA CR-120492](https://ntrs.nasa.gov/citations/19720016072), pp. 2–5). Equal branches combined before detector add 3 dB carrier/noise (calculated), shifting threshold likewise. Drone Racing League patent uses A/D, FIFO sync, D/A, analog weighted blend based on RSSI because simple switching interrupts while image resynchronizes ([US 9,813,659](https://patents.google.com/patent/US9813659B1/en)).

Selection with weaker branch below stronger (calculated from Adve eq. 12; gain over strong branch alone):

| Weaker branch | equal | −3 dB | −6 dB | −10 dB | −20 dB |
|---|---:|---:|---:|---:|---:|
| Gain at 1% outage | 10.2 | 8.7 | 7.3 | 5.4 | 1.3 dB |
| Gain at 10% outage | 5.6 | 4.1 | 2.8 | 1.3 | 0.0 dB |

Patch typically has 6–8 dB more gain in its lobe than lollipop and 10–20 dB less backward (catalog figures, selected antennas unverified). Pair gives estimated 6–7 dB fading gain in patch lobe, 1–5 dB outside; remaining value is directional coverage. TBS says Fusion need not use identical antennas. A user report says mixing works best with identical antennas (`docs/bench/SPEEDYBEE_STANDALONE.md`). No published analog-FPV diversity gain measurements found.

| Signal | Detects | Misses / caveat |
|---|---|---|
| RSSI | Total power in IF: carrier, interferers, and noise | Multipath distortion; interferer can raise RSSI as image worsens; bottoms at −91 dBm |
| Baseband video-band noise | Demod noise (rises with frequency), clicks, distortion, beat tones independent of picture | Need band without audio carrier. Philips TEA6101 (1992) uses high-frequency components + level; Sanyo patent US 4,977,615 high-pass filters FM detector and adjusts threshold by field strength. |
| FM clicks | Threshold crossing itself; one click is one-cycle phase jump. After 8 MHz LP peak ~16 MHz, exceeding video deviation of a few MHz (calculated) | Does not see noise above threshold; NASA CR-120492 ch. II |
| Sync | Tearing/rolling | Noise until sync damaged; low-frequency sync is large and FM noise lowest there |
| Snow Σ|ΔY| | Noise plus picture detail | Flat lines/content changes |

RTC6715 has internal squelch (reg 09h) but no noise output. Open rx5808-pro-diversity reads RSSI via ADC and switches when other receiver is 2 percentage points stronger for 5 ms (receiver.cpp); HDZero one receiver samples RSSI every 100 ms; C5VRX one receiver, fusion selects gain. RapidFire/Fusion/SteadyView closed; vendor claims noise detection/image processing without details. Per-line choice at 64 µs is ~80× faster than open precedent.

For two rows same picture, independent noise, σ₁²≤σ₂²: equal average variance `(σ₁²+σ₂²)/4`, better than best row only if σ₂²<3σ₁² (4.8 dB). Inverse-variance weights `w₁=σ₂²/(σ₁²+σ₂²)`, `w₂=σ₁²/(σ₁²+σ₂²)` yield variance `σ₁²σ₂²/(σ₁²+σ₂²)`, always below best. Current rule blends only when HF-energy differs <15%; use this margin only once metric truly represents noise. M-7 lateral jitter between decoders applies for any weights.

## 3. Per-line quality signals

Line duration 63.6 µs NTSC / 64 µs PAL. Tang Nano 20K has no free ordinary pins (`OpenVRX-Core: gateware/BRINGUP.md`, §5), so options except 0 cost pins or wait for larger FPGA.

| Method | Parts/pins | Measurement | Limitation |
|---|---|---|---|
| 0. Count luma samples outside 16–235 per line | None / 0 | Content-independent click metric | Unknown whether TVP5150 passes clicks; 0Dh=`47h` may enable extended code, not checked against SLES209E; camera whites/OSD may exceed 235 |
| A. RSSI A/B comparator | TI TLV3201 Active / 1 | Which receiver stronger | No absolute level; module variation needs trim; RSSI limitations above |
| B. RSSI ADC | TI ADC124S021 Active, 4-ch 12-bit, 50–200 ksps SPI / 4 | RSSI each receiver/line, two channels spare | RSSI response unknown; measure with pulsed signal |
| C. Video-band noise | OPA356 buffer → ~7–8 MHz bandpass → AD8307 logarithmic detector → ADC B / no extra beyond B | Per-line image-independent noise, clicks/multipath | High impedance tap before 2×37.4 Ω divider. Scope/FFT first: is noise present at 7–8 MHz, where audio carrier? Clock harmonics may beat at 6–7.8 MHz too. |
| D. Click counter | Two TLV3201/window per receiver / 1–2 per receiver | Click count per line | Thresholds track sync tip; proposed, untested |
| E. Sync separator | TI LMH1980 Active / 1–2 per receiver | Receiver H-sync jitter/missing pulses per line, before TVP lock bits polled every 20 ms | No noise metric until sync fails |
| F. Parallel baseband ADC beside decoder | ADI AD9280 Production, 8-bit 32 MSPS / 9 per receiver | Gateware computes noise at sync tip (4.7 µs blank region), clicks, sync | Does not fit Nano 20K; most gateware work |

With noise density rising as f², 7–8 MHz band has 1.3 dB more energy than 0–5 MHz total (calculated; assumes module does not filter it; spec says 0–8 MHz). GW5A-25 internal ADC is delta-sigma, 0–1 V, one input at a time; shortest conversion `(128+20)` cycles at 2.5 MHz=59 µs (UG299 tables 2-2, 3-5, 3-6), at best every other line per receiver, and RSSI 0.5–1.1 V needs division. Open-tool support unverified. 400 kHz I2C ADC read ~73 µs (~29 bits), so cannot read both receivers every line. Order: start with zero-cost #0 to see if clicks appear in BT.656; E cheapest hardware and sees what HF energy misses; C adds most new information; F can replace C/D/E if enough FPGA pins.

## 4. Self-interference

IF is 479/480 MHz; module filter bandwidth undocumented. Carson estimate gives signal ~18 MHz wide (±2.5 MHz deviation + 6.5 MHz audio); example filter class is 20–24 MHz. These clock harmonics fall in passband:

| Harmonic | Frequency | Offset from IF |
|---|---:|---:|
| 18×27 MHz (TVP SCLK/Tang oscillator)=36×13.5 MHz (BT.656) | 486.0 MHz | +6–7 MHz |
| 34×14.31818 MHz (TVP crystal) | 486.8 MHz | +6.8–7.8 MHz |
| 33×14.31818=35×13.5 MHz | 472.5 MHz | −6.5–7.5 MHz |
| SDRAM 64.8 MHz, pixel 74.25 MHz | None within ±20 MHz | — |

All three are present on every channel. A 27 MHz square with 1 ns edges has 18th harmonic ~43 dB stronger than 215th at 5805 MHz (calculated trapezoid model). Random TMDS at 742.5 Mbit/s (720p) spectral density is 7 dB below max at 480 MHz and 33 dB below at 5.8 GHz; at 1485 Mbit/s (1080p) it is 1.5 dB below max at 480 MHz (calculated NRZ sinc²; real edges reduce 5.8 GHz more).

FM theory, unmeasured: tone at offset Δf creates baseband tone Δf. At 6–8 MHz it is above luma and barely visible on strong signal; on weak signal it competes with carrier and image fails sooner without obvious pattern. Broadband noise acts similarly. Must measure at threshold. Potential coupling paths (not measured): module's 12 pins/cable to decoder and shield-can seams; decoder-to-FPGA cable has one ground per header pin for nine 27 MHz signals (B-7), likely radiator.

At 5.8 GHz, Puck concept harmonics recalculated: 78×74.25=5791.5; 79×74.25=5865.75; 89/90×64.8=5767.2/5832.0 MHz. Add 215×27=5805 MHz (A4) and 405×14.31818=5798.9 MHz, 1.1 MHz from F4.

Mitigation evidence: seam estimate `SE≈20log(λ/2L)` (Brewer/Fenical): 5 mm slot gives 14 dB at 5.8 GHz, 36 dB at 486 MHz; 2 mm 22 dB and 1 mm 28 dB at 5.8. Thus Puck rule <5 mm gives 36 dB IF but only 14 dB 5.8. Intel USB 3.0 measurement: noise floor rose ~20 dB in 2.4 GHz with drive attached and ~25 dB at connector; fully shielded drive lowered noise ~12 dB; chassis-bonded connector shell + rear shield at least 10 dB ([Intel 2012](https://www.usb.org/document-library/usb-30-radio-frequency-interference-impact-24-ghz-wireless-devices)). Raspberry Pi 4 2560×1440 TMDS clock 2.415 GHz interfered with Wi-Fi ch.1 ([2019 measurement](https://www.raspberrypi.com/news/)). Only SDRAM clock is movable for us; TVP crystal/27 MHz and pixel clock fixed. Spread spectrum lowers narrow measurement peak, not total radiated energy; little help to ~20 MHz receiver, converts fixed tone to sweep (reasoning, unmeasured). No per-receiver supply filter result found.

Add to Puck measurement plan: wired VTX in shield box → attenuator → splitter → both receivers at just above threshold (remove multipath); snow log with decoder board, HDMI cable, receiver B, 2.4 GHz radio 30 cm away, Wi-Fi/backpack each toggled; RSSI with 50 Ω antenna termination and digital section off/on (6.25 mV/dB, only sees above about −91 dBm); near-field probe/simple SDR around 470–490 MHz by receiver shield/wires.

## 5. Other RF-chain details often missed

- **Height above ground:** two-ray model breakpoint `d=4πh₁h₂/λ`; beyond it power falls as d⁴ and scales with antenna height squared ([formula](https://en.wikipedia.org/wiki/Two-ray_ground-reflection_model)). λ=51.7 mm. Ground receiver at 0.1 m and aircraft at 1 m → breakpoint 24 m; aircraft 5 m → 122 m. Receiver at 1.5 m → 365 m / 1.8 km. Beyond breakpoint, 0.1 vs 1.5 m differs 23.5 dB (calculated, flat-ground simplified model).
- **Body shadow:** body between antenna and transmitter costs >10 dB for most 5.8 GHz indoor placements ([Yoo et al., IEEE TWC 2016](https://doi.org/10.1109/TWC.2016.2520935), Table II); outdoor reflections may fill in, unverified.
- **Image frequency:** LO below signal, so image `RF−2×IF≈RF−958 MHz`, or 4767–4917 MHz for 5725–5875. Second harmonic of 2.4 GHz band (4800–4967) overlaps image for channels 5758–5875 (calculated). Handheld radio and 2.4 GHz devices (Wi-Fi/backpack) could couple through image; hypothesis because image rejection/transmitter harmonic levels unknown. Image lies 80–230 MHz below Divimath filter passband; rejection there unspecified. Fundamental is separate issue: 1 W at 0.3 m gives ~0 dBm at antenna (isotropic, calculated).
- **LNA/filter options:** Qorvo QPL9503 Production: 0.6–6 GHz, 21.6 dB gain, 0.9 dB NF at 5.5 GHz, shutdown pin; ADI HMC717A Recommended for New Designs: 4.8–6.0 GHz, 14.5 dB, 1.1 dB. With 1.5 dB pre-LNA filter, system NF ~2.5 dB (QPL9503) or 2.9–3.6 dB (HMC717A) for module NF 5–10 dB (Friis calculation); but 15–22 dB less overload margin. 25 mW at 1 m with 8 dBi patch gives ~−24 dBm (14 dBm +2 dBi TX +8 dBi RX−47.7 dB). Filter should reject 2.4–2.5 GHz and image band. No part selected.
- **Loss before first gain stage** (pigtail/connector/filter) costs sensitivity dB-for-dB.
- **Power:** IC 3.1–3.5 V, module 3.5–5.5 V implies onboard regulator (inference; no schematic). Ripple rejection unknown. Rev A feeds receiver from FPGA 5 V through PTC. Consider linear regulator each receiver, e.g. ADI LT3045 (Recommended for New Designs), 500 mA, 76 dB rejection at 1 MHz.
- **Video load:** 75 Ω source into 2×37.4 Ω divider gives 0.45–0.55 Vpp at TVP, below 0.75 Vpp limit. Any extra tap (detector/CVBS/DVR) must be high impedance or it halves level.
- **Temperature:** RX5808 rated −10°C; IC −40°C.

## Unverified and 2026-10-17 Bardwell addendum

Unverified: RX5808 NF, image rejection, max input, RSSI response, SAW type/bandwidth in purchased modules; video noise at 7–8 MHz/audio carrier; RTC6715/6716S lifecycle; RapidFire/Fusion IC (forum says RTC6715); C5VRX sensitivity/range/near-VTX behavior; whether FM clicks appear as luma outside 16–235 after TVP; image-frequency interference and inter-receiver LO leakage; analog-FPV diversity benefit (no published measurements).

Joshua Bardwell's 5m43s livestream “ESP32-C5 As An Analog Video Receiver!” transcript read 2026-10-17: he said cheap VRX use 5808, good modules use a more sensitive IC but could not name it. This is an opinion. Our evidence (RapidFire MM238R/RTC6715 forum claim; Fusion forum claim; SteadyView uses RTC6715 register protocol; HDZero one RTC6715) points toward same IC with better surrounding circuitry (LNA/filter/power/fusion), but Fusion/RapidFire markings remain unverified. Bardwell said RX5808 price went from ~$8 to ~$40 in 2026 due to RichWave scarcity; his figures only. Buy modules early if needed; lifecycle risk is in Puck `LIFECYCLE.md`. C5VRX and CapnBrys `widscan58` use same radio; sensitivity vs RapidFire/Fusion/SpeedyBee unknown to him too. Lap-timer use (one C5 scans eight channels) drives project. Treat C5VRX as low-cost experiment, not receiver replacement until range is measured.

Sources beyond inline citations: [RTC6715 preliminary datasheet](https://opendevices.ru/wp-content/uploads/2015/02/7058r.pdf), [RX5808 Product Specification V1.0](https://www.skyworksinc.com/), [RichWave](https://www.richwave.com.tw/en/page_prd_new.aspx?Id=8); [HDZero `rtc6715.c`](https://github.com/hd-zero/hdzero-goggle/blob/main/src/driver/rtc6715.c), [ExpressLRS Backpack](https://github.com/ExpressLRS/Backpack/blob/master/src/steadyview.cpp), [rx5808-pro-diversity receiver](https://github.com/sheaivey/rx5808-pro-diversity/blob/master/receiver.cpp), [C5VRX](https://github.com/Twotoz/C5VRX); [TI ADC124S021](https://www.ti.com/product/ADC124S021), [OPA356](https://www.ti.com/product/OPA356), [ADI AD8307](https://www.analog.com/en/products/ad8307.html), [TI LMH1980](https://www.ti.com/product/LMH1980), [ADI AD9280](https://www.analog.com/en/products/ad9280.html); NASA CR-120492 and Drone Racing League patent linked above.

The [original source list](https://github.com/LAP87/OpenVRX/blob/882b0c08c16b930cd6f80d19a871a5315fac581d/research/RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md) preserves the full set of references for this dated survey.
