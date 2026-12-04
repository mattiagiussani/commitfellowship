# Model selection and resource governance

CommitFellowship recommends a configuration appropriate to each phase, rather than automatically using the most powerful available model. The coordinator recommends; the human owner or authorized operator selects the client configuration before startup and controls any exception. This convention is provider-neutral.

## Execution recommendation

Include an `execution` block in the canonical task specification for each AI phase. The following identifiers are illustrative; replace them with aliases actually available in the chosen client.

```yaml
execution:
  client: example-cli
  provider: example-router
  recommended_model: example-balanced
  reasoning_effort: medium
  resource_profile: balanced
  mismatch_policy: require_confirmation
  automatic_escalation: false
```

- `client` and `provider`: recommended client and inference provider or routing service. An upstream provider is not necessarily known.
- `recommended_model`: exact recommended identifier or alias, not evidence of actual execution.
- `reasoning_effort`: client-native value, or null when unspecified or unsupported. Do not assume that effort levels are equivalent between clients. Null is not a verified or unlimited effort setting.
- `resource_profile`: economy, balanced, premium or unclassified. See [profiles](../shared/execution/PROFILES.yaml).
- `mismatch_policy`: require_confirmation (default and only active policy in this draft).
- `automatic_escalation`: false (the only active setting in this draft).

Use separate recommendations for implementation, review and other phases as appropriate. Do not inherit the implementer's configuration implicitly. If an appropriate configuration is not known, document that limitation and defer selection to the operator. Task specifications take precedence over summaries in issues or prompts; resolve conflicting instructions before proceeding. A model catalog is optional and editable: see [catalog](../shared/execution/MODELS.yaml). Its entries are recommendations or historical observations, not live model availability or performance guarantees.

## Manual preflight

1. **Before starting a client:** the coordinator presents the recommended client, provider, model, effort and resource profile in plain language. The operator selects and checks the actual configuration before submitting the prompt.
2. **Minimal bootstrap:** read the agent instructions, protocol, this convention, issue and the execution block for the assigned phase. Do not load large source trees, reports or attachments, start application work or spawn subagents before preflight is resolved. Even this minimal check consumes tokens.
3. Identify the observed configuration and sources. Use runtime-reported, operator-reported, configured or unknown. A configured value is not proof of the resolved backend. An explicit operator statement about the current session can establish an operator-reported selection. Do not infer actual configuration from the recommendation. Report effort when known, even if not prescribed.
4. Compare prescribed fields, not free-form product descriptions. If a known value differs, report MISMATCH. If a required value cannot be verified or explicitly confirmed by the operator, report UNVERIFIED. Request manual selection or explicit human authorization to proceed despite the discrepancy or uncertainty. Do not treat configured-only values as runtime verification; known runtime information takes precedence. An unspecified effort does not itself block execution.
5. On a confirmed match, record MATCH, indicating whether evidence was runtime-reported or operator-reported. A human-authorized exception is OVERRIDE, not MATCH; record the approving human, scope, reason and authorization reference for the current phase and session. If the task has no execution recommendation, report LEGACY and follow the existing workflow. Do not invent a recommendation for historical tasks.
6. Until the preflight is resolved, do not claim or advance the task, start substantive work or launch other agents. For a resumed task, respect the existing pause, blocker and handoff rules. After MATCH, OVERRIDE or LEGACY, register the new RUN and correlate the preflight event before substantive work and any applicable claim transition.

The operator controls model switches, fallback and escalation. If the selected configuration changes, repeat preflight and register a new run. If quota is exhausted or a different model is needed, record an appropriate checkpoint and ask for an authorized alternative. Do not launch subagents or change model, provider or reasoning effort autonomously.

## Event format

```text
[PREFLIGHT] task: <task-id> | phase: <phase> | run: <run-id or not-started>
expected: client=<...> provider=<...> model=<...> effort=<...> profile=<...>
observed: client=<...> provider=<...> model=<...> effort=<...>
sources: client=<...> provider=<...> model=<...> effort=<...>
result: MATCH|MISMATCH|UNVERIFIED|OVERRIDE|LEGACY
decision: <proceed, requested switch or human authorization reference>
```

The events are append-only by convention. A stopped preflight may be recorded with `run: not-started` if publication is authorized; it does not represent an operational claim. Record recommended and observed configuration separately, including the recommendation's version or reference. Use `reasoning_effort_source` for the observed effort; use unknown for unavailable values.

| Scenario | Expected procedure |
| --- | --- |
| Required values match, with identified evidence | MATCH; start the run |
| Premium configuration observed instead of the prescribed balanced model | MISMATCH; stop before substantive work |
| Required model or effort is not exposed and not confirmed | UNVERIFIED; request operator confirmation |
| Human owner expressly accepts a mismatch | OVERRIDE; record the reason and reference |
| Effort is null and all other prescribed fields match | MATCH; report actual effort or unknown |
| Existing task has no execution block | LEGACY; retain compatibility |
| Model, client, provider or effort changes mid-task | New preflight and RUN; retain historical records |

## Scope and limitations

This is a procedural check, not a technical token or cost limit, a security boundary or automatic model selector. A noncompliant agent or a client that hides configuration can defeat the check. Catalog profiles do not establish prices, quotas or quality. Do not publish private diagnostics, credentials, billing identifiers or account information.

A future optional dispatcher could resolve client-native aliases, select models before process startup, verify actual configuration, apply authorized budget and fallback policies and collect attributable usage. No dispatcher, technical enforcement or client adapter is implemented by this convention. Existing states and historical run records remain unchanged.
