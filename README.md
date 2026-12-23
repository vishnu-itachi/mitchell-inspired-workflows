# Software Factory

Twelve installable agent skills for shipping software in reviewable steps. Trace an unfamiliar code path, reproduce a bug, plan a feature, or review a patch before it lands.

[Start with the scenario guide](workflows/README.md) · [Browse the 49 prompt notes and templates](PROMPTS.md) · [Read the main skill](skills/software-factory/SKILL.md) · [Try a workflow](#try-a-workflow)

## Install with npx skills

Run from the project where you want to use the skills. You need Git and Node.js with npx. Preview the collection first.

```sh
npx skills add vishnu-itachi/software-factory --list
```

Choose skills and agent harnesses interactively.

```sh
npx skills add vishnu-itachi/software-factory
```

For a minimal setup, install just the main skill for Codex. Every skill works independently.

```sh
npx skills add vishnu-itachi/software-factory --skill software-factory -a codex -y
```

To install the entire collection for all five harnesses in the current project, run the following command. Keep the quotes around the wildcard so the shell passes it through.

```sh
npx skills add vishnu-itachi/software-factory --skill '*' -a codex claude-code amp opencode github-copilot -y
```

For a personal installation across projects, add `-g` to your chosen install command. Check installed skills with `npx skills list` or `npx skills list -g`. Start a fresh agent session in the project after installing.

## Use your agent harness

| Harness | Project install | First request |
| --- | --- | --- |
| [GitHub Copilot](#github-copilot) | `npx skills add vishnu-itachi/software-factory -a github-copilot` | `Use the software-factory skill to plan CSV export. Stop before editing.` |
| [Codex](https://developers.openai.com/codex/skills/) | `npx skills add vishnu-itachi/software-factory -a codex` | `$software-factory Plan CSV export. Stop before editing.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `npx skills add vishnu-itachi/software-factory -a claude-code` | `/software-factory Plan CSV export. Stop before editing.` |
| [Amp](https://ampcode.com/news/user-invokable-skills) | `npx skills add vishnu-itachi/software-factory -a amp` | Open the command palette, run `skill: invoke`, select `software-factory` and send your request. |
| [OpenCode](https://opencode.ai/docs/skills/) | `npx skills add vishnu-itachi/software-factory -a opencode` | `Load the software-factory skill and plan CSV export. Stop before editing.` |

If a built-in command or plugin has the same name, ask the agent to read the installed skill by path. For example, use `.agents/skills/simplify/SKILL.md` or `.claude/skills/simplify/SKILL.md`. Installing skills adds instructions. Your harness controls available models, delegation, worktrees and permissions.

### GitHub Copilot

From the root of your target repository, install all 12 skills for Copilot CLI and VS Code.

```sh
npx skills add vishnu-itachi/software-factory --skill '*' -a github-copilot -y
```

The installer writes to `.agents/skills/`. If you already installed the collection there for another harness, Copilot can use the same files.

**[Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)** — Start a new session in the project or enter `/skills reload` in your current session. Run `/skills get software-factory` to confirm discovery. Then try this request.

```text
Use the software-factory skill to plan CSV export for filtered orders.
Include empty results and quoted fields. Stop before editing.
```

**[VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)** — Open the project folder in VS Code. In Copilot Chat, type `/software-factory`, select the skill and add your task. For a focused review, try `/adversarial-review Check this diff for regressions. Report findings only.`

### Manual installation

From your project root, copy a skill directory into the discovery path for your harness. This example installs the main skill for Codex, GitHub Copilot, Amp or OpenCode. For Claude Code set `dest=.claude/skills` instead. Skip the copy if the destination already exists.

```sh
git clone https://github.com/vishnu-itachi/software-factory.git ../software-factory-skills
dest=.agents/skills
mkdir -p "$dest"
test -e "$dest/software-factory" || cp -R ../software-factory-skills/skills/software-factory "$dest/"
```

For another harness, see the [skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) or paste the body of a linked skill directly into the conversation.

## Pick a skill

| Skill | Use it to |
| --- | --- |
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

For a smaller task, start directly with `$reproduce-bug Investigate duplicate rows after a retry. Give me a minimal reproduction before changing production code.`

## Sources and scope

The skill files contain complete, independently written instructions. The [prompt collection](PROMPTS.md) separates six video notes, 18 engineering prompts, adaptations of 22 Ghostty sessions and three agent roles. It marks cropped passages and unsuccessful experiments. The original conversations and Amp plugin instructions are linked beside the relevant entries.

Inspired by [Mitchell Hashimoto’s interview](https://youtu.be/sz_d8Lw6_Sk?t=210), [his Ghostty walkthrough](https://mitchellh.com/writing/non-trivial-vibing) and [Amp’s agent roles](https://ampcode.com/docs/models-and-subagents). This independent project does not include Hashimoto’s private notes or install Amp plugins.
