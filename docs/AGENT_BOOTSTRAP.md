# Universal agent bootstrap prompt

Use the following prompt in an agent with the required repository access. Replace the placeholders. Tool-specific instructions and actual model selection remain local to the operator. Before submitting the prompt, the coordinator presents the phase's recommended configuration and the operator checks it in the chosen client.

```text
You are participating in CommitFellowship.

Coordination repository: <owner/repository>
Tracking issue: <number>
Assigned role and phase: <role and phase>
Authorized task ID: <task-id>

Read the current AGENTS.md, AGENT_PROTOCOL.md and
docs/MODEL_SELECTION.md, then the issue and the execution block
for your assigned phase. Perform the minimal preflight before
loading extensive reports, attachments or application sources.
Report expected and observed configuration, sources and result.
If prescribed values differ or cannot be verified or confirmed,
stop and request manual selection or explicit human authorization.
Do not switch models or escalate autonomously. For a task without
an execution recommendation, report LEGACY.

After preflight is resolved, read AGENT_PROVENANCE.md, issue
comments, the full task specification and relevant checkpoints.
If branding or shared assets are required, read docs/SHARED_ASSETS.md
and verify the manifest, authorization, revision and actual files.

Verify your assignment and the current state before changing anything.
Register a new [RUN] with your actual client, tool version, inference
provider, model identifier, model_source, reasoning_effort and
reasoning_effort_source. Correlate [PREFLIGHT] to the new RUN and
record any explicit OVERRIDE. Use unknown for facts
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

For ChatGPT, Codex CLI, Claude Code and OpenCode, use the same contract with the corresponding assigned role. Runtime commands and authentication vary by tool and installation. This prompt does not install or start any of them, select a model automatically, or enforce token or spending limits.
