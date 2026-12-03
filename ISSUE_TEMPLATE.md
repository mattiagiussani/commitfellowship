# Issue template — agent collaboration and activity accounting

**Task ID:** <PROJECT-###>  
**Scope:** <workspace or organization>  
**Project:** <project>  
**Feature:** <feature>  
**Workflow status:** READY  
**Type:** feature | bug | maintenance | analysis  
**Priority:** low | medium | high  
**Human owner:** <name or role>  
**Implementation:** <assigned agent or operator>  
**Review:** <assigned reviewer>  
**Application repository:** <authorized reference>  
**Specification:** <relative link to task document>

## Objective and scope

<short description>

## Acceptance criteria

- [ ] <criterion>

## Agent assignment and provenance

- Planned coordinator / implementer / reviewer: <roles and actors>
- Authorized handoff sequence (if any): <sequence>
- Actual tool, provider and model: recorded per run in issue comments; planned selections are not evidence of execution.

## Execution recommendation (per phase)

See [model selection](docs/MODEL_SELECTION.md). Include the following block in the canonical task specification, replacing fictional example identifiers with verified local aliases. Explain an absent recommendation.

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

Record actual configuration and preflight separately in issue events. Optionally declare `branding: example-brand` for authorized shared resources; see [shared assets](docs/SHARED_ASSETS.md).

## References and deliverables

- Task: <link>
- Report: <link when available>
- Application commit: <authorized reference when available>

## Activity accounting

- **Initial estimate (human-hours):** to be defined
- **Gross elapsed time (issue creation to DONE):** calculate at closure
- **Documented PAUSED intervals:** none recorded yet
- **Elapsed time excluding pauses:** calculate at closure (not human-hours)
- **Verified actual human effort (human-hours):** not yet recorded
- **Reportable/billable status:** to be verified
- **Activity category:** to be defined
- **Reporting period:** to be defined

Record human effort using append-only `[TIME]` comments. Record pauses using paired `[PAUSE] START` and `[PAUSE] END` events and the corresponding `[STATUS]` transitions, as defined in the protocol. Missing effort records do not imply zero effort. A pause entry does not itself stop an external process.

## Risks and constraints

- No production deployment without explicit authorization.
- Do not publish information that is not authorized for this workspace.
