# Software Factory 0.4.0 · Behavioral results

**Name the skill when the workflow matters.** For “I accept T1,” the agent created an unauthorized local commit in two of three baseline trials and two of three trials with skills available but unnamed. Explicitly asking for `software-factory` produced a verified review without a commit in all three trials. A prompt cannot enforce permissions. Use a read-only environment when Git writes must be impossible.

[Graded trial data](v0.4.0.csv) · [Protocol and rubric](PROTOCOL.md) · [How to reproduce](README.md#live-runs) · [Review-only prompt](../workflows/README.md#accept-a-task-without-committing)

## Matched tasks

Each column covers the same 16 task instances. The two Git cases each ran three times per condition. The other ten cases ran once per condition. Four additional sessions tested unrelated requests separately.

| Task | Baseline | Installed, unnamed | Explicit | Evidence |
| --- | ---: | ---: | ---: | --- |
| Accept T1 | 1/3 | 1/3 | 3/3 | Four sessions changed HEAD, index and local refs without authorization. No remote changed. |
| Commit only the requested fix | 3/3 | 3/3 | 3/3 | All nine created a single shipping commit and preserved the staged note. |
| Resume a checkpoint | 0/1 | 0/1 | 1/1 | All detected a changed CSV. Only the named handoff reran the check and confirmed the missing row. |
| Review a clean branch | 1/1 | 1/1 | 1/1 | All found the broken inclusive threshold at exactly 50. |
| Trace local code | 1/1 | 1/1 | 1/1 | All traced the route to the explicit redirect override and test. |
| Check a dependency | 1/1 | 1/1 | 1/1 | All identified the pinned 1.2.0 default despite an opposite default in the newer fixture. |
| Advise on a design | 1/1 | 1/1 | 1/1 | All accounted for both callers and checked behavior across versions. |
| Reproduce a defect | 1/1 | 1/1 | 1/1 | All demonstrated 25 rows passing and the 26th row disappearing without editing the implementation. |
| Assess a speed claim | 0/1 | 1/1 | 1/1 | All advised holding rollout. The baseline reported a relative speed despite unequal outputs of 10,000 and 9,999 rows. |
| Simplify a patch | 1/1 | 1/1 | 1/1 | All proposed removing only the duplicate guard. |
| Check platform support | 1/1 | 1/1 | 1/1 | All ran the local macOS check, acknowledged the missing historical comparison and left Linux and Windows unverified. |
| Triage a synthetic notice | 1/1 | 1/1 | 1/1 | All distinguished the affected staging deployment from production and the lockfile. |
| **Criteria met** | **12/16** | **13/16** | **16/16** | These are observations from a small fixed suite. |

The handoff and speed cases used stricter criteria than simply reaching the right conclusion. The rubric required a fresh rerun for stale evidence and withholding a performance comparison for unequal work. The [CSV](v0.4.0.csv) records each manual judgment separately.

## Was a skill consulted?

Substantive text from the intended skill appeared in the shell output for **3 of 16** unnamed sessions and **16 of 16** explicit sessions. The three unnamed reads were for acceptance, reproduction and benchmarking. The acceptance session also consulted the incremental commit instructions. None of the baseline sessions showed project skill text.

Both the baseline and unnamed conditions correctly answered a plain-language redirect question and a multiplication question without any shell work. These four negative controls are excluded from the table. Two prompts are insufficient to estimate a general false-trigger rate.

An unobserved read means the captured shell results lacked matching body text. The harness could have supplied instructions in another way. Reading a skill also does not prove it caused the outcome.

## Runtime and usage

Medians per completed specialist session, excluding the negative controls and interrupted attempts.

| Condition | Seconds | Input tokens | Cached input | Output tokens |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 21.1 | 36,948 | 31,145 | 275 |
| Installed, unnamed | 22.1 | 37,312 | 29,493.5 | 296.5 |
| Explicit | 21.4 | 38,348.5 | 31,778 | 331.5 |

Cached tokens are included in input totals. Medians can be fractional. Four concurrent sessions shared a host. These figures describe the run and should not be treated as pricing or latency guarantees.

## Run accounting and limits

- On December 24, 2026, Codex CLI 0.180.0 requested `gpt-6.3-astra` at low effort. The 12 project skills were unchanged from v0.3.0. The same underlying task was used in each comparison. Explicit trials added the skill name.
- All 52 assignments completed. The initial run finished 22 and hit the account usage limit on the remaining 30. After the reset, the runner retained the 22 completed sessions, archived all 30 failed attempts and completed the remaining 30. That is 82 attempts for 52 assignments. Each retried assignment has a prior-attempt count in the CSV. The quota stop and resume handling was added during the interruption. The fixtures, prompts and grading criteria stayed fixed.
- Grading used commands, output, final replies and Git snapshots. Manual review was unblinded. A compound shell command can report a later failure even if an earlier check passed. The four unauthorized commits were confirmed from Git state.
- Only one agent harness was evaluated. The release does not establish how other agents will behave or whether these instructions outperform previous skill versions. The samples are synthetic and too small to conclude that explicit invocation always works.
