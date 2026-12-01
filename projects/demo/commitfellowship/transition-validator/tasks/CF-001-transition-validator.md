# CF-001 — Build a small state-transition validator

## Objective

Use a small, deterministic Python exercise to validate cross-client handoffs and provenance in a real shared workspace. The exercise is deliberately limited so the focus stays on collaboration, not implementation complexity.

## Deliverable

A Python 3.10+ standard-library-only module at `examples/multi-agent-pilot/app/transition_validator.py`, with tests in `examples/multi-agent-pilot/app/test_transition_validator.py`.

Expose `is_allowed(current: str, target: str, previous: str | None = None) -> bool`. Inputs are case-sensitive canonical uppercase state names. Return False for unknown names and invalid transitions. Use the transition table in the current AGENT_PROTOCOL.md as the source of truth.

For PAUSED, only allow resumption to the supplied previous state when it is IN_PROGRESS or REVIEW. With no valid previous state, return False. DONE has no automatic outgoing transition; explicit reopening is intentionally outside this validator. This validates state edges only, not approvals, events or authorization.

## Acceptance criteria

- The main workflow edges all return True.
- The WAITING_FEEDBACK, BLOCKED, CHANGES_REQUESTED and REVIEWED branches match the protocol table.
- PAUSED can resume only to the matching permitted previous state.
- Unknown states, lowercase state names, self-transitions, invalid shortcuts and automatic reopening of DONE return False.
- A standard library unittest suite checks permitted and rejected transitions and the PAUSED edge cases.
- Run tests with `python -m unittest discover -s examples/multi-agent-pilot/app -v` from repository root (or an equivalent local Python launcher).
- Publish actual test output summary, commit references, provenance and handoff records. Do not mark the issue DONE.

## Authorized phase boundaries

1. **Codex CLI:** claim READY -> IN_PROGRESS, implement module and initial tests, run them, commit and push only authorized paths. Publish a checkpoint under the feature's reports directory (for example `CF-001-codex-checkpoint.md`) with run ID, actual checks, commit, remaining work and an offer to OpenCode. Leave IN_PROGRESS; stop.
2. **OpenCode:** after the owner starts your session, accept the handoff while IN_PROGRESS. Independently inspect the remote commit, extend tests to cover gaps, fix issues if necessary, run tests, commit and push authorized changes. Publish `CF-001-implementation.md` including both runs and evidence. Transition IN_PROGRESS -> IMPLEMENTED and offer to Claude Code; stop.
3. **Claude Code:** accept the handoff, transition IMPLEMENTED -> REVIEW, inspect implementation and test evidence independently and run tests. Write `CF-001-review.md` with run ID, reviewed commit, findings, acceptance criteria and actual checks. Transition REVIEW -> REVIEWED or CHANGES_REQUESTED as justified. Offer to ChatGPT for consolidation; stop. Do not fix implementation during independent review.
4. **ChatGPT:** consolidate actual evidence and report any deviations. If changes are requested, the owner authorizes a new implementation iteration. Only the human owner can authorize DONE.

The phase sequence authorizes these transfers, but the owner controls when each tool starts. Do not impersonate another phase. Use the issue-body fallback if status labels are not configured. Do not publish local private information. No production deployment is part of this exercise.
