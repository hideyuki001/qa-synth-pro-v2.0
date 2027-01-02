# QA Synth Pro v2.0.1 — official release

Published January 2, 2027. [Official Release and verified assets](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/tag/v2.0.1). Start with [START.txt](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt) or [full release ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip).
The existing public RC2 is unchanged. This release adds a package/CLI, a prompt-first copyable translation workflow, and a separate human-readable report with UTF-8 output. Existing review records and the published verdict/exit-code contract are retained.
Distribution verification uses the exact committed source archive, already-present build tooling and a clean virtual environment, without network dependency resolution. A portable wheel is built and verified on Linux, and the same-run artifact is then verified and installed on Windows/macOS using a separate SHA-256 output and source-byte comparison. Consult the actual workflow run for results. A supplied trusted wheel can also be verified locally without building it on that OS. Actual platform results must be read from the associated CI run; no guarantee of all OS/Python versions is made.
The package does not generate translations or certify semantic correctness. AI quality depends on the chosen host and the input. Human review is required, especially for specialist or uncertain documents.
See INSTALL.md, FORMAT.md, LIMITS.md, CHANGELOG.md and SECURITY.md. Future releases, merges and publication continue to require owner approval.

Agent integration: AGENTS.md, an interchange JSON schema with nine required fields, and a machine-readable CLI contract document the existing boundary.

First-response workflow: full improved translation first, including safe provisional text for HOLD; explicit partial/no-output cases when a safe complete draft is impossible. Optional HOLD-only JSON extension preserves existing records/exit codes; the checker never generates wording or approves delivery.

## User-facing improvements
The visible first heading identifies the improved or provisional translation in the explanation language. One copyable full text block retains paragraph structure; any incomplete output must be labeled partial. Draft assessment and candidate readiness are separate, and HOLD is never approval. For local record reports, --report-language en/ja/zh-Hans/zh-Hant localizes heading labels only, not supplied reviewer text or machine states.

## Recommended distribution
For ordinary review use QA-Synth-Pro-START.txt or quick-review.md with an approved AI host. The versioned source ZIP includes START-HERE.md, original synthetic examples and optional checker; wheel is optional for offline record checking. No paid API required by the prompt. Older public RC2 and legacy records remain reference/compatible. No model weights or AI service are bundled.

## Validation scope
The owner reported good practical results with the preceding candidate; this version incorporates the reported heading/readability issues. Synthetic technical/patent EN/ZH→JA checks and a same-family recipient role are not independent external human evidence or a general translation accuracy guarantee. The owner approved v2.0.1, merge and formal publication. [Integration CI](https://github.com/hideyuki001/qa-synth-pro-v2.0/actions/runs/53251735594) passed 69/69 source and ZIP tests on all three OS, identical-wheel installation and eight sample parity. The tag points to commit `8abeeae02fcfe56458a30b8f0def9fd3951175da` with the verified candidate tree; all six published assets were retrieved and matched byte for byte. The original tag and assets remain unchanged. This online note corrects historical preparation-state wording.
