# v0.1-prehw: baseline before hardware (2026-10-17)

Annotated `v0.1-prehw` tags exist in all three repos. Bench results should name this tag (for example, “M0 from v0.1-prehw on display X”), not a vague date. There are no GitHub releases or downloadable bitstreams; build from the tag and compare with the manifest/table below.

| Repo | Tag target | Contents |
|---|---|---|
| OpenVRX-Core | `ff2efce` | Gateware, models, tests, `gateware/BRINGUP.md` |
| OpenVRX-Puck | `c80ed57` | Rev A SKiDL schematic and unrouted KiCad project; `core/` points to Core `ff2efce` |
| OpenVRX hub | merge adding this note | Plans, research, [Hardware measurement sheets](MATPROTOKOLL.md) |

**Nothing here has been tested on hardware.** Simulated means checked against a model/oracle in the Core suite. Built means synthesis and place-and-route with Yosys, nextpnr-himbaechel, and Apicula, including routed timing; it says nothing about electrical margins on the board.

## Simulation

Core suite on `d3d9753` (same sources as tag): 772 tests, 769 pass and 3 strict xfails for open findings (Core #21–23). Formal checks included 10 proofs and 17 negative controls; limits are listed in Core `gateware/formal/README.md`. Separate fuzz campaign: 2,032 full-chain seeds, nine findings, all fixed (Core `gateware/sim/FUZZ_2026-10-07.md`). Puck `c80ed57`: six tests against Core `ff2efce`, ERC clean, 126 components.

| Block | Simulated against | Hardware question |
|---|---|---|
| BT.656 capture/line numbering | `model/bt656.py`, `test_bt656_rx.py` | Real TVP5150 lock, field phase, no-signal behavior (measurement sheets 3–4) |
| Decoder control/I²C | I²C slave models, `model/i2c_ref.py`, `test_tvp_ctrl.py`, `test_i2c_master.py` | Register settings produce video; TV/VCR behavior (sheets 12–13) |
| Mixer | `model/line_mixer_ref.py` every decision/word; `test_mixer.py`, `test_fuzz_chain.py` | Decisions improve real radio picture (sheets 6, 11, 15) |
| SDRAM field store (`BUF`) | `model/fb_ref.py`, timed SDRAM model; `test_fb.py`, `test_sdram.py` | Phase/read point (sheet 2), field-store image (sheet 5) |
| `LOW` and genlock | `model/ll_ring_ref.py`, formal checks, `test_genlock.py`, `test_ll_ring.py` | Display/goggles compatibility (sheets 10, 14, 16) |
| DVI/HDMI | TMDS and packet decoders (`test_video.py`, `test_hdmi.py`) | A physical display; HDMI mode not yet observed on a display |
| RSSI, SCAN, saved settings | ADS1115/RSSI/scan/flash models | Real thresholds, channel scan, flash persistence (sheets 17–19) |
| Menu, OLED, OSD, RX5808 SPI | channel model, OLED I²C output (`test_puck_ui.py`, `test_osd.py`) | Menu on board; RX5808 rewrite glitch (sheet 7) |

## Builds from tag

The five bring-up tops (Core `gateware/BRINGUP.md` §2) were built from a clean `ff2efce` checkout on 2026-10-17. Manifests record commit, inputs, and tool versions. Versions: yowasp-yosys `0.69.0.0.post1233`, yowasp-nextpnr-himbaechel-gowin `0.11.1.0.post826`, Apicula 0.32. All routed clocks exceed 75 MHz. SDRAM I/O-cell registers enabled for M2a/M4/M6; M6 uses `--mspi_as_gpio`; M4/M6 HDMI pairs pass `tools/tmds_fuses.py` like M0.

| Stage | Top | Seed | LUT4 | BSRAM | Lowest clock (MHz) | Bitstream SHA-256 |
|---|---|---:|---:|---:|---|---|
| M0 | `m0_testpattern` | 0 | 787 | 0 | 158.18 (pixel) | `dcc860e389311c8799b7cfd51dbe928d161c3a66881382942292ec91123d76c3` |
| M3 | `m3_probe` | 0 | 2,690 | 0 | 119.35 (decoder A) | `11ce8ed4dff41ea304797c0f3199f3f29ea8e0220b4bcfe7207dbccbf88a524d` |
| M2a | `m2a_memtest` | 0 | 2,373 | 0 | 81.84 (SDRAM) | `0a58ea6c343733af65df18a32135bac38916215a297763140ae110efa86819b6` |
| M4 | `m4_dual_mix` | 0 | 5,810 | 29 | 115.06 (pixel) | `225892051890657aedc06b61c0d5a48324313823fa69ed6b48aec4b9f4c739a4` |
| M6 | `m6_puck_proto` | 2 | 13,259 | 29 | 91.70 (SDRAM) | `948ccb0c46e5e41c70260438855c33fc6c2f35ce18bb866c216d4266b9ed4fb0` |

Each top was built twice with identical bitstreams. M4/M6 also match the build from review merge `8a71a0a` byte for byte with the same inputs/tools.

```sh
git clone --recurse-submodules --branch v0.1-prehw https://github.com/LAP87/OpenVRX-Puck
cd OpenVRX-Puck/core
python -m venv .venv && .venv/bin/pip install -r requirements.txt
gateware/build.sh m0_testpattern
.venv/bin/python gateware/tools/build_manifest.py verify gateware/build/m0_testpattern.build.json --root .
sha256sum gateware/build/m0_testpattern.fs
```

With the same tool versions and seed, the bitstream should match the table. Different versions can change placement; use the timing report in that build’s manifest. M1/M1s/M2/M2s and `HDMI=1`/`VINTERP=1` were not built from the tag; current figures are in Core `gateware/README.md`.

## Not tested

No hardware work from the bring-up sequence had been done at this baseline: M0 display, M3 decoders, M2a, M4 with one/two decoders, or M6 menu/log/RSSI/SCAN/flash. Use [Hardware measurement sheets](MATPROTOKOLL.md), sheets 1–19, and [Bring-up materials](MATERIAL_UPPSTART.md). Also untested: HDMI mode and range on a display (Core #23); XTX flash datasheet (commands were inferred from openFPGALoader and Sipeed sources); RX5808 RSSI span/output impedance; and rev A routing/order.

## Open questions at this baseline

| Question | Status | Reference |
|---|---|---|
| Keep both BUF/LOW modes | Owner chose both until bench evidence; no new LOW-only features | [Owner decisions, October 12](BESLUT_2026-10-12.md) §1 |
| 1080p for XR glasses | Defer until glasses are available; first test M0 through bridge | decision 6, [1080p output options](../research/UTGANG_1080P_2026-10.md) |
| Display/goggles purchase set | Owner choice still needed | [October 12 home bench plan](ARBETSPLAN_HEMMA_2026-10-12.md) §5 |
| Rev A order | After M4 works on modules; next schematic round still open | owner decision; Puck task 3 |
| RSSI warning margin | Tune thresholds on bench | Core #21 |
| HDMI range | Measure grayscale/EDID; DDC is not read by the board | Core #23 |

Two open review findings are engineering work, not owner decisions: equal SCAN scores use table order (Core #22), and formal proof does not cover `VINTERP` (Core #24).
