---
name: adversarial-review
description: "Use when reviewing a PR, committed branch or local diff for regressions, unsupported claims or missing acceptance coverage. Report findings without edits."
---

# Review a change against its requirements

Determine the review base, head and intended contract. For a PR or committed branch, identify the intended target from the request, PR metadata or project evidence. Compare the merge base to the proposed head, for example `git diff <target>...HEAD` on the current branch. A clean working tree says nothing about committed changes. If the target is unknown, ask for it or report the comparison as missing. For a single ordinary commit compare it with its parent. For a merge, state which parent you used.

For a local review, check `git status --short`, `git diff --cached` and `git diff`. Inspect relevant untracked files separately, including new tests. Distinguish what the staged snapshot ships from what the working tree does. Respect narrower scopes such as staged-only review. If a required revision or file is unavailable, identify the gap and label the assessment partial. Inspect changed lines with their callers and tests before relying on the author’s summary. Keep review findings separate from implementation work.

Map each acceptance condition to a code path and evidence. Trace one ordinary case, one boundary and one realistic failure or retry. Check ordering, cleanup, backwards compatibility and missing state transitions where applicable. For performance claims compare workload, environment, baseline and variance. Use isolated checks when available.

Challenge each finding with a counterexample or an existing guard. Drop speculation that lacks a plausible trigger. Distinguish pre-existing issues from regressions. For each confirmed issue provide priority, file and line, triggering input, expected and actual effect, and a regression check. Separate optional suggestions from blockers.

Lead with the highest-impact finding. If clear, say so and identify untested conditions. Never claim independent execution of tests you only read about.
