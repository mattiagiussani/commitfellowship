# CommitFellowship — TODO and roadmap

This is a planning backlog, not an execution queue. Items below do not authorize an agent to start work. Promote an item to a task specification and tracking issue when the human owner approves its scope and execution. Proposed version numbers are indicative, not release commitments.

## 0.1 — Sequential collaboration (demonstrated)

- [x] Define the Git-native collaboration protocol, state machine and human approval gate.
- [x] Record per-run client, provider and model provenance.
- [x] Validate sequential handoffs across ChatGPT, Codex CLI, OpenCode and Claude Code in [CF-001](https://github.com/mattiagiussani/commitfellowship/issues/1).
- [x] Adopt Apache-2.0 for the public repository.
- [x] Prepare the first formal release (v0.1.1).
- [ ] Publish the first formal release on GitHub (maintainer publication step).
- [ ] Run the example's tests on Python 3.10 to verify its stated minimum version.

The pilot is complete and accepted. Version 0.1.0 was a development draft; the first formal release is planned as v0.1.1.

## 0.1.1 — Resource governance and shared assets (documented and reviewed)

- [x] Define phase-specific execution recommendations, profiles and manual preflight.
- [x] Define shared asset manifests, authorization and integrity verification.
- [x] Align bootstrap, provenance and report templates.
- [x] Independently review and accept the consolidated documentation in [CF-002](https://github.com/mattiagiussani/commitfellowship/issues/2).
- [ ] Validate positive and negative preflight cases in a public reproducible pilot, including configuration changes and effort unavailable from the runtime.
- [ ] Validate import and cross-client retrieval with an authorized, redistributable test asset in a public reproducible pilot.

## 0.2 — Parallel collaboration (next priority)

- [ ] Define a parent task, independent child tasks, explicit dependencies and a join condition.
- [ ] Define task ownership, permitted write scopes, branch naming and isolated working directories (e.g. Git worktrees).
- [ ] Specify a safe claim and transfer mechanism: start with explicit human assignment, then investigate atomic claims or leases, stale ownership recovery and fencing against obsolete writers.
- [ ] Define how the coordinator consolidates child results, handles failed or blocked dependencies, and resolves merge conflicts.
- [ ] Define how simultaneous state updates, run IDs and report publication remain consistent. Issue comments and read-before-write checks alone are not atomic locks.
- [ ] Validate an actual parallel pilot: **The Fellowship Splits**.

### Proposed pilot: The Fellowship Splits

```text
                  ChatGPT / coordinator
                          |
                     Parent task
                   /             \
          Codex CLI               OpenCode
          Child task A            Child task B
          Branch/worktree A       Branch/worktree B
                   \             /
                    Integration
                          |
                  Claude Code / review
                          |
                  ChatGPT / consolidation
                          |
                  Human owner / approval
```

Initially, the human owner explicitly starts both clients. Assign separate child issues and disjoint write scopes on isolated branches/worktrees. Each agent records its own run and publishes commit-linked evidence. A designated integrator merges or reconciles the results before independent review. The parent cannot be accepted until the required child results and integration checks are available and the human owner approves closure.

Success criteria for the future experiment:

- Actual overlapping execution is evidenced, not inferred merely from overlapping issue states.
- Each child has independent ownership, provenance, deliverables and status history.
- No shared working-directory interference or lost updates occur in the tested scenario.
- Integration and review recover context from the shared artifacts.
- A blocked child or rejected merge cannot silently satisfy the parent join condition.
- Any conflict or failed check is recorded and handled explicitly.

Do not claim safe concurrent writers on one issue or automatic locking until those mechanisms are specified and tested separately.

## 0.3 — Optional automated agent dispatch

- [ ] Design a dispatcher that launches a suitable agent when an authorized task is ready or a handoff has been accepted by the scheduling policy.
- [ ] Investigate supported non-interactive CLI invocation, session bootstrap, provider/model selection using the execution contract, native effort mapping, and exit/result capture for Codex CLI, OpenCode and Claude Code.
- [ ] Assess supported API or integration paths for the coordinator; do not assume the consumer ChatGPT desktop session can be programmatically controlled.
- [ ] Generate the bootstrap prompt from the current task, protocol and assigned role.
- [ ] Track process identity, actual runtime provenance, checkpoints and completion evidence; prevent duplicate launches and stale execution.
- [ ] Keep human approval and production authorization gates explicit, even when dispatch is automated.
- [ ] Demonstrate a complete automatically dispatched workflow with a human approval gate.

The dispatcher must be optional. The protocol must remain usable with manual session startup and prompt entry, independent of any specific orchestration runtime or model provider. Do not equate an issue update with actual process startup or completion.

- [ ] Validate client-native mappings, verified configuration checks, technical budget limits, quota handling and explicit fallback policies before introducing automatic escalation or fallback.

## 0.4 — Resilience and recovery

- [ ] Validate actual pause/resume and crash recovery.
- [ ] Define retry, timeout and model fallback policies with budget and authorization constraints.
- [ ] Validate a mid-task model/tool switch and native subagent provenance.
- [ ] Distinguish process failure from task failure and avoid duplicate side effects on retries.

## 0.5 — Observability

- [ ] Explore machine-readable run and event records, schema validation and workflow consistency checks.
- [ ] Collect attributable token usage, reported costs and execution durations where available, keeping them separate from reported human effort.
- [ ] Evaluate a lightweight dashboard for tasks, dependencies, runs, handoffs and review outcomes.

## Design principles

Git and the issue tracker remain the shared coordination and evidence layer. Parallel execution and automated dispatch are distinct capabilities. Automation implements the protocol rather than becoming a prerequisite for it. Prefer native client features, explicit permissions and reproducible evidence over unnecessary infrastructure. Do not publish sensitive runtime identifiers or credentials.
