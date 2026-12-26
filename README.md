# Itachi Mode

A portable agent workflow inspired by Mitchell Hashimoto’s approach to building and reviewing software. Use the [Itachi Mode skill](skills/itachi-mode/SKILL.md) to deliver work in reviewable steps.

[Start with the scenario guide](workflows/README.md) · [Browse the 49 prompt notes and templates](PROMPTS.md) · [Direct skill commands](#pick-a-skill) · [Review checkpoints](#review-checkpoints-and-diffs) · [Try a workflow](#try-a-workflow) · [Behavioral evaluations](evals/README.md) · [Changelog](CHANGELOG.md)

## Invoke Itachi Mode

Install the workflow from your project root. Add `-a claude-code` or `-a github-copilot` to select a harness directly.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill itachi-mode
```

Use Itachi Mode when one task spans several stages, such as implementing a feature, diagnosing a failed check, and reviewing the finished patch. It can consult the relevant specialist as the work progresses and pause at [review checkpoints](#review-checkpoints-and-diffs). Install the full collection below to make every specialist available.

**Codex**

```text
$itachi-mode Add CSV export for paid orders. I’m unfamiliar with this part of the codebase.
```

**VS Code Copilot Chat** (also works in Claude Code)

```text
/itachi-mode Add CSV export for paid orders. I’m unfamiliar with this part of the codebase.
```

For a focused job, [invoke the specialist directly](#pick-a-skill). In Copilot CLI, Amp, or OpenCode, ask “Use the itachi-mode skill” followed by your task. Start a fresh session after installation if the skill picker does not show it.

If you installed the workflow under its previous name, update your project instructions to reference `itachi-mode` and remove the old `software-factory` copy from the same install scope.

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

For the [four-message walkthrough](#try-a-workflow), install these three skills. Replace `codex` with your harness ID from the table below. For planning alone, keep just `itachi-mode`.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill itachi-mode adversarial-review factory-handoff -a codex
```

To install the entire collection for all five harnesses in the current project, run the following command. Keep the quotes around the wildcard so the shell passes it through.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill '*' -a codex claude-code amp opencode github-copilot
```

For a personal installation across projects, add `-g` to your chosen install command. Check installed skills with `npx skills list` or `npx skills list -g`. Start a fresh agent session in the project after installing. For removal, see [Uninstall Itachi Mode](#uninstall-itachi-mode).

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

### Start Itachi Mode automatically as a plugin

The optional plugin bundles the same portable skills and adds a session-start hook. It asks the agent to load Itachi Mode for engineering tasks and answer general questions directly. The hook only emits instructions. Use a plugin install for startup routing or a skills-only install for manual invocation and project-level routing. If you already installed the skills separately, remove duplicate copies from the same scope to keep discovery unambiguous.

The hook needs Node.js on the harness’s PATH. For local development, replace the GitHub marketplace source below with the absolute path to your checkout.

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add vishnu-itachi/mitchell-inspired-workflows
copilot plugin install itachi-mode@itachi-workflows
```

Start a new session and give it a normal engineering request. The bundled Copilot hook uses Copilot CLI’s session-start API. Check your Copilot surface and policy for plugin hook support if you use a different client. [Copilot plugins](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-creating) · [Hook reference](https://docs.github.com/en/copilot/reference/hooks-reference)

**VS Code Copilot Chat**

1. Select **Copilot** as the chat session target. Open **Chat: Open Customizations → Plugins**.
2. If **Itachi Mode** is already listed from a Copilot CLI installation, confirm it is enabled. Otherwise open **Browse → Add Marketplace**, enter `vishnu-itachi/mitchell-inspired-workflows`, and install **Itachi Mode**. [VS Code agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins)
3. Start a new chat. Use `/hooks` to check the plugin's session-start hook. If it shows **Won’t run**, check the explanation. Node.js must be available where the agent runs, including in a remote workspace or container. [VS Code hook setup](https://code.visualstudio.com/docs/agent-customization/hooks)
4. Try “Plan CSV export for paid orders. Stop before editing.” The startup hook supplies the routing instruction.

Can’t enable the plugin or its hooks? Install the skills and use the [project instructions above](#use-skills-without-naming-them) to route tasks from `AGENTS.md`.

**Codex CLI**

```sh
codex plugin marketplace add vishnu-itachi/mitchell-inspired-workflows
codex plugin add itachi-mode@itachi-workflows
```

Open `/hooks`, review and trust the Itachi Mode session-start hook, then start a new session. Codex skips an untrusted hook. [Codex hook trust](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)

Set `ITACHI_MODE_AUTOSTART=0` in the environment that launches the harness and restart it to suppress routing while keeping the plugin skills available. You can also invoke the installed skill directly.

### Use Poteto Mode and Itachi Mode together in VS Code

Copilot combines the context from enabled session-start hooks. On a task that matches both workflows, the two hooks can each ask the agent to load their mode. Choose one for automatic startup. [Copilot hook behavior](https://docs.github.com/en/copilot/reference/hooks-reference#sessionstart--sessionstart)

**Keep Poteto Mode automatic and invoke Itachi Mode on demand.**

1. In VS Code, select **Copilot** as the chat session target. Open **Chat: Open Customizations → Plugins** and confirm that `pstack` is enabled. Leave its startup routing on. [VS Code agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins#plugins-installed-by-github-copilot-cli)
2. Install Itachi Mode as a skill in your project. This command adds the skill without a plugin hook. If you already have the Itachi Mode plugin installed, use its opt-out below and keep its bundled skills instead of installing a duplicate.

   ```sh
   npx skills add vishnu-itachi/mitchell-inspired-workflows --skill itachi-mode -a github-copilot
   ```

3. Start a new chat and invoke Itachi Mode when you want its review checkpoints.

   ```text
   /itachi-mode Plan CSV export for paid orders. Stop before editing.
   ```

   For specialist handoffs during the task, install the [full skill collection](#install-with-npx-skills). If your project's `AGENTS.md` already routes work to Itachi Mode, remove those routing rules if you want manual invocation only.

**Disable either startup route and keep its skills available.**

| Startup route | How to turn it off |
| --- | --- |
| **Itachi Mode** | Set `ITACHI_MODE_AUTOSTART=0` in the environment that launches the agent. |
| **Poteto Mode** | Set `PSTACK_SESSION_HOOK=off` in that environment, or run `setup-pstack` in Copilot and choose **Off** for the session hook. This suppresses the Poteto Mode routing instruction. [pstack setup](https://github.com/michael-denyer/pstack-claude/blob/main/plugins/pstack/skills/setup-pstack/copilot.md) · [pstack startup hook](https://github.com/michael-denyer/pstack-claude/blob/main/plugins/pstack/hooks/session-start.sh) |

After changing an environment variable, restart the agent host so it inherits the new value, then open a fresh chat. In a remote workspace or container, set it in the environment where the agent runs. To restore startup routing, unset the variable and turn the pstack session hook back on if you changed it in setup.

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
| [GitHub Copilot](#github-copilot) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a github-copilot` | `Use the itachi-mode skill to plan CSV export. Stop before editing.` |
| [Codex](https://developers.openai.com/codex/skills/) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a codex` | `$itachi-mode Plan CSV export. Stop before editing.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a claude-code` | `/itachi-mode Plan CSV export. Stop before editing.` |
| [Amp](https://ampcode.com/docs/customize/skills) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a amp` | Run `amp skills list` to check discovery. Ask Amp to use the itachi-mode skill to plan CSV export without editing. |
| [OpenCode](https://opencode.ai/docs/skills/) | `npx skills add vishnu-itachi/mitchell-inspired-workflows -a opencode` | `Load the itachi-mode skill and plan CSV export. Stop before editing.` |

If a built-in command or plugin has the same name, ask the agent to read the installed skill by path. For example, use `.agents/skills/simplify/SKILL.md` or `.claude/skills/simplify/SKILL.md`. Installing skills adds instructions. Your harness controls available models, delegation, worktrees and permissions.

### GitHub Copilot

From the root of your target repository, check for same-name folders in `.agents/skills/` before installing the full collection for Copilot CLI and VS Code.

```sh
npx skills add vishnu-itachi/mitchell-inspired-workflows --skill '*' -a github-copilot
```

The installer writes to `.agents/skills/`. If you already installed the collection there for another harness, Copilot can use the same files.

**[Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)** — Start a new session in the project or enter `/skills reload` in your current session. Run `/skills get itachi-mode` to confirm discovery. Then try this request.

```text
Use the itachi-mode skill to plan CSV export for filtered orders.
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
  target="$dest/itachi-mode"
  if [ -e "$target" ] || [ -L "$target" ]; then
    echo "Skill already exists. Skipping installation."
    exit 0
  fi
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/itachi-mode.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  git clone --depth 1 https://github.com/vishnu-itachi/mitchell-inspired-workflows.git "$tmp/repo"
  mkdir -p "$dest"
  cp -R "$tmp/repo/skills/itachi-mode" "$dest/"
)
```

For another harness, see the [skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) or paste the body of a linked skill directly into the conversation.

## Uninstall Itachi Mode

Use the steps that match your installation. If you installed both the plugin and standalone skills, remove each separately.

| Installation | How to uninstall |
| --- | --- |
| **VS Code Copilot Chat plugin** | Select **Copilot** as the session target. Open **Chat: Open Customizations → Plugins → Itachi Mode → Uninstall**. If you installed the plugin through Copilot CLI, you can also use the CLI command below. [VS Code plugin docs](https://code.visualstudio.com/docs/agent-customization/agent-plugins#uninstall-plugins) |
| **Copilot CLI plugin** | Run `copilot plugin uninstall itachi-mode@itachi-workflows`. |
| **Codex CLI plugin** | Run `codex plugin remove itachi-mode@itachi-workflows`. |
| **Skills-only install with `npx skills`** | From the project root, run `npx skills remove itachi-mode`. Add `-g` for a global install. If you installed the full collection, run `npx skills remove` in the same scope and select any companion skills you also want to remove. |

**Keep Poteto Mode installed.** Select **Itachi Mode** in VS Code or use the exact `itachi-mode@itachi-workflows` plugin ID above. Leave the `pstack` plugin and `pstack-claude` marketplace enabled. If you also use standalone skills, verify which copy you installed before removing any companion skill with a shared name.

If you added Itachi Mode routing to `AGENTS.md` or another project instruction file, remove the Itachi-specific guidance there. Start a fresh chat to reload your remaining plugins, skills, and instructions.

## Pick a skill

For a focused task, select the installed skill by name. Each skill has its own command. There is no `/itachi-mode:finder` syntax. Use the task text in the last column after the command for your harness.

| Skill | Codex | VS Code Copilot Chat | Example task |
| --- | --- | --- | --- |
| [itachi-mode](skills/itachi-mode/SKILL.md) | `$itachi-mode` | `/itachi-mode` | Add CSV export for paid orders. Run acceptance checks and review the final diff. |
| [finder](skills/finder/SKILL.md) | `$finder` | `/finder` | Trace the paid orders route from request to response. Point me to the relevant test. |
| [librarian](skills/librarian/SKILL.md) | `$librarian` | `/librarian` | Check whether our pinned HTTP client follows redirects by default. Cite upstream source and tests. |
| [oracle](skills/oracle/SKILL.md) | `$oracle` | `/oracle` | Recommend where CSV export authorization should live. Explain the tradeoffs. Stay read-only. |
| [reproduce-bug](skills/reproduce-bug/SKILL.md) | `$reproduce-bug` | `/reproduce-bug` | Reproduce the export dropping the first row on page two. Find a passing control. Stop before fixing. |
| [simplify](skills/simplify/SKILL.md) | `$simplify` | `/simplify` | Find redundant checks and abstractions in this patch. Explain which can be removed safely. |
| [adversarial-review](skills/adversarial-review/SKILL.md) | `$adversarial-review` | `/adversarial-review` | Review this branch against main for regressions. Report findings only. |
| [benchmark-change](skills/benchmark-change/SKILL.md) | `$benchmark-change` | `/benchmark-change` | Verify whether the new exporter is faster on the same input. Compare the outputs first. |
| [platform-check](skills/platform-check/SKILL.md) | `$platform-check` | `/platform-check` | Check the filename change on available platforms and list untested targets. |
| [advisory-triage](skills/advisory-triage/SKILL.md) | `$advisory-triage` | `/advisory-triage` | Assess this published advisory against the versions we ship. Recommend a fixed version. |
| [incremental-commits](skills/incremental-commits/SKILL.md) | `$incremental-commits` | `/incremental-commits` | Propose a commit series for this diff. Leave existing staged work alone. |
| [factory-handoff](skills/factory-handoff/SKILL.md) | `$factory-handoff` | `/factory-handoff` | Write a checkpoint with the verified patch, checks, and next runnable action. |

**Copilot CLI** uses a natural-language request. Substitute any installed skill name and its task from the table. Run `/skills get reproduce-bug` to confirm discovery if needed.

```text
Use the reproduce-bug skill to reproduce the export dropping the first row on page two.
Find a passing control. Stop before fixing.
```

## Review checkpoints and diffs

For work that spans several reviewable slices, Itachi Mode shows the plan before editing and waits for you to approve it. When the affected code path is unclear or you’re unfamiliar with it, the workflow consults `finder` first to trace the entry point, the code that owns the behavior, and the nearest test.

| When | What to review |
| --- | --- |
| **Before editing** | Review the plan, scope decisions, and acceptance checks. For a CSV export, decide whether it includes the current page or every matching row. |
| **After each verified slice** | Review that slice’s diff before the next slice starts. Expect file and symbol pointers, a short excerpt for a key change, one input traced through the new behavior, the exact test command and result, and any gaps. Include new files in the review. |
| **Before opening a PR** | Review the integrated diff against the target branch. Check interactions between slices and revisit any unverified cases. |

Approving the plan starts the first ready slice. At its checkpoint, review the diff and say which slice to start next. Approval to continue is separate from permission to stage, commit, push, or deploy.

For a single focused change, the workflow can go straight to final review. If you want a larger task completed in one turn, say “Take this through implementation and review end to end.” Itachi Mode verifies the slices as it goes and presents their evidence together at the final review.

## Try a workflow

In a project that already lists orders, send these messages one at a time. These examples use Codex syntax. In VS Code Copilot Chat, use the corresponding slash command in the table.

1. `$itachi-mode Plan CSV export for the filtered orders list. Preserve current permissions. Include quoting and empty results. Stop after the plan.`
2. `The plan looks good. Start the first task.` Review the resulting slice at its checkpoint.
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
