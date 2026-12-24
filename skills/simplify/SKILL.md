---
name: simplify
description: "Use when reviewing a patch for redundant checks, abstractions or tests. Preserve behavior and apply reductions only when requested."
---

# Simplify a diff while preserving behavior

Establish the diff boundary and the public behavior it protects. Preserve unrelated changes. If asked for review only, propose edits without changing files.

For each candidate deletion, explain the invariant making it safe. Check every entry point before removing validation. Keep checks at trust boundaries and preserve meaningful error messages. Inline a helper when its purpose is clearer at the call site and it carries no policy or resource lifetime. Replace speculative configuration with the actual supported behavior only when compatibility permits.

For tests, identify the distinct failure each detects. Remove a redundant case only when another test catches that same failure. Compare the before and after behavior with focused checks. Inspect the final diff for accidental churn.

Report what was removed, why behavior is preserved, checks run and anything intentionally retained. If no reduction improves clarity, say so.
