# CommitFellowship

*Many agents. One mission. A shared history.*

CommitFellowship is a Git-native protocol for persistent, asynchronous, human-governed AI agent collaboration.

And, for the geeks among us: *One Git to orchestrate them all.*

## What it is

A lightweight coordination protocol, not an orchestration engine. Agents exchange task specifications, decisions, checkpoints, implementation reports and review outcomes through a shared workspace. Git provides versioned documents; GitHub Issues provide task state, discussion and an audit trail.

Agents do not have to run simultaneously or use the same model, provider or local environment. A new session can recover relevant context from the workspace. The initial workflow uses a human owner, a coordinator, an implementer and a reviewer. These are roles, not specific products.

## Repository boundaries

The coordination workspace can be separate from application repositories. It contains only authorized, minimized coordination material. Application source code, secrets, restricted data and production access remain in their designated environments.

```text
projects/
└── demo/
    └── notes-app/
        └── export-notes/
            ├── tasks/
            ├── reports/
            └── decisions/
```

Create directories as their documents are needed. This example is fictional.

## Typical workflow

1. The coordinator prepares the task, acceptance criteria and tracking issue.
2. The implementer reads the protocol, issue and task specification, claims the work, implements it in the authorized application workspace and runs tests.
3. The implementer publishes a sanitized report and records the implementation outcome.
4. The reviewer examines the report and, when authorized and available, the relevant diff and evidence.
5. The human owner validates the outcome and authorizes closure. Production deployment requires separate explicit authorization.

```text
READY -> IN_PROGRESS -> IMPLEMENTED -> REVIEW -> REVIEWED -> DONE
```

The protocol also supports pauses, blockers, feedback requests and review iterations.

## Model selection and shared resources

The 0.1.1 draft adds two optional coordination conventions:

- [Model selection and resource governance](docs/MODEL_SELECTION.md): phase-specific recommendations, editable model catalog, qualitative resource profiles and manual preflight. The operator retains control over configuration, exceptions and escalation.
- [Shared asset management](docs/SHARED_ASSETS.md): canonical, versioned resources with manifests, integrity checks and visibility-aware publication rights.

Preflight is a procedural safeguard, not automatic model switching or a technical spending limit. Shared resources are optional and must be authorized for the workspace.

## Getting started

Use these documents as the starting configuration of a coordination workspace. Choose its visibility according to the information you are authorized to share.

- [AGENTS.md](AGENTS.md): operational instructions for participating agents.
- [AGENT_PROTOCOL.md](AGENT_PROTOCOL.md): state transitions, handoffs, evidence, approval gates and activity accounting.
- [AGENT_PROVENANCE.md](AGENT_PROVENANCE.md): per-run tool and model identity, evidence correlation and cross-agent handoffs.
- [ISSUE_TEMPLATE.md](ISSUE_TEMPLATE.md): tracking issue template.
- [REPORT_TEMPLATE.md](REPORT_TEMPLATE.md): implementation report template.
- [CHANGELOG.md](CHANGELOG.md): documentation revisions.

Create the status labels described in the protocol, or use the documented issue-body fallback. Define the human owner and role assignments for each task. Give agents access only to the repositories and environments they actually need. Show the phase's recommended configuration to the operator before launching an agent. Instruct participating agents to perform preflight, read the protocol and their assigned issue before substantive work.

## Multi-tool collaboration

The protocol records actual client, provider and model information per run, rather than assigning a fixed model to each role. Tool changes and model changes are explicit handoffs or new execution segments. Provenance is self-reported, not cryptographic attestation.

See [the quickstart](docs/QUICKSTART.md) and [the multi-agent pilot](examples/multi-agent-pilot/README.md) for the first cross-client experiment.

## First Fellowship: completed pilot

On December 1, 2026, the protocol completed its first documented cross-client pilot: ChatGPT (GPT-6.2) coordinated, Codex CLI (gpt-6.2-sol) implemented a small Python state-transition validator, OpenCode (glm-5.3 through OpenCode Go) extended the tests, and Claude Code (claude-opus-5-5) independently reviewed the result. ChatGPT consolidated the evidence and the human owner approved closure.

The agents recorded their runs, handoffs, commits and workflow transitions in GitHub without requiring a dedicated orchestration server or changes to the protocol during the CLI phases. The 9-test suite passed on Python 3.11 and 3.12 according to the agent reports; Python 3.10 was not executed. Model identifiers are runtime-reported, not independently attested.

- [Completed tracking issue — CF-001](https://github.com/mattiagiussani/commitfellowship/issues/1)
- [Pilot walkthrough and actual results](examples/multi-agent-pilot/README.md)
- [Consolidated evidence and limitations](projects/demo/commitfellowship/transition-validator/reports/CF-001-consolidation.md)

This is evidence of sequential, human-started collaboration, not autonomous scheduling or concurrent orchestration.

## Roadmap

The next proposed milestone is parallel collaboration across isolated tasks and branches, followed by optional automated agent dispatch. See [TODO.md](TODO.md) for the planning backlog and the next proposed experiment, **The Fellowship Splits**.

## Scope and limitations

The current draft specifies a human-supervised GitHub workflow. Other platforms and agent integrations are possible extensions, not certified implementations. It requires no dedicated orchestration server, but it does require suitable repository access and agents or operators able to read and update the workspace.

A state change does not launch, stop or resume an external agent. The protocol is not a security sandbox, a concurrency lock or a substitute for human authorization. Review evidence is limited to the artifacts actually inspected.

**Project status:** 0.1.1-draft (documentation revision, not a formal release). Licensing terms have not yet been established; public visibility alone does not grant an open-source license.
