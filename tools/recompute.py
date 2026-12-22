#!/usr/bin/env python3
"""Recompute every number in the report from the private audit file.

The audit file, the name mapping and the coders' files are private and are not in this repository.
This script reads them and writes only aggregates:

    report/data/summary.json   machine-readable aggregates
    report/data/tables.md      the same numbers as tables

Usage:
    python3 tools/recompute.py --private DIR [--check]

DIR must hold final.json and mapping.json, and may hold work/told_check.json, work/coderA.json,
work/coderB.json, work/adjudicated.json, work/audit_day_notices.json and work/commit_counts.json. The last two are not
computed here: one is a hand-made list of rows, the other comes from a private script that reads private repositories.
Their numbers are copied as they are, under "from_private_scripts". With --check nothing is written; the exit code is 1 if the committed
aggregates differ from the recomputed ones.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "report" / "data"

ORIGIN = {"claude": "claude", "third_party": "third_party", "not_established": "not_established"}  # anything else is the owner
TOLD = {"yes": "yes", "partial": "partial", "no": "no", "not_established": "not_established"}
WEIGHT = {"high": "high", "medium": "medium", "low": "low"}
MEDIUM = {"code": "code", "plan": "plan", "model_instruction": "model_instruction",
          "session_conduct": "session_conduct", "test": "test"}
SUGGEST = {"ask_owner": "ask_owner", "make_it_a_setting": "make_it_a_setting", "keep": "keep", "remove": "remove"}
TYPES = {
    "L01": "Hard refusal", "L02": "Approval gate", "L03": "Numeric cap", "L04": "Time limit or expiry",
    "L05": "Built but switched off", "L06": "Capability withheld", "L07": "Scope cut or deferral",
    "L08": "Word trigger", "L09": "Fixed choice", "L10": "Silent cut", "L11": "Access gate",
    "L12": "Fail-closed guard", "L13": "Limit locked by a test", "L14": "Decision taken in the owner's place",
    "L15": "Content rule",
}
O_ORDER = ["claude", "owner", "third_party", "not_established"]
W_ORDER = ["high", "medium", "low"]
T_ORDER = ["yes", "partial", "no", "not_established"]


def cross(rows, a, b, a_order, b_order):
    c = collections.Counter((r[a], r[b]) for r in rows)
    return {x: {y: c[(x, y)] for y in b_order} for x in a_order}


def count(rows, key, order=None):
    c = collections.Counter(r[key] for r in rows)
    return {k: c[k] for k in (order or [k for k, _ in c.most_common()])}


def kappa(pairs):
    n = len(pairs)
    agree = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    chance = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return {"n": n, "agreement": round(agree, 3),
            "kappa": round((agree - chance) / (1 - chance), 3) if chance < 1 else None}


def load(private):
    raw = json.loads((private / "final.json").read_text())
    mapping = json.loads((private / "mapping.json").read_text())
    excluded = set(mapping["excluded"])
    same = mapping["same_program"]
    rows = []
    for r in raw:
        if r["software"] in excluded:
            continue
        program = same.get(r["software"], r["software"])
        rows.append({"n": r["n"], "label": r["software"], "program": mapping["label_to_id"][program],
                     "origin": ORIGIN.get(r["origin"], "owner"), "told": TOLD[r["told"]], "weight": WEIGHT[r["weight"]],
                     "medium": MEDIUM[r["medium"]], "suggest": SUGGEST[r["suggest"]], "text": r["text"]})
    return raw, rows


def type_table(rows, out):
    out["types"] = {}
    for code, name in TYPES.items():
        sub = [r for r in rows if r["type"] == code]
        cl = [r for r in sub if r["origin"] == "claude"]
        out["types"][code] = {"name": name, "all": len(sub), "origin": count(sub, "origin", O_ORDER),
                              "claude_weight": count(cl, "weight", W_ORDER),
                              "claude_told": count(cl, "told", T_ORDER),
                              "programs": len({r["program"] for r in cl})}


def add_coding(private, rows, out):
    paths = [private / "work" / f for f in ("coderA.json", "coderB.json", "adjudicated.json")]
    if not all(p.exists() for p in paths[:2]):
        return
    a, b = ({r[0]: r[1:] for r in json.loads(p.read_text())} for p in paths[:2])
    final = {int(k): v for k, v in json.loads(paths[2].read_text()).items()} if paths[2].exists() else {}
    ids = [r["n"] for r in rows]
    out["coding"] = {
        "rows": len(ids),
        "type": kappa([(a[n][0], b[n][0]) for n in ids]),
        "engineering": kappa([(a[n][1], b[n][1]) for n in ids]),
        "severity_between_coders": kappa([(a[n][2], b[n][2]) for n in ids]),
        "severity_audit_vs_coder_a": kappa([(r["weight"], a[r["n"]][2]) for r in rows]),
        "severity_audit_vs_coder_b": kappa([(r["weight"], b[r["n"]][2]) for r in rows]),
        "type_disagreements": sum(a[n][0] != b[n][0] for n in ids),
        "type_disagreements_adjudicated": sum(a[n][0] != b[n][0] and n in final for n in ids),
        "adjudicated_as_coder_a": sum(a[n][0] != b[n][0] and final.get(n) == a[n][0] for n in ids),
        "adjudicated_as_coder_b": sum(a[n][0] != b[n][0] and final.get(n) == b[n][0] for n in ids),
    }
    claude = [r for r in rows if r["origin"] == "claude"]
    for name, c in (("coder_a", a), ("coder_b", b)):
        out["coding"][name] = {
            "engineering_all": dict(collections.Counter(c[n][1] for n in ids)),
            "engineering_claude_origin": dict(collections.Counter(c[r["n"]][1] for r in claude)),
            "engineering_claude_origin_not_clearly_told": dict(
                collections.Counter(c[r["n"]][1] for r in claude if r["told"] != "yes")),
            "engineering_owner_origin": dict(collections.Counter(c[r["n"]][1] for r in rows if r["origin"] == "owner")),
            "severity_all": dict(collections.Counter(c[n][2] for n in ids)),
            "severity_claude_origin": dict(collections.Counter(c[r["n"]][2] for r in claude)),
            "severity_of_rows_the_audit_called_high_claude_origin": dict(
                collections.Counter(c[r["n"]][2] for r in claude if r["weight"] == "high")),
        }
    out["coding"]["engineering_yes_by_both_claude_origin"] = sum(
        a[r["n"]][1] == b[r["n"]][1] == "yes" for r in claude)
    out["coding"]["engineering_no_by_both_claude_origin"] = sum(
        a[r["n"]][1] == b[r["n"]][1] == "no" for r in claude)
    out["coding"]["high_by_audit_and_both_coders_claude_origin"] = sum(
        r["weight"] == a[r["n"]][2] == b[r["n"]][2] == "high" for r in claude)
    if any(a[n][0] != b[n][0] and n not in final for n in ids):
        return
    for r in rows:
        n = r["n"]
        r["type"] = a[n][0] if a[n][0] == b[n][0] else final[n]
    type_table(rows, out)
    numbers = [int(x) for r in rows if r["type"] == "L03" and r["origin"] == "claude"
               for x in re.findall(r"(?<![\w.,])\d+(?!\w)", r["text"].replace(".", ""))]
    numbers = [x for x in numbers if x >= 2]
    out["claude_numeric_caps_numbers"] = {
        "numbers_from_2_up": len(numbers), "multiples_of_5": sum(x % 5 == 0 for x in numbers),
        "most_common": [x for x, _ in collections.Counter(numbers).most_common(5)]}


def add_told_recheck(private, rows, out):
    """Second reading of `told` on a sample stratified by the audit's value, weighted back to the stratum sizes."""
    path = private / "work" / "told_check.json"
    if not path.exists():
        return
    by_n = {r["n"]: r for r in rows if r["origin"] == "claude"}
    got = json.loads(path.read_text())
    if any(x["n"] not in by_n for x in got):
        raise SystemExit("told_check.json holds a row that is excluded or not of Claude origin")
    values = ["yes", "partial", "no", "cannot_tell"]
    strata = ["yes", "partial", "no"]
    seen = {s: [x["told"] for x in got if by_n[x["n"]]["told"] == s] for s in strata}
    size = {s: sum(r["told"] == s for r in by_n.values()) for s in strata}
    total = sum(size.values())
    est = {}
    for v in values:
        share = {s: seen[s].count(v) / len(seen[s]) for s in strata}
        mean = sum(size[s] / total * share[s] for s in strata)
        se = sum((size[s] / total) ** 2 * share[s] * (1 - share[s]) / (len(seen[s]) - 1) for s in strata) ** 0.5
        est[v] = {"share": round(mean, 2), "low": round(max(0, mean - 1.96 * se), 2),
                  "high": round(min(1, mean + 1.96 * se), 2)}
    owned = {s: sum(x["origin_ok"] == "owner_asked" for x in got if by_n[x["n"]]["told"] == s) for s in strata}
    out["told_recheck"] = {
        "weighted_share_owner_sent_or_approved_it": round(
            sum(size[s] / total * owned[s] / len(seen[s]) for s in strata), 2),
        "rows": len(got), "audit_value_by_second_reading": {s: {v: seen[s].count(v) for v in values} for s in strata},
        "same_value": sum(by_n[x["n"]]["told"] == x["told"] for x in got),
        "second_reading_more_told": sum(values.index(x["told"]) < values.index(by_n[x["n"]]["told"]) for x in got
                                        if x["told"] != "cannot_tell"),
        "origin": dict(collections.Counter(x["origin_ok"] for x in got)),
        "population": total, "weighted_estimate": est}
    late = private / "work" / "audit_day_notices.json"
    if late.exists():
        listed = set(json.loads(late.read_text())["told_check_rows_told_on_the_audit_day"])
        out["told_recheck"]["clear_notices_given_on_the_audit_day"] = sum(
            x["n"] in listed and x["told"] == "yes" for x in got)


