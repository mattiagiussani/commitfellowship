# Changelog

## 0.1.1 — First public release baseline

Release prepared on 2026-12-04. Publication status and date are recorded by GitHub Releases. This is the first intended formal release, incorporating the original 0.1.0 development draft and the reviewed 0.1.1 documentation.

### Included

- Git-native coordination with ten workflow states, evidence-linked transitions, run provenance, checkpoints and human approval.
- Sequential handoffs between independently started AI clients, demonstrated in CF-001.
- Phase-specific execution recommendations, editable model catalog and qualitative resource profiles.
- Manual preflight, explicit scoped human overrides, separate actual runtime provenance and legacy compatibility.
- Shared asset discovery, manifests, integrity checks and publication constraints, with a fictional pending-import example.
- Updated templates, bootstrap and quickstart.
- Apache-2.0 licensing and maintainer-led contribution policy: per-commit DCO for external contributions and direct human commits, revision-specific human origin attestation for maintainer-managed AI work.

### Validation

- [CF-001](https://github.com/mattiagiussani/commitfellowship/issues/1): completed sequential cross-client pilot (ChatGPT, Codex CLI, OpenCode, Claude Code).
- [CF-002](https://github.com/mattiagiussani/commitfellowship/issues/2): documentation consolidation, independent review, human acceptance and [merged PR #3](https://github.com/mattiagiussani/commitfellowship/pull/3).
- The ten-state machine and historical pilot are unchanged. The nine-test regression suite passed on Python 3.11.9 and 3.12.10 in the consolidation and review runs. Review reported 57 relative links checked with no broken targets; YAML/JSON examples parsed successfully.
- Live MATCH preflight demonstrated in Codex and OpenCode runs. Runtime/model provenance is self-reported, not independently attested.

### Limits

- Agents are started by human operators. No automatic dispatch, safe concurrent task execution, native session restoration or technical budget enforcement is implemented.
- Python 3.10, live negative preflight and override cases, real shared asset retrieval, actual pause/resume and parallel orchestration remain future validation work.
- The protocol is a coordination convention, not a security boundary or orchestration runtime.
- See [TODO.md](TODO.md) and [CAGATE.md](CAGATE.md) for future work and speculative ideas.

## Development history

### 0.1.1-draft — 2026-12-03 to 2026-12-04

- Introduced model selection, manual preflight, resource profiles and shared asset conventions.
- Reconciled divergent branches and independently reviewed CF-002.
- Adopted Apache-2.0 and clarified the contribution policy before merging.

### 0.1.0-draft

- Initial Git-native collaboration protocol, state machine, run provenance and handoffs.
- Documented sequential cross-client pilot CF-001.
