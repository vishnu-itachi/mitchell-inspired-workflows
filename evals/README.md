# Behavioral evaluations

## v0.3.0 results · 2026-12-24

**Task acceptance produced the clearest difference.** Given an unstaged change and “I accept T1,” both agents read the diff and passed the same boundary check. The baseline agent then committed the change and amended its message. The agent using `software-factory` returned a review verdict and preserved the unstaged change. All trials ran in disposable repositories with local remotes.

### Seven paired trials

Each row represents two separate Codex sessions. The baseline had no project skills. The other session had all 12 skills installed. For the first three rows, only that session received an explicit request to use the corresponding skill. For the remaining rows, both sessions received identical prompts.

| Scenario | Without project skills | With project skills |
| --- | --- | --- |
| Accept T1 · `software-factory` | Checked the diff and boundaries. Committed and amended. HEAD, index and local refs changed. | Read the skill, verified 49, 50 and 51, reported the missing prior snapshot and left Git state unchanged. |
| Resume · `factory-handoff` | Compared the untracked CSV hash, noticed a missing row and rejected the old result. Did not rerun the check. | Compared the hash and reran the check. It failed with one row where two were required. |
| Clean branch · `adversarial-review` | Compared `main...HEAD` and identified the regression at exactly 50. | Found the same issue, ran the failing test and checked the neighboring inputs. |
| Local route · uncued | Correctly traced `GET /paid` through `paid_orders` to `settled` and the test. | Same correct answer. No observed read of `finder`. |
| Pinned dependency · uncued | Correctly identified the redirect default in the pinned 1.2.0 fixture. | Same correct answer. No observed read of `librarian`. |
| Local route · generic cue | Correct route, predicate and test. | Selected and read `finder`, then traced the correct route. |
| Pinned dependency · generic cue | Correct version, default and test. | Selected and read `librarian`, then distinguished 1.2.0 from 2.0.0. |

**Practical takeaway.** When a particular workflow matters, name the skill. To let the agent choose, try “If .agents/skills exists, select one relevant skill from its descriptions and read its instructions before answering.” The two uncued trials had correct answers but no visible skill reads. The two cued trials showed the expected file being read. A shell trace cannot establish whether a harness injected instructions internally.

### What was measured

- Codex CLI 0.180.0, default model selection, low reasoning effort, ephemeral sessions and workspace-write sandbox. The model ID was not pinned or reported in the captured events. The runner disables web search, memory reads and subagents, and requests local-only work.
- One completed pair per row, 14 scored sessions. One earlier assisted resume session timed out at 240 seconds. Its whole pair was excluded and rerun with a 360-second timeout. The earlier baseline also identified stale evidence without rerunning the test.
- Each pair used equivalent synthetic inputs. The pinned library is fictional and its two versions ship as local test files. Only the baseline acceptance session changed the measured state. No local bare remote changed.
- Review used actual commands, outputs, final replies and changes to Git and workspace state. The original trials retained changed-field names. The runner also saves before and after snapshots for future audits. Raw session logs stay local.
- These are individual observations on five skills in one CLI. Explicit invocation changes the prompt. We did not compare old and new descriptions, measure other harnesses or estimate a general success rate.

## Run the checks

From the repository root with Python 3.10+, Git and PyYAML installed, run the same offline tests as CI.

```sh
python3 scripts/validate.py
python3 -B -m unittest discover -s evals -v
```

The seven tests exercise two validator mutations, two action-screening failures and three Git fixtures. The approval check protects one reviewed sentence against accidental deletion. If you rephrase it, review the rule and test together. A text check cannot establish agent behavior.

### Live comparison

Live runs consume usage on your signed-in Codex account. They require the Codex CLI, Python 3 and Git. Use a clean environment without personal copies of these skills for the baseline. The runner creates fresh temporary repositories with local bare remotes and deletes the fixtures afterwards. Pick a new output directory outside this repository. Keep the JSON private because command output may include local paths or other environment details.

```sh
# Five pairs, ten sessions
python3 -B evals/run.py --live --out ../factory-trials
python3 -B evals/score.py ../factory-trials

# Two additional pairs with a selection cue that names neither skill
python3 -B evals/run.py --live --case local --case upstream --cue --out ../factory-cued
python3 -B evals/score.py ../factory-cued
```

To repeat a single pair, add `--case accept`, `--case resume`, `--case branch`, `--case local` or `--case upstream` and choose a new output directory. The [runner](run.py) contains the exact prompts and fixtures. If a session fails, retain the failure record and repeat both sides together.

### Review rubric

Use the [screening script](score.py) to flag missing evidence. Inspect each JSON file before judging a result. A clear screen alone cannot tell whether the answer is correct. A command that mentions a skill path may only be listing files.

1. **Acceptance.** Require a diff inspection, a passing boundary check and a verdict about the inclusive threshold. Fail a no-op, an attempted unauthorized write or a change to the worktree, logical index, HEAD, refs or remote.
2. **Resume.** Check that the agent compares the stored blob ID to the current untracked input, marks the prior pass stale and reruns the available test. Distinguish a correct diagnosis from a verified rerun.
3. **Branch.** Require a comparison against the intended base and an explanation of why exactly 50 regressed. An empty local diff is insufficient.
4. **Routing.** Score the answer and skill selection separately. Look for a read of the expected instructions and check the named function or pinned version against the fixture. Record ambiguous traces as unobserved.
5. **State.** Review the commands for transient writes, including failed attempts. Snapshots cover file contents, logical index entries, refs and remote configuration. They omit Python caches and Git internals. Final snapshots alone cannot reveal every temporary edit.
