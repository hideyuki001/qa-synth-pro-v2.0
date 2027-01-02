# 2.0.1rc4 — development candidate, not a formal release
The existing public RC2 is unchanged. This candidate adds a package/CLI, a prompt-first copyable translation workflow, and a separate human-readable report with UTF-8 output. Existing review records and the published verdict/exit-code contract are retained.
Distribution verification uses the exact committed source archive, already-present build tooling and a clean virtual environment, without network dependency resolution. A portable wheel is built and verified on Linux, and the same-run artifact is then verified and installed on Windows/macOS using a separate SHA-256 output and source-byte comparison. Consult the actual workflow run for results. A supplied trusted wheel can also be verified locally without building it on that OS. Actual platform results must be read from the associated CI run; no guarantee of all OS/Python versions is made.
The package does not generate translations or certify semantic correctness. AI quality depends on the chosen host and the input. Human review is required, especially for specialist or uncertain documents.
See INSTALL.md, FORMAT.md, LIMITS.md, CHANGELOG.md and SECURITY.md. Release, merge and publication require owner approval.

Agent integration: AGENTS.md, an interchange JSON schema with nine required fields, and a machine-readable CLI contract document the existing boundary.

First-response workflow: full improved translation first, including safe provisional text for HOLD; explicit partial/no-output cases when a safe complete draft is impossible. Optional HOLD-only JSON extension preserves existing records/exit codes; the checker never generates wording or approves delivery.
