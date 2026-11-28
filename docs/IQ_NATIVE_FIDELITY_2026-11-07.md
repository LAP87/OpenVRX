# Saved IQ codes through actual RTL: model matches, image not accepted

Task 84 ran three first-pass, separate Icarus cases on frozen Core `031bba053943ee04ce303ae75b5e701746169c97`, tree `83734acc12ba3c4708a002fef3fd85abd9279fc5`. Reused exact seed-2/CN12/7-bit codes and model results from tasks 81–83. No IQ/demodulator/model rerun and no production setting changes.

| Case | Compiled AVG/COMB/WHITE_X8/SW | Entries | Closed rows | Driver seconds |
|---|---|---:|---:|---:|
| `gated_avg8` | 8/1/20/10 | 0 | 0 | 32.276 |
| `gated_avg16` | 16/1/20/11 | 261,363 | 723 | 35.455 |
| `no_v_avg16` | 16/1/20/11 | 0 | 0 | 32.090 |

All raw words and markers are byte-identical to saved model output. Six native invocations (3 compiles + 3 VVP runs) ended rc0; each consumed all 2,669,333 samples. No signal, timeout, or rerun. Icarus/VVP 12.0, 40 MHz bench, reset 4/drain 8, COMB1, WHITE_X8=20. Original `readmemh` short-file warning retained; explicit sample count and end marker determine completion.

## What is established

AVG8 emits no words from these PLL codes. AVG16 emits 723 closed, structurally valid rows plus 360 words in an incomplete row. Independent decoding of actual RTL text/timestamps gives same source-row mapping as model: 377/723 closed rows mislabeled, distribution −4:20, −3:70, −2:108, −1:179, 0:346.

Native timestamps are 4 or 5 bench samples after corresponding model output: 129,760 and 130,880 words. Difference is reported, not fitted away. Source-time mapping uses original H bounds with no estimated compensation.

Pixel metric is reused from task 83 after exact raw-byte identity: **0/723 valid rows meet original RMSE <16**. No new pixel limits, offset/gain fitting, or green image acceptance. [Startup issue Core #34](https://github.com/LAP87/OpenVRX-Core/issues/34) and stopped design review remain open.

Third case uses the already-created/hash-bound V-masked input from task 83; actual AVG16 RTL emits zero words. This is an actual semantic input control. It does not prove a particular internal RTL V-arm/countdown cause; no new internal signals were logged.

## Audit and limits

Independent stdlib reader decoded 53-bit words, markers, compiled params, source timestamps. Six owned raw/param/node/false-image/broad-native/hardware corruptions rejected. Final read same copies. All 264 Git blob/archive/source bytes and bound runtime/tool/helper/input/oracle bytes unchanged. Raw inventory 57 files/42,091,471 bytes; hashes/sizes in [evidence](IQ_NATIVE_FIDELITY_2026-11-07.json).

An inline preparation wrote a JSON boolean as Python syntax and failed before contract/receipt creation. The following driver found no contract and started no work. Failure preserved; a separate corrected inline preparation only set up the not-yet-started third case. No compile/simulation repeated.

Only these three parameter cases have native/model parity. This does not accept a usable noisy image, full receiver, current main, full suite, FPGA route, physical HDMI/SDRAM, or hardware. No Core commit. [Exact helpers and bench](../research/experiments/iq_native_2026-11-07/).
