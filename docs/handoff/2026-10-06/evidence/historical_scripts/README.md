# Original audit and export scripts

These five files preserve the tools used on the development machine. Their absolute paths and `private/` assumptions refer to the original workspace.

- `reproduce.py`, `check_schematic.py` and `probe_edges.py` exercised the inherited snapshot. Some assertions intentionally reproduce faults and can fail on corrected Core versions.
- `record_build.py` and `check_puck_export.py` recorded D00 acceptance. The Puck script regenerates exports. Use a separate checkout and a fresh output directory before adapting paths.

[Recorded results and current test references for this snapshot](../../RESULTAT.md)
