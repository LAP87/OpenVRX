# Reproduce the October 14 review

Use Core’s Python environment and Icarus Verilog 12. The [recorded output](results.txt) comes from Core `072dbde`. The scripts leave generated files under `gateware/sim/build/review2_*`. From this directory run:

```sh
OPENVRX_CORE=/path/to/OpenVRX-Core ./run_all.sh | tee results.txt
```

Allow about two minutes. After the RS-1 and FL-1 fixes, those historical failure cases should stop reproducing. See the [findings and issue links](../ADVERSARIAL_REVIEW_2.md).

| Script | Scope |
|---|---|
| `review2_mixer_weak.py` | RS-1 on RTL and model. Compare a weak healthy receiver with an unlocked asynchronous peer, then remove the warning or align the channels. |
| `review2_rssi_margin.py` | RS-2 on the RSSI model. Use fixed A and noisy B around the threshold, 20,000 reads per case. |
| `review2_flash_interrupted.py` | FL-1 on the flash model, confirming each candidate with `scan()` and checking the first failing image in RTL. Independent zero-bit transitions are an assumed interruption model. |
| `review2_scan_ties.py` | SC-1 on the scan model. Compare two clean channels, noisy/clean, and one noisy channel. |
| `review2_hdmi_independent.py` | HD-1 on the RTL testbench. Independently decode HDMI with both RGB range settings and DVI. |
| `review2_vinterp_full.py` | VI-1 on `fb_display.v` with interpolation and full 720-line output. Compare source rows and weights against the mapping. |

Core has separate tests comparing the RSSI, scan and flash models with RTL. The reported interruption frequencies depend on the assumed bit behaviour.
