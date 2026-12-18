# CAGATE.md — **C**ollaborative **A**gent **G**overnance **A**nd **T**echnology **E**xploration

*Not every thought needs a task. Some just need a place to live.*

An informal parking lot for ideas, experiments and half-baked architectural thoughts. Unlike [TODO.md](TODO.md), this document is not a roadmap or a commitment. Nothing here authorizes implementation, changes the protocol or promises a release. Ideas can be refined, discarded or promoted to the TODO by the human owner.

## Fellowship Terminal — One terminal to rule them all

**Status:** raw idea — 2026-12-04.

What if an operator could reopen the exact native agent session associated with a GitHub issue, rather than starting a fresh conversation or manually searching session history?

### Possible approach

- Distinguish shared task context (GitHub issues, specifications, reports and checkpoints) from individual agent context (native CLI conversation history).
- Introduce an optional local session registry mapping a logical session reference to the task, run history, client, native session ID, host and working directory/worktree. Multiple runs may belong to one session; a run is not a session or a process.
- Explore native session discovery, capture and resume mechanisms in Codex CLI, Claude Code and OpenCode. Verify capabilities against actual installed versions before choosing adapters.
- Explore a lightweight local dispatcher that observes authorized GitHub issue events through polling or webhooks and opens a dedicated Windows Terminal tab in the appropriate directory, starting or resuming the selected client. Windows Terminal is one possible UI, not a protocol dependency.
- Start with operator confirmation: open or restore a session, then prepare a prompt; autonomous execution would be a later, separate decision.

### Questions worth exploring

- Is the session still active, stopped, unavailable, or already resumed elsewhere? Can native hooks/events reliably distinguish these cases?
- How should session references survive a host change, missing history, model change or stale workspace?
- Can a local registry (possibly SQLite) retain native identifiers without exposing them in public GitHub comments? What is the minimum safe shared reference?
- How should the dispatcher deduplicate events, verify authorization and current issue state, enforce preflight, and prevent arbitrary commands from being triggered by issue content?
- Would a local user-session process (for example a small .NET worker) be enough for the first experiment?

No native session IDs, local paths, credentials or conversation logs belong in this public idea file. GitHub remains the shared source of task context; native session restoration is optional and cannot replace checkpoints, fresh state verification, model preflight or human approval.

This is a concept only. No commands, hooks, adapters or terminal integration have been tested as part of this idea.

## Fellowship Dashboard — One dashboard to see them all

**Status:** raw idea — 2026-12-11.

What if the shared GitHub workspace could also provide a lightweight, read-only view of the entire Fellowship's workload? After a day of parallel work across multiple projects and agents, simply counting closed issues does not tell the whole story.

### Possible approach

- Read GitHub issues across explicitly selected repositories and distinguish GitHub's native state (open or closed) from CommitFellowship's canonical workflow status. Resolve the status label first, with the issue-body field as the documented fallback.
- Show a compact overview of total issues, open/closed counts, completion ratio, workflow distribution and recent closures.
- Group issues by project or feature, with stacked progress bars and filters for active, completed and waiting work. Link each item to its source issue.
- Cross-check state against status. Flag open issues marked DONE, closed issues not marked DONE, missing or conflicting workflow statuses and other protocol inconsistencies rather than silently correcting them.
- Highlight work awaiting human review or final approval, external feedback and blocked tasks. Provide a drill-down to the evidence and checkpoints already recorded in GitHub.
- Explore a CLI summary, a generated Markdown report or a small interactive dashboard before committing to a particular UI or stack.

### Questions worth exploring

- Can we obtain a complete, paginated inventory while respecting GitHub permissions, API limits and the user's chosen repository scope?
- How should legacy issues, conflicting labels, missing metadata and reopened issues be represented?
- Can the dashboard distinguish work completed today from work merely closed today, without inferring effort from elapsed calendar time or issue counts?
- How should project grouping and status resolution work across different repository conventions?
- Could the same view help an operator identify administrative backlog before starting new work, without turning a review candidate into an automatic approval?

Issue counts are coordination metrics, not measures of productivity, cost, code quality or hours worked. A REVIEWED issue is not DONE until the human owner authorizes closure. The initial experiment should be read-only; any write action would require separate authorization and normal protocol transitions.

Keep private repository data, customer names, issue contents and credentials out of public reports and telemetry. This is a concept only; no dashboard, collector or reconciliation logic has been implemented or tested as part of this idea.


## Fellowship Fuel Gauge — Token accounting per run

**Status:** raw idea — 2026-12-18.

When multiple agents run concurrently, an account-level usage dashboard makes it difficult to attribute resource consumption to individual tasks, models or failed attempts. Could a deterministic local collector provide a useful per-run fuel gauge without using an LLM?

### Possible approach

- Explore native usage telemetry, starting with Codex CLI session JSONL token-count events; verify actual schemas and counter semantics against installed versions before adding adapters for other clients.
- Associate local session identifiers and run boundaries with task, run, client, model and reasoning effort through the optional session registry. Account for multiple runs within a session, resumptions, compaction, concurrent sessions and model changes.
- Calculate deltas from cumulative counters without double-counting; distinguish uncached input, cached input, output and reasoning tokens, avoiding duplicate accounting when a field is already included in another total.
- Keep observed token metrics separate from estimated credits using a versioned rate card with provider, model, speed and effective date. Do not represent estimates as official subscription quota usage.
- Compare resource consumption per completed task, including unsuccessful runs, and integrate aggregates into the proposed Fellowship Dashboard if useful.

Keep collection local and read-only; publish only explicitly approved aggregates. Never export conversation content, raw session logs, credentials or native session IDs. Missing or ambiguous telemetry should be marked unknown rather than inferred. No collector, pricing adapter or telemetry mapping has been implemented or tested for this idea.

---

*Ideas are cheap. Implementations need evidence.*
