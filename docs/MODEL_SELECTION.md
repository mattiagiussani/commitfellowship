# Model selection and resource governance

The coordinator recommends a configuration appropriate to each phase. The human operator selects it before starting the client. Recommendations are not runtime provenance, performance benchmarks, or spending limits.

## Execution contract

Use a phase-specific block in the canonical task specification:

```yaml
execution:
  client: example-cli
  provider: example-provider
  recommended_model: example-model
  reasoning_effort: medium
  resource_profile: balanced
  mismatch_policy: require_confirmation
  automatic_escalation: false
```

All identifiers above are fictional. Use exact locally supported aliases. Provider may be a routing service; do not infer its upstream provider. Reasoning effort is client-specific, and may be null when not prescribed. Null is not unlimited effort. Profiles are qualitative; see [PROFILES.yaml](../shared/execution/PROFILES.yaml). The [model catalog](../shared/execution/MODELS.yaml) is customizable. A coordinator may recommend an uncataloged model or explicitly explain why no recommendation is available. Do not inherit implementation recommendations into review. The canonical specification prevails over the issue summary; resolve inconsistencies before proceeding.

## Manual preflight

1. Before launching, show the operator the recommended client, provider, model, effort and profile. The operator selects these manually.
2. The agent reads only the minimum bootstrap instructions, issue and phase execution block before substantive work. Do not read bulk evidence, run application commands or launch subagents before preflight passes.
3. Compare prescribed fields with observed values and record sources: runtime-reported, operator-reported, configured, or unknown. Configuration alone is not evidence of runtime execution. Accept explicit operator confirmation for the current session when runtime data are unavailable; do not infer observed values from recommendations. An unprescribed effort does not block execution.
4. Report MATCH when prescribed fields agree with verified or explicitly operator-confirmed values; distinguish those sources. MISMATCH or UNVERIFIED requires manual correction or explicit human authorization. An authorized exception is OVERRIDE, with its source and scope recorded, not MATCH. LEGACY applies when no execution block exists; report its absence without blocking existing tasks.
5. On unresolved mismatch or uncertainty, stop before substantive work or claiming the issue. Do not advance an active task on resumption either. No new workflow state is introduced. After correction, repeat preflight. No automatic model switching, escalation, fallback or unauthorized subagent launch.
6. After MATCH, OVERRIDE or LEGACY, register the new RUN and correlate PREFLIGHT before substantive execution and normal state transitions. A stopped attempt may be recorded without an operational RUN, using run: not-started, if authorized to write the issue.

```text
[PREFLIGHT] task: <task-id> | phase: <phase> | run: <run-id or not-started>
expected: client=<...> provider=<...> model=<...> effort=<...> profile=<...>
observed: client=<...> provider=<...> model=<...> effort=<...>
sources: client=<...> provider=<...> model=<...> effort=<...>
result: MATCH|MISMATCH|UNVERIFIED|OVERRIDE|LEGACY
decision: <proceed, manual switch, confirmation or scoped human exception>
```

Events are append-only. Reference the specification revision; record actual effort and reasoning_effort_source in the RUN, using unknown when unavailable. Changes to client, provider, model or selected effort require a fresh preflight and RUN. If quota runs out or a stronger model is needed, checkpoint and request authorization. Record measured usage only when available, separately from human effort.

## Limits and compatibility

This is a procedural gate, not a technical token or cost ceiling. Bootstrap consumes resources; clients may not expose runtime identity or effort. No automatic dispatcher, client adapter, budget enforcement or fallback is implemented. Existing records remain unchanged. Future automation may interpret the same contract before launching a process, with native client mappings, verified configuration, explicit approvals and actual resource limits.
