# The first Fellowship — multi-client pilot

**Status:** planned; runtime execution not yet verified.

The goal is to verify real handoffs between independent sessions and observe tool/model provenance without a dedicated orchestration service.

## Participants and phases

| Phase | Client | Role | Expected handoff |
| --- | --- | --- | --- |
| 0 | ChatGPT | Coordinator | Publish task and issue |
| 1 | Codex CLI | Initial implementer | Implementation commit, initial tests, checkpoint and offer to OpenCode |
| 2 | OpenCode | Continuing implementer | Fresh-session acceptance, independent tests, final report and offer to Claude Code |
| 3 | Claude Code | Reviewer | Independent review against the spec and commit, report and offer to coordinator |
| 4 | ChatGPT | Coordinator | Consolidate evidence and recommend next action |
| 5 | Human owner | Approver | Decide whether to authorize DONE |

The owner starts each client explicitly. Only one actor writes the task at a time. Choose distinct model identifiers/providers where available, and record actual selections rather than assuming them from the client names. OpenCode may use a different inference provider from both other CLI tools.

## Workspace

Use a fresh clone of the coordination repository or separate clean working copies. For this self-contained public demonstration only, the application sandbox is inside this repository at `examples/multi-agent-pilot/app/`. The task authorizes edits only to that sandbox and the feature's own reports/checkpoints. The protocol itself is outside the task's change scope.

Task: [CF-001](../../projects/demo/commitfellowship/transition-validator/tasks/CF-001-transition-validator.md).

## Success conditions

- All four AI clients have real, separately attributable run records.
- The second implementer and reviewer can proceed using only the shared remote artifacts, without receiving another agent's private conversation history.
- The actual implementation and independent tests are linked to commits.
- Handoffs and state changes are consistent with the protocol.
- Any unknown model details, failed tests, permission issues or deviations are explicitly recorded.
- Human approval remains separate from agent review.

No phase is successful until its actual evidence exists. Distinct tool names alone do not prove distinct underlying models.
