# CommitFellowship — Agent Collaboration Protocol

**Version:** 0.1.1-draft

## Purpose and boundaries

Coordinate human operators and AI agents through GitHub Issues and Markdown documents while keeping application source code in its designated repositories. The coordination workspace contains only authorized coordination documentation and, where needed, authorized shared assets; never restricted data or credentials.

The human owner is accountable for approvals and final validation. The coordinator prepares work, the implementer executes it, and the reviewer evaluates evidence. These roles may be assigned to different agents or human operators; they do not depend on a particular model or provider.

## Model selection and resource governance

Follow [MODEL_SELECTION.md](docs/MODEL_SELECTION.md). The coordinator recommends a configuration per phase; the operator selects it before starting the client. A minimal preflight distinguishes recommended from observed client, provider, model and reasoning effort. Resolve MISMATCH or UNVERIFIED before claiming or advancing work; an explicit human exception is OVERRIDE. MATCH and LEGACY preserve the normal workflow. Repeat preflight and register a new run after a configuration change. Link the PREFLIGHT event to its RUN. The execution convention leaves the workflow states intact. No automatic escalation, fallback, model selection or technical budget enforcement is introduced.

## Shared assets

Follow [SHARED_ASSETS.md](docs/SHARED_ASSETS.md) for versioned asset discovery, manifests, integrity checks and publication rights. A task may declare `branding: <brand>`. Use only assets authorized for the workspace's actual visibility, record the revision consumed and do not assume access to local files. Asset consumers are read-only unless explicitly assigned maintenance.

## Agent provenance and handoffs

Every substantive AI execution segment must have an identified run. Follow [AGENT_PROVENANCE.md](AGENT_PROVENANCE.md) for tool, tool version, provider, model, source of model identification, run correlation and cross-agent handoffs. Record actual runtime information where available; unknown is valid. Link AI-authored status transitions, checkpoints and reports to their run IDs. Do not equate GitHub account identity with agent identity.

An authorized handoff can transfer the active role without changing the task state. The outgoing actor records a checkpoint and offer; the incoming actor re-reads the issue and evidence, registers a new run and accepts the handoff. This does not start an external process or authorize new work. Only one actor should update the same task at a time unless a safe concurrency procedure is explicitly established.

## Hierarchy

`projects/<scope>/<project>/<feature>/{tasks,reports,decisions}/`.

An issue is the unit of work. It also has a stable, human-readable ID (for example, DEMO-001), distinct from its GitHub issue number.

## States and transitions

The canonical state is exactly one `status:*` label per issue. Until labels are configured, use the line `**Workflow status:** READY` in the issue body and log every transition in a comment. Missing labels do not excuse failing to update the status line.

| State | Entry condition | Responsible role | Allowed next states |
| --- | --- | --- | --- |
| READY | Specification and acceptance criteria are ready | Coordinator / human owner | IN_PROGRESS |
| IN_PROGRESS | Explicit claim or verified resumption | Implementer / operator | IMPLEMENTED, WAITING_FEEDBACK, BLOCKED, PAUSED |
| PAUSED | Voluntary interruption; no technical impediment to resumption | Human owner or agent/operator acting on their request | Previous state only: IN_PROGRESS or REVIEW |
| WAITING_FEEDBACK | Specific request has been sent; no further useful work on the issue until a response | Implementer / coordinator / operator | IN_PROGRESS, REVIEW, BLOCKED |
| BLOCKED | Concrete impediment documented and attributed | Implementer / coordinator | IN_PROGRESS, READY, WAITING_FEEDBACK |
| IMPLEMENTED | Work completed; report and tests documented | Implementer | REVIEW |
| REVIEW | Review underway | Reviewer / human owner | REVIEWED, CHANGES_REQUESTED, WAITING_FEEDBACK, PAUSED |
| CHANGES_REQUESTED | Review unsuccessful | Reviewer | IN_PROGRESS |
| REVIEWED | Technical or documentary review passed | Reviewer | DONE, CHANGES_REQUESTED |
| DONE | Final validation by human owner | Human owner | Explicit reopening only |

Close the issue only in DONE. REVIEWED does not authorize deployment or imply administrative completion. WAITING_FEEDBACK denotes a specific outstanding request; BLOCKED denotes a concrete technical or operational impediment; PAUSED denotes a voluntary interruption and does not by itself prove that any agent process has stopped.

## WAITING_FEEDBACK

1. Use this state only after the clarification, approval or verification request has actually been sent or assigned. A draft awaiting review is insufficient. Record the responsible party, question, date/reference, resumption condition and a deadline or reminder only if agreed.
2. The state applies to the whole issue. If other work packages can continue, retain IN_PROGRESS and record the individual dependency in a comment or dashboard.
3. On receipt of feedback, record its source, outcome and next step. Return to IN_PROGRESS or REVIEW according to remaining work, or move to BLOCKED if a concrete impediment emerges. Neither execution resumption nor authorization is automatic.
4. WAITING_FEEDBACK is not PAUSED: do not log pause events, automatically subtract waiting from elapsed time, or count time spent waiting as human effort.

Append-only examples:

```text
[STATUS] IN_PROGRESS -> WAITING_FEEDBACK | actor: <role> | recipient: <role> | request: <question> | sent: <date, reference> | resume: on response
[STATUS] WAITING_FEEDBACK -> IN_PROGRESS | actor: <role> | outcome: <response and reference> | next: <authorized action>
```

## PAUSED and resumption

