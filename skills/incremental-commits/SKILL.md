---
name: incremental-commits
description: "Plan or create an ordered commit series from mixed edits while preserving the existing index and unrelated work."
---

# Organize a patch into reviewable commits

Inspect status, staged and unstaged diffs, untracked paths and project conventions. Work out which changes belong to this request. Treat existing staged work as user-owned unless clearly included. Default to a proposed series for planning requests.

Group changes by observable outcome. Pair tests with the implementation. Place prerequisites before consumers and keep each intermediate revision buildable. For each proposed commit give the paths or hunks, dependency, suggested subject and a targeted check. If the work is atomic, keep it together.

When committing is authorized, stage only included changes and inspect the complete staged diff before each commit. If user hunks cannot be separated safely, leave them intact and report the overlap. Verify intermediate states in isolation where possible. Never discard changes to make a split easier.

Write plain-language messages explaining intent and impact. Include only supplied or observed measurements. Report commit IDs, checks, remaining changes and any unverified intermediate state. Push only when requested.
