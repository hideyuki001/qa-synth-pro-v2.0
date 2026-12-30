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

def check(row):
    fields = "source target context source_quote target_quote verdict reason repair".split()
    if type(row) is not dict or set(row) != set(fields):
        raise ValueError("expected exactly " + ", ".join(fields))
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
    return verdict

def validate(row, original=None):
    verdict = check(row)
    if original is not None:
        if original != {k:row[k] for k in ("source","target","context")}:
            raise ValueError("input mismatch")
    return {"record":"VALID", "verdict":verdict, "input":"MATCH" if original is not None else "UNCHECKED",
            "meaning":"UNVERIFIED", "acceptance":"PENDING", "auto_approve":False,
            "review":["Check verdict against reason and original evidence",
                      {"ERROR":"Check repair preserves all unaffected facts",
                       "OK":"Look for contradictions and omissions before acceptance",
                       "HOLD":"Resolve the question before deciding"}[verdict]]}

if __name__ == "__main__":
    parser = Parser(description=__doc__,allow_abbrev=False)
    parser.add_argument("file", type=Path)
    parser.add_argument("--input",type=Path,help="Original JSON with source, target and context")
    args = parser.parse_args()
    try:
        original = load(args.input) if args.input else None
        if args.input and not isinstance(original,dict):
            raise ValueError("invalid original")
        result = validate(load(args.file),original)
    except (OSError, ValueError, RecursionError) as error:
        message = str(error) if type(error) is ValueError else "invalid file or JSON"
        print(json.dumps(dict(record="INVALID",auto_approve=False,error=message)))
        sys.exit(1)
    print(json.dumps(result))
    sys.exit(2 if result["verdict"] == "HOLD" else 3)
