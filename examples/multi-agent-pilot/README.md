# The first Fellowship — multi-client pilot

**Status:** completed and accepted by the human owner on 2026-12-01. See [tracking issue #1](https://github.com/mattiagiussani/commitfellowship/issues/1).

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

## Actual results

| Run | Client | Provider | Model (runtime-reported) | Result |
| --- | --- | --- | --- | --- |
| CF-001-r01 | ChatGPT | OpenAI | GPT-6.2 | Specification and coordination |
| CF-001-r02 | Codex CLI 0.171.0 | OpenAI | gpt-6.2-sol | Validator and 5 passing tests |
| CF-001-r03 | OpenCode 2.4.3 | opencode-go | glm-5.3 | Extended suite to 9 passing tests |
| CF-001-r04 | Claude Code 2.1.333 | Anthropic | claude-opus-5-5 | Independent review passed |
| CF-001-r05 | ChatGPT | OpenAI | GPT-6.2 | Consolidation and recording of human approval |

The human owner started each client explicitly. The CLI agents reported recovering context through shared artifacts without importing the other agents' conversations. The recorded workflow reached DONE after explicit human approval. No protocol changes were required during the CLI phases.

The reviewer reported 16,250 independent protocol-derived comparisons with zero mismatches; this temporary oracle was not committed. The 9-test suite passed on Python 3.11 and 3.12 according to the implementer and reviewer. Python 3.10 was not executed and remains an accepted pilot limitation.

See the [consolidation report](../../projects/demo/commitfellowship/transition-validator/reports/CF-001-consolidation.md) for evidence and limitations, and [the owner's approval](https://github.com/mattiagiussani/commitfellowship/issues/1#issuecomment-7310540115) for the final decision.

The experiment demonstrates sequential, human-started collaboration with self-reported provenance. It does not validate concurrent writers, automated dispatch, subagent attribution, mid-task model switching or runtime pause/resume.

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
