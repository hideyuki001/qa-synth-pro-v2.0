# QA Synth Pro · 2.0.1 development candidate

**[Start here (English / 日本語)](START-HERE.md)** · [Open current review prompt](quick-review.md) · [Download development candidate ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/dot/qa-synth-stable.zip)

[Historical public RC2 ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip) · [Fork](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)

This is the tested candidate for the planned v2.0.1 release, not a formal release yet. For this candidate, the development ZIP and quick-review prompt above are recommended; the old RC2 is retained only for compatibility/reference. After explicit approval, use the versioned GitHub Release asset rather than a moving branch. The historical RC2 is a different build. To use this candidate in a fork, include non-default branches and switch to dot/qa-synth-stable.

[Japanese guide](README.ja.md) · [Checklist](review.md) · [Record format](FORMAT.md) · [Migration](CHANGELOG.md)

Check short English or Chinese → Japanese translations with a human reviewer. Optional local software compares a review record to your input and checks the quoted passages. It does not generate translations or decide whether a repair is correct.

## Quick start: Review and improve
For anyone who needs to check Japanese translations (including non-Japanese-speaking users), open [quick-review.md](quick-review.md) in [Raw form](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/dot/qa-synth-stable/quick-review.md), give the prompt to an approved AI you already use, and paste the original and draft together. Context is optional. The AI returns a visible localized “Improved translation” (or “Provisional improved translation”) heading, then the entire copyable Japanese candidate **first**, then assessment, mandatory fixes, optional suggestions, clarification, recheck and delivery readiness. On HOLD it supplies a safe full provisional translation where possible, or clearly identified partial text; no approval is implied. No JSON or programming is needed. Use the same chat for future reviews; no paid API is required by this prompt. The host, not this repository, supplies semantic evaluation. Never send confidential content to an unapproved AI. A HOLD has no finalized candidate.

Example input (invented):

> Source: Save the file only after approval.
> Draft: 承認前にファイルを保存してください。

Example final candidate (illustrative, not delivery approval):

> 承認後に限り、ファイルを保存してください。

For a local human-readable report from a **previously generated** review record with its original input, run `python3 check.py examples/refine.json --input examples/original.json --human-report`. This renders safely selected wording and the reported reasons; it does not generate or independently verify meaning. Optional refinements are not automatically applied. High risk, HOLD or requested human adjudication cannot produce finalized wording. A HOLD record can include supplied provisional text and assumptions; legacy HOLD records without this extension explicitly report missing wording instead of inventing it. Exit 3/2 still indicates pending human review.

## Review with AI
Give [review.md](review.md) and an authorized source, draft and context to your AI. Review explanations default to English. You can request another language. Every review includes a recommendation with a reason. Expect a full optional rewrite when it helps, a specific explanation when keeping the wording, or a provisional full text (when safe) and clarification step when the meaning is unresolved. Mandatory corrections stay separate.

[Multi-issue example](examples/complex-review.json) · [Traditional Chinese example](examples/zh-tw-review.json) · [Optional edit](examples/refine.json) · [Keep](examples/keep.json) · [Required fix](examples/mandatory.json) · [Clarify](examples/clarify.json)

For JSON also supply [FORMAT.md](FORMAT.md). The ninth field records the recommendation, rationale, recheck, residual risk and need for adjudication. The optional HOLD-only provisional field carries a supplied provisional draft and assumptions. The local checker validates the record. It does not generate suggestions or certify meaning.

    python3 check.py examples/refine.json --input examples/original.json --require-recommendation

Expect exit 3, pending human review. Omit the flag for legacy eight-field records.

## Installation

The complete source ZIP works without installation. The optional Python package adds the `qa-synth-pro` command while retaining `check.py`. See the [installation and troubleshooting guide](INSTALL.md).

## Optional record-checking walkthrough (not needed for everyday AI review)
Unzip and open the folder containing **check.py**. Manual review only needs a UTF-8 text editor. The five-minute target has not been tested with new users.

1. Open [input.json](examples/input.json). “Only after approval” became “before approval” in the Japanese draft. Decide whether to flag it. Compare [start.json](examples/start.json), where the repair restores the timing.
2. Keep your own original in a separate file with source, target and context (use "" if absent). Follow [review.md](review.md) and [FORMAT.md](FORMAT.md), or give both files plus authorized data to an approved AI. Save the complete response as a single JSON object. Do not overwrite your original or send sensitive text to an unapproved service.
3. Optional local check from that folder with Python 3.10+ (tested 3.12.16), no dependencies. Substitute py -3 on Windows. Use small trusted files.

    python3 check.py examples/start.json --input examples/input.json

Expect VALID, ERROR, MATCH, UNVERIFIED, PENDING and auto_approve false, **exit 3**. ERROR describes the reviewer's judgment. MATCH means the three original strings agree. Without --input the origin is UNCHECKED. Exit 1 means invalid or unreadable record, 2 valid HOLD, 3 valid OK or ERROR awaiting human review, 64 incorrect arguments. Help alone exits 0. Never treat any code as acceptance.

4. Read the evidence against the original. For OK challenge the justification. For ERROR check the full repair for omissions or new errors. For HOLD answer the question before reassessment. Record a separate human decision using [decision.md](decision.md). This step is manual.

Run tests with `python3 -B -m unittest discover -s tests`. [Limits](LIMITS.md) · [MIT](LICENSE) (keep notice). Templates are optional note sheets, legacy files include simulated scores.

[Contributing](CONTRIBUTING.md) · [Security and data handling](SECURITY.md) · [Candidate release notes](RELEASE_NOTES.md)

### Agent and CLI integration
See [AGENTS.md](AGENTS.md), the [review-record schema](spec/review-record.schema.json) and [CLI contract](spec/cli-contract.json). These document the interchange format, not semantic truth. The local checker is the executable validation boundary.
