# October 6 development handoff

This snapshot contains the inherited-work audit, the verified changes, the development plan and four routed bitstreams. At the time, no OpenVRX hardware had been tested.

| Repository | Accepted source |
|---|---|
| Core | [1a1e5c7](https://github.com/LAP87/OpenVRX-Core/tree/1a1e5c7fb7b8f9a991e27cd70f871a923f42ce7b) |
| Puck | [e65cd8e](https://github.com/LAP87/OpenVRX-Puck/tree/e65cd8e25e40712d7c76075931b7715defc85474), with its `core/` submodule at `1a1e5c7` |
| Hub | [e424460](https://github.com/LAP87/OpenVRX/tree/e4244600485145a3591ab69227b5dabaf624de54), followed by the handoff documents |

To reproduce the Puck checkout, clone the repository, switch to the archived commit, then initialize its pinned Core submodule.

```sh
git clone https://github.com/LAP87/OpenVRX-Puck.git
git -C OpenVRX-Puck switch --detach e65cd8e25e40712d7c76075931b7715defc85474
git -C OpenVRX-Puck submodule update --init --recursive
```

The [clone check](evidence/puck_clone_check.json) verified the pair on the original development machine. Install the Core dependencies separately on a new machine.

## Compare the work

The accepted commits contain both inherited and subsequent changes. [provenance.json](provenance.json) records the base, the reconstructed inherited tree, the accepted tree and SHA-256 values for the 23 inherited Core files and two Puck files. Compare two trees with `git diff A B`. The archived comparison branches were siblings, so a three-dot diff answers a different question.

| Repository | Base | Inherited | Accepted |
|---|---|---|---|
| Core | `dec88d6` | `8a0eef4` | `1a1e5c7` |
| Puck | `bdee8e4` | `fc2ab71` | `e65cd8e` |

The base hub was clean at `4fd0f11`. The inherited work included reset/SPI pin assignments, receiver retuning, decoder status and clock constraints. Subsequent changes addressed constant-F line numbering, mixer health/order, whole-line loss, negative controls, Puck export verification and latency edge pairing.

## Read and reproduce

1. [Audit before the fixes](AUDIT.md) and its [counterexamples](evidence/audit_before_changes/).
2. [Accepted changes and limits](RESULTAT.md), [machine-readable acceptance](evidence/acceptance.json) and [build manifest](evidence/build_manifest.json).
3. [D00–D11 plan](WORKPLAN.md). At this handoff the next package was D01, the timing-aware SDRAM model and memory test.

The [build archive](artifacts/core-builds-1a1e5c7.tar.gz) holds M0, M3, M4 and M6, with the original logs, build scripts and source/pin/clock records. Verify the [archive checksum](artifacts/SHA256SUMS) before extraction. The [historical scripts](evidence/historical_scripts/) include paths specific to the original machine.
