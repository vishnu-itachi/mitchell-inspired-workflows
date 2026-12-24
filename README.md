# Itachi Mode

A portable agent workflow inspired by Mitchell Hashimoto’s approach to building and reviewing software. Start with the [Itachi Mode shortcut](skills/itachi-mode/SKILL.md) to load `software-factory` and deliver work in reviewable steps.

[Start with the scenario guide](workflows/README.md) · [Browse the 49 prompt notes and templates](PROMPTS.md) · [Read the main skill](skills/software-factory/SKILL.md) · [Try a workflow](#try-a-workflow) · [Behavioral evaluations](evals/README.md) · [Changelog](CHANGELOG.md)

## Invoke Itachi Mode

Install the shortcut and its workflow from your project root. Add `-a claude-code` or `-a github-copilot` to select a harness directly.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill itachi-mode software-factory
```

In Claude Code or VS Code Copilot Chat, choose `/itachi-mode` and enter a task.

```text
/itachi-mode Plan CSV export for paid orders. Stop before editing.
```

In Codex, use `$itachi-mode`. In Copilot CLI, Amp, or OpenCode, ask “Use the itachi-mode skill” followed by your task. Start a fresh session after installation if the skill picker does not show it. Install the full collection below to make the specialist skills available for mid-task transitions.

## Install with npx skills

Run from the project where you want to use the skills. You need Git and **Node.js 22.20.0 or newer** with npx for the [skills CLI](https://github.com/vercel-labs/skills/blob/main/package.json). Check with `node --version`. The [manual install](#manual-installation) only needs Git and a POSIX shell. Preview the collection first.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --list
```

**Check for existing skills before installing.** The installer can replace an entire folder with the same name, including custom files. Some agent sessions skip confirmation even without `-y`. Compare the preview with your installed folders and back up custom skills or skip conflicting names before proceeding. Project installs share `.agents/skills/` across Codex, Copilot, Amp and OpenCode. Claude Code can link from `.claude/skills/`. Review `skills-lock.json` and the installed directories before committing them.

For interactive selection, run this in your terminal.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows
```

For the [four-message walkthrough](#try-a-workflow), install these three skills. Replace `codex` with your harness ID from the table below. For planning alone, keep just `software-factory`.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill software-factory adversarial-review factory-handoff -a codex
```

To install the entire collection for all five harnesses in the current project, run the following command. Keep the quotes around the wildcard so the shell passes it through.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill '*' -a codex claude-code amp opencode github-copilot
```

For a personal installation across projects, add `-g` to your chosen install command. Check installed skills with `npx skills list` or `npx skills list -g`. Start a fresh agent session in the project after installing.

## Use skills without naming them

The skills use the portable [Agent Skills format](https://agentskills.io/home). Their `SKILL.md` files contain the workflows. Harness-specific metadata, settings and evaluation tools are optional.

Install the skills in your project, then copy the relevant rules from [AGENTS.md](AGENTS.md) into the project's existing instructions. Preserve its local conventions. If it has no instruction file, use the routing guide as a starting point. The skill installer copies skill folders. Add project routing separately so each repository can choose its own rules.

| Harness | Where to put project routing |
| --- | --- |
| Codex | Project-root `AGENTS.md`. [Project instructions](https://developers.openai.com/codex/guides/agents-md) |
| Claude Code | Use `AGENTS.md` where supported and selected. If your project uses `CLAUDE.md`, add the rules there or import them with `@AGENTS.md`. [Project memory and precedence](https://code.claude.com/docs/en/memory#agentsmd) |
| GitHub Copilot | Use project-root `AGENTS.md` for CLI and supported VS Code agent sessions. In the CLI, use `/instructions` to confirm it loaded. [Copilot CLI instructions](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) · [VS Code instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| Amp | Project-root `AGENTS.md`. Reload configuration in an existing thread. [Amp instructions](https://ampcode.com/docs/customize/agents-md) |
| OpenCode | Project-root `AGENTS.md`. [OpenCode rules](https://opencode.ai/docs/rules/) |

Try a normal request such as “Trace how this route reaches the order filter” or “Resume from the checkpoint and verify the last result.” Prefer routing for tasks where the workflow matters. For approval-sensitive work, use read-only permissions when Git writes must be impossible.

### Codex CLI description setting

Starting with Codex CLI 0.176.0, the default initial skill list omits descriptions. To include them, add this key to the existing `[features]` section of `~/.codex/config.toml` and restart Codex.

```toml
[features]
omit_skill_descriptions = false
```

For a single noninteractive run, pass `codex exec --disable omit_skill_descriptions`. This setting applies to Codex CLI. Project routing uses the instruction file supported by your harness. See the [Codex skills docs](https://learn.chatgpt.com/docs/build-skills) and the [discovery results](evals/DISCOVERY-RESULTS.md).

## Use your agent harness

| Harness | Project install | First request |
| --- | --- | --- |
| [GitHub Copilot](#github-copilot) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a github-copilot` | `Use the software-factory skill to plan CSV export. Stop before editing.` |
| [Codex](https://developers.openai.com/codex/skills/) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a codex` | `$software-factory Plan CSV export. Stop before editing.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a claude-code` | `/software-factory Plan CSV export. Stop before editing.` |
| [Amp](https://ampcode.com/docs/customize/skills) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a amp` | Run `amp skills list` to check discovery. Ask Amp to use the software-factory skill to plan CSV export without editing. |
| [OpenCode](https://opencode.ai/docs/skills/) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a opencode` | `Load the software-factory skill and plan CSV export. Stop before editing.` |

If a built-in command or plugin has the same name, ask the agent to read the installed skill by path. For example, use `.agents/skills/simplify/SKILL.md` or `.claude/skills/simplify/SKILL.md`. Installing skills adds instructions. Your harness controls available models, delegation, worktrees and permissions.

### GitHub Copilot

From the root of your target repository, check for same-name folders in `.agents/skills/` before installing the full collection for Copilot CLI and VS Code.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill '*' -a github-copilot
```

The installer writes to `.agents/skills/`. If you already installed the collection there for another harness, Copilot can use the same files.

**[Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)** — Start a new session in the project or enter `/skills reload` in your current session. Run `/skills get software-factory` to confirm discovery. Then try this request.

```text
Use the software-factory skill to plan CSV export for filtered orders.
Include empty results and quoted fields. Stop before editing.
```

**[VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)** — Open the project folder in VS Code. In Copilot Chat, type `/itachi-mode`, select the skill and add your task. For a focused review, try `/adversarial-review Check this diff for regressions. Report findings only.`

If the skill is missing, run `npx skills list -a github-copilot` from the project root and check that VS Code opened that same folder. The installer listing confirms files on disk. Verify discovery in Chat or Copilot CLI separately.

### Manual installation

Run this from your project root in a POSIX shell. It installs the main skill for Codex, GitHub Copilot, Amp or OpenCode. For Claude Code change `dest` to `.claude/skills`. Each run uses a fresh temporary checkout, cleans it up on exit and skips an existing skill.

```sh
(
  set -eu
  dest=.agents/skills
  target="$dest/software-factory"
  if [ -e "$target" ] || [ -L "$target" ]; then
    echo "Skill already exists. Skipping installation."
    exit 0
  fi
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/software-factory.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  git clone --depth 1 https://github.com/vishnu-itachi/mitchell-inspired-workflows.git "$tmp/repo"
  mkdir -p "$dest"
  cp -R "$tmp/repo/skills/software-factory" "$dest/"
)
```

For another harness, see the [skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) or paste the body of a linked skill directly into the conversation.

## Pick a skill

| Skill | Use it to |
| --- | --- |
| [itachi-mode](skills/itachi-mode/SKILL.md) | Start the Software Factory workflow by its Itachi Mode name |
| [software-factory](skills/software-factory/SKILL.md) | Break a feature into tasks with dependencies, review points and acceptance checks |
| [finder](skills/finder/SKILL.md) | Trace a request from entry point to observable output |
| [librarian](skills/librarian/SKILL.md) | Check a dependency against its pinned source and tests |
| [oracle](skills/oracle/SKILL.md) | Get a read-only second opinion on an engineering decision |
| [reproduce-bug](skills/reproduce-bug/SKILL.md) | Isolate a failure and compare it with a passing control |
| [simplify](skills/simplify/SKILL.md) | Find deletions that preserve observable behavior |
| [adversarial-review](skills/adversarial-review/SKILL.md) | Challenge a patch with concrete failure cases |
| [benchmark-change](skills/benchmark-change/SKILL.md) | Test a speed claim under matched conditions |
| [platform-check](skills/platform-check/SKILL.md) | Separate tested platforms from unverified targets |
| [advisory-triage](skills/advisory-triage/SKILL.md) | Check a published advisory against deployed dependencies |
| [incremental-commits](skills/incremental-commits/SKILL.md) | Split mixed changes without losing staged work |
| [factory-handoff](skills/factory-handoff/SKILL.md) | Resume work in another session with the evidence intact |

## Try a workflow

In a project that already lists orders, send these messages one at a time. The examples use Codex syntax. Select the same skill in your harness using the table above.

1. `$software-factory Plan CSV export for the filtered orders list. Preserve current permissions. Include quoting and empty results. Stop after the plan.`
2. `Implement the first task from that plan. Run its checks and leave the changes unstaged.`
3. `$adversarial-review Review the current diff. Check commas, quotes, embedded newlines and whether filters still apply. Report findings only.`
4. `$factory-handoff Summarize the current diff, unverified cases and the next task for a fresh session.`

If you also installed `reproduce-bug`, try `$reproduce-bug Investigate duplicate rows after a retry. Give me a minimal reproduction before changing production code.`

## Sources and scope

The skill files contain complete, independently written instructions. The [prompt collection](PROMPTS.md) separates six video notes, 18 engineering prompts, adaptations of 22 Ghostty sessions and three agent roles. It marks cropped passages and unsuccessful experiments. The original conversations and Amp plugin instructions are linked beside the relevant entries.

Inspired by [Mitchell Hashimoto’s interview](https://youtu.be/sz_d8Lw6_Sk?t=210), [his Ghostty walkthrough](https://mitchellh.com/writing/non-trivial-vibing) and [Amp’s agent roles](https://ampcode.com/docs/models-and-subagents). This independent project does not include Hashimoto’s private notes or install Amp plugins.

## Validation

Pushes to `main` and pull requests run 18 offline regression tests and check skill metadata, the prompt catalog, local links and installation in a disposable project. A weekly run also checks external links. To run the local checks from the repository root with Python 3.10+ and PyYAML installed, use `python3 scripts/validate.py`. Add `--external` for the network checks.

The [live Codex evaluation](evals/README.md) compares baseline, automatic discovery and explicit invocation. Read the [0.4.0 results](evals/RESULTS.md) before choosing a workflow. Live sessions are opt-in and consume model usage.

## License

[MIT](LICENSE) covers the original skills, templates and documentation in this repository. Quoted material and linked third-party sources retain their own terms.