1. Before pausing, the responsible operator must actually stop or suspend the agent processes they control. Do not leave processes with production privileges running unattended. An issue update alone does not stop agents, jobs or pipelines.
2. Record a sanitized checkpoint: latest result, uncommitted changes, branch/commit if shareable, completed and remaining tests, next action, risks and processes requiring restart.
3. Record two events in the same comment: a transition from IN_PROGRESS or REVIEW to PAUSED and a [PAUSE] START event containing the timestamp and previous state. Update the canonical state.
4. Resumption is not automatic. After verifying the checkpoint, status, comments, files and environment, record [PAUSE] END and the transition back to the previous state. Update the canonical state. The resumption timestamp starts a new active interval.
5. Pausing does not alter acceptance criteria, assignments or permissions. Reconfirm any production approval if its validity window expired or prerequisites or environment changed.
6. Use BLOCKED instead for genuinely blocking dependencies; document cause, owner and unblock condition.
7. When the actual pause or resumption time is unknown, the issue-comment timestamp may be used only as an explicitly documented proxy, not as the confirmed physical event time. Retrospective corrections require a time reported by the operator and a new append-only correction referencing the original event. Never invent durations.
8. Do not close an issue with an open pause interval. Record its end and complete the required state transitions first.

```text
[STATUS] IN_PROGRESS -> PAUSED | actor: <operator> | reason: voluntary interruption | evidence: <checkpoint>
[PAUSE] START | task: DEMO-001 | effective_at: <ISO8601 with offset> | timezone: <IANA timezone> | source: issue-comment-timestamp (proxy) | from: IN_PROGRESS | note: resume from checkpoint
```

```text
[PAUSE] END | task: DEMO-001 | effective_at: <ISO8601 with offset> | timezone: <IANA timezone> | source: <operator-reported or issue-comment-timestamp (proxy)> | to: IN_PROGRESS
[STATUS] PAUSED -> IN_PROGRESS | actor: <implementer> | reason: verified resumption | evidence: <checkpoint>
```

These examples are event formats, not execution commands. Multiple pauses require separate, non-overlapping START/END pairs.

## Update rules

1. Re-read the current state, issue body and latest comments before updating.
2. Change only the status label, preserving unrelated labels; under the fallback, change only the Workflow status line, preserving the rest of the issue body.
3. Every transition requires a comment: `[STATUS] OLD -> NEW | actor | reason | evidence reference`.
4. Never attribute tests, reviews, deployments or effort to a person or agent that did not perform them.
5. Stop and seek the human owner's guidance in case of conflict or unexpected state. These checks are procedural and do not provide atomic locking or prevent concurrent writes.
6. Never deploy to production without explicit authorization.

## Labels

- Status: status:ready, status:in-progress, status:waiting-feedback, status:paused, status:blocked, status:implemented, status:review, status:changes-requested, status:reviewed, status:done.
- Optional scope/project labels: scope:demo, project:notes-app.
- Type: type:feature, type:bug, type:maintenance, type:analysis.
- Priority: priority:low, priority:medium, priority:high.

Auxiliary labels support filtering; document paths provide the full context. Labels must exist before use.

## Task artifacts

- Specification: `tasks/<task-id>-<slug>.md`, including objective and acceptance criteria.
- Implementation report: `reports/<task-id>-implementation.md`, including authorized application commit references, changes, actual tests, results and unresolved issues. For PAUSED, include a sanitized checkpoint or reference the corresponding pause comment.
- Architectural decisions: `decisions/<decision-id>.md`, when needed.
- Tracking issue: coordination, references, state, comments and activity accounting.

## Activity accounting

Record initial estimates and final summaries in the issue. Distinguish:

- **Gross elapsed time:** issue closure timestamp minus creation timestamp after DONE, including pauses, waiting and blockers.
- **Documented pauses:** sum of paired [PAUSE] START/END intervals with reliable timestamps and stated provenance. If incomplete, mark the total provisional or not calculable. Comment timestamps are acceptable only as explicit proxies.
- **Elapsed time excluding pauses:** gross elapsed minus documented pauses. It still includes waiting and blockers. It is not human effort and must not automatically be billed.
- **Actual human effort:** reported only by the operators who performed the work. Never infer it from issue timestamps, AI session duration or test duration. Missing records do not mean zero effort.
- **Blocked/waiting duration (optional):** report separately. Do not subtract these intervals from elapsed time excluding pauses without an explicit accounting decision. State intervals must not overlap.

Human effort event:

```text
[TIME] <YYYY-MM-DD> | operator: <name or role> | activity: <analysis|development|test|review|deploy|PM>
Duration: <actual minutes> | reportable: <yes|no|to be verified>
Reference: <commit, report or deliverable> | note: <brief description>
```

Treat [TIME], [PAUSE], [STATUS], [RUN], [HANDOFF] and [PREFLIGHT] events as append-only. Correct mistakes using a new [CORRECTION] comment referencing the original event rather than rewriting history. This is a procedural rule, not a guarantee of immutable GitHub storage. Validate accounting data before using it for billing or transferring it to an official reporting system.

Use the [issue template](ISSUE_TEMPLATE.md) and [implementation report template](REPORT_TEMPLATE.md).

## Security

Never publish unauthorized customer information, personal data, extracts, credentials, proprietary source code, sensitive infrastructure details or restricted access links. Apply least-privilege access and verify publication rights for the workspace's actual visibility. The protocol is not an authorization or security boundary by itself.
