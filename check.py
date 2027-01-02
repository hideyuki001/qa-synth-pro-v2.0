"""Backward-compatible QA Synth Pro script and Python imports."""
from pathlib import Path
import sys

# Python -I does not automatically add the script directory. Resolve the
# shipped package relative to this trusted script, never the working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_synth_pro.checker import (Parser, clean, meaningful, repair_text,
    usable_repair, load, unique, check_recommendation, check, validate, main)

if __name__ == "__main__":
    raise SystemExit(main())
