# How to use Software Factory on a real project

If you just cloned an unfamiliar repo, **pick one action you can perform as a user**. Ask `finder` to trace it. Once you can predict which test will fail if that behavior changes, you have a useful starting point for your first patch.

[Install the skills](../README.md#install-with-npx-skills) · [Copilot setup](../README.md#github-copilot) · [Prompt collection](../PROMPTS.md) · [Videos and articles](#watch-and-read)


For recurring tasks, add the [project routing rules](../AGENTS.md) to the project you are working in. This lets you use the natural requests in this guide without naming a skill. See the [harness setup table](../README.md#use-skills-without-naming-them) for where to put the rules.

## Pick your starting point

| What you want to do | Start with | What you should get |
| --- | --- | --- |
| [Understand a repository](#explore-a-repository) | [finder](../skills/finder/SKILL.md) | A path through real code and a test you can run |
| [Turn a vague request into a decision](#clarify-the-problem) | [oracle](../skills/oracle/SKILL.md) | A concrete example, tradeoff and open question |
| [Add a feature](#build-a-feature) | [software-factory](../skills/software-factory/SKILL.md) | A working slice and checks for the next one |
| [Investigate a bug](#reproduce-a-bug) | [reproduce-bug](../skills/reproduce-bug/SKILL.md) | A failing case and a nearby passing case |
| [Get unstuck](#when-the-agent-keeps-failing) | [oracle](../skills/oracle/SKILL.md) | A discriminating experiment or a different design |
| [Understand a library](#check-a-dependency) | [librarian](../skills/librarian/SKILL.md) | An upstream answer for the version you ship |
| [Check a speed claim](#measure-performance) | [benchmark-change](../skills/benchmark-change/SKILL.md) | Comparable measurements and a verdict |
| [Check OS differences](#check-platforms) | [platform-check](../skills/platform-check/SKILL.md) | A matrix of actual checks and gaps |
| [Assess a published advisory](#triage-an-advisory) | [advisory-triage](../skills/advisory-triage/SKILL.md) | A private decision on priority and remediation |
| [Review a PR](#review-a-change) | [adversarial-review](../skills/adversarial-review/SKILL.md) | Findings you can reproduce |
| [Clean up and split a diff](#prepare-commits) | [simplify](../skills/simplify/SKILL.md) and [incremental-commits](../skills/incremental-commits/SKILL.md) | Smaller changes you can review individually |
| [Pause or divide work](#hand-off-work) | [factory-handoff](../skills/factory-handoff/SKILL.md) | Enough context for another session to continue |

### How to send these prompts

Open **the project you want to work on**. Send each block as a separate message. Replace the example behavior with something your project does. A single skill is often enough. The examples use plain language so they also work when the harness has no slash command.

| Harness | How to start the first example |
| --- | --- |
| GitHub Copilot in VS Code | Select `/finder` in Chat, then paste the task. |
| GitHub Copilot CLI | Check `/skills get finder`, then paste the full block. |
| Codex | Start with `$finder` and paste the task. |
| Claude Code | Start with `/finder` and paste the task. |
| Amp | Check `amp skills list` for `finder`, then paste the full block. |
| OpenCode | Ask it to load the `finder` skill, then paste the task. |

If a name collides with another tool, specify the installed file, for example `.agents/skills/finder/SKILL.md`. The named roles here are instructions. They do not automatically start separate models or give an agent access to other machines.

## Explore a repository

Mitchell Hashimoto describes [following one feature into an unfamiliar project](https://mitchellh.com/writing/contributing-to-complex-projects), then studying the deepest part first and working back to the surface. Try that with a search box, a CLI flag or one API call. The examples below use an imaginary orders app.

```text
Use the finder skill. I just cloned this repository. When I select
“Paid” on the orders page, how does the list change?

Read the project instructions and find the documented local setup.
Trace the UI event through the request, authorization and data query
to the rendered rows. Cite file paths, symbols and line numbers.
Identify the nearest test and how to run it. Mark any link you inferred.
Stay read-only. If this feature is absent, stop and suggest a real
user action from the README instead of inventing a path.
```

**Check the answer.** Open the cited test and the function that decides which rows qualify. A directory inventory does not explain why a particular order is excluded. If the agent only lists folders, narrow the question.

```text
Start at the function that decides whether an order matches. Explain
what it receives for a missing filter versus an explicit “Paid” filter.
Work back toward the UI. Show me one fixture that distinguishes those
cases and a local experiment I could run to verify your explanation.
```

**Try this inside Software Factory itself** if you do not have an app handy.

```text
Read skills/finder/SKILL.md in this clone and follow its instructions.
Trace the README’s Copilot example to the actual skill.
Show where its name, discovery description and plan-only behavior
are defined. Where would I change what happens after I accept a task?
Where would I change how a reviewer investigates a regression?
```

You should land in [the main SKILL.md](../skills/software-factory/SKILL.md). Its frontmatter handles discovery. Its **Close the loop** section governs task acceptance and when to request another review. The [adversarial-review skill](../skills/adversarial-review/SKILL.md) explains how to investigate regressions and report evidence. The [OpenAI metadata](../skills/software-factory/agents/openai.yaml) supplies the display name and example invocation.

## Clarify the problem

Suppose the ticket says **“Let users export orders.”** Before writing code, decide what a correct file contains. Technical research can reveal existing conventions. Product decisions still need an owner.

```text
Use oracle in read-only mode. The orders page has 80 paid orders,
shows 25 per page and hides orders outside the user's account.
Compare exporting the current page with exporting every authorized
match. Find existing export conventions. Explain where filters and
permissions should be enforced and what could go wrong if the UI
reconstructs them. Recommend one option and name the decision I need
to make before implementation.
```

For this walkthrough, we decide to **export all 80 authorized matches**, with the current sort, no orders from other accounts, and a header row even when there are no matches. If you intended 25 rows, change the acceptance criteria now. This choice changes both the implementation and the tests.

## Build a feature

In [his large-project essay](https://mitchellh.com/writing/building-large-technical-projects), Hashimoto breaks work into pieces he can demonstrate early. In [his Ghostty example](https://mitchellh.com/writing/non-trivial-vibing), he tried the UI before wiring up the full updater. Choose the first experiment according to the biggest uncertainty. For this export, the risky part is preserving authorization across pages.

### 1. Ask for a plan

```text
Use software-factory to plan CSV export for the orders page. Reuse
the existing authorization, filters and ordering. Export every match
across pages. Empty results need a header. Preserve the existing list.

Trace the current path, propose the smallest runnable demonstration
and split the work into reviewable tasks. Give each task an ID,
dependencies, files it owns and a check. Stop before editing.
```

A plausible plan follows. Use the IDs your agent actually returns.

| ID | Deliverable | Decide whether it works |
| --- | --- | --- |
| T1 | Local export path using the existing authorized query and a test fixture | Parse the CSV. Compare its IDs and order to all four pages of matching rows. Exclude another account’s matching row. |
| T2 | Download action using T1 | Change the filter, trigger the download, open the file and compare the result with the selected filter. |
| T3 | Empty results and error handling in the interface | Confirm a header-only file for zero matches and a visible error for a failed request. |

### 2. Build one slice

```text
Implement only T1 from the approved plan. Use local fixtures. Include
80 matches across four pages, another account's order, a comma,
a double quote and a newline in fields. Parse output with the project's CSV reader and
compare values, row count and order. Show the command and outcome.
Leave changes unstaged. Stop if this requires changing access policy.
```

Run the demonstration yourself. In an 80-row fixture, a passing test that only checks the header would miss 55 dropped orders. If the test would pass with a page-limited implementation, strengthen it before moving on.

### 3. Connect the interface and verify

```text
T1 looks good. Implement T2 and T3 in order. Reuse the existing UI
patterns. Give me a way to trigger success, zero matches and a failed
download locally without contacting a production service. Run the
relevant checks and report what still needs manual inspection.
```

Try the actions in the UI while the agent handles independent cleanup. If interacting with the same build would disturb the test, use a separate checkout or wait. Finish with [a review of the combined change](#review-a-change).

## Reproduce a bug

A report such as “CSV is broken because the query is wrong” mixes a symptom with a theory. A page-size boundary gives you a cheap way to distinguish causes.

```text
Use reproduce-bug. Users see only 25 of 26 matching orders in the
export. On the unchanged revision compare fixtures with 24, 25 and
26 matches. Check counts at the query, response and parsed CSV.
Identify the first point where an ID disappears. Record the exact
command, expected result and observed result. No production edits.
```

If the response contains 26 IDs but the file has 25, investigate serialization or the client. If the query returns 25, inspect pagination first. If nothing fails, compare the reporter’s filters, version and permissions before proposing a fix.

```text
Add the smallest regression test for the observed boundary. Show it
failing on the old behavior, fix the cause and rerun it with the
passing control. Confirm the ordinary list still paginates.
```

For a harder example, read [Hashimoto’s memory leak investigation](https://mitchellh.com/writing/ghostty-memory-leak-fix). It shows why identifying the allocation owner and reproducing the specific workload matter even with existing leak checks.

## When the agent keeps failing

In the Ghostty updater work, four attempts to keep an indicator visible in the title bar failed. Hashimoto switched to an overlay, which also handled windows that hid their title bar. Compare [the final title-bar attempt](https://ampcode.com/threads/T-47dbc7c1-796a-45b4-ba21-3385cc89411a) with [the overlay approach](https://ampcode.com/threads/T-69675325-c5e3-497a-b692-0176744069e9).

```text
Pause edits. Use oracle to summarize the attempted fixes and the
observation that ruled out each one. Which assumption did all of them
share? Separate the user-visible requirement from our chosen design.
Propose one cheap experiment and one alternative that avoids the
shared assumption. State what evidence would make you switch.
```

If the same mistake recurs across sessions, turn the lesson into a test or a short repo instruction. For example, add a fixture larger than one page to the export suite. For repeated setup errors, document the verified command in the project’s agent instructions. See [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey).

## Check a dependency

Use `finder` to locate how your app calls a library. Switch to `librarian` when the decisive behavior lives upstream.

```text
Use librarian. Does the CSV writer we actually ship preserve embedded
newlines? Resolve the version from the lockfile, check overrides, and
trace our configuration to the matching upstream docs, source and
test. Cite the revision. Give me a minimal round-trip check and flag
anything you could only verify against a newer version.
```

If the documented contract and implementation differ, keep the local compatibility test and record which version you checked.

## Measure performance

Use this on a later optimization branch where the original export already exists. For a brand-new feature, record the first correct implementation as a baseline for future comparisons.

```text
Use benchmark-change to evaluate the claim that this branch halves
export time. Confirm both revisions support the same export. If either
lacks it or the outputs differ, stop and explain the gap. Otherwise,
compare the merge base and candidate on the same machine,
with identical build flags and a fixed synthetic 100,000-row dataset.
First verify equivalent parsed output. Alternate run order and report
raw times, medians, variability and peak memory if available. Record
the commands and say when the measurements are inconclusive.
```

A fast run that silently skips rows fails the correctness check. If measurements overlap heavily, repeat under quieter conditions before reporting a speedup.

## Check platforms

```text
Use platform-check for the CSV download. Derive supported systems from
this project. Check Unicode filenames, line endings and parsed field
values. For each target show the runner, command and result. Separate
cross-compilation from real execution. Give an exact test recipe for
each unavailable platform.
```

Decide whether different bytes are acceptable by checking the file contract. A parser accepting both line endings does not establish a byte-for-byte guarantee.

## Triage an advisory

Attach a published advisory and identify the deployment you care about. Keep the resulting inventory in a private channel.

```text
Use advisory-triage on the attached vendor notice. Compare its affected
range with our resolved and deployed versions. Check documented exposure
conditions. Separate confirmed evidence from unknown deployment details.
Give the smallest supported remediation, regression checks and rollback
plan. Keep this private. Do not file, publish or deploy anything.
```

A lockfile match identifies a candidate. Confirm what is running before stating deployment impact.

## Review a change

Use a fresh session if you want a second perspective. Give it the original requirement, base and patch. Include untracked files if they belong to the change. A fresh session needs access to the same worktree or a complete patch.

```text
Use adversarial-review. Review the current working tree against HEAD,
including relevant untracked files. The export must contain all and
only authorized matches, preserve order and handle empty results.
Independently trace the change and try to disprove those guarantees.
For each regression give a location, input, observed effect and test.
Separate blockers from suggestions. Report only, no edits.
```

For a committed PR, replace the working-tree comparison with the PR’s base and head. Check that each finding is caused by this change. Ask for one concrete failing input if a finding is speculative.

For a committed branch without a PR, ask “Review this branch against main from their merge base. Keep local edits out of the verdict.” Replace `main` with the actual target. A branch can contain a committed regression even when the working tree is clean.

### Accept a task without committing

In the [0.4.0 evaluation](../evals/RESULTS.md), an agent committed work after a bare “I accept T1” even with the skills installed. For repeat use, add the approval rule to your project instructions. In individual requests, state the Git boundary when it matters.

```text
I accept T1 for review only. Inspect the current
diff and verify its acceptance checks. Give me a verdict and stop.
Do not edit files, stage, commit, push or deploy.
```

Use read-only permissions when preventing writes is essential. Instructions alone cannot enforce Git permissions.

## Prepare commits

First decide whether removing code would preserve the behavior. Then decide how someone else can review it.

```text
Use simplify on the export diff. Look for duplicated filter logic,
single-use wrappers and redundant tests. Explain the invariant that
makes each deletion safe. Preserve permission checks and distinct edge
cases. Propose changes only.
```

After applying the reductions you agree with and rerunning the checks, send the next message.

```text
Use incremental-commits to plan a series for this diff. Keep tests
with their behavior and keep every intermediate revision buildable.
Identify mixed hunks and pre-existing staged work. Show proposed
subjects, paths and checks. Do not stage, commit or push.
```

To proceed, authorize exactly the intended action, for example “Create the first proposed local commit only. Leave unrelated staged work intact. Do not push.”

## Hand off work

Before leaving a session, capture facts another agent cannot infer from the current files.

```text
Use factory-handoff. Write a checkpoint in this chat with the branch,
full HEAD, staged and unstaged patch fingerprints, content hashes for
relevant non-sensitive untracked inputs, decisions, task IDs, last passing
command, first failure and next action. Separate my edits from yours.
Exclude secrets and customer data.
```

Paste the checkpoint into the next session with this request.

```text
Use software-factory to resume from the attached checkpoint. Compare
the branch, patch and untracked hashes with the checkpoint. Rerun each affected
check, and tell me what changed before starting the next open task.
```

For parallel work, separate tasks by ownership. For example, one worker can build the CSV writer while another prepares UI fixtures against an agreed interface. Give them isolated worktrees and combine their work before running end-to-end checks. If both need to edit the same query, sequence those tasks. A single session can follow the same plan sequentially.

## Watch and read

These are my examples and skill mappings. Hashimoto’s approach varies with the project and how easily he can verify the result. The sources below let you compare the early hands-on work with his later orchestration workflow.

| Source | What to look for |
| --- | --- |
| [Zed · Agentic Engineering in Action](https://youtu.be/XyQ4ZTS5dGw) · [Session notes](https://zed.dev/blog/agentic-engineering-with-mitchell-hashimoto) | Start here for a one-hour walkthrough of [an actual undo/redo fix](https://github.com/ghostty-org/ghostty/commit/3de3f48faf830fe1326f44b08fb9f27fa65cefcd). Follow who decides where state lives and who tests the result. |
| [The Peterman Pod · 24:06](https://youtu.be/qHrXR1KYVjg?t=1446) · [Transcript](https://www.developing.dev/p/e079-mitchell-hashimoto) | The full interview behind the [original clip](https://youtu.be/sz_d8Lw6_Sk?t=210). At [26:41](https://youtu.be/qHrXR1KYVjg?t=1601) he explains the second review after accepting a task. |
| [Software Unscripted · 05:53](https://youtu.be/ljoNEH39lyw?t=353) | Think through shared behavior versus native presentation before asking for a cross-platform change. |
| [Fragmented 310](https://youtu.be/pKrsF3eQQnQ) · [Show notes](https://fragmentedpodcast.com/episodes/310/) | Compare background research, speculative attempts and well-defined implementation tasks. |
| [The Pragmatic Engineer · 1:19:13](https://youtu.be/WjckELpzLOU?t=4753) · [Chapter guide](https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto) | Hear how he uses AI. Jump to [1:47:52](https://youtu.be/WjckELpzLOU?t=6472) for how that practice developed. |
| [Vibing a Non-Trivial Ghostty Feature](https://mitchellh.com/writing/non-trivial-vibing) | Follow one feature from [UI planning](https://ampcode.com/threads/T-9fc3eb88-5aa2-45e4-8f6d-03697f53102d) through [simulation](https://ampcode.com/threads/T-a2faf4af-c67b-47a5-99d1-b1a0f957cafb) to [final review](https://ampcode.com/threads/T-e4cc70f0-d222-4c40-a1e7-745025e3dc9c). The [prompt collection](../PROMPTS.md) links all 22 sessions. |
