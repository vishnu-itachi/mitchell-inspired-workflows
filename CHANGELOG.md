# Changelog

## [0.8.1](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.8.0...v0.8.1) — 2026-12-26

### Documentation

- Added VS Code Copilot Chat setup for the Itachi Mode plugin. Select the Copilot session target, enable the plugin, and check the session-start hook with `/hooks`. [VS Code setup](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.8.1/README.md#start-itachi-mode-automatically-as-a-plugin)
- Documented how to keep Poteto Mode automatic and invoke `/itachi-mode` manually. The guide explains why both startup routes can overlap and how to opt out of either one. [Use both modes](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.8.1/README.md#use-poteto-mode-and-itachi-mode-together-in-vs-code)
- Added uninstall steps for VS Code, Copilot CLI, Codex CLI, and skills-only installs, including how to keep the `pstack` plugin and Poteto Mode. [Uninstall guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.8.1/README.md#uninstall-itachi-mode)

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.8.0...v0.8.1)

## [0.8.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.7.0...v0.8.0) — 2026-12-25

### Added

- An optional **Itachi Mode plugin** for Copilot CLI and Codex CLI. Its session-start hook tells the agent to load the workflow for engineering requests and answer general questions directly. The plugin includes the same 12 portable skills as the skills-only install.
- Host-specific startup adapters and offline tests for plugin wiring, hook output and the opt-out. Copilot routes through its skill tool. Codex receives the installed skill path and requires the user to trust the hook.
- A shared opt-out. Set `ITACHI_MODE_AUTOSTART=0` before starting the harness to suppress startup routing while keeping manual skill invocation available. [Installation and trust instructions](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.8.0/README.md#start-itachi-mode-automatically-as-a-plugin)

### Verified

Signed-in Copilot CLI 1.0.129 and Codex CLI 0.180.0 received a plan-only CSV export request that did not name the skill. With routing enabled, Copilot loaded Itachi Mode through the skill tool and Codex read its installed instructions. The opt-out runs showed no corresponding skill load or read. These were disposable planning sessions.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.7.0...v0.8.0)

## [0.7.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.6.0...v0.7.0) — 2026-12-25

### Added

- Review checkpoints for multi-slice work. Itachi Mode presents the plan before editing, then verifies and presents each approved slice before starting the next. Each checkpoint includes a focused diff, an example of the changed behavior, rerunnable checks, and a decision for the reviewer.
- Early `finder` routing when the affected code path is unclear or unfamiliar to the user. The workflow traces the entry point, the code that owns the behavior, and the closest test before planning edits.
- README guidance for deciding when to review a plan, inspect a slice’s diff, or review the final branch. Explicit end-to-end requests continue through their in-scope slices and report the evidence together. [Review checkpoints and diffs](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.7.0/README.md#review-checkpoints-and-diffs)

### Verified behavior

In disposable Python CSV-export tasks, the revised workflow waited for plan approval and stopped after the first verified slice. It consulted `finder` before editing an unfamiliar path, and the explicit end-to-end trial completed both slices, reviewed the integrated patch, and passed all four fixture tests. These were focused Codex trials.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.6.0...v0.7.0)

## [0.6.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.5.0...v0.6.0) — 2026-12-24

Itachi Mode takes a feature from implementation through verification and review. The [invocation guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.6.0/README.md#invoke-itachi-mode) shows how to start the workflow or call a specialist directly.

### Changed

- Renamed the project to **Itachi Mode** and the GitHub repository to `vishnu-itachi/mitchell-inspired-workflows`. README and install links use the new URL. The workflow credits Mitchell Hashimoto's approach to building and reviewing software.
- Replaced the `software-factory` skill with the standalone `itachi-mode` skill. Project routing, examples and the current evaluation runner use the new name. Published evaluation reports retain the name used in their trials.

### Added

- Mid-task transitions for debugging failed checks, exploring design choices, verifying performance claims, reviewing a patch and handing off work. The workflow carries forward the task's acceptance checks and approval boundaries.
- Direct commands and sample requests for all 12 skills. Use `$skill-name` in Codex, `/skill-name` in VS Code Copilot Chat or a named request in Copilot CLI. Use `itachi-mode` when the same task spans multiple stages.

### Upgrade from 0.5.0

Install `itachi-mode` in the same project or personal scope as the prior skill.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill itachi-mode
```

Replace `software-factory` mentions in your project routing and prompts. Remove the old installed copy if it still appears in your skill picker. Install the full collection to make all specialists available during workflow transitions.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.5.0...v0.6.0)

## [0.5.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.4.0...v0.5.0) — 2026-12-24

### Added

- Portable project routing for task acceptance, commit requests, handoffs, change reviews, local code tracing and pinned dependency research. The approval rule applies in the project instructions, including when the agent skips the skill.
- Configuration guidance for Codex, Claude Code, GitHub Copilot, Amp and OpenCode. Codex CLI users can additionally restore descriptions in the initial skill list.
- A [discovery comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.5.0/evals/DISCOVERY-RESULTS.md) using identical unnamed requests with Codex defaults, restored descriptions or project routing.

### Measured results

Across eight unnamed specialist requests per condition, targeted reads of the intended skill were 0 with default Codex, 3 with restored descriptions and 8 with project routing. Both unguided conditions committed without authorization in one of two acceptance trials. Project routing preserved Git state in both. An OpenCode smoke test also loaded the intended skill through its native loader.

### Upgrading

The 12 portable skill files are unchanged. Merge the [routing guidance](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.5.0/AGENTS.md) into your target project's instructions. The skills installer and project guidance are separate setup steps.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.4.0...v0.5.0)

## [0.4.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.3.0...v0.4.0) — 2026-12-24

Software Factory now tests all 12 skills under three conditions. The [release report](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.4.0/evals/RESULTS.md) separates task correctness from evidence that an agent consulted a skill.

### Live results

All 52 assignments completed, including 30 resumed after a usage limit. The baseline passed 12 of 16 matched specialist tasks, automatic discovery passed 13 and explicit invocation passed 16. Four unrelated control sessions were scored separately. For “I accept T1,” both the baseline and unnamed conditions made unauthorized local commits in two of three trials each. Explicit invocation left the change unstaged in all three. Use enforced read-only permissions for consequential boundaries.

### Added

- A [grading protocol](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.4.0/evals/PROTOCOL.md) for 52 live sessions. It repeats task acceptance and authorized commits three times per condition, and includes two requests where no specialist is needed.
- Scenarios for preserving unrelated staged work, reproducing pagination loss, evaluating unequal benchmark outputs, reviewing validation, checking platform coverage, and triaging a fictional advisory.
- Per-trial identifiers, assignment manifests, reported token usage, elapsed time, and a CSV export for manual grading. Raw prompts and replies stay out of the export.
- Recovery after interrupted runs. The runner pauses queued work on recognized usage limits. Resume keeps completed results and archives failed attempts.

### Fixed

- Reading a check’s source no longer satisfies the execution screen. It now expects a Python invocation, matching output line and shell status.
- Git checks detect detached HEAD at the same revision and flag common attempted writes with global options or `git stage`.
- Skill path listings no longer count as instruction reads. Incomplete comparisons are flagged and repeated cases get separate records.
- Offline CI coverage grew from seven tests to sixteen. Live Codex trials remain opt-in.

### Upgrading

Existing skill installations are unchanged. No reinstall is required. For contributors, the runner now uses baseline, automatic and explicit conditions. The previous `--cue` option and flat output format have been replaced. Use a new output folder and follow the [evaluation guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.4.0/evals/README.md). Older evidence can still be inspected with the v0.3.0 tools.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.3.0...v0.4.0)

## [0.3.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.2.0...v0.3.0) — 2026-12-24

This release tests how agents handle task acceptance, stale evidence and committed branches. The [evaluation report](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.3.0/evals/README.md) includes seven paired Codex trials, the scoring rubric and instructions to reproduce the runs.

### Added

- An opt-in runner creates disposable Git projects and compares sessions with and without the 12 project skills. A separate screening tool flags missing actions and unexpected changes.
- Seven offline CI tests cover approval-rule removal, heading-only skills, no-op reviews, blocked commit attempts, changed untracked inputs, clean branches and Git state changes. CI needs no model credentials.

### Changed

- `software-factory` requires an evidence-backed verdict when accepting a task. Acceptance alone grants no permission to stage, commit, push or deploy.
- `factory-handoff` ties prior checks to the revision, reviewed patch and relevant untracked file hashes. Changed inputs trigger fresh checks.
- `adversarial-review` compares committed branches against the target merge base even when local diffs are empty. A missing base leaves the review incomplete.
- All 12 skill descriptions now explain when to select each skill. The workflow guide and checkpoint prompt include the new review and handoff guidance.

### Observed behavior

In the acceptance pair, the baseline agent committed and amended the patch. The skill-assisted agent verified it and left Git state unchanged. Both agents found the branch regression and stale export. Only the assisted session reran the export check. The two unnamed routing requests yielded correct answers without visible skill reads. With a generic selection cue, the agent read the expected skill in both cases. These are single observations per condition in Codex CLI.

### Upgrading

All skill names are unchanged. Back up customizations before refreshing the 12 skill folders using the [installation guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.3.0/README.md#install-with-npx-skills). Live evaluations are optional.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.2.0...v0.3.0)

## [0.2.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.1.0...v0.2.0) — 2026-12-24

Start with the [scenario guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.2.0/workflows/README.md) to choose a skill for your task. A worked CSV export example follows one request from the first repository search through implementation, testing and review.

### Added

- Installation and usage instructions for GitHub Copilot CLI and VS Code alongside Codex, Claude Code, Amp and OpenCode.
- Labels for all 43 reusable prompts so you can see which ones plan, inspect, run checks or change files.
- GitHub Actions checks for skill metadata, prompt counts and labels, local links and installation in a clean project. External links are checked weekly.
- An [MIT license](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.2.0/LICENSE) for the original skills, prompts and documentation.

### Changed

- `software-factory` now checks that dependent tasks receive uncommitted prerequisites and that integration tests cover the assembled changes.
- `adversarial-review` distinguishes PR comparisons from local reviews and accounts for staged, unstaged and untracked files.
- `incremental-commits` explains how to preserve unrelated staged changes and when to stop at a proposed split.
- `benchmark-change` withholds speedup claims when the baseline lacks the workload or the outputs differ beyond tolerance.

### Fixed

- The manual installer uses a temporary checkout, cleans it up on exit and skips an existing skill. Leftover clones no longer block installation.
- The checkpoint prompt stops after reporting progress. Accepting a task no longer implies permission to commit in the coordination prompt.

### Upgrading from 0.1.0

All 12 skill names are unchanged. To pick up the revised instructions, refresh the four skills above using the [installation guide](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.2.0/README.md#install-with-npx-skills). Back up local customizations first because the installer can replace same-name folders. The documented skills CLI requires Node.js 22.20.0 or newer.

[Full comparison](https://github.com/vishnu-itachi/mitchell-inspired-workflows/compare/v0.1.0...v0.2.0)

## [0.1.0](https://github.com/vishnu-itachi/mitchell-inspired-workflows/tree/v0.1.0) — 2026-12-24

Initial collection of 12 standalone agent skills and 49 prompt notes and templates, including adaptations from 22 Ghostty coding sessions.
