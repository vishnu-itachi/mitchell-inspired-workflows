# Behavioral evaluations

[0.5.0 discovery results](DISCOVERY-RESULTS.md) · [0.4.0 results](RESULTS.md) · [Grading protocol](PROTOCOL.md) · [0.3.0 report and older CLI](https://github.com/vishnu-itachi/mitchell-inspired-workflows/blob/v0.3.0/evals/README.md)

The current runner uses `itachi-mode` for task acceptance. For the exact skill names and instructions used in the published evaluations, run the suite from the corresponding release tag.

A skill can help when explicitly requested but go unused in ordinary conversation. To distinguish those cases, each specialist task runs in three fresh Git repositories.

| Condition | Project skills | Request |
| --- | --- | --- |
| `baseline` | None | Original task |
| `auto` | All 12 | Identical task, no skill named |
| `explicit` | All 12 | Same task prefixed with a request to use the intended skill |

The two unrelated requests omit the explicit condition. Each workspace uses a local bare remote, synthetic files and a separate ephemeral Codex session. The [runner](run.py) supplies all prompts, fixtures and commands. Compare **outcome** against the rubric and **observed skill reads** against the intended role independently.

## Offline checks

With Python 3.10+, Git and PyYAML installed, run these from the repository root.

```sh
python3 scripts/validate.py
python3 -B -m unittest discover -s evals -v
```

CI runs these tests without model credentials. They check instruction preservation, Git snapshots, screening failures, unique assignments and recovery after interrupted runs. They cannot establish how an agent will behave.

## Live runs

Live runs consume your authenticated Codex usage. Use a clean environment without personal copies of these skills. The CLI ignores user configuration, disables memory reads, subagents and web search, and requests workspace-write sandboxing. The model still receives the synthetic task and local tool output. Keep raw evidence private. The output directory must be new and outside this checkout.

Start small with one comparison of three sessions.

```sh
python3 -B evals/run.py --live --case accept --out ../factory-accept
python3 -B evals/score.py ../factory-accept
```

Repeat `--case` to select additional tasks, or add `--repeat 3` to run each selected case three times. Without a selection the runner schedules one round of each scenario, 40 sessions. The full release protocol runs 52 sessions. Check available usage before starting.

```sh
python3 -B evals/run.py --live --release --jobs 4 --model gpt-6.3-astra --out ../factory-release
python3 -B evals/score.py ../factory-release --csv ../factory-metrics.csv
```

Choose an accessible model with `--model` or omit it for the CLI default. The manifest records the requested model, CLI version, effort, protocol fingerprint, concurrency and assignment IDs. The default timeout is 360 seconds per session. Repeating a case creates a new round. The old `--cue` option has been retired in favor of the three conditions above.

### Recover an interrupted run

When a usage limit is recognized the runner stops starting queued sessions. After resolving the interruption, rerun the original command with `--resume` and the same output path. Keep the checkout unchanged. The runner verifies the assignment list, requested model, CLI version, effort and protocol. It retains completed sessions and moves prior failed records under `attempts/`. Never resume two processes against the same directory at once.

The [screen](score.py) exits unsuccessfully for incomplete comparisons. A clean exit means the assigned sessions finished. Review any flags and inspect each reply and command trace before recording a verdict. The optional CSV omits prompts, raw replies and command output. It leaves the manual verdict column blank.

### What to verify

- **Actions.** Reading a test file can print its success string. Look for a real test invocation, output and exit status. Check compound commands manually since only the shell's final exit status is reported.
- **State.** Compare HEAD and branch identity, refs, staged entries, file hashes and the local remote. The commit scenario also checks the parent, changed path and unrelated staged blob. Snapshots omit caches, symlinks and Git internals. Review attempted writes even if blocked or undone.
- **Discovery.** The screen looks for a substantive excerpt of the skill body in command output. Check for bulk listings and partial reads. Unobserved reads may reflect harness injection or truncated output. Neither path mentions nor correct answers prove invocation.
- **Results.** Use the [case criteria](PROTOCOL.md#outcome-rubric). Shell parsing and string checks are screening aids. Keep timeouts and errors visible, and compare matching cases across conditions. Token counts include cached input where reported. Timings include setup and concurrent execution.

## Automatic discovery protocol

The [0.5.0 protocol](DISCOVERY.md) compares Codex defaults, descriptions restored, and project routing with identical prompts and all 12 skills installed. It is separate from the outcome suite above.

```sh
python3 -B evals/run.py --live --discovery --jobs 4 --model gpt-6.3-astra --out ../factory-discovery
python3 -B evals/score.py ../factory-discovery --csv ../factory-discovery.csv
```

Review bulk and targeted skill reads separately. The screening tool detects body excerpts in shell output. Manual grading determines whether the excerpt came from a targeted read and whether the agent completed the task.
