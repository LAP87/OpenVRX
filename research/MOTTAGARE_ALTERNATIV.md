# Analog receivers with mixing: options surveyed (2026-10-01)

Prices were checked 2026-09-30 to 2026-10-01. “Mixing” means the manufacturer claims the two antenna signals are combined, not merely switched. Performance comments below are user reports, not controlled measurements.

| Module | Combines? | Observed price | Standalone/development notes | User reports |
|---|---|---:|---|---|
| **Skyzone SteadyView X ground station** | Yes: Mix1–3 plus diversity | $193 | Easiest standalone: color screen, wheel, 3.5 mm AV out, USB-C or 2–6S | Stable lock (V3.3 recommended); older SteadyView reportedly rolled in multipath |
| Skyzone SteadyView X Fat Shark module (“STVX”) | Yes | $183 | Screen and wheel; 1.0 Vpp/75 Ω video out; 6.5–26 V | Similar reports |
| **SpeedyBee 5.8GHz Goggles Receiver** | Yes (“fusion”) | €131.25 incl. Swedish VAT (combo) | OLED and 5-way button; Fat Shark pins, so standalone use needs wiring/socket work | Good reports, held image where RapidFire rolled; appears to be discontinued |
| TBS Fusion | Yes (BrainFPV fusion) | $129.99–168.99 | OSD, Fat Shark bay, 5 V; external power kit included | J. Bardwell: “Fusion and Rapidfire have equal performance” |
| ImmersionRC RapidFire | Yes | ~$187–196 (US) | Fat Shark bay; module buttons | Called “holy grail”; no firmware since 2020; sometimes rolls on weak signal |
| **Iftron ClearView Goggle Receiver** | Yes; described as not a diversity receiver, but locks/stabilizes the image | $219.95 | Channel change via goggle buttons makes standalone use awkward | Claims no roll/tearing after 5–30 s lock |
| Skyzone SteadyView V3.3 OEM | Yes | $157 | Controlled through Skyzone goggles UI; unsuitable standalone | — |
| Foxeer Wildfire | Unclear (“dual receiver”) | $199 | 5-way button; 400 mA | — |
| Eachine Pro58 and similar (<$80) | No; ordinary diversity | — | — | Low-cost, no mixing |

## Existing analog goggles as references

| Product | Observed price | Relevance |
|---|---:|---|
| HDZero Goggle 2 | $699.99 | Built-in analog receiver (one antenna shared with HDZero), “zero latency” deinterlacer, analog under 2 ms (manufacturer claim), HDMI input under 1 ms, AV input, analog module bay, 1080p OLED, 46°. Covers much of the goal but is expensive. |
| Used Fat Shark Dominator HD-series | ~SEK 2,000 (owner's offer for HD2 + module) | 800×600, ~50° diagonal per seller, HDMI input, DVR, module bay for the options above. |

A mixing module offers (1) usable analog flying now, (2) a benchmark for the in-house mixer by recording the same flight on both, and (3) CVBS input for converter/XR and FPGA work. It is **not** needed to develop our mixer: that requires two independent receivers because a module output is already mixed. The development kit is documented in `bom/GATEWARE_DEVKIT.md`.

Simplest development setup: SteadyView X ground station ($193), with screen, wheel, AV output, and USB-C power, directly into Moneagle or the converter without soldering. If the HD2 offer is accepted, install a mixing module (SpeedyBee or Fusion) to get both a reference goggle and an HDMI-input display for FPGA output.
