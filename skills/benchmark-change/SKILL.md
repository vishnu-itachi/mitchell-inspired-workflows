---
name: benchmark-change
description: "Use when a speed or resource claim needs comparable baseline and candidate measurements, including checks for noise and unequal outputs."
---

# Verify a performance claim with evidence

Define the workload, primary metric, units and meaningful threshold before measuring. Identify the baseline and candidate revisions. Verify equivalent outputs on the same input first. If either revision lacks the workload or results differ beyond the agreed tolerance, document the mismatch and withhold a speedup verdict. For a new capability, record a standalone baseline.

Use matching toolchains, build settings and hardware. Isolate heavy background work. Choose warm or cold caches according to the claim. Warm up consistently and alternate baseline and candidate order across repeated runs. Keep measurement and setup time separate unless the claim concerns startup. Respect resource limits.

Report reproduction commands, environment, raw samples, median and spread for each version. Compute the relative change against the baseline and explain whether higher or lower is better. Flag outliers and order effects. If the observed change is comparable to noise, report an inconclusive result. If measurement is unavailable, provide the experiment and mark it unrun.
