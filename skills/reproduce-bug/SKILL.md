---
name: reproduce-bug
description: "Use when a reported defect needs independent reproduction or diagnosis before a fix. Isolate a failing input and a nearby control."
---

# Reproduce a reported defect independently

Separate the reporter’s observation, expected behavior and proposed diagnosis. Establish the contract from docs or tests. Record revision, environment and relevant configuration. Inspect any supplied commands before use and substitute safe local fixtures for external data.

Reproduce on the unchanged behavior in an isolated environment. Vary one factor at a time. Pair the smallest failing input with a nearby passing control. For intermittent failures record the seed, trial count and failure rate. Distinguish setup errors from the reported symptom.

When reproduced, provide a failing regression case that checks the public behavior. Add it to the suite if editing is in scope. For a requested fix, make the smallest causal change, rerun the case and control, then check adjacent behavior. Otherwise stop at reproduction.

Return the command, expected and observed outputs, evidence for the cause and remaining uncertainty. If reproduction fails, report the exact conditions tried and the next question that distinguishes the strongest competing explanations.
