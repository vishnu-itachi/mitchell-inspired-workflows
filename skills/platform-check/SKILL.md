---
name: platform-check
description: "Build and execute a targeted compatibility matrix for changes affected by operating system, architecture or runtime differences."
---

# Check behavior across supported platforms

Derive the supported combinations from project policy, build config and existing tests. Map the change to likely differences such as path separators, case sensitivity, locale, threading or native APIs. Select representative cases and one invariant all systems should satisfy.

Use available authorized runners. Record revision, OS, architecture, runtime, command and outcome per row. Distinguish compilation, emulation and actual runtime checks. When a target is unavailable provide its exact test recipe and mark it untested. Never infer a platform pass from another system.

For disagreement, normalize the fixture and vary one environment factor at a time. Compare against the baseline on the same target. Summarize confirmed regressions, environmental failures and remaining gaps. Identify the smallest test that should live in the project.
