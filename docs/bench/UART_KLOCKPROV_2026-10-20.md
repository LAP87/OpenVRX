# UART checks at 27 MHz and from the SDRAM PLL: both readable

Claude's two new fixed UART controls ran on the same Tang Nano 20K as M0/M2a, using the unchanged 115200 8N1 reader. Each produced **39/39 exact template rows** in its ten-second capture, with no malformed or incomplete rows.

| Loaded top | Nominal source clock | IOREG | Bytes received | Exact rows | Bad rows |
|---|---|---:|---:|---:|---:|
| `m2u_uart27` | 27 MHz, direct board clock | 0 | 3,198 | 39 | 0 |
| `m2u_uart64` | 64.8 MHz, `clocks_sdram` | 0 | 3,198 | 39 | 0 |

Exact received row, followed by CRLF:

```text
M rs=5 pass=0012 err=00000000 bits=0123456789ABCDEF0123456789ABCDEF pos=UUUUUUUU
```

The captures are byte-identical, SHA256 `8a2afca1a35c90212a17becd8a8fcf30153a5d7c3f7e1cec6eb04f56291af213`. Timings, pre-load raw bytes, programming logs and reader are in the [raw evidence](2026-10-20/uart-clock-checks/EVIDENCE.json). These were not new simulations/builds and did not repeat the earlier M2a test.

## Identity and loading

Bitstreams were fetched with authenticated Git from Core branch `bench/bitstreams-2026-10-20`, frozen commit `5a43c830a579b0e092c22ae29638380a62191132`. Source branch `bench/uart-check` was frozen at `e53c7aa89ce2d7d7cf3460e9bf6b353987ff283d`.

- `m2u_uart27.fs`: 731,566 bytes, SHA256 `6d68159b106feea4a16a77841f4440f614baa9064e4419168925a3ae76689f28`.
- `m2u_uart64.fs`: 738,086 bytes, SHA256 `7cba51f0c41e9c996e14e4f585f564ea9f1fead6f9d264438bf55c0d90e048cf`.

Both `.fs` files matched their manifests; all 52 manifest inputs per build matched source-branch Git blobs. The six other declared artifacts per build were absent from the bitstream branch, so this is not an independent full build/route audit. Sources and constraints show only board clock, S1, LEDs and UART on pin 69; neither top uses SDRAM or video.

Each control was loaded separately with `openFPGALoader -b tangnano20k --ftdi-serial 2025030317 -m`, rc0/DONE. The same reader/settings were used. Pre-load raw bytes were saved separately; no UART payload was sent and no flash was written. After both checks, the previously confirmed corrected M0 bench image was reloaded to SRAM, rc0; that image remains in flash from earlier.

## What this establishes about M2a

**This is not a memory result.** `rs=5`, `err=00000000` and the rest of the row are fixed test text. No SDRAM is read or written, and the clock frequencies are nominal source values, not measurements.

The result shows a known row can traverse the UART chain in both builds. It does not establish the cause of the earlier M2a failure. **Both controls use IOREG=0; the distorted M2a log came from IOREG=1.** The report generator, I/O registers and rest of the design also differ, so this does not isolate M2a's text logic or prove a general PLL fault.

Task 47 remains open. Next, review M2a's transmitted row and differences from the controls. A fixed-row test with IOREG=1 could be a targeted follow-up if source/build review supports it. No such run or firmware change was made. There is still no accepted `rs=5 err=0` from real memory comparison or physical S2 fault injection.
