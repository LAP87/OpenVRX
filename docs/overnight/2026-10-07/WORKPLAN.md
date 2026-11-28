# October 7–8 verification plan

This dated plan covers the baseline, fuzz campaign integrity, mixer decisions, PAL/LOW behaviour and the Puck integration. Start revisions were hub `4d43600`, Core `7cc4eda` and Puck `9d2fb57` (`core/` at `82c4134`). The deadline was 08:00 Stockholm time on October 8. The [task register](tasks.json) gives each dependency, owned path, acceptance rule, evidence file and outcome.

| Package | Test and outcome |
|---|---|
| R00 | Freeze the baseline and resolve the test-count discrepancy. The actual run gave 395 passed and one expected failure, 396 collected. |
| R01 | Check documentation against Core source. Correct claims about LOW mode, field boundaries and noise metrics. |
| R02 | Require exact revision, source hashes, parameters and seed definitions before resume. Reject incompatible legacy or changed rounds before writing a result. Test the real process-pool restart as well as the runner controls. |
| R03 | Review the overnight branch commit by commit. Replay seed 48 (mixer return) and seed 126 (field-store read). Preserve the strict checksum and detect a damaged displayed line with a negative control. |
| R04 | Remove one channel for a complete output field, then restore it. Exercise both A and B as the returning channel. Compare all words and decisions and build M4 and M6. |
| R05 | Proposed density-2.5 sweep on seeds 50–99. Deferred due to overlap with an existing campaign. |
| R06 | Run full-geometry PAL/LOW using at least eight input fields. Exercise at least two whole output frames and retain the coverage threshold. Seed 49 yielded four frames. |
| R07 | Reproduce #17 (early LOW enable) and #18 (field marker). Keep expected failures narrow. A change to display policy required the owner's decision. |
| R08 | Verify final suite, raw logs, manifests, both repositories and the Puck pointer. Close before the deadline. |

Each round used its own settings/source identity. A resumed round had to match its original geometry, density, field count, force flags and revision. A single heavy process held the shared build lock. Cases with inadequate coverage were expanded rather than accepted on a lower threshold.

The campaign raised OVN-F1 on the LOW→BUF transition. A passing fixed-seed suite could coexist with a failing seed-126 replay. Bench work still needed to check SDRAM timing and the LOW ring, decoder recovery, noise and lock on real signals. The formal clock-domain checks excluded reset during operation. [Finding and follow-up](LOW_BUF_FINDING.md) · [Final report](FINAL_REPORT.md) · [Run status](STATUS.md)
