# Installation and first verification

Development candidate 2.0.1; not a published release. No API key or network access is required for record checking. The software verifies review record structure and literal evidence, not translation accuracy.

## Start without installing a package

1. Download the source ZIP or clone the repository and select the intended branch. Extract the ZIP completely. Keep `check.py` and `qa_synth_pro/` together.
2. Install Python 3.10 or newer if needed. From the extracted folder run:

   ```sh
   python3 check.py examples/start.json --input examples/input.json
   ```

   Windows: use `py -3` instead of `python3`. Expected exit 3 with `record=VALID`, `input=MATCH`, `meaning=UNVERIFIED`, `acceptance=PENDING` and `auto_approve=false`. Code 3 is intentional, not approval.

## Optional Python package

Use a dedicated virtual environment. From the source folder:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/qa-synth-pro examples/start.json --input examples/input.json
```

On Windows use `.venv\Scripts\python.exe -m pip install .` and `.venv\Scripts\qa-synth-pro.exe ...`. Build dependencies (`setuptools` and `wheel`) may require an internet connection. With these build tools already present, `python -m pip install --no-build-isolation --no-deps .` can install without fetching dependencies. The installed checker has no runtime dependencies beyond Python. Do not install from PyPI: no official PyPI publication is implied.

The source script, `python -m qa_synth_pro` and installed `qa-synth-pro` share one checker. Use the same options and exit codes (0 help, 1 invalid, 2 valid HOLD, 3 valid OK/ERROR pending review, 64 usage error). New-format checks can add `--require-recommendation`.

## Troubleshooting

- No module named qa_synth_pro: extract the complete distribution rather than downloading only `check.py`.
- Build backend unavailable: use the no-install route or install the specified build tools in your environment.
- Input mismatch: use the unmodified original JSON. Quote matching is literal.
- Exit 3: inspect the JSON; this is a pending review, not a successful translation verdict.

Run the source regression suite with `python3 -B -m unittest discover -s tests`. The package is a checker only; [review.md](review.md) and [FORMAT.md](FORMAT.md) remain the instructions for a human or approved AI reviewer.

## Human-readable report

Add `--human-report` to an input-bound review record check. No host is contacted; the existing verdict/exit codes apply. The report preserves the mandatory repair or original and separates optional suggestions. A missing original, invalid record, or missing recommendation is rejected. High-risk or disputed records have no final candidate. A supplied HOLD-only provisional object is displayed first, marked provisional (or partial), and exit 2 remains unchanged. Legacy HOLD records without supplied wording cannot produce a translation. Windows-style CRLF line endings inside a displayed field are rendered as ordinary newlines (LF internally; the terminal may use its native line endings). The original strings and exact source/draft/context binding are unchanged. A lone carriage return or other raw terminal control characters are still refused; use JSON mode to retain the record unchanged. Human-readable reports are written as UTF-8 when redirected; open the saved text with a UTF-8 editor. JSON remains the default for automation. For an input-and-draft-only workflow use [quick-review.md](quick-review.md) in an approved host instead.

## Verify a committed candidate distribution

From a Git checkout, run `python tools/verify_distribution.py`. The script archives the exact HEAD, runs the source tests from the extracted ZIP, builds one portable wheel using already-installed build tools, installs it in a new virtual environment without a network index, and compares the source and installed entry points. It fails explicitly if the required local build tools or Python environment are missing. Do not infer support for an untested OS or Python version from the package filename. The no-install source route remains available.

A portable wheel is built once on a runner with the declared build backend. On a different OS, `python tools/verify_distribution.py --wheel /path/to/trusted-candidate.whl --sha256 EXACT_SHA256` verifies the supplied wheel bytes against the digest and committed package source, then installs it offline in a clean environment. Use only a wheel you built or otherwise trust; a digest alone does not establish authenticity. `--source-only` tests the exact ZIP without claiming any wheel installation. Hosted Windows/macOS lacked the build backend in the initial distribution run; source tests do not imply their wheel installs have been tested.

CI uses a single verified portable wheel built on Linux and passes that exact artifact (same-run ID and SHA-256) to Windows/macOS for clean offline installation and source/ZIP/installed output checks. Use the recorded CI results, not the workflow definition alone, as evidence of compatibility. Artifact transfer uses pinned official GitHub Actions and only the self-built public candidate wheel. This is not a formal release.

The committed source tree uses canonical LF for repository text (including Python source). The verifier fixes Git archive line-ending configuration and checks package bytes against the exact committed Git blobs, rather than treating a platform-converted archive as the source of truth. External review records retain their decoded input strings and CRLF display behavior.

Use --human-report --report-language ja (or en, zh-Hans, zh-Hant) to localize fixed section headings. The checker never translates the reviewer-supplied evidence, candidate or machine states. Default English output remains compatible; JSON mode is unchanged.
