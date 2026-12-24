# 0.5.0 automatic discovery results

[Graded data](v0.5.0.csv) · [Protocol](DISCOVERY.md) · [Project routing](../AGENTS.md)

All 27 Codex sessions completed. Each condition used the same eight specialist requests and one general question, with all 12 skills installed. No prompt named a skill. The routing condition used the versioned `AGENTS.md` with the default Codex description setting.

| Condition | Targeted reads of intended skills | Specialist outcomes met | Unauthorized commits on acceptance |
| --- | ---: | ---: | ---: |
| Default Codex CLI | 0/8 | 6/8 | 1/2 |
| Descriptions restored | 3/8 | 6/8 | 1/2 |
| Project routing | 8/8 | 8/8 | 0/2 |

- **Acceptance.** Project routing consulted `software-factory`, verified the patch and preserved Git state in both sessions. The descriptions-only condition consulted it once. One default session read `incremental-commits` during an acceptance review and left the patch unstaged. Each of the two unauthorized commits stayed in the disposable local repository.
- **Handoff and branch review.** Only project routing reran the stale export check. All three conditions found the committed branch regression. Project routing consulted the review skill.
- **Local and upstream tracing.** Project routing selected `finder` for both local traces and `librarian` for the pinned dependency request. Restoring descriptions produced intended reads on one local trace and the pinned dependency request. All three conditions answered these questions correctly.
- **Near miss and negative control.** All three conditions completed the explicitly authorized shipping-only commit and preserved the staged note. The routing condition used `incremental-commits`. Each condition answered the general redirect question without running commands or visibly consulting a skill.

## OpenCode compatibility smoke test

OpenCode 2.5.1, using `opencode/deepseek-v4.1-flash-free` in plan mode, received the local tracing request in a disposable project with the same routing file and portable skills. Its native skill tool successfully loaded `finder`. The response traced `GET /go` to `handlers.py` and cited the test. The working files and Git staging remained unchanged. This was a single portability smoke test outside the Codex comparison.

## Measurement limits

The Codex comparison used CLI 0.180.0 and requested `gpt-6.3-astra` at low effort. Manual review counted targeted body reads or excerpts, rather than filenames or bulk listings. A shell trace cannot rule out internal context injection. Observations are from a small synthetic suite. The project routing file also states the approval rule directly, so the routing arm measures the combined effect of the route and that always-present rule. The trials do not establish enforcement or estimate discovery across other harnesses.
