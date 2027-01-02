# QA Synth Pro — AI agent acquisition and verification guide

Canonical repository: https://github.com/hideyuki001/qa-synth-pro-v2.0. Current recommended release: **v2.0.1** (commit 8abeeae02fcfe56458a30b8f0def9fd3951175da).
Use this guide when the repository URL is the only input. Read [README](README.md), [AGENTS](AGENTS.md), [FORMAT](FORMAT.md), [CLI contract](spec/cli-contract.json), [schema](spec/review-record.schema.json), [LIMITS](LIMITS.md) and [LICENSE](LICENSE) as applicable. Use original synthetic examples for evaluation, and do not send private manuscripts to unauthorized services.

## Select the correct path

- **Semantic QA and repair:** obtain [Quick Start TXT](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt) or [version-pinned raw prompt](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md). Supply source (English or Chinese), draft (Japanese), optional context/terminology and requested explanation language. The host LLM performs QA. The first response should contain clearly labeled full improved Japanese or safe provisional text, with mandatory/optional findings, clarification, recheck and readiness separate. This is not a standalone translation API.
- **Audit an existing review record:** use the optional offline checker from the released clone/ZIP/wheel. It validates exact input strings, literal quote membership and record constraints. It does not generate wording or independently verify semantic truth. Keep the original source/target/context file separate.
- **Customize:** use a [fork](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork) or isolated local checkout. Do not change upstream, publish or send data without authority.

## Pinned acquisition and actual execution

Download the [complete release ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip) and compare assets against the [checksums](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/SHA256SUMS.txt) and [manifest](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/RELEASE_MANIFEST.json). Or, in an authorized isolated environment:

~~~sh
git clone --depth 1 --branch v2.0.1 https://github.com/hideyuki001/qa-synth-pro-v2.0.git
cd qa-synth-pro-v2.0
git rev-parse HEAD
python3 -B -m unittest discover -s tests -v
python3 check.py examples/start.json --input examples/input.json
python3 check.py examples/refine.json --input examples/original.json --human-report --report-language ja
~~~

Windows: use py -3 instead of python3. Expected commit above, 69 tests, exit 3 for both examples; report candidate not delivery approval. Interpret nonzero status **intentionally**, not as generic failure:

| Exit | Meaning |
| --- | --- |
| 0 | Help only |
| 1 | Invalid record or input mismatch |
| 2 | Valid HOLD awaiting clarification |
| 3 | Valid OK or ERROR awaiting review |
| 64 | Invalid arguments |

Record fields: source, target, context, verdict, source_quote, target_quote, reason, repair, recommendation; optional provisional only for HOLD. See [FORMAT.md](FORMAT.md) for exact contract. For exact sample, record=VALID, input=MATCH, meaning=UNVERIFIED, acceptance=PENDING, auto_approve=false. Do not silently treat exit 3 as successful semantic translation.

## Evaluate added value, not just a passing test

1. Freeze a small set of new synthetic EN/ZH→JA examples before evaluation. Include known semantic errors, faithful controls, and genuine ambiguity. Separate gold from the reviewing model when possible.
2. Give the same source/draft/context and model budget to baseline direct review and QA Synth Pro prompt. Save raw first outputs, exact prompt version, model, parameters and constraints.
3. Count material defects, missed errors, false alarms, unwanted changes in valid controls, full/partial/provisional first output, and repair regressions. Check the proposed text against the source again. Retain unresolved cases as HOLD. Evaluate human usability and time separately; do not infer these from a structural pass.
4. Run local tests and actual CLI invocation separately. Record exit code, input binding and test output. Treat the checker as structural evidence, not independent proof of meaning. Approvals must remain with the responsible human.
5. Compare to simpler alternatives; document limitations and negative results. Preserve original source/tag, report actual tests vs unverified results, and require authorization before publishing.

[Release CI](https://github.com/hideyuki001/qa-synth-pro-v2.0/actions/runs/53251735594) verified the same wheel across Windows/macOS/Linux and 69 source/ZIP tests. It does not prove superiority over a standard LLM or practical accuracy for unseen documents.
