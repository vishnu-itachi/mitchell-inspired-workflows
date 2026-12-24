---
name: software-factory
description: "Coordinate a substantial engineering task across dependencies, isolated work, verification and review. Use for multi-step delivery or a software factory workflow."
---

# Plan and deliver reviewable changes

Start from the requested outcome, project instructions and current worktree. Capture the base revision and existing edits so later reports distinguish your work. Honor plan-only, review-only and approval boundaries throughout. For a planning request, finish with the plan.

## Turn scope into reviewable tasks

Trace a representative input through the affected code. Define the observable result, a failure case and what must remain unchanged. Identify decisions that materially change the design. Resolve them from local evidence or ask one focused question if necessary.

Use stable IDs. Give each task one coherent result including its tests. Record dependencies, owned paths, acceptance evidence and status. Keep short plans in the conversation. For work that spans sessions, use the project’s progress file or agree on a location. A useful split for CSV export is T1 for encoding and quoting, T2 for the download endpoint using T1, and T3 for the UI using T2. Avoid splitting tests away from the behavior they protect.

## Execute and collect evidence

Start ready tasks in dependency order. Delegate only when the user and harness allow it. Otherwise execute sequentially. For parallel work, isolate changes in distinct worktrees and check for shared generated files, ports, caches and databases. Serialize tasks with conflicting ownership. Give each worker the base revision, scope, exclusions, check command and expected handoff. Preserve user edits and leave changes unstaged unless instructed otherwise.

Have each worker report changed paths, observed results, failures and assumptions. Inspect the actual diffs. A base revision alone omits uncommitted work. Before starting a dependent task, make its prerequisites available in that worktree, including new files. For separate worktrees, collect scoped patches or authorized commits into an isolated integration tree. Resolve overlaps before testing and verify that every expected file is present. Run integration checks on that combined result. If you cannot assemble it, report integration as unverified. When a check fails, compare with the base under the same conditions and flag dependent tasks. Keep unrelated work moving.

## Close the loop

Return a review queue ordered by dependency. For each ID state the behavior, evidence, residual risk and next decision. When the user accepts a task, check its current diff against the reviewed revision. Reopen any changed scope. Use an independent reviewer if authorized and available, otherwise identify the review as your own. Resolve blocking findings and retest. Distinguish task approval from permission to commit, push or deploy. Carry out authorized actions only.

For a resume request, check the actual branch, local changes and test results against the handoff before acting. End with the next runnable check and the first incomplete ID when work remains.
