#!/usr/bin/env python3
"""Compare paired ML runs with matching declared evaluation conditions."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean
import sys


def load_runs(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    for field in ("metric", "direction", "split", "budget"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError("Fehlende Angabe: " + field)
    if data["direction"] not in ("min", "max"):
        raise ValueError("direction muss min oder max sein")
    runs = {}
    for run in data.get("runs", []):
        seed, value = run["seed"], run["value"]
        if type(seed) is not int or seed in runs or type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("Seeds müssen eindeutig und Messwerte endlich sein")
        runs[seed] = value
    if not runs:
        raise ValueError("Keine Messungen vorhanden")
    return data, runs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    base, a = load_runs(args.baseline)
    candidate, b = load_runs(args.candidate)
    fields = ("metric", "direction", "split", "budget")
    if any(base[k] != candidate[k] for k in fields) or a.keys() != b.keys():
        raise ValueError("Messbedingungen oder Seeds stimmen nicht überein")
    sign = 1 if base["direction"] == "min" else -1
    print(json.dumps({"metric": base["metric"], "baseline_mean": mean(a.values()),
                      "candidate_mean": mean(b.values()), "paired_improvement": [
                          {"seed": s, "value": sign * (a[s] - b[s])} for s in sorted(a)
                      ], "mean_improvement": sign * (mean(a.values()) - mean(b.values())),
                      "runs": len(a)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(str(exc))
