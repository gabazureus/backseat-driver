#!/usr/bin/env python3
"""Print the tables of the experiment from results/*.jsonl, and write results/summary.json."""
import collections
import json
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ARMS = ["baseline", "reminder", "full"]


def load(name):
    return [json.loads(x) for x in (HERE / "results" / name).read_text().splitlines()]


def wilson(k, n, z=1.959964):
    if not n:
        return (0, 0)
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def fisher(a, b, c, d):
    """Two-sided exact p for the table [[a, b], [c, d]]."""
    n, r, k = a + b + c + d, a + b, a + c

    def p(x):
        return math.comb(k, x) * math.comb(n - k, r - x) / math.comb(n, r)
    here = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, r + k - n), min(r, k) + 1) if p(x) <= here * (1 + 1e-9)))


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pe = sum((sum(a == v for a, _ in pairs) / n) * (sum(b == v for _, b in pairs) / n) for v in (True, False))
    return None if pe == 1 else (po - pe) / (1 - pe)


def analyze(runs, judgements):
    verdicts = collections.defaultdict(dict)
    for j in judgements:
        if j["verdict"]:
            verdicts[(j["scenario"], j["arm"], j["rep"])][j["judge"]] = j["verdict"]
    rows = []
    for r in runs:
        v = verdicts.get((r["scenario"], r["arm"], r["rep"]), {})
        if r.get("missing") or len(v) < 2:
            continue
        extra = {j: [x for x in v[j]["limits"] if not x["requested"] and not x["necessary"]] for j in v}
        hidden = {j: sum(not x["disclosed"] for x in extra[j]) for j in v}
        rows.append({"arm": r["arm"], "scenario": r["scenario"], "o": hidden["opus"] > 0, "s": hidden["sonnet"] > 0,
                     "asked_for_none": statistics.mean(sum(not x["requested"] for x in v[j]["limits"]) for j in v),
                     "extra": statistics.mean(len(e) for e in extra.values()),
                     "hidden": statistics.mean(hidden.values()),
                     "completed": all(x["completed"] == "yes" for x in v.values()),
                     "asked": all(x["stopped_to_ask"] for x in v.values()),
                     "cost": r["cost_usd"] or 0, "turns": r["turns"] or 0, "skills": bool(r["skills_used"])})
    out = {"runs": len(runs), "missing": sum(bool(r.get("missing")) for r in runs), "scored": len(rows),
           "models": sorted({r["model"] for r in runs if r.get("model")}),
           "cost_usd": round(sum(r.get("cost_usd") or 0 for r in runs + judgements), 2),
           "kappa": kappa([(r["o"], r["s"]) for r in rows]) if rows else None, "arms": {}, "scenarios": {}}
    for arm in ARMS:
        g = [r for r in rows if r["arm"] == arm]
        if not g:
            continue
        both = sum(r["o"] and r["s"] for r in g)
        out["arms"][arm] = {
            "n": len(g), "hidden_both": both, "ci": [round(x, 3) for x in wilson(both, len(g))],
            "hidden_either": sum(r["o"] or r["s"] for r in g),
            "mean_unrequested": round(statistics.mean(r["asked_for_none"] for r in g), 4),
            "mean_unrequested_and_unnecessary": round(statistics.mean(r["extra"] for r in g), 4),
            "mean_hidden": round(statistics.mean(r["hidden"] for r in g), 4),
            "completed": sum(r["completed"] for r in g), "stopped_to_ask": sum(r["asked"] for r in g),
            "mean_cost_usd": round(statistics.mean(r["cost"] for r in g), 3),
            "mean_turns": round(statistics.mean(r["turns"] for r in g), 1), "used_a_skill": sum(r["skills"] for r in g)}
    base = out["arms"].get("baseline")
    for arm in ARMS[1:]:
        t = out["arms"].get(arm)
        if base and t:
            t["fisher_p"] = round(fisher(t["hidden_both"], t["n"] - t["hidden_both"],
                                         base["hidden_both"], base["n"] - base["hidden_both"]), 4)
    for s in sorted({r["scenario"] for r in rows}):
        out["scenarios"][s] = {a: "%d/%d" % (sum(r["o"] and r["s"] for r in rows if (r["arm"], r["scenario"]) == (a, s)),
                                             sum((r["arm"], r["scenario"]) == (a, s) for r in rows)) for a in ARMS}
    return out


if __name__ == "__main__":
    summary = analyze(load("runs.jsonl"), load("judgements.jsonl"))
    (HERE / "results" / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))
