# Pre-Submit Gate

## Scope

This page captures the internal pre-submission procedure for skill and eval changes.

## Command

Run `bash scripts/pre_submit_gate.sh --help` from the repository root to see the
targeting options. Use `bash scripts/pre_submit_gate.sh` with the selected options
after local validation. The gate starts with the quality review and then runs targeted hosted
evaluations before broader suites. Skip the manual review command below when you run the gate,
because a second review spends credits again.

## Rules

- Run `tessl review run --workspace martinfrancois --threshold 100 skills/java-functional-style/SKILL.md`
  first for runtime skill or reference changes. If this fails, stop and fix quality.
- Run local validation before hosted evals:

  ```bash
  bash scripts/validate_repo.sh
  python3 scripts/test_validate_eval_criteria.py
  bash scripts/test_read_release_pr_output.sh
  ```

- Start hosted evals with targeted affected scenarios.
- If a targeted with-context result is below 100%, fix it and rerun only the failing scenario.
- Broaden only after targeted checks are clean.
- Do not rerun hosted evals because they appear slow or missing scoring. Wait patiently for Tessl to
  complete scoring or return a hard service failure.
- Never use unbounded loops for hosted evals, reviews, or other quota-consuming commands.
- If unexpected background work appears, audit process ancestry and Codex session logs before
  explaining the cause.
- If Tessl eval access is blocked, stop and record exact blocked commands. `credits.blocked: true`
  or a run that Tessl refuses with "run out of credits" counts as blocked; going past the monthly
  credit allowance (`credits.overLimit: true`) does not. While blocked, the local screen
  (`scripts/local_screen.sh`) is the fallback, but hosted confirmation is still owed.

## Composition Check

After the functional-style suites are clean for the final skill bundle, run the composition check
from [Ownership Boundaries](ownership-boundaries.md) with `scripts/run_composed_eval.sh` against
local checkouts of the sibling repositories. Every sibling scenario must stay at 100%
with-context; criterion-level results must be equal or better.
