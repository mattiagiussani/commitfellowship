# Contributing to CommitFellowship

CommitFellowship is a maintainer-led project. Suggestions, experiments, documentation improvements and code contributions are welcome.

## Discuss and propose

- Use GitHub Issues to report problems or propose scoped improvements.
- Speculative ideas may be proposed for [CAGATE.md](CAGATE.md). A proposal is not an implementation authorization or a roadmap commitment.
- Discuss substantial protocol changes before implementation. Keep changes focused, preserve backward compatibility where practical and explain any proposed breaking changes.
- Submit a pull request with the rationale, affected files, checks actually performed and known limitations. Do not claim tests you did not run.
- For agent-assisted contributions, identify relevant tool/model provenance where available, and take responsibility for reviewing the submitted changes.

## Licensing and origin

Contributions intended for inclusion are submitted under [Apache-2.0](LICENSE), in accordance with section 5 of that license. Only submit material you have the right to contribute. Do not submit confidential employer or customer information, credentials, private conversation logs, or third-party material without the necessary permissions.

### External contributions and direct human commits

Use the [Developer Certificate of Origin (DCO), version 1.1](https://developercertificate.org/) to certify the origin of each external contributed commit and each direct human-authored commit. Sign off with your own name and email:

```sh
git commit -s -m "Describe your change"
```

Sign-off is a declaration of origin, not a cryptographic signature. External contributors remain responsible for their submissions, including AI-assisted changes. An external contribution does not qualify for the maintainer-managed exception below merely because AI was used.

### Maintainer-managed agent work

For work performed by authorized AI agents under the maintainer's supervision in this repository, individual agent commits may remain unsigned. Preserve the protocol's run provenance, review evidence and commit history. Before merging a pull request, the responsible human maintainer must personally record a public origin attestation in the pull request discussion, identifying the reviewed head SHA and confirming that they have the right to submit the included material under Apache-2.0.

A single attestation covers the specified reviewed revision, including its maintainer-managed agent contributions. If that revision changes, the maintainer must verify and renew the attestation for the new head before merging. This is a project-specific alternative to per-commit DCO sign-off for this category; it does not add DCO trailers to existing commits or constitute cryptographic verification. Do not generate sign-offs or origin attestations on another person's behalf. Technical approval alone is not origin certification.

Use pull requests for future maintainer-managed agent contributions. If an exceptional direct maintenance change is authorized, the maintainer must personally attest to its origin, identifying the relevant commit, before including it in a release.

### Transitional history

The original DCO policy was introduced during development of the first public draft. Existing maintainer-managed commits need not be rewritten or retrospectively signed off individually. Before accepting PR #3 under this revised policy, the maintainer must personally attest to the final PR revision; before the first release, the maintainer must also confirm the origin and publication rights of the existing public main history. This does not certify external contributors' work or waive applicable third-party rights.

DCO and origin-attestation review are manual for now; no automated enforcement is implied. The maintainer decides whether a contribution is accepted. A pull request does not authorize deployment or execution on another person's machine.
