# CF-001 — Implementation report

**Scope / Project / Feature:** public demonstration / CommitFellowship / transition-validator
**Issue:** [mattiagiussani/commitfellowship#1](https://github.com/mattiagiussani/commitfellowship/issues/1)
**Report date:** 2026-12-01
**Implementer:** OpenCode, continuing implementer (run CF-001-r03); initial phase by Codex CLI (run CF-001-r02)
**Outcome:** IMPLEMENTED

## Execution provenance

| Run ID | Actor / role | Tool / version | Provider | Model / source | Contribution |
| --- | --- | --- | --- | --- | --- |
| [CF-001-r02](https://github.com/mattiagiussani/commitfellowship/issues/1#issuecomment-7307589680) | codex-cli / initial implementer | Codex CLI 0.171.0 | OpenAI | `gpt-6.2-sol` / runtime-reported | Validator module, initial 5-test suite, checkpoint and handoff offer |
| [CF-001-r03](https://github.com/mattiagiussani/commitfellowship/issues/1#issuecomment-7308537255) | opencode / continuing implementer | OpenCode 2.4.3 | `opencode-go` (harness routing service; upstream inference provider unknown) | `glm-5.3` / runtime-reported | Independent table verification, test coverage extension, this report |

For CF-001-r03, the tool version is the locally verified `opencode --version` output; the provider ID and model ID are as reported by the OpenCode runtime at session start. The resolved backend revision and upstream provider are unknown. Run CF-001-r03 recorded its [HANDOFF] ACCEPT of the [offer](https://github.com/mattiagiussani/commitfellowship/issues/1#issuecomment-7307646306) before any technical change.

## Summary

The initial phase (CF-001-r02) delivered `transition_validator.py` and a 5-test suite. The continuing phase (CF-001-r03) independently re-verified the implementation's transition table against the protocol table in [AGENT_PROTOCOL.md](https://github.com/mattiagiussani/commitfellowship/blob/main/AGENT_PROTOCOL.md), found no defect, and extended the suite from 5 to 9 test methods (105 added lines) with systematic coverage: every ordered pair of canonical states checked against an independently derived expected table, every `(previous, target)` pair for PAUSED resumption, case-sensitivity and unknown-name rejection in every argument position, and pinning that `previous` only gates PAUSED. The full suite passes on Python 3.12.10 and Python 3.11.9. The validator module itself required no change; its public API and behavior are unchanged.

## Analysis and decisions

- **Independent verification first.** The transition table in `transition_validator.py` was compared pair-by-pair with the "States and transitions" table in AGENT_PROTOCOL.md. All ten states match, including PAUSED resuming only to the supplied previous state in {IN_PROGRESS, REVIEW} and DONE having no automatic outgoing edge. No implementation fix was required.
- **Independent expected table.** The new pairwise test derives its expectations from `EXPECTED_DIRECT_TARGETS`, a transcription of the protocol table written independently of the implementation's `_ALLOWED_TARGETS`, so the matrix check is a cross-check rather than a tautology. PAUSED and DONE have empty unconditional target sets there; PAUSED resumption is exercised separately through the `previous` parameter.
- **`previous` semantics pinned.** The specification defines `previous` only for PAUSED. The new test documents that a supplied `previous` neither opens a rejected edge (in particular, no automatic reopening of DONE, per the acceptance criteria) nor closes an ordinary permitted edge. This is an interpretation of unspecified behavior, recorded here for the reviewer.
- **Launcher choice.** On this host the bare `python` command resolves to 3.9.13, below the module's 3.10 minimum, so the suite was run with the `py` launcher selecting 3.12 and 3.11, as the specification allows ("or an equivalent local Python launcher").
- **Minimal diff.** The five original test methods are preserved verbatim; only coverage was added, with no change to the module or the protocol.

## Application changes

- Application repository: `mattiagiussani/commitfellowship`, branch `main` (restricted demo sandbox inside this coordination repository).
- Initial implementation and tests (CF-001-r02): commit [16ecc8bacc12f7c8f878712f85bd64bdfd6768ae](https://github.com/mattiagiussani/commitfellowship/commit/16ecc8bacc12f7c8f878712f85bd64bdfd6768ae) — `examples/multi-agent-pilot/app/transition_validator.py`, `examples/multi-agent-pilot/app/test_transition_validator.py`.
- Test coverage extension (CF-001-r03): commit [afaa795e59aab0dcfa8b0236d96ca2b09e09e3fa](https://github.com/mattiagiussani/commitfellowship/commit/afaa795e59aab0dcfa8b0236d96ca2b09e09e3fa) — `examples/multi-agent-pilot/app/test_transition_validator.py` only.
- No uncommitted changes to the sandbox files at either commit. No protocol files were modified.

## Checks actually performed

| Check | Environment / method | Result | Evidence |
| --- | --- | --- | --- |
| Independent transition-table verification | Manual pair-by-pair comparison of the module table against AGENT_PROTOCOL.md (10 states) | Match; no defect found | This report (CF-001-r03) |
| Full suite, Python 3.12.10 | Windows, `py -3.12 -B -m unittest discover -s examples/multi-agent-pilot/app -v`, from repository root | `Ran 9 tests in 0.001s` / `OK` | Run CF-001-r03; summary posted to issue #1 |
| Full suite, Python 3.11.9 | Windows, `py -3.11 -B -m unittest discover -s examples/multi-agent-pilot/app`, from repository root | `Ran 9 tests in 0.002s` / `OK` | Run CF-001-r03; summary posted to issue #1 |
| Interpreter availability | `py -0p`, `py -3.12 --version`, `py -3.11 --version`, `python --version` | 3.12.10 and 3.11.9 available; bare `python` is 3.9.13; 3.10 not installed | Run CF-001-r03 |
| Diff hygiene | `git diff --cached --check` before committing | Passed | Run CF-001-r03 |

Python 3.10 (the minimum supported version) is not installed on this host and was not exercised. Tests not run on 3.9 because it is below the supported minimum. Pairwise loops use `subTest`, so they are reported as single test methods with per-pair detail on failure.

## Risks and open questions

- Python 3.10 was not available locally; minimum-version behavior is inferred from the 3.11/3.12 results and the module's standard-library-only, 3.10-compatible syntax, not from a 3.10 run.
- The `previous`-gating test pins behavior the specification does not fully define; the reviewer may wish to confirm the interpretation.
- Independent review (Claude Code), consolidation (ChatGPT) and final acceptance (human owner) are still pending; this report does not claim any of them.
- Human effort was not reported for either implementation phase; no effort figures are invented here.

## Checklist

- [x] Acceptance criteria checked (main edges, protocol branches, PAUSED origin matching, unknown/lowercase/self-transition/shortcut/DONE rejection, stdlib unittest suite, launcher equivalent)
- [x] Regression testing documented (original 5 tests preserved and re-run; 9 total)
- [x] No secrets or unauthorized sensitive data published
- [x] Outcome communicated in the tracking issue (IN_PROGRESS -> IMPLEMENTED with run CF-001-r03)

> Workflow transition and review handoff are recorded as append-only comments on issue #1, linked to run CF-001-r03. Do not mark the issue DONE; final validation belongs to the human owner.
