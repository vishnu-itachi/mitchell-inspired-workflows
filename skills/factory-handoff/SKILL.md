---
name: factory-handoff
description: "Capture a checkpoint for another session or worker, including dirty state, tested behavior and the next concrete action."
---

# Prepare a resumable engineering handoff

Inspect the task, branch, base revision, current status and relevant diffs. Distinguish committed changes, pending edits and unrelated user work. Identify any assumptions the next worker cannot recover from the repository. Omit secrets and private payloads.

Write a self-contained handoff in the conversation or the requested file. Include the task ID and intended outcome, paths owned, exclusions, decisions and their rationale. Give the last successful check and first failure with exact commands, environment needs and concise outputs. Label checks that were skipped. Note stale evidence if files changed after testing.

Finish with the smallest safe next action, the acceptance condition and anything requiring the user’s decision. For parallel tasks name shared dependencies and who owns integration. Before resuming from a handoff, reconcile branch and file state with the checkpoint. If they diverge, refresh evidence before editing.
