---
name: adversarial-review
description: "Perform a read-only critical review of a PR or diff for concrete regressions, unproven claims and missing acceptance coverage."
---

# Review a change against its requirements

Determine the review base, head and intended contract. For a PR, compare its merge base to the proposed head and keep unrelated local work out of the verdict. For a local review, check `git status --short`, `git diff --cached` and `git diff`. Inspect relevant untracked files separately, including new tests. Distinguish what the staged snapshot ships from what the working tree does. Respect narrower scopes such as staged-only review. If a required revision or file is unavailable, identify the gap and label the assessment partial. Inspect changed lines with their callers and tests before relying on the author’s summary. Keep review findings separate from implementation work.

Map each acceptance condition to a code path and evidence. Trace one ordinary case, one boundary and one realistic failure or retry. Check ordering, cleanup, backwards compatibility and missing state transitions where applicable. For performance claims compare workload, environment, baseline and variance. Use isolated checks when available.

Challenge each finding with a counterexample or an existing guard. Drop speculation that lacks a plausible trigger. Distinguish pre-existing issues from regressions. For each confirmed issue provide priority, file and line, triggering input, expected and actual effect, and a regression check. Separate optional suggestions from blockers.

Lead with the highest-impact finding. If clear, say so and identify untested conditions. Never claim independent execution of tests you only read about.
