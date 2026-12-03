# Quickstart

## Prepare a workspace

1. Create a GitHub repository with appropriate visibility. Public workspaces must contain only material authorized for public release.
2. Copy the protocol documents and templates (subject to applicable licensing terms). Enable Issues.
3. Configure the status labels listed in [the protocol](../AGENT_PROTOCOL.md), or explicitly use the issue-body status fallback.
4. Assign a human owner, coordinator, implementer and reviewer. Define authorized application repositories and permissions.
5. Give each agent access to the coordination repository and the minimum application access it needs. Authenticate locally; never place credentials in prompts or shared documents.

## Start a task

The coordinator creates a task specification, tracking issue and acceptance criteria. The human owner authorizes the work and identifies who may claim it. The coordinator specifies recommended execution configuration per phase; the operator selects it before launch. Agents perform minimal [preflight](MODEL_SELECTION.md) before reading bulk evidence or claiming the work, then register actual runtime provenance. For document and design tasks, authorized [shared assets](SHARED_ASSETS.md) can be declared by brand slug.

A generic session bootstrap prompt is available in [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md). It deliberately avoids dependence on a particular CLI flag or provider.

## Change agents or models

The outgoing agent publishes a checkpoint and a handoff offer. The human owner starts the next tool after the previous writer has stopped. The incoming agent reloads the remote repository state, reads the evidence, performs a fresh preflight, registers a new run and accepts the handoff. Do not copy entire chat transcripts or rely on undocumented local changes.

A model or tool change does not automatically change the issue status. A genuine voluntary pause uses the separate PAUSED procedure.

## Finish

Publish a report with actual tests, run IDs and application commit references. A reviewer records an independent review and its evidence. Only the human owner can authorize DONE; deployment is separately authorized.

## Try it

Run the [multi-agent pilot](../examples/multi-agent-pilot/README.md) using fresh sessions and different tools. It is an experiment, not a claim that the integrations have already been validated.
