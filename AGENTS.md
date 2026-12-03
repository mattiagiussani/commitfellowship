# Agent instructions — CommitFellowship

This repository is a coordination workspace. It is not necessarily the application repository.

- Do not copy proprietary source code, credentials, tokens, connection strings, restricted data or database exports into the workspace.
- Do not change application repositories or production environments solely because a coordination document mentions them. Use the specific environment and authorization assigned to the task.
- Use the workspace layout `projects/<scope>/<project>/<feature>/{tasks,reports,decisions}/`. A fictional example is `projects/demo/notes-app/export-notes/`.
- Read the feature's task specification. Write the implementation report under `reports/<task-id>-implementation.md` within the same feature. Include a summary, authorized references to changed files and commits, decisions, actual tests and results, risks and open questions.
- Distinguish verified facts from assumptions. Never claim to have performed a check that was not performed.
- Assign stable task IDs in the form `PROJECT-###`.
- Before publishing any artifact, remove sensitive material and verify that it is authorized for the workspace's visibility.

## Execution configuration and shared resources

- Follow [MODEL_SELECTION.md](docs/MODEL_SELECTION.md). Perform minimal preflight for the assigned phase before bulk reading or substantive work. Stop on unresolved mismatch or unknown prescribed fields; request manual correction or human authorization. Do not switch models, escalate or launch subagents autonomously.
- For tasks declaring branding or shared resources, follow [SHARED_ASSETS.md](docs/SHARED_ASSETS.md). Verify the manifest, actual files and publication rights; report their revision and usage.

## Mandatory collaboration rules

- Read [AGENT_PROTOCOL.md](AGENT_PROTOCOL.md) before acting on issues.
- Register the actual client, provider and model for each execution segment according to [AGENT_PROVENANCE.md](AGENT_PROVENANCE.md). Never guess model identity. Link your events and reports to your run ID. Follow the authorized handoff procedure when changing agents.
- Re-read the current issue status, body and recent comments before making changes.
- Record every state transition with a comment and evidence. Do not mark a task DONE without explicit human-owner validation.
- For a voluntary pause, the responsible operator must actually stop or suspend the relevant processes, record a checkpoint, and log the PAUSED state and corresponding pause event. On verified resumption, record the matching end event and restore the previous state. Updating an issue does not control external processes.
- Separate gross elapsed time, documented pause duration, elapsed time excluding pauses, and actual human effort. Record human effort only when reported by the operator who performed it.
- Use [ISSUE_TEMPLATE.md](ISSUE_TEMPLATE.md) and [REPORT_TEMPLATE.md](REPORT_TEMPLATE.md) for new tasks and implementation reports.
- Stop and seek the human owner's guidance if the state, authorization or evidence conflicts with the assigned task.
