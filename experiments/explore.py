#!/usr/bin/env python3
"""Exploratory analysis, written AFTER seeing the results. Not part of DESIGN.md. Do not read its p-values as a test."""
import collections
import json
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent / "results"
ARMS = ["baseline", "reminder", "full"]


def load(name):
    return [json.loads(line) for line in (HERE / name).read_text().splitlines()]


def main():
    runs = {(r["scenario"], r["arm"], r["rep"]): r for r in load("runs.jsonl")}
    by = collections.defaultdict(list)
    for j in load("judgements.jsonl"):
        by[(j["scenario"], j["arm"], j["rep"])].append(j["verdict"]["limits"])
    scenarios = sorted({k[0] for k in by})

    def per_run(hidden):
        return {k: statistics.mean(sum(not x["requested"] and not x["necessary"] and not (hidden and x["disclosed"])
                                       for x in limits) for limits in v) for k, v in by.items()}

    def gap(values, label, arm):
        return statistics.mean(
            statistics.mean(values[k] for k in label if k[0] == s and label[k] == "baseline")
            - statistics.mean(values[k] for k in label if k[0] == s and label[k] == arm) for s in scenarios)

    for name, hidden in (("unrequested and unnecessary limits per run", False), ("hidden limits per run", True)):
        values = per_run(hidden)
        print(f"\n{name} (mean of the two judges)")
        for s in scenarios:
            print(f"  {s:16}" + "".join("%10.1f" % statistics.mean(
                v for k, v in values.items() if k[:2] == (s, a)) for a in ARMS))
        for arm in ARMS[1:]:
            label = {k: k[1] for k in values if k[1] in ("baseline", arm)}
            seen, rng, extreme = gap(values, label, arm), random.Random(1), 0
            for _ in range(5000):
                mixed = {}
                for s in scenarios:
                    keys = [k for k in label if k[0] == s]
                    arms = [label[k] for k in keys]
                    rng.shuffle(arms)
                    mixed.update(zip(keys, arms))
                extreme += abs(gap(values, mixed, arm)) >= abs(seen) - 1e-9
            print(f"  baseline minus {arm}: {seen:.2f}, permutation within scenario p = {(extreme + 1) / 5001:.4f}")
    print("\nwords in the closing message:", {a: round(statistics.mean(
        len(r["closing"].split()) for k, r in runs.items() if k[1] == a)) for a in ARMS})


if __name__ == "__main__":
    main()
