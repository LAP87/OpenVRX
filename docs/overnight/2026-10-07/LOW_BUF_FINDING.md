# LOW to BUF could show video before a field was published

**OVN-F1, simulation.** On Core `7cc4eda`, seed 126, scaled geometry, density 2.5 and ten camera fields, LOW began near 9.14 ms and BUF near 15.79 ms. The switch at pixel clock 1,178,661 fell between the last blank-line sample (1,178,141) and the next active picture (1,179,791). BUF inherited LOW's `have_video` while `have_pub` was zero.

A read of buffer 0, line 5, gave checksum `db82d583` against `6a4f29aa` at read start. It occurred between 16.487 and 16.551 ms. Identical camera and control bytes produced 72 active RGB samples different from blank, including 45 before BUF publication. Discarding a read because no later display decision referred to it would hide the error. [Observation](evidence/transition-probe-126.json) · [Review](evidence/low-buf-review.json)

## Replays and correction

- On `e113cf6` with C1's strict checker, the same stimulus still failed `store/read` and produced an X/Z at pixel clock 882,791. In the original 72-sample window, however, `have_video=0` and RGB was `202020`. An observation script had expected the older blank value `404040`. The corrected interpretation is tied to the RTL, with the initial failure retained. [Replay record](../2026-10-08/evidence/ovn-f1-e113-replay.json)
- Clean C1 `629806f` reproduced the read and X/Z faults. `7e5fe09` corrected the checksum. A ring slot could still be read before its first complete write. `39c7dc9` displayed black for that slot and passed seed 126. The full suite then caught a weak control that could accept a wrong ring address as black (323 passed, one failed).
- On `8d7b0e9`, the LOW write address, word index and data were checked against the independent mixer stream. The wrong-address variant failed with `display/ll_word`. Seed 126 passed with 216 lines checked, using six byte-identical stimulus/raw files from the previous run. Uninitialized slots display black and initialized slots retain older pixels.
- The frozen 490-test suite passed. M4 seed 0 and M6 seed 3 met 75 MHz on all five reported clocks, and all four HDMI pairs were verified. The fix merged as `edb85d0`. The broader 260-seed campaign and other switch phases were still open at that point. Physical timing was unmeasured. [Acceptance record](../2026-10-08/evidence/C3_fix.json)
