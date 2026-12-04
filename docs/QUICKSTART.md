# Quickstart

## Prepare a workspace

1. Create a GitHub repository with appropriate visibility. Public workspaces must contain only material authorized for public release.
2. Copy the protocol documents and templates (subject to applicable licensing terms). Enable Issues.
3. Configure the status labels listed in [the protocol](../AGENT_PROTOCOL.md), or explicitly use the issue-body status fallback.
4. Assign a human owner, coordinator, implementer and reviewer. Define authorized application repositories and permissions.
5. Give each agent access to the coordination repository and the minimum application access it needs. Authenticate locally; never place credentials in prompts or shared documents.

## Start a task

The coordinator creates a task specification, tracking issue and acceptance criteria. The human owner authorizes the work and identifies who may claim it. For each AI phase, the coordinator specifies the recommended configuration or explains why it is not prescribed. The operator checks the selection before startup; the agent performs the minimal [preflight](MODEL_SELECTION.md) before substantive work and records actual runtime provenance separately. Resolve a mismatch or unknown required value through manual selection or explicit authorization.

A generic session bootstrap prompt is available in [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md). It deliberately avoids dependence on a particular CLI flag or provider.

## Use shared resources

Declare an optional brand identifier, such as `branding: example-brand`, in the task specification. Follow [shared asset management](SHARED_ASSETS.md) and check the canonical manifest, file integrity and publication rights. The example is fictional and intentionally contains no usable graphics.

## Change agents or models

The outgoing agent publishes a checkpoint and a handoff offer. The human owner starts the next tool after the previous writer has stopped. The incoming agent checks the assignment and remote issue state, performs a new preflight, and registers a new run. They read the supporting evidence before accepting the handoff. Do not copy entire chat transcripts or rely on undocumented local changes.

A model or tool change does not automatically change the issue status. A genuine voluntary pause uses the separate PAUSED procedure.

## Finish

Publish a report with actual tests, run IDs and application commit references. A reviewer records an independent review and its evidence. Only the human owner can authorize DONE; deployment is separately authorized.

## Try it

Run the [multi-agent pilot](../examples/multi-agent-pilot/README.md) using fresh sessions and different tools. It is an experiment, not a claim that the integrations have already been validated.
