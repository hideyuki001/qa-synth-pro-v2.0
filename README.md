# QA Synth Pro · 2.0.1-rc2

**[Download RC2 ZIP / 試験版をダウンロード](https://github.com/hideyuki001/qa-synth-pro-v2.0/archive/refs/heads/v2.0.1-rc2.zip)** · [Fork](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)

Public preview. To include this version in a fork, uncheck “Copy the default branch only” and switch to v2.0.1-rc2.

[日本語](README.ja.md) · [Checklist](review.md) · [Record format](FORMAT.md) · [Migration](CHANGELOG.md)

Check short English or Chinese → Japanese translations with a human reviewer. Optional local software compares a review record to your input and checks the quoted passages. It does not generate translations or decide whether a repair is correct.

## First review
Unzip and open the folder containing **check.py**. Manual review only needs a UTF-8 text editor. The five-minute target has not been tested with new users.

1. Open [input.json](examples/input.json). “Only after approval” became 承認前 (before). Decide whether to flag it. Compare [start.json](examples/start.json), where the repair restores the timing.
2. Keep your own original in a separate file with source, target and context (use "" if absent). Follow [review.md](review.md) and [FORMAT.md](FORMAT.md), or give both files plus authorized data to an approved AI. Save the eight-field response as a single JSON object. Do not overwrite your original or send sensitive text to an unapproved service.
3. Optional local check from that folder with Python 3.10+ (tested 3.12.16), no dependencies. Substitute py -3 on Windows. Use small trusted files.

    python3 check.py examples/start.json --input examples/input.json

Expect VALID, ERROR, MATCH, UNVERIFIED, PENDING and auto_approve false, **exit 3**. ERROR describes the reviewer's judgment. MATCH means the three original strings agree. Without --input the origin is UNCHECKED. Exit 1 means invalid or unreadable record, 2 valid HOLD, 3 valid OK or ERROR awaiting human review, 64 incorrect arguments. Help alone exits 0. Never treat any code as acceptance.

4. Read the evidence against the original. For OK challenge the justification. For ERROR check the full repair for omissions or new errors. For HOLD answer the question before reassessment. Record a separate human decision using [decision.md](decision.md). This step is manual.

Run tests with `python3 -B -m unittest discover -s tests`. [Limits](LIMITS.md) · [MIT](LICENSE) (keep notice). Templates are optional note sheets, legacy files include simulated scores.
