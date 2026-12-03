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

## Recommended execution and assets

- Phase: <implementation, review, or other assigned phase>
- Recommended configuration: <link to canonical execution block; explain if not specified>
- Preflight and any override: <event reference when available>
- Branding or shared assets: <optional brand identifier or authorized canonical reference>

Include a separate execution block for each AI phase in the task specification, replacing these fictional example values:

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

See [model selection](docs/MODEL_SELECTION.md) and [shared assets](docs/SHARED_ASSETS.md). Recommendations do not establish actual execution or authorization.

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
