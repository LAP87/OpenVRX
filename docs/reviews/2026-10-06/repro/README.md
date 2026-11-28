# Reproduce the October 6 review

Run from the directory containing sibling `OpenVRX` and `OpenVRX-Core` checkouts. Core needs commit `e5585ba`, Icarus Verilog and its Python environment with pytest. The runner extracts frozen sources from Git, runs serially and writes each run to a fresh ignored `repro/build/review-*/` directory. The original run took about a minute including the three field-memory simulations.

```sh
OpenVRX-Core/.venv/bin/python OpenVRX/docs/reviews/2026-10-06/repro/run.py --core OpenVRX-Core
```

Use `--skip-fb` for the small fixtures only. `--ref` selects the revision to check. To compare with the earlier handoff, make [Core commit 1a1e5c7](https://github.com/LAP87/OpenVRX-Core/commit/1a1e5c7fb7b8f9a991e27cd70f871a923f42ce7b) available locally and add `--control-ref 1a1e5c7fb7b8f9a991e27cd70f871a923f42ce7b`. The runner also supports formal snapshot `53e5ab2da0002ee19d4b8160f46590e6628b1c3f`, including its `cdc_sync.v`.

| Fixture | Observation |
|---|---|
| `short_active.v` | Four full lines followed by a 359-word line with correct EAV spacing. The reused slot retains an old final word. |
| `tvp_partial_nack.v`, `i2c_completion_stub.v` | A valid poll followed by a NACK at 0x88 and later ACKs. The stub supplies transaction outcomes to the real controller. |
| `ll_payload.v` | LOW transfers 3 as 2 without a gap, or as 3 with a gap. |
| `i2c_held_low.v` | Released SCL allows completion. Holding it low leaves the master busy. |
| `genlock.v` | Checks the minimum frame period after reset. |
| Core field-memory helpers | Complete fields as controls, then missing first line with real-time mode on and off. |

**Exit zero means the historical observations reproduced**, including known failures. A corrected implementation needs independent expectations for valid data and a regression test. These fixtures model RTL and I²C completion events. Physical RF, video, cabling and bus behaviour belong on the bench.
