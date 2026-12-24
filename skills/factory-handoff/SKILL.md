---
name: factory-handoff
description: "Use when pausing, transferring or resuming work across sessions. Record or verify a checkpoint and flag stale test evidence."
---

# Prepare a resumable engineering handoff

Inspect the task, branch, base revision, current status and relevant diffs. Distinguish committed changes, pending edits and unrelated user work. Identify any assumptions the next worker cannot recover from the repository. Omit secrets and private payloads.

Record the branch and full HEAD ID. Identify the reviewed patch with a durable reference or separate fingerprints for the staged and unstaged diffs. For each relevant non-sensitive untracked input, record its path and content hash, for example `git hash-object --no-filters -- export.csv`. This reads the file without staging it. A status listing alone misses changes inside an untracked file. Tie test outcomes to this snapshot.

Write a self-contained handoff in the conversation or the requested file. Include the task ID and intended outcome, paths owned, exclusions, decisions and their rationale. Give the last successful check and first failure with exact commands, environment needs and concise outputs. Label checks that were skipped. Note stale evidence if files changed after testing.

Finish with the smallest safe next action, the acceptance condition and anything requiring the user’s decision. For parallel tasks name shared dependencies and who owns integration.

On resume, compare the branch, HEAD, patch and untracked hashes with the checkpoint. If an input changed, disappeared or lacks a reliable fingerprint, mark affected evidence stale. Rerun the affected checks before relying on them, or explain why they remain unverified. Report discrepancies before advancing the task.
