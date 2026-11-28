# October 5 development results, package D00

The accepted sources were Core `1a1e5c7`, Puck `e65cd8e` and hub `e424460`. Puck pinned this Core revision. The recorded tests ran locally on Linux. [Revision comparison](README.md#compare-the-work) · [Machine-readable results](evidence/acceptance.json)

**Capture and mixer.** Vertical blanking restarts the line count when F stays constant. A lost SAV still reserves a line position. The mixer waits a bounded time for a partner, checks channel health, and rejects stale/repeated keys. The four-slot ring publishes complete lines. Marker-time error status survives recovery and fresh failures suppress waiting lines. Negative controls reintroduced incomplete lines, the older VBI deadline, and lost error state. Latency analysis now pairs each screen edge to at most one preceding LED edge.

In a three-field run with 24 active and 20 blank lines per field, B lagged five lines and was forced unlocked. The old mixer displayed 65 lines from B, went backwards 56 times and produced 59 inferred output fields. The revised mixer gave **0, 0 and 3** respectively. Five lag/selection patterns checked decisions and all output words. These were mixer-output traces. The SDRAM/HDMI chain and physical image alignment awaited separate tests. [Traces](evidence/mixer_regressions.json)

**Tests and FPGA builds.** The Core suite passed 78 tests in 710.42 s. Puck's regression with negative controls passed in 1.28 s. [Core log](evidence/core_pytest.log) · [Puck log](evidence/puck_pytest.log)

| Top | LUT4 | BSRAM | Final timing in MHz (achieved / required) |
|---|---:|---:|---|
| M0 | 792 | 0 | Pixel 138.81 / 75 |
| M3 | 2,379 | 0 | Slowest domain 129.23 / 75 |
| M4 | 7,782 | 24 | SDRAM 88.05 / 64.8, pixel 109.13 / 74.25 |
| M6 | 11,000 | 24 | SDRAM 98.73 / 64.8, pixel 128.12 / 74.25 |

M4's original script returned 141 after successful pack because its report pipeline received SIGPIPE. The corrected report ran on the original logs, and M6 ran the corrected script end to end. The archive retains the original exit and inputs. Physical SDRAM sampling margin, wiring and display lock were still open. [Exit check](evidence/summary_exit_check.json) · [Build manifest](evidence/build_manifest.json) · [Artifacts](artifacts/core-builds-1a1e5c7.tar.gz)

**Schematic export.** The regenerated export has 110 parts, 83 connected nets and zero ERC errors or warnings. RESETB is on J6-18. A functional check now rejects the old Core that put a different signal on that pin. Two independent exports differed only in date. SKiDL library/root-tag messages were separate from ERC. Footprints, layout, DRC, mechanical fit and electrical behaviour remained to be checked. [Export comparison](evidence/puck_export_evidence.json) · [Historical scripts](evidence/historical_scripts/)

[D01 and later packages](WORKPLAN.md) cover SDRAM sampling, store ownership, genlock minimum period, TVP/I²C recovery and whole-chain faults. M6 lacked a dedicated overflow display. The eight-bit epoch comparison and the need to pair again after a long outage limit what these mixer tests establish.
