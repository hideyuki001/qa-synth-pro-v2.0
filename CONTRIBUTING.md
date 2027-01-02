# Contributing to QA Synth Pro
Use the intended development branch; the release owner controls merge and release decisions.
- Keep a change focused, with a reproducible failing example and a regression test.
- Use original synthetic examples only. Do not submit client translations, credentials, private prompts, or confidential data.
- Retain the input-bound record contract, the documented exit codes and the distinct human acceptance decision. A structural success cannot certify translation accuracy.
- Run `python -B -m unittest discover -s tests -v`. For the committed checkout, `python tools/verify_distribution.py` verifies its source ZIP, wheel and clean installation using preinstalled build tools; no downloads.
- Describe expected versus observed behavior, Python/OS, and any untested limitations. Do not claim tests that were not run. Review prompt changes using new examples, including correct translations and uncertainty.
