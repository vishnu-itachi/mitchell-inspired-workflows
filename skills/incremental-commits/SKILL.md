---
name: incremental-commits
description: "Use when a mixed diff needs splitting into reviewable commits or a commit plan while preserving unrelated staged and unstaged work."
---

# Organize a patch into reviewable commits

Inspect status, staged and unstaged diffs, untracked paths and project conventions. Work out which changes belong to this request. Treat existing staged work as user-owned unless clearly included. Default to a proposed series for planning requests.

Group changes by observable outcome. Pair tests with the implementation. Place prerequisites before consumers and keep each intermediate revision buildable. For each proposed commit give the paths or hunks, dependency, suggested subject and a targeted check. If the work is atomic, keep it together.

When committing is authorized, check the exact candidate diff. A regular commit includes everything already staged. If unrelated changes are staged and every edit in the selected tracked paths belongs to this commit, inspect `git diff HEAD -- <paths>` and use `git commit --only -- <paths>`. This takes the entire working copy of each path, so avoid it for mixed hunks. For partial files, use an isolated index only if you can preserve the original staging intent. Otherwise leave the hunks intact and report the overlap.

After each commit, check its actual diff and verify unrelated staged and unstaged work is intact. Verify intermediate states in isolation where possible. Never discard changes to make a split easier.

Write plain-language messages explaining intent and impact. Include only supplied or observed measurements. Report commit IDs, checks, remaining changes and any unverified intermediate state. Push only when requested.