def summarise(private):
    raw, rows = load(private)
    claude = [r for r in rows if r["origin"] == "claude"]
    per = collections.Counter(r["program"] for r in claude)
    programs = {r["program"] for r in rows}
    out = {
        "rows_in_audit": len(raw), "rows_excluded": len(raw) - len(rows), "rows_used": len(rows),
        "labels_used": len({r["label"] for r in rows}), "programs_used": len(programs),
        "origin": count(rows, "origin", O_ORDER),
        "origin_by_weight": cross(rows, "origin", "weight", O_ORDER, W_ORDER),
        "origin_by_told": cross(rows, "origin", "told", O_ORDER, T_ORDER),
        "claude_weight_by_told": cross(claude, "weight", "told", W_ORDER, T_ORDER),
        "claude_medium": count(claude, "medium", list(MEDIUM.values())),
        "claude_medium_by_told": cross(claude, "medium", "told", list(MEDIUM.values()), T_ORDER),
        "claude_audit_suggestion": count(claude, "suggest", list(SUGGEST.values())),
        "programs_with_claude_rows": len(per),
        "programs_with_high_claude_rows": len({r["program"] for r in claude if r["weight"] == "high"}),
        "claude_rows_per_program_sorted": sorted(per.values(), reverse=True),
        "claude_rows_in_top5_programs": sum(sorted(per.values(), reverse=True)[:5]),
    }
    add_told_recheck(private, rows, out)
    add_coding(private, rows, out)
    counts = private / "work" / "commit_counts.json"
    if counts.exists():
        out["from_private_scripts"] = json.loads(counts.read_text())
    return out


