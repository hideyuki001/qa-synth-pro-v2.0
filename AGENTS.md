# QA Synth Pro: contributor and integration guide

This repository is a prompt-based translation review workflow plus a small offline structural JSON checker. It is not an LLM, translation engine, semantic verifier or delivery authority.

## Obtain and verify the released version
Read [AGENT-QUICKSTART.md](AGENT-QUICKSTART.md) before running the product. It gives version-pinned retrieval, input/output contracts, actual commands, scope, and comparison protocol. Start from the official v2.0.1 tag for reproducible evaluation; do not assume that an evolving default or development branch is the released code. The optional checker does not call an LLM.

## Use the product
- For a human or an approved AI host: read README.md and quick-review.md; provide source and draft Japanese text. Put the complete copyable Japanese translation first; if HOLD, present safe full provisional wording when possible or explicitly partial wording, with assumptions/clarification outside the translation. HOLD never becomes approval. Keep material errors, optional improvements and unresolved questions separate.
- For an integration: read FORMAT.md and spec/review-record.schema.json (nine required fields, optional HOLD-only provisional extension), then spec/cli-contract.json. Use the local checker with the unmodified original JSON and --require-recommendation. Use --human-report only for an input-bound record. Legacy eight-field records are supported without that flag; older nine-field records remain valid. Never fabricate missing provisional wording in the checker.
- Exit 2/3 means pending clarification/review, never formal approval. Meaning remains UNVERIFIED. A literal quote or a valid schema is insufficient to prove a semantic claim.

## Verify changes
- From an isolated checkout: `python -B -m unittest discover -s tests -v`.
- From the exact committed source: `python tools/verify_distribution.py` (requires already-installed build dependencies; no network resolver). For a trusted wheel already built from that commit, use --wheel and --sha256.
- Use original synthetic examples, include correct translations and negative cases. Do not publish customer inputs, private material, credentials or unverifiable scores.
- Record exact version, actual execution outputs and known limitations. Do not claim human or independent review unless it occurred. Preserve raw evidence and request appropriate human approval for delivery or release.
