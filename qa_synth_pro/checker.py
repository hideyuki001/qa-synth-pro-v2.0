"""Check review records locally. No network, no translation engine."""
import argparse
import json
from pathlib import Path
import sys
import unicodedata

class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(64, "USAGE: " + message + "\n")

def clean(value):
    # For emptiness/placeholder checks only. Evidence uses original strings.
    return ''.join(c for c in value if unicodedata.category(c)[0] not in 'CM'
                   and c not in '⠀ㅤᅟᅠﾠ').strip()

def meaningful(value):
    v = unicodedata.normalize("NFKC", clean(value)).casefold()
    token = ''.join(c for c in v if c.isalnum())
    return bool(token) and token not in {"todo", "tbd", "placeholder", "fixme", "仮記入", "修正案を入力", "未記入", "入力してください"}

def repair_text(value):
    # Keep accents and combining operators. Never normalize the evidence itself.
    visible = ''.join(c for c in value if unicodedata.category(c)[0] != 'C'
                      and c not in '⠀ㅤᅟᅠﾠ')
    return unicodedata.normalize("NFC", visible.strip())

def usable_repair(value):
    if not clean(value):
        return False
    if any(c.isalnum() for c in clean(value)):
        return meaningful(value)
    # Standalone operators, punctuation and UI icons are valid translations.
    return clean(value) != '...' and any(
        unicodedata.category(c)[0] in 'PS' for c in value)

