# Evidence from the October 6 review

[Review findings](../README.md) and [reproduction instructions](../repro/README.md). Machine names and absolute workspace paths were redacted in these copies. Commit IDs, tool versions, test outcomes and SHA-256 hashes were retained.

| Record | What it establishes |
|---|---|
| `snapshot.json` | Revisions at review start. The report lists the later integration commits. |
| `core_full.log`, `path_fix_tests.log` | 280 passes and four long-path failures on the initial Core revision, then five passing targeted tests. |
| `build_artifact_tests.log`, `main_collect.log` | 24 new build checks plus one existing check, and 308 tests collected. |
| `main_build_results.json`, the two `.build.json` manifests | Two builds on clean Core `6a61a17`. Verifying a bitstream also requires its matching build artifact. |
| `noise_targeted.log`, `i2c_targeted.log`, `formal_targeted.log` | Targeted checks on the three separate branches. |
| `puck_main_result.json`, `puck_main_tests.log`, `puck_tests.log` | Updated Core pin and isolated 114-part export, plus the earlier Puck run. |
| `repro_results.json`, `missing_first_line_summary.json` | Historical failure signatures, including unknown active-video words when the first line is absent. These were simulations. |

New runs go under the ignored `repro/build/` directory. Exit zero from the historical runner means the requested observations, including failure cases, were reproduced.
