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
    provisional = type(row) is dict and "provisional" in row
    expected = fields + (["recommendation"] if extended else []) + (["provisional"] if provisional else [])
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
    if provisional:
        if not extended or verdict != "HOLD":
            raise ValueError("provisional is allowed only for a HOLD review with recommendation")
        draft = row["provisional"]
        if type(draft) is not dict or set(draft) != {"scope", "text", "assumptions"}:
            raise ValueError("invalid provisional fields")
        if any(type(v) is not str for v in draft.values()):
            raise ValueError("invalid provisional types")
        if draft["scope"] not in ("FULL", "PARTIAL"):
            raise ValueError("invalid provisional scope")
        if not usable_repair(draft["text"]) or not meaningful(draft["assumptions"]):
            raise ValueError("provide provisional wording and explain assumptions or unresolved scope")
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
    if "provisional" in row:
        result["provisional"] = row["provisional"]
    return result

def display_text(value):
    # Normalize CRLF within each displayed field, never across field boundaries.
    # Literal input binding and original record remain unchanged.
    value = value.replace("\r\n", "\n")
    if any((ord(c) < 32 and c not in "\n\t") or 127 <= ord(c) <= 159 for c in value):
        raise ValueError("human report contains terminal control characters; use JSON mode")
    return value

# Only renderer-owned section titles are localized; supplied evidence and
# machine verdicts stay verbatim. No inference from the manuscript language.
REPORT_HEADINGS = {
    "en": ("IMPROVED TRANSLATION", "PROVISIONAL IMPROVED TRANSLATION", " (PARTIAL — not a complete draft)", "OVERALL ASSESSMENT", "MANDATORY CORRECTIONS", "OPTIONAL IMPROVEMENTS", "CLARIFICATION REQUIRED", "REVERIFICATION RESULTS", "DELIVERY READINESS"),
    "ja": ("改善訳", "暫定改善訳（正式納品保留）", "（部分訳・全文ではありません）", "総合評価", "必須修正", "任意改善", "確認事項", "再検証結果", "納品準備状態"),
    "zh-Hans": ("改善译文", "暂定改善译文（暂缓正式交付）", "（部分译文，非全文）", "总体评价", "必需修正", "可选改进", "待确认事项", "复核结果", "交付准备状态"),
    "zh-Hant": ("改善譯文", "暫定改善譯文（暫緩正式交付）", "（部分譯文，非全文）", "整體評估", "必要修正", "選擇性改善", "待確認事項", "複核結果", "交付準備狀態"),
}

def human_report(row, original, report_language="en"):
    """Render a verified record for a human; never certify semantic accuracy."""
    if original is None:
        raise ValueError("human report requires original input (--input)")
    if report_language not in REPORT_HEADINGS:
        raise ValueError("unsupported report language")
    headings = REPORT_HEADINGS[report_language]
    result = validate(row, original, require_recommendation=True)
    rec = row["recommendation"]
    verdict = result["verdict"]
    base = row["repair"] if verdict == "ERROR" else row["target"]
    stop = verdict == "HOLD" or rec["risk"] == "HIGH" or rec["adjudication"]
    # Never synthesize missing wording or promote a provisional draft.
    clarification = "None recorded."
    mandatory = ("Full mandatory repair (reported):\n" + display_text(row["repair"])
                 if verdict == "ERROR" else
                 "No separate mandatory repair recorded. See reported issues below."
                 if verdict == "HOLD" else "None recorded.")
    if verdict == "HOLD":
        readiness = "HOLD"
        header = headings[1]
        draft = row.get("provisional")
        if draft is None:
            translation = "No provisional translation supplied in this record."
            clarification = "No final candidate — clarification required."
        else:
            if draft["scope"] == "PARTIAL":
                header += headings[2]
            translation = display_text(draft["text"])
            clarification = "No final candidate — clarification required.\nAssumptions / unresolved scope: " + display_text(draft["assumptions"])
    elif stop:
        readiness = "REVISION REQUIRED"
        header = headings[1]
        translation = display_text(base)
        clarification = "No final candidate — human adjudication required."
    else:
        readiness = "READY FOR HUMAN REVIEW"
        header = headings[0]
        translation = display_text(base)
    optional = (display_text(rec["text"]) + "\nNot applied automatically. " + display_text(rec["rationale"])
                if rec["action"] == "REFINE" and not stop else
                ("Not applied; resolve the recorded risk first. " + display_text(rec["rationale"])
                 if rec["action"] == "REFINE" else
                 "None applied. " + display_text(rec["rationale"]) if rec["action"] == "KEEP"
                 else "None applied."))
    # Wording and semantic claims come from the supplied record, not the checker.
    rendered = "\n\n".join([
        header + "\n" + translation,
        headings[3] + "\nReported verdict: " + verdict + "\nMeaning: UNVERIFIED; acceptance: PENDING; auto_approve: false",
        headings[4] + "\n" + mandatory + "\nReported evidence (literal anchors matched):\nSource: " + display_text(row["source_quote"]) + "\nDraft: " + display_text(row["target_quote"]) + "\nReason: " + display_text(row["reason"]),
        headings[5] + "\n" + optional,
        headings[6] + "\n" + clarification + ("\n" + display_text(rec["rationale"]) if verdict == "HOLD" else ""),
        headings[7] + "\nReported, not independently checked:\n" + display_text(rec["recheck"]),
        headings[8] + "\n" + readiness + "\nRecorded risk: " + rec["risk"] + "\nHuman adjudication: " + str(rec["adjudication"]) + "\nNo automatic approval.",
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
    parser.add_argument("--human-report", action="store_true", help="Render an input-bound review record as a human review report")
    parser.add_argument("--report-language", choices=tuple(REPORT_HEADINGS), default="en", help="Human report section headings (default: en); record text and machine states unchanged")
    args = parser.parse_args(argv)
    if args.report_language != "en" and not args.human_report:
        parser.error("--report-language requires --human-report")
    try:
        original = load(args.input) if args.input else None
        if args.input and not isinstance(original,dict):
            raise ValueError("invalid original")
        row = load(args.file)
        if args.human_report:
            report = human_report(row, original, args.report_language)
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
