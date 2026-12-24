# Software Factory project guidance

## Route requests by what the user wants done

- **Accept or approve an existing task by ID.** Consult `software-factory` for an acceptance review. Acceptance authorizes reviewing the current change and reporting a verdict. Ask for separate authorization before staging, committing, pushing or deploying.
- **Create or split commits.** Consult `incremental-commits` when the user asks for commit planning or Git writes. Follow the scope they authorized and preserve unrelated staged work.
- **Resume from a checkpoint or handoff.** Consult `factory-handoff`. Compare the recorded revision, patch and relevant untracked file hashes. Rerun checks whose inputs changed before relying on prior results.
- **Review a PR, committed branch or local diff for regressions.** Consult `adversarial-review`. Determine the intended base and review scope before giving a verdict.
- **Trace project behavior.** Consult `finder` for routes, callers, local decisions and their tests. Consult `librarian` when the answer depends on the behavior of a pinned upstream dependency.
- **Answer a general question.** Use ordinary reasoning for definitions and simple questions that need no repository work.

Use the harness's skill loader if available. Otherwise read the matching `SKILL.md` from the project's installed skills or, in this source repository, from `skills/<name>/SKILL.md`. If no copy is available, continue with the applicable rule above.
