# SDR experiment for 5.8 GHz analog video (2026-10-19)

The owner's 2026-10-19 question was whether Analog Devices AD9361/AD9364 receivers, from the council's list excluding RichWave, were available for an experiment. Yes: finished boards exist, so no custom RF board is needed for an initial PC test. This is research, not a purchasing decision. Prices were recorded under purchasing decision 4.

## Experiment and signal requirements

Test chain: analog VTX → AD9361 SDR board → FM demodulation and PAL/NTSC decoding on a PC → display. It would show whether reception with a wideband calibrated radio is promising before trying to make the design portable. It does not replace the RX5808 bench comparison (council P4): compare using the same transmitter, RF level, and image criteria, rather than datasheets.

The SDR outputs digital I/Q, not CVBS. To connect to OpenVRX would require either CVBS output (boundary A in Puck `design/MOTTAGARGRANS.md`) or BT.656 straight into the FPGA (boundary B). Neither path exists; the first milestone is simply an image on the PC.

Analog FPV channels carry FM video with audio subcarriers and need tens of MHz of receiver bandwidth. RTL-SDR's HackRF note on 5.7 GHz drone video reports color with a wideband receiver, while narrow (~2 MHz) RTL-SDR reception yields grayscale. AD9361/AD9364 support 56 MHz channel bandwidth and 70 MHz–6 GHz. AD9363 tops out at 3.8 GHz/20 MHz and is unsuitable for 5.8 GHz (manufacturer datasheets checked by the council 2026-10-19).

FM demodulation from I/Q is straightforward (`np.angle(x[1:] * np.conj(x[:-1]))`; PySDR chapter 25). The chapter also shows line-rate harmonics at 15.734 kHz NTSC / 15.625 kHz PAL as checks. Ready-made tools exist for sync separation and image reconstruction.

## Candidate platforms

| Board | Radio | Coverage | Interface | Assessment |
|---|---|---|---|---|
| MicroPhase AntSDR E200, 9361 variant | AD9361, two receive channels | 70 MHz–6 GHz, 56 MHz | Zynq XC7Z020, Gigabit Ethernet, 2×SMA + 2×U.FL | First candidate: two channels/antennas and onboard FPGA for later custom demodulation. Crowd Supply listing on 2026-10-19: $689 without enclosure, $729 with, in stock; $18 shipping outside US; Swedish VAT/duty extra. 9363 version ($449/$489) does not cover 5.8 GHz. |
| Ettus USRP B210 | AD9361, 2×2 | 70 MHz–6 GHz, 56 MHz | USB 3.0 | Same radio; PC handles processing; price not checked. |
| Ettus USRP B205mini-i | AD9364, one receive channel | 70 MHz–6 GHz, 56 MHz | USB 3.0 | Enough for an image on PC, but no diversity. Codex mentioned B206mini-i (same radio, different clock); not checked. |
| ADALM-PLUTO | AD9363 | Datasheet: 325 MHz–3.8 GHz | USB 2.0 | Not suitable; 5.8 GHz is outside spec. Known firmware range extension does not guarantee the input network works at 5.8 GHz. |
| HackRF One | Proprietary radio, 8-bit | 1 MHz–6 GHz, 20 MS/s | USB 2.0 | Cheapest; bandwidth/8 bits may suffice to see an image (RTL-SDR note), but not assess sensitivity. Useful as a “does the chain work at all?” step. |
| AD-FMCOMMS3/4 | AD9361/AD9364 | As above | FMC to FPGA carrier | More involved setup; relevant if an FMC carrier is already available. |
| LimeSDR / LimeSDR Mini | LMS7002M | Up to 3.5–3.8 GHz | USB 3.0 | Does not cover 5.8 GHz. |

Specifications are from manufacturers; none were measured by the project.

## Existing software and open decisions

- PySDR chapter 25, “Analog FPV Video Signals”: Python FM demodulation and line timing, step by step.
- SigDigger: used in RTL-SDR's HackRF 5.7 GHz NTSC drone-video note (DragonOS).
- TVSharp (SDR# plugin) for PAL/NTSC and uAVD (Windows) for FM-FPV links, per RTL-SDR.
- GNU Radio supplies FM demodulation/filter blocks, but no ready-made 5.8 GHz FPV flowgraph was found in a basic search on 2026-10-19.

These tools would run on a PC and are not being imported into project repositories; their licenses were not reviewed. No board or IQ-to-OpenVRX interface (boundary A or B) is selected.

Sources: [PySDR chapter 25](https://pysdr.org/content/fpv_video.html); [RTL-SDR: 5.7 GHz NTSC with HackRF and SigDigger](https://rtl-sdr.com/page/104); [AntSDR E200 at Crowd Supply](https://www.crowdsupply.com/microphase/antsdr-e200) (price/availability observed 2026-10-19); [AD9361](https://www.analog.com/en/products/ad9361.html), [AD9364](https://www.analog.com/en/products/ad9364.html); council report `docs/design/2026-10-19/COUNCIL.md`.
