# Reproduce the October 5 review

Use an OpenVRX-Core checkout at `dec88d6` with its Python environment and Icarus Verilog 12. From this directory run the jobs serially (about 45 minutes).

```sh
OPENVRX_CORE=/path/to/OpenVRX-Core ./run_all.sh
```

The scripts add temporary testbenches in `gateware/sim/`, clean them up and leave generated output in the ignored build directory. The [recorded output](results.txt) and [review](../ADVERSARIAL_REVIEW.md) identify the baseline findings.

| Cases | Check |
|---|---|
| VBI = 20, E1 | Extend vertical blanking in the stock mixer test. Compare RTL with the reference using 24 active and 20 blank lines. |
| E2/E3 and E2b/E3b | Lose one receiver, first with the default timeout, then with 262,144. |
| E3c | Start on an unlocked receiver. Inspect the unpaired line policy and the two late tail lines. |
| E4/E4d | Delay the unlocked channel by 2, 5 or 12 lines relative to the healthy one. |
| E5/E5b | Hold F at 1. B uses 37.001 ns to avoid cumulative drift from the usual 37.00/37.07 ns test clocks. |
| E6 | Alternate 12- and 11-line fields in low-latency mode. |
| E7/E7b | Check triple-buffer ownership near frame start with a slower or faster field source. |
| Bank 5 | Compare TMDS IOB settings with and without an output on pin 25. |

`tb_review_mixer.v` adds `EXT_A`, state logging and optional output-word logging to the original bench. The driver reuses the Core BT.656 generator, mixer reference and stimulus. E2–E4 count only intervals in which both streams are running.
