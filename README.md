# QA Synth Pro | Translation review

Review a translation against its source, quote the evidence and explain what to fix. QA Synth Pro separates errors that change meaning from optional edits that improve readability.

**[Open the AI review prompt](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/review.md)** · [Download RC2 ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip) · [Read the RC2 guide](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/README.md)

## Try a review without installing anything

1. Copy the [review prompt](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/review.md) into an AI system approved for your material.
2. Add a short English or Chinese source, a Japanese draft and any context that affects the meaning. For a practice run, use [this sample input](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/input.json).
3. Compare the quoted passages. Check the proposed wording against the original before accepting a change.

### What a review looks like

| Item | Example |
| --- | --- |
| Source | Save the draft **only after** approval. |
| Draft, translated back into English | Save the draft **before** approval. |
| Finding | The draft reverses the order and allows saving too soon. |
| Required correction | Restore “only after approval” in the Japanese instruction. |
| Recommendation | Keep the corrected wording. It already makes the restriction explicit. |

[Required correction](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/mandatory.json) · [Optional rewrite](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/refine.json) · [Keep the draft](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/keep.json) · [Ask for context](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/examples/clarify.json)

## Choose your download

| Version | Contents | Download |
| --- | --- | --- |
| [2.0.1-rc2](https://github.com/hideyuki001/qa-synth-pro-v2.0/tree/v2.0.1-rc2) · public preview | AI prompt, JSON examples, Python checker and tests | [RC2 ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip) |
| v2.0 · default branch | Manual worksheets, guides and worked examples | [Manual ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/hideyuki001.zip) |

The default download contains the manual kit. For the checker, use the RC2 link above or clone the branch below. The older v3.0 release label refers to a separate project history. Its tag and branch point to different commits.

## Check a review record locally

Use Python 3.10 or later. No additional packages are required. If you downloaded the RC2 ZIP, extract it and open the folder containing `check.py`. Git users can get the same files with these commands.

```sh
git clone --single-branch --branch v2.0.1-rc2 https://github.com/hideyuki001/qa-synth-pro-v2.0.git
cd qa-synth-pro-v2.0
```

Run the sample check. On Windows, you can replace `python3` with `py -3`.

```sh
python3 check.py examples/refine.json --input examples/original.json --require-recommendation
```

**Expected exit code 3** means the record is valid and awaits human review. Look for `VALID`, `MATCH`, `UNVERIFIED` and `PENDING`. The checker verifies fields, quotations and input consistency. It cannot translate text, verify meaning or approve delivery.

For your own review, supply the [JSON format](https://github.com/hideyuki001/qa-synth-pro-v2.0/blob/v2.0.1-rc2/FORMAT.md) with the prompt and keep the original input separately. Run the test suite with `python3 -B -m unittest discover -s tests`.

## Review by hand with v2.0

Choose a worksheet for [Notion](templates/notion_template.md), [Google Docs](templates/google_docs_template.md) or [Word](templates/word_template.md). Compare meaning, sentence structure, time and causality, editing quality and how claims align across languages. Record the evidence and flag unresolved questions.

- [Five review axes](docs/self_review_axes.md) · [Full instructions](docs/system_instructions.md) · [Scoring guide](docs/scoring_logic.md)
- [Worked examples](docs/examples.md) · [English to Japanese](examples/en-ja_review.md) · [Chinese to Japanese](examples/cn-ja_review.md) · [English to French](examples/en-fr_review.md)

The manual examples use illustrative scores. No measured BLEU or ROUGE results are supplied.

[MIT license](LICENSE) · [Fork on GitHub](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)