def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def unique(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate key")
    return obj

def check_recommendation(row):
    rec = row["recommendation"]
    keys = {"action", "text", "rationale", "recheck", "risk", "adjudication"}
    if type(rec) is not dict or set(rec) != keys:
        raise ValueError("invalid recommendation fields")
    if any(type(rec[k]) is not str for k in keys - {"adjudication"}) or type(rec["adjudication"]) is not bool:
        raise ValueError("invalid recommendation types")
    if not all(meaningful(rec[k]) for k in ("rationale", "recheck")):
        raise ValueError("explain the recommendation and recheck")
    if not all(row[k] for k in ("source_quote", "target_quote")):
        raise ValueError("quote both texts")
    hold = row["verdict"] == "HOLD"
    if rec["risk"] not in ("LOW", "MEDIUM", "HIGH") or (hold and rec["risk"] == "LOW"):
        raise ValueError("invalid residual risk")
    if (hold or rec["risk"] == "HIGH") and not rec["adjudication"]:
        raise ValueError("human adjudication required")
    allowed = ("CLARIFY",) if hold else ("REFINE", "KEEP")
    if rec["action"] not in allowed:
        raise ValueError("action incompatible with verdict")
    if rec["action"] == "REFINE":
        previous = {repair_text(row[k]) for k in ("target", "repair")}
        if not usable_repair(rec["text"]) or repair_text(rec["text"]) in previous:
            raise ValueError("provide a distinct optional translation")
    elif rec["text"]:
        raise ValueError("only REFINE permits optional text")

def check(row, require_recommendation=False):
    fields = "source target context source_quote target_quote verdict reason repair".split()
    extended = type(row) is dict and "recommendation" in row
    if require_recommendation and not extended:
        raise ValueError("recommendation required")
    expected = fields + (["recommendation"] if extended else [])
    if type(row) is not dict or set(row) != set(expected):
        raise ValueError("expected exactly " + ", ".join(expected))
    for key in fields:
        if type(row[key]) is not str:
            raise ValueError(key + " must be text")
    for key in ("source", "target", "reason"):
        if not clean(row[key]):
            raise ValueError("missing " + key)
    if not meaningful(row["reason"]):
        raise ValueError("provide a substantive reason")
    verdict = row["verdict"]
    if verdict not in ("OK", "ERROR", "HOLD"):
        raise ValueError("unknown verdict")
    if verdict == "HOLD":
        question = clean(row["reason"])
        if not question.endswith(("?", "？")) or sum(c.isalnum() for c in question) < 2:
            raise ValueError("end HOLD with a clarification question (? or ？)")
    for key in ("source", "target"):
        quote = row[key + "_quote"]
        if (quote or verdict == "ERROR") and (not clean(quote) or quote not in row[key]):
            raise ValueError("check " + key + "_quote")
    if verdict == "ERROR":
        if not usable_repair(row["repair"]) or repair_text(row["repair"]) == repair_text(row["target"]):
            raise ValueError("provide a changed target")
    elif row["repair"]:
        raise ValueError("no edits allowed for OK or HOLD")
    if extended:
        check_recommendation(row)
    return verdict

def validate(row, original=None, require_recommendation=False):
    verdict = check(row, require_recommendation)
    if original is not None:
        if original != {k:row[k] for k in ("source","target","context")}:
            raise ValueError("input mismatch")
    result = {"record":"VALID", "verdict":verdict, "input":"MATCH" if original is not None else "UNCHECKED",
            "meaning":"UNVERIFIED", "acceptance":"PENDING", "auto_approve":False,
            "review":["Check verdict against reason and original evidence",
                      {"ERROR":"Check repair preserves all unaffected facts",
                       "OK":"Look for contradictions and omissions before acceptance",
                       "HOLD":"Resolve the question before deciding"}[verdict]]}

    if "recommendation" in row:
        result["recommendation"] = row["recommendation"]
    return result

def display_text(value):
    # Normalize CRLF within each displayed field, never across field boundaries.
    # Literal input binding and original record remain unchanged.
    value = value.replace("\r\n", "\n")
    if any((ord(c) < 32 and c not in "\n\t") or 127 <= ord(c) <= 159 for c in value):
        raise ValueError("human report contains terminal control characters; use JSON mode")
    return value

def human_report(row, original):
    """Render a verified record for a human; never certify semantic accuracy."""
    if original is None:
        raise ValueError("human report requires original input (--input)")
    result = validate(row, original, require_recommendation=True)
    rec = row["recommendation"]
    verdict = result["verdict"]
    base = row["repair"] if verdict == "ERROR" else row["target"]
    mandatory = display_text(row["repair"]) if verdict == "ERROR" else "None recorded"
    stop = verdict == "HOLD" or rec["risk"] == "HIGH" or rec["adjudication"]
    # Prefer the mandatory repair or original. Never automatically apply an
    # optional rewrite, nor designate an unresolved record as final.
    if verdict == "HOLD":
        readiness = "HOLD"
        translation = "No final candidate — clarification required."
    elif stop:
        readiness = "REVISION REQUIRED"
        translation = "No final candidate — human adjudication required.\n\nPROVISIONAL WORDING (not approved)\n" + display_text(base)
    else:
        readiness = "READY FOR HUMAN REVIEW"
        translation = display_text(base)
    optional = (display_text(rec["text"]) + "\nNot applied automatically. " + display_text(rec["rationale"])
                if rec["action"] == "REFINE" and not stop else
                ("Not applied; resolve the recorded risk first. " + display_text(rec["rationale"])
                 if rec["action"] == "REFINE" else display_text(rec["rationale"])))
    # Labels are the local renderer's; all rationale/evidence/recheck text is
    # a supplied review claim and has not been independently semantically verified.
    rendered = "\n\n".join([
        "FINAL TRANSLATION — candidate for human review\n" + translation,
        "MANDATORY CORRECTION (reported)\n" + mandatory,
        "OPTIONAL IMPROVEMENTS / NEXT STEP (reported)\n" + optional,
        "EVIDENCE (literal anchors matched; reason is a reviewer claim)\nSource: " + display_text(row["source_quote"]) + "\nDraft: " + display_text(row["target_quote"]) + "\nReason: " + display_text(row["reason"]),
        "REVERIFICATION (reported, not independently checked)\n" + display_text(rec["recheck"]),
        "REMAINING RISKS\nRecorded risk: " + rec["risk"] + "\nHuman adjudication: " + str(rec["adjudication"]) + "\nMeaning: UNVERIFIED; acceptance: PENDING; auto_approve: false",
        "DELIVERY READINESS\n" + readiness,
    ])
    # Prevent raw terminal control sequences from rendering as commands or
    # overwriting labels. Keep JSON mode available, preserving all raw fields.
    if any((ord(c) < 32 and c not in "\n\t") or 127 <= ord(c) <= 159 for c in rendered):
        raise ValueError("human report contains terminal control characters; use JSON mode")
    return rendered

def main(argv=None):
    parser = Parser(description=__doc__,allow_abbrev=False)
    parser.add_argument("file", type=Path)
    parser.add_argument("--input",type=Path,help="Original JSON with source, target and context")
    parser.add_argument("--require-recommendation", action="store_true", help="Require the full AI review format")
    parser.add_argument("--human-report", action="store_true", help="Render an input-bound nine-field record as a human review report")
    args = parser.parse_args(argv)
    try:
        original = load(args.input) if args.input else None
        if args.input and not isinstance(original,dict):
            raise ValueError("invalid original")
        row = load(args.file)
        if args.human_report:
            report = human_report(row, original)
            verdict = row["verdict"]  # already validated by human_report
        else:
            report = None
            result = validate(row, original, args.require_recommendation)
            verdict = result["verdict"]
    except (OSError, ValueError, RecursionError) as error:
        message = str(error) if type(error) is ValueError else "invalid file or JSON"
        print(json.dumps(dict(record="INVALID",auto_approve=False,error=message)))
        return 1
    if report is not None:
        # Japanese reports must remain copyable when stdout is redirected to
        # a legacy Windows code page. JSON mode already emits ASCII escapes.
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(report)
    else:
        print(json.dumps(result))
    return 2 if verdict == "HOLD" else 3