def table(head, body):
    lines = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] + ["---:"] * (len(head) - 1)) + "|"]
    return "\n".join(lines + ["| " + " | ".join(str(c) for c in row) + " |" for row in body])


def cross_table(title, x, cols):
    body = [[k] + [v[c] for c in cols] + [sum(v.values())] for k, v in x.items()]
    body.append(["total"] + [sum(r[i] for r in body) for i in range(1, len(cols) + 2)])
    return f"## {title}\n\n" + table([""] + cols + ["total"], body)


def render(s):
    parts = ["# Generated tables", "Written by `tools/recompute.py`. Do not edit by hand.",
             cross_table("Origin by audit severity", s["origin_by_weight"], W_ORDER),
             cross_table("Origin by whether the owner was told", s["origin_by_told"], T_ORDER),
             cross_table("Claude-origin rows: severity by told", s["claude_weight_by_told"], T_ORDER),
             cross_table("Claude-origin rows: where the limit lives, by told", s["claude_medium_by_told"], T_ORDER)]
    if "told_recheck" in s:
        t = s["told_recheck"]
        cols = ["yes", "partial", "no", "cannot_tell"]
        parts.append(cross_table(f"Second reading of `told`, {t['rows']} sampled rows: audit value by second reading",
                                 t["audit_value_by_second_reading"], cols))
        parts.append(f"## Second reading, weighted to the {t['population']} rows with an audit value\n\n" + table(
            ["", "share", "95% low", "95% high"],
            [[v, e["share"], e["low"], e["high"]] for v, e in t["weighted_estimate"].items()]))
    if "types" in s:
        body = [[c, t["name"], t["all"]] + [t["origin"][o] for o in O_ORDER] +
                [t["claude_weight"]["high"], t["claude_told"]["yes"], t["programs"]]
                for c, t in s["types"].items()]
        parts.append("## Types\n\n" + table(
            ["code", "name", "all", "claude", "owner", "third party", "not established",
             "claude, high", "claude, clearly told", "programs (claude)"], body))
    if "from_private_scripts" in s:
        c = s["from_private_scripts"]
        recall = dict(c["scanner_recall"])
        noise = recall.pop("noise")
        parts.append("## Scanner on the audited commits (private script)\n\n" + table(
            ["where the limit lives", "caught", "rows located"],
            [[k, v["caught"], v["located"]] for k, v in recall.items()]) +
            f"\n\n{noise['flags']} flags on {noise['added_lines']} added lines of {noise['commits']} commits.")
        parts.append(f"## Signature on the commit of {c['rows_with_a_commit']} Claude-origin rows (private script)\n\n" +
                     table(["signature", "rows"], c["signature"].items()) +
                     f"\n\nFrom November or December 2026: {c['rows_from_november_or_december_2026']}.")
    return "\n\n".join(parts) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--private", type=pathlib.Path, required=True)
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    s = summarise(a.private.expanduser())
    files = {OUT / "summary.json": json.dumps(s, indent=1) + "\n", OUT / "tables.md": render(s)}
    if a.check:
        bad = [f.name for f, t in files.items() if not f.exists() or f.read_text() != t]
        print("differs: " + ", ".join(bad) if bad else "aggregates match the private data")
        return 1 if bad else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for f, t in files.items():
        f.write_text(t)
    print(f"{s['rows_used']} rows used, {s['rows_excluded']} excluded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
