# Agent and model provenance

CommitFellowship separates a logical role (coordinator, implementer, reviewer) from the runtime that performs it. A single role may be transferred between tools or models during a task.

## Required run record

Before the first substantive action in a new execution segment, publish an append-only [RUN] event on the tracking issue. Use a unique task-scoped run ID. Start a new record whenever the actor, role, tool, provider, selected model or selected reasoning effort changes, including when a known subagent performs independently attributable work.

```text
[RUN] id: <task-id>-<unique-suffix> | actor: <public agent identifier> | role: <role>
tool: <client/runtime> | tool_version: <version or unknown> | interface: <cli|web|desktop|api|other|unknown>
provider: <provider or unknown> | model: <model ID or alias or unknown>
model_source: <runtime-reported|operator-reported|configured|unknown>
```

- **Tool** is the actual client, e.g. Codex CLI, Claude Code, OpenCode or ChatGPT. It is not necessarily the model provider.
- **Provider** is the known inference provider or routing service. Record an upstream provider separately only when actually known.
- **Model** is the exact available identifier; preserve aliases as aliases. Do not infer the resolved backend from an alias, brand or configured default. If a distinct resolved model is exposed, add `resolved_model` and its source.
- **Model source** describes how the identifier was obtained. A configured model is not proof of actual backend execution. If unknown, say unknown.
- Record reasoning_effort and reasoning_effort_source (runtime-reported, operator-reported, configured, unknown). Use unknown when unavailable. Keep recommendations separate from actual provenance.
- Optional fields: harness/plugin and version, upstream provider, parent run ID, public environment identifier. Record only observed or operator-confirmed values and identify the source when ambiguous.
- A run ID is a public correlation key, not a provider session ID, account identifier or credential. Do not publish raw diagnostic logs, local paths, private configuration, secrets or internal account identifiers.
- If a human performs the action without AI, identify the human role and use not-applicable for model/provider fields. Human approval must not be attributed to an agent.

Illustrative records (not evidence of an actual run):

```text
[RUN] id: DEMO-001-r01 | actor: implementer-a | role: implementer
tool: Codex CLI | tool_version: unknown | interface: cli
provider: OpenAI | model: unknown | model_source: unknown
```

```text
[RUN] id: DEMO-001-r02 | actor: implementer-b | role: implementer
tool: OpenCode | tool_version: unknown | interface: cli
provider: unknown | model: unknown | model_source: unknown
```

## Execution preflight

Follow [MODEL_SELECTION.md](docs/MODEL_SELECTION.md). Record the phase recommendation, observed values, sources, result and human decision in a separate append-only [PREFLIGHT] event. Correlate it with the RUN before substantive execution. A stopped attempt may use run: not-started. Model or effort changes require fresh preflight and RUN. An operator-confirmed value is not runtime attestation; an authorized mismatch is OVERRIDE, not MATCH. Historical records remain unchanged.

## Linking actions and evidence

Append `run: <run-id>` to AI-authored [STATUS] and [HANDOFF] events and checkpoint entries. Include relevant run IDs in implementation and review reports. When an artifact incorporates several runs, identify each contribution separately; do not overwrite the original provenance. A reviewer must record their own run, rather than reuse the implementer's run ID.

When the owner authorizes a transfer between agents, the outgoing agent writes a checkpoint and a handoff event, naming the intended recipient. The incoming agent re-reads the canonical issue state and referenced evidence, starts its own run and records acceptance. A handoff is not an implicit state transition, execution trigger or authorization grant.

```text
[HANDOFF] OFFER | from: <actor/role> | to: <actor/role> | run: <outgoing-run> | evidence: <checkpoint or commit> | next: <action>
[HANDOFF] ACCEPT | from: <actor/role> | to: <actor/role> | run: <incoming-run> | evidence: <offer and checkpoint>
```

Use PAUSED only for an actual voluntary pause as specified in the protocol, not simply because the next actor has not been started. The human owner controls execution and transfers. Avoid simultaneous writers for a single task unless an explicit safe concurrency procedure exists.

## Limitations

This is self-reported operational provenance, not cryptographic attestation of model identity, tool behavior or who actually authored a commit. GitHub may show the same account for several agents. Never infer that two runs used different underlying models just because their clients differ. Unknown values are valid and preferable to guesses. Corrections are append-only and reference the original event.
