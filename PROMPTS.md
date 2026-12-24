# Software factory prompts

6 video notes · 18 software engineering prompts · 22 Ghostty sessions · 3 Amp roles

[Hashimoto’s Ghostty walkthrough](https://mitchellh.com/writing/non-trivial-vibing) · [Amp agent documentation](https://ampcode.com/docs/models-and-subagents)

[Choose a workflow](workflows/README.md) · [Installable skills](README.md#pick-a-skill)

The first six entries summarize the video. Copy the later text blocks as chat messages. Replace bracketed fields with your own values and use real file paths for `@[file]`. The entry numbers are for navigation. Only installed skills can be invoked by skill name. Where an example mentions Oracle, you can ask for a read-only second opinion with the `oracle` skill.

**How to read the labels**

| Label | What the prompt asks for |
| --- | --- |
| **Plan only** | Propose steps in chat and stop before editing. |
| **Read only** | Inspect evidence and return an answer without changing project files. |
| **Verification** | Run checks or measurements. These may produce temporary artifacts. |
| **Implementation** | Create or edit files, or launch work in a separate workspace. |

The labels describe intent. Your harness controls permissions. For a plan without edits, use the [planning example](workflows/README.md#1-ask-for-a-plan). Prompt 01 requests delivery, including a written task list.

## On screen at 3:30

Three panels from “Goated Prompts”. These are condensed paraphrases. The short quotes preserve visible wording. The two cutoffs are marked.

### Simplification

“Now do a pass through this diff and look for any simplification opportunities (result in net less code).” Check whether earlier assertions or acceptable downstream errors already cover a guard. Look for excessive generalization, single-use helpers and tests that add little coverage. Say so if nothing qualifies.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### Incremental commits · cropped

Stack changes in reviewable steps. Avoid both tiny fragments and a single giant commit. Each step should deliver a meaningful part of the work. The panel ends at “Don’t make the”.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### Parallel dispatch in Rex

Choose the relevant Rex session and confirm if ambiguous. Open a tab for each independent handoff. Start Claude with Opus 5.5 medium in each. Wait for its worktree, then open hunk diff in a right-hand split there. Leave edits unstaged and uncommitted for review.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### After approval

For each approved task, collect a written handoff, preferably in a file. Commit the changes where the handoff or reviewer specifies. Close that task’s Rex tab.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### Commit messages and follow-ups

Explain the change and motivation in plain language. Avoid jargon, semicolons and em dashes. Include references when useful and only relevant benchmarks already in the handoff. Omit co-author credit. Do not push. Turn follow-up ideas from worker reports into new handoffs and dispatch them as needed.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### PR review · cropped

Challenge the proposed change. Evaluate correctness, performance claims and missed improvements. Write a report. The visible text ends at “Use dynamic”.

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

## Reconstructed from the interview

Original prompts based on the screenshots and spoken workflow. Replace bracketed fields. Start with 01 for a feature or 08 for a bug.

### 01 · Coordinate a feature

**Implementation**

~~~text
Deliver [goal] in [repo]. Read project instructions and inspect the affected
code. Record the delivery plan in tasks.md using IDs T1, T2, etc. Give each
task one reviewable outcome, dependencies, files it owns, a test and a
completion condition.
Delegate only when authorized and supported. Use isolated worktrees for
parallel tasks when available. Otherwise work sequentially. Keep overlapping
changes in order. Record the actual environment used. Leave changes
unstaged. Give me a review queue with evidence and risks.
When I say “accept T5”, get a critical review of T5 from a separate reviewer
if authorized and available. Otherwise label it a self-review. If it passes,
draft the commit message. If it fails, report the blocker and return the
revised diff for review. Leave staging, committing and pushing for explicit
instructions.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 02 · Split a large diff

**Plan only**

~~~text
Propose an ordered commit series for [diff]. For each commit list the
behavior it changes, the hunks that belong together and the check that
should pass at that point. Keep implementation and regression coverage
together. Flag any intermediate state that would break the build. Leave the
index untouched.
~~~

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### 03 · Dispatch handoffs

**Implementation**

~~~text
Read [plan]. Identify tasks ready now and check for shared files, ports,
generated outputs or databases. For each independent task, prepare a handoff
with its ID, base revision, allowed files, exclusions, acceptance test and
expected report. Dispatch only when authorized. Use separate worktrees
when possible. If Rex is available,
use one tab per task with a diff beside it. Keep work uncommitted. Report
actual launches separately from proposed ones.
~~~

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### 04 · Build a review inbox

**Read only**

~~~text
Collect [worker reports] and verify them against the diffs. Return one row
per task with ID, outcome, changed files, tests actually run, unresolved
risk and review order. Separate ready, blocked and unverified items. Include
a command to inspect each diff. Highlight any decision I need to make.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 05 · Simplify the patch

**Read only**

~~~text
Review [diff] for code we can remove. For every redundant guard, identify
the invariant that makes it safe to delete. Inline one-use abstractions only
where clarity improves. For overlapping tests, name the remaining test that
catches the same failure. Preserve observable behavior and public contracts.
Show the smallest justified patch in chat without applying it, or say no
change is warranted.
~~~

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### 06 · Challenge an approved PR

**Read only**

~~~text
Review [PR] independently against [requirements]. Trace the changed behavior
from caller to output. Try a boundary case and an ordinary failure path.
Check performance claims against comparable baseline data. For each issue
give file and line, trigger, expected versus actual behavior, impact and a
test. Separate blockers from optional improvements. If clear, say what
remains untested.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 07 · Write a commit message

**Read only**

~~~text
Read [diff] and [handoff]. Draft a short imperative title and a body
explaining why the change matters and what changed. Use plain language.
Avoid jargon, semicolons, em dashes and co-author trailers. Include relevant
references and measured results only if the handoff contains them. Do not
benchmark, commit or push.
~~~

[Clip at 3:30](https://youtu.be/sz_d8Lw6_Sk?t=210)

### 08 · Reproduce a bug independently

**Implementation**

~~~text
Treat [bug report] as observations plus hypotheses. Derive expected behavior
from the documented contract and existing tests. On the unchanged revision,
build the smallest local example that distinguishes the reported behavior
from the expected one. Run it and a nearby control case. Record version,
environment, command, expected output and observed output. If reproduced,
write a failing regression test before fixing anything. Otherwise list the
missing condition and the next discriminating check.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 09 · Triage a received advisory

**Read only**

~~~text
Privately summarize [existing advisory] against [component inventory].
Identify affected versions, exposure conditions, documented impact, fixes
and unknowns. Separate the publisher’s severity from local priority. Check
for an existing CVE or duplicate advisory. If none is listed, explain what
the maintainer should confirm with the appropriate numbering authority.
Draft a private decision memo. Do not publish or file anything.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 10 · Verify across systems

**Verification**

~~~text
Use the project’s supported platform list to build a test matrix for
[change]. Choose the smallest relevant check per OS and architecture. Run
only on available authorized environments. Record revision, toolchain,
command and outcome in each row. Mark missing runners as untested. For
divergent results, isolate one environment difference at a time.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

### 11 · Check a speed claim

**Verification**

~~~text
Test [claim] on a quiet machine. Compare [base] and [candidate] with
identical build settings, input and hardware. Check equivalent outputs
first. Stop if they differ. Warm up, alternate run order
and collect repeated measurements. Report raw samples, median, variability
and output equivalence. If noise can explain the difference, say the result
is inconclusive.
~~~

[Full interview transcript · 24:06–28:23](https://www.developing.dev/p/e079-mitchell-hashimoto)

## Related public workflows

These are original adaptations. Each source link leads to the underlying example or template.

### 12 · Plan a UI in isolation

**Plan only**

~~~text
Plan only the UI for [feature]. Inspect nearby components, identify the
visible states and propose the smallest preview using fake data. Explain
where state belongs and how I can inspect each state. Leave backend
integration and implementation for later. Return the plan in chat only.
~~~

[Hashimoto · Ghostty feature and linked coding sessions](https://mitchellh.com/writing/non-trivial-vibing)

### 13 · Correct misplaced responsibilities

**Implementation**

~~~text
Inspect [component]. List decisions that belong to the view, its model and
shared application state. For each, name who owns its lifetime. Move only
logic whose current owner causes duplication or incorrect behavior. Preserve
the UI and verify it with two simultaneous windows or sessions.
~~~

[Hashimoto · Ghostty feature and linked coding sessions](https://mitchellh.com/writing/non-trivial-vibing)

### 14 · Document the design

**Implementation**

~~~text
Read [implementation] and its callers. Document the public contract, state
transitions and one surprising constraint where the next maintainer will
encounter it. Include a small usage example verified against the code.
Remove comments that only repeat syntax.
~~~

[Hashimoto · Ghostty feature and linked coding sessions](https://mitchellh.com/writing/non-trivial-vibing)

### 15 · Prevent a recurring agent mistake

**Implementation**

~~~text
Review [failed session]. Find the first wrong assumption and the cheapest
check that would have exposed it. If a repository command was unclear,
propose one precise AGENTS.md instruction. If the mistake is mechanically
detectable, add a focused check instead. Demonstrate that the check catches
the original mistake.
~~~

[Hashimoto · My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)

### 16 · Leave a resumable checkpoint

**Read only**

~~~text
Read [spec] and [progress file]. Compare them with the current branch,
revision and working tree. Include full HEAD, a reviewed patch reference
and hashes of relevant non-sensitive untracked files. Return a checkpoint
in chat with changed files, decisions, commands already run and their
outcomes, unverified assumptions,
open risks and the next action. Redact secrets and private data. Leave files
unchanged and stop before starting the next milestone.
~~~

[OpenAI · Long-running Codex tasks](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)

### 17 · Implement one assigned task

**Implementation**

~~~text
Own [task ID] within [allowed files]. Read the acceptance criteria and
adjacent tests. Identify any ambiguity that changes behavior. Implement the
narrowest complete change and run targeted tests. Inspect the final diff for
unrelated edits. Return changed paths, test evidence, open concerns and any
dependency that blocked completion.
~~~

[Superpowers · Implementer prompt](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/implementer-prompt.md)

### 18 · Audit requirements independently

**Read only**

~~~text
Use [spec] and [diff]. Before reading the implementation summary, map each
requirement to a code path and test. Mark each met, missing or unverifiable.
Identify extra behavior outside scope. Then compare your findings with the
author’s claims and give a verdict with precise evidence.
~~~

[Superpowers · Reviewer prompt](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/task-reviewer-prompt.md)

## Amp · Ghostty in 22 sessions

Adaptations of the opening requests and selected follow-ups, in the order Hashimoto published them. Each link opens the original conversation. A05–A08 are failed experiments. For the alternative, skip to A09. For a general feature, start with A01 and finish with A22.

### A01 · Oracle planning

**Plan only**

~~~text
Plan only the UI for [feature]. Read [protocol] and map every required state
to a view and user action. Show how it fits in [location]. Consult the
Oracle about missing states and lifecycle risks. Return the plan without
editing files.
~~~

[Hashimoto’s original Amp thread 01](https://ampcode.com/threads/T-9fc3eb88-5aa2-45e4-8f6d-03697f53102d)

### A02 · Presentation logic

**Implementation**

~~~text
Move [color, label and badge helpers] from @[view] to @[view model]. Rename
them for reuse across views. Check that existing callers render the same
result.
~~~

[Hashimoto’s original Amp thread 02](https://ampcode.com/threads/T-cad10729-a348-4dc6-9297-e1130a12f5da)

### A03 · Component docs

**Implementation**

~~~text
Update the documentation for @[component]. Describe when it appears, what
its inputs mean and how callers handle user actions. Verify each claim
against the implementation.
~~~

[Hashimoto’s original Amp thread 03](https://ampcode.com/threads/T-ae7a7144-6293-4bf6-af24-982b8ff09984)

### A04 · Shared state

**Implementation**

~~~text
Move ownership of [state] from each window to [application owner]. Have all
windows observe it. Check that opening a second window shares the current
state.
~~~

[Hashimoto’s original Amp thread 04](https://ampcode.com/threads/T-af16fe85-bdc5-4fcb-b7e7-dbc425ca5da7)

### A05 · Failed attempt 1 · Symptom

**Implementation**

~~~text
With [native tabs] enabled, [accessory] disappears. Reproduce the problem
and keep the accessory visible in the title bar when tabs are active.
~~~

[Hashimoto’s original Amp thread 05](https://ampcode.com/threads/T-5b64618e-3884-4bf9-87cb-e041f755279f)

### A06 · Failed attempt 2 · Constraints

**Implementation**

~~~text
In @[tab layout], test whether ending the tab strip at the accessory’s
leading edge prevents overlap. Compare narrow and wide windows before
keeping this change.
~~~

[Hashimoto’s original Amp thread 06](https://ampcode.com/threads/T-0230ecf6-4d77-48da-99e8-ffeb35d3163b)

### A07 · Failed attempt 3 · Placement

**Implementation**

~~~text
Try mounting [tab strip] at the top of the title bar instead of the bottom.
Check whether both controls remain visible. Revert only your experiment if
it fails.
~~~

[Hashimoto’s original Amp thread 07](https://ampcode.com/threads/T-2b5aecbe-7a48-4a4e-b5ad-c355b751042b)

### A08 · Failed attempt 4 · Competing layouts

**Implementation**

~~~text
Compare the right-side layout rules in @[window subclass] and @[base
window]. Test whether reserving the accessory’s width keeps tabs clear of
it. Report which constraint wins.
~~~

[Hashimoto’s original Amp thread 08](https://ampcode.com/threads/T-47dbc7c1-796a-45b4-ba21-3385cc89411a)

### A09 · Alternative design · Overlay

**Implementation**

~~~text
Add a bottom overlay to @[content view] for [notification]. Preserve the
original click actions. It must sit above the content without resizing it.
Verify the content dimensions before and after.
~~~

[Hashimoto’s original Amp thread 09](https://ampcode.com/threads/T-69675325-c5e3-497a-b692-0176744069e9)

### A10 · Complete a scaffold

**Implementation**

~~~text
Fill the TODOs in @[driver]. Follow the existing function signatures and
check [official protocol docs] for callback order. Flag any missing
requirement before changing the interface.
~~~

[Hashimoto’s original Amp thread 10](https://ampcode.com/threads/T-d812d8a2-b7af-47ca-a91b-5ce3a18068b2)

### A11 · Finish a state migration

**Implementation**

~~~text
Make @[view model] use only [new state type]. Remove the superseded
representation, give the replacement its final name and update every
consumer. Build to detect stale references.
~~~

[Hashimoto’s original Amp thread 11](https://ampcode.com/threads/T-29c43cfa-5b00-420d-9490-ce16cea29103)

### A12 · Retire obsolete actions

**Implementation**

~~~text
Check whether [new callbacks] now cover every use of [old action type]. Map
each old action to its replacement. Remove the old type if no behavior
depends on it.
~~~

[Hashimoto’s original Amp thread 12](https://ampcode.com/threads/T-5c8f7208-fcad-4f62-a212-65c7c2d61346)

### A13 · Build repair with immutable state

**Implementation**

~~~text
Run the build and fix the first underlying error. Preserve immutable fields.
When a value must change, construct a replacement containing the new value
and all unchanged fields. Rebuild and report the result.
~~~

[Hashimoto’s original Amp thread 13](https://ampcode.com/threads/T-214e0715-3fbb-42ee-9ad7-bc3ded364f36)

### A14 · Typed views

**Implementation**

~~~text
Extract each case in @[parent view] into a file-private view. Pass only that
case’s typed payload. Keep the parent responsible for choosing the view.
~~~

[Hashimoto’s original Amp thread 14](https://ampcode.com/threads/T-3ff3649d-4610-4bbe-8c2a-7875b03e9a5d)

### A15 · Optional values

**Implementation**

~~~text
Replace the empty-string sentinel in [property] with an optional. Update all
consumers so absent data omits the corresponding UI and its spacing.
~~~

[Hashimoto’s original Amp thread 15](https://ampcode.com/threads/T-0477a9aa-e1ff-4df0-bf16-eed5131b6c14)

### A16 · Scenario simulator

**Implementation**

~~~text
Move demo behavior from @[app entry point] into a separate simulator. Add
deterministic scenarios for success, no results, permission required and an
error. Give me a way to trigger each without a live service.
~~~

[Hashimoto’s original Amp thread 16](https://ampcode.com/threads/T-a2faf4af-c67b-47a5-99d1-b1a0f957cafb)

### A17 · Dismiss an empty result

**Implementation**

~~~text
When [no results] is active, clicking the status badge should dismiss it
directly. Verify that other states still open their normal detail views.
~~~

[Hashimoto’s original Amp thread 17](https://ampcode.com/threads/T-01583a65-e9c8-457d-bf27-603b0297bb8d)

### A18 · Recover from errors

**Implementation**

~~~text
When the user acknowledges [error], return the model to idle and hide the
indicator. Check that a later operation can still display another error.
~~~

[Hashimoto’s original Amp thread 18](https://ampcode.com/threads/T-e5a5cd11-c024-4562-8afc-8d1574b32a87)

### A19 · Permission copy

**Implementation**

~~~text
Make [permission request] easier to notice. Use a short label that names the
required action and an additional visual cue. Check how it reads without
color.
~~~

[Hashimoto’s original Amp thread 19](https://ampcode.com/threads/T-f41a9020-e665-4d67-aa7a-d2e96124ad8c)

### A20 · Adapt an upstream controller

**Implementation**

~~~text
Study [upstream controller URL]. Map its initialization, ownership and
delegation to our [custom types]. Implement the equivalent integration and
verify that initialization occurs once.
~~~

[Hashimoto’s original Amp thread 20](https://ampcode.com/threads/T-6968a022-f1a2-4011-806a-1060e8e8fd81)

### A21 · Optional metadata

**Implementation**

~~~text
Check [API reference] for useful optional metadata, including [size]. Show
each field only when meaningful. Format it for users and test missing
values.
~~~

[Hashimoto’s original Amp thread 21](https://ampcode.com/threads/T-fce4f9e0-7bb4-4930-b2b1-34fd600bc242)

### A22 · Oracle final review

**Read only**

~~~text
Review @[feature directory] without editing. Consult the Oracle for
overlooked failure modes and missing unit tests. Rank findings by impact,
cite code locations and suggest the smallest test that exposes each problem.
~~~

[Hashimoto’s original Amp thread 22](https://ampcode.com/threads/T-e4cc70f0-d222-4c40-a1e7-745025e3dc9c)

## Amp · Agent roles

My templates for three Amp roles. The source links open Amp’s own plugin code. In current Amp you can also ask Task to perform these roles. These are separate from Hashimoto’s personal prompts.

### Oracle

**Read only**

~~~text
Review [decision] using [files], [constraints] and [candidate approaches].
Work read-only. Recommend the simplest viable approach, identify the
strongest objection and say what evidence would change your recommendation.
~~~

[Amp’s original Oracle instructions · see const instructions](https://ampcode.com/@amp/plugins/oracle.ts)

### Finder

**Read only**

~~~text
Find where [behavior] enters this workspace, where it changes state and
which tests exercise it. Return a short call path with file and line
references. Flag any missing link. Do not edit.
~~~

[Amp’s original Finder instructions · see const instructions](https://ampcode.com/@amp/plugins/finder.ts)

### Librarian

**Read only**

~~~text
Research [dependency] at [version] in its upstream repository. Trace [API
behavior] to its implementation and tests. Link to the exact revision and
distinguish the documented guarantee from incidental behavior.
~~~

[Amp’s original Librarian instructions · see const instructions](https://ampcode.com/@amp/plugins/librarian.ts)
