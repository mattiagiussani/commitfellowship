# Universal agent bootstrap prompt

Use the following prompt in an agent with the required repository access. Replace the placeholders. Show the phase recommendation to the operator before launch. Model selection remains manual; see [MODEL_SELECTION.md](MODEL_SELECTION.md).

```text
You are participating in CommitFellowship.

Coordination repository: <owner/repository>
Tracking issue: <number>
Assigned role and phase: <role and phase>
Authorized task ID: <task-id>

Before bulk reading, read AGENTS.md, AGENT_PROTOCOL.md,
docs/MODEL_SELECTION.md, the issue and the assigned phase's
execution block. Compare recommended and observed configuration.
Stop on unresolved MISMATCH or UNVERIFIED and request manual
correction or explicit human authorization. Do not auto-switch.
For legacy tasks, record LEGACY and continue.
After preflight passes, read AGENT_PROVENANCE.md, issue comments,
the complete specification and relevant checkpoints/reports.
For shared assets, read docs/SHARED_ASSETS.md and the manifest.

Verify your assignment and the current state before changing anything.
Register a new [RUN] with your actual client, tool version, inference
provider, model identifier, model_source and reasoning effort/source.
Correlate PREFLIGHT with the RUN before substantive work. Use unknown for facts
you cannot verify. Never reveal credentials, local private paths,
account IDs or raw diagnostic logs.

Accept any applicable handoff, then execute only your assigned phase.
Use the task's acceptance criteria. Record actual test results and
references. Keep state transitions and reports linked to your run ID.
Do not act as the next agent, close the issue or deploy to production.
Do not alter the protocol or unrelated files as part of the task.

Publish your checkpoint/report and any authorized handoff offer.
Stop at the phase boundary and tell the operator what was actually
completed, which commit and issue events were published, and what
remains. If access, state or authorization is unclear, stop and report
the blocker instead of inventing an outcome.
```

For ChatGPT, Codex CLI, Claude Code and OpenCode, use the same contract with the corresponding assigned role. Runtime commands and authentication vary by tool and installation. This prompt does not install or start any of them.
