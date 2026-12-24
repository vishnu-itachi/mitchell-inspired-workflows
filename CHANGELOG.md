# Changelog

## [0.2.0](https://github.com/vishnu-itachi/software-factory/compare/v0.1.0...v0.2.0) — 2026-12-24

Start with the [scenario guide](https://github.com/vishnu-itachi/software-factory/blob/v0.2.0/workflows/README.md) to choose a skill for your task. A worked CSV export example follows one request from the first repository search through implementation, testing and review.

### Added

- Installation and usage instructions for GitHub Copilot CLI and VS Code alongside Codex, Claude Code, Amp and OpenCode.
- Labels for all 43 reusable prompts so you can see which ones plan, inspect, run checks or change files.
- GitHub Actions checks for skill metadata, prompt counts and labels, local links and installation in a clean project. External links are checked weekly.
- An [MIT license](https://github.com/vishnu-itachi/software-factory/blob/v0.2.0/LICENSE) for the original skills, prompts and documentation.

### Changed

- `software-factory` now checks that dependent tasks receive uncommitted prerequisites and that integration tests cover the assembled changes.
- `adversarial-review` distinguishes PR comparisons from local reviews and accounts for staged, unstaged and untracked files.
- `incremental-commits` explains how to preserve unrelated staged changes and when to stop at a proposed split.
- `benchmark-change` withholds speedup claims when the baseline lacks the workload or the outputs differ beyond tolerance.

### Fixed

- The manual installer uses a temporary checkout, cleans it up on exit and skips an existing skill. Leftover clones no longer block installation.
- The checkpoint prompt stops after reporting progress. Accepting a task no longer implies permission to commit in the coordination prompt.

### Upgrading from 0.1.0

All 12 skill names are unchanged. To pick up the revised instructions, refresh the four skills above using the [installation guide](https://github.com/vishnu-itachi/software-factory/blob/v0.2.0/README.md#install-with-npx-skills). Back up local customizations first because the installer can replace same-name folders. The documented skills CLI requires Node.js 22.20.0 or newer.

[Full comparison](https://github.com/vishnu-itachi/software-factory/compare/v0.1.0...v0.2.0)

## [0.1.0](https://github.com/vishnu-itachi/software-factory/tree/v0.1.0) — 2026-12-24

Initial collection of 12 standalone agent skills and 49 prompt notes and templates, including adaptations from 22 Ghostty coding sessions.
