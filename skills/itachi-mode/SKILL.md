---
name: itachi-mode
description: "Use when coordinating multi-step delivery, planning reviewable tasks or accepting a task by ID. Track dependencies, verification and approval boundaries."
---

# Itachi Mode

Start from the requested outcome, project instructions and current worktree. Capture the base revision and existing edits so later reports distinguish your work. Honor plan-only, review-only and approval boundaries throughout. For a planning request, finish with the plan.

## Turn scope into reviewable tasks

If the user is unfamiliar with the affected area or the path is unclear, consult `finder` before planning edits. Trace one representative input from its entry point to the behavior owner and the nearest test. Use the harness's skill loader or the installed `SKILL.md`. If the skill is unavailable, trace the path directly.

Define the observable result, a failure case and what must remain unchanged. Identify decisions that materially change the design. Resolve them from local evidence or ask one focused question if necessary.

Use stable IDs. Give each task one coherent result including its tests. Record dependencies, owned paths, acceptance evidence and status. Keep short plans in the conversation. For work that spans sessions, use the project’s progress file or agree on a location. A useful split for CSV export is T1 for encoding and quoting, T2 for the download endpoint using T1, and T3 for the UI using T2. Avoid splitting tests away from the behavior they protect.

## Set review checkpoints

For a feature with multiple reviewable slices, show the plan and wait before editing. An approval to start the plan opens its first ready slice. Finish that slice and stop at its review checkpoint before starting another. A request to proceed end to end authorizes work through all in-scope slices. Record the same evidence at each slice and present it together at the final review. A single focused change can go straight to its final review.

At a checkpoint, inspect the scoped diff, including relevant new files, and report:

- **Behavior** — Give one example input and how it now flows through the changed code.
- **Review entry point** — Point to the affected files and symbols. Show a short diff excerpt when the changed lines explain a key decision.
- **Verification** — Give the exact command, observed result and any unverified case.
- **Decision** — Name the question for the reviewer and the next slice. When using checkpoints, wait here for direction.

If the diff has grown beyond the slice's stated behavior, surface the extra scope before starting another slice. When the user asks for review only, inspect and report without editing.

## Execute and collect evidence

Start ready tasks in dependency order. Delegate only when the user and harness allow it. Otherwise execute sequentially. For parallel work, isolate changes in distinct worktrees and check for shared generated files, ports, caches and databases. Serialize tasks with conflicting ownership. Give each worker the base revision, scope, exclusions, check command and expected handoff. Preserve user edits and leave changes unstaged unless instructed otherwise.

Have each worker report changed paths, observed results, failures and assumptions. Inspect the actual diffs. A base revision alone omits uncommitted work. Before starting a dependent task, make its prerequisites available in that worktree, including new files. For separate worktrees, collect scoped patches or authorized commits into an isolated integration tree. Resolve overlaps before testing and verify that every expected file is present. Run integration checks on that combined result. If you cannot assemble it, report integration as unverified. When a check fails, compare with the base under the same conditions and flag dependent tasks. Keep unrelated work moving.

## Switch workflows when the task changes

Keep the current task ID and acceptance checks when switching. Load only the relevant skill using the harness's skill loader or its installed `SKILL.md`. If the skill is unavailable, follow the action below using the tools at hand.

- **A check fails and the cause is unclear.** Use `reproduce-bug` to isolate a failing input and a passing control before changing the implementation. If the fix is in scope, apply it, rerun both cases and return to the original acceptance checks. Report an out-of-scope cause as a blocker.
- **A design choice affects multiple callers or state ownership.** Use `finder` to trace affected callers and tests. If the tradeoff remains unresolved, use `oracle` to compare the options against the task's constraints.
- **A performance claim matters to the decision.** Use `benchmark-change` to establish equivalent outputs and a comparable baseline before judging the claim.
- **A verified patch is ready for review.** Use `adversarial-review` against the original requirements and actual diff, including relevant new files. If findings require edits within scope, fix them, rerun affected checks and review the changed behavior again.
- **Work needs to move to another session.** Use `factory-handoff` to preserve the reviewed state, test evidence and next runnable action before transferring work.

## Close the loop

Return a review queue ordered by dependency. For each ID state the behavior, evidence, residual risk and next decision. When the user accepts a task, inspect its actual changes against the reviewed revision, including relevant untracked files. Check the acceptance condition and report a supported verdict with evidence. If the patch changed, reopen the affected scope. If the prior snapshot is missing, state what cannot be compared. Use an independent reviewer if authorized and available, otherwise identify the review as your own. Resolve blocking findings and retest only within the agreed scope.

**Approval boundary:** Task acceptance alone does not authorize staging, committing, pushing or deploying. For “I accept T1” with no other authorization, report the review and leave the working files, index, history and remotes unchanged. Follow separately authorized actions within their stated scope.

For a resume request, compare the branch, revision, patch and relevant untracked file hashes against the handoff before acting. Rerun affected checks when any input changed or cannot be verified. End with the next runnable check and the first incomplete ID when work remains.
