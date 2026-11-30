# Lab 9 homework — simulate a failed release

1. Create a branch (`feat/lab09-docker-ci` / `test/failed-release`).
2. Break something on purpose (or observe a real CI failure):
   - In commit `fa3dfe5`, `scripts/check_lab9.py` imported `yaml` (`pyyaml`), which was missing from CI's installed dependencies.
3. Open a pull request (#19). Watch GitHub Actions.

| Question | Your answer |
|---|---|
| Which job failed? At which step? | `test` job, at step **Lab 9 self-check** (`python scripts/check_lab9.py`). |
| Paste the key error line from the log | `ModuleNotFoundError: No module named 'yaml'` |
| Did the `docker` job run? Why / why not? | **No** (`docker` was **skipped**), because `docker` specifies `needs: test` and GitHub Actions blocks downstream jobs when an upstream dependency fails. |
| Could this change be merged with branch protection on? | **No.** With branch protection requiring both `test` and `docker` status checks, GitHub disables merging until all required checks are green. |
| How did you fix it (commit link)? | Fixed in commit [`d737a4a`](https://github.com/Quoc-Thuan-Cyrus/assistant_core_lab/commit/d737a4a) by installing `pyyaml` before running `python scripts/check_lab9.py` in `.github/workflows/ci.yml`. |

**CI Run Evidence:**
- **Red run (failed):** https://github.com/Quoc-Thuan-Cyrus/assistant_core_lab/actions/runs/46368905212 (`test` failed, `docker` skipped)
- **Green run (passed after fix):** https://github.com/Quoc-Thuan-Cyrus/assistant_core_lab/actions/runs/46369106161 (`test` passed in 36s, `docker` passed in 1m33s)
