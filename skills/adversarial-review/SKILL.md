---
name: adversarial-review
description: "Perform a read-only critical review of a PR or diff for concrete regressions, unproven claims and missing acceptance coverage."
---

# Review a change against its requirements

Determine the review base, head and intended contract. If the base is ambiguous, state the comparison used. Inspect changed lines with their callers and tests before relying on the author’s summary. Keep review findings separate from implementation work.

Map each acceptance condition to a code path and evidence. Trace one ordinary case, one boundary and one realistic failure or retry. Check ordering, cleanup, backwards compatibility and missing state transitions where applicable. For performance claims compare workload, environment, baseline and variance. Use isolated checks when available.

Challenge each finding with a counterexample or an existing guard. Drop speculation that lacks a plausible trigger. Distinguish pre-existing issues from regressions. For each confirmed issue provide priority, file and line, triggering input, expected and actual effect, and a regression check. Separate optional suggestions from blockers.

Lead with the highest-impact finding. If clear, say so and identify untested conditions. Never claim independent execution of tests you only read about.
