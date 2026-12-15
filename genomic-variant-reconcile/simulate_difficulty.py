#!/usr/bin/env python3
"""Run naive and evidence-aware synthetic solvers against the task verifier."""
import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
HELPER = ROOT / "tests" / "helpers.py"


def load_vcf(path):
    variants = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if not line.strip() or line.startswith("#"):
                continue
            chrom, pos, variant_id, ref, alt, qual, filt, info = line.rstrip("\n").split("\t", 7)
            variants.append({"variant_id": variant_id, "qual": float(qual), "filter": filt, "info": info})
    return variants


def naive_solver(variants):
    chosen = max(variants, key=lambda item: item["qual"])
    return {"variant_id": chosen["variant_id"],
            "evidence": f"Selected {chosen['variant_id']} because it had the highest raw QUAL value."}


def smart_solver(variants, panel_path):
    with panel_path.open(newline="", encoding="utf-8") as handle:
        frequencies = {row["variant_id"]: float(row["population_frequency"]) for row in csv.DictReader(handle)}
    # The LowQual noise call is excluded; compare population-panel values for PASS calls.
    eligible = [v for v in variants if v["filter"] == "PASS" and v["variant_id"] in frequencies]
    if not eligible:
        raise RuntimeError("No PASS variants have matching population-panel records")
    chosen = min(eligible, key=lambda item: frequencies[item["variant_id"]])
    decoys = [v["variant_id"] for v in eligible if frequencies[v["variant_id"]] >= 0.01]
    evidence = (f"The population panel shows {chosen['variant_id']} has a rare population frequency; "
                f"the high-QUAL {', '.join(decoys) if decoys else 'competing call'} is a common polymorphism/decoy. "
                "The LowQual noise call is an artifact candidate.")
    return {"variant_id": chosen["variant_id"], "evidence": evidence}


def score_with_verifier(result):
    with tempfile.TemporaryDirectory(prefix="kestrel-sim-") as tmp:
        result_path = Path(tmp) / "result.json"
        result_path.write_text(json.dumps(result), encoding="utf-8")
        env = os.environ.copy()
        env["KESTREL_RESULT_PATH"] = str(result_path)
        completed = subprocess.run([sys.executable, str(HELPER)], capture_output=True,
                                    text=True, env=env, check=False)
        print(completed.stdout, end="")
        if completed.stderr:
            print(completed.stderr, file=sys.stderr, end="")
        return 1.0 if completed.returncode == 0 else 0.0


def main():
    variants = load_vcf(DATA / "input.vcf")
    naive = naive_solver(variants)
    smart = smart_solver(variants, DATA / "population_panel.csv")
    print("=== Naive Solver ===")
    print(f"Predicted variant: {naive['variant_id']} (expected decoy rs999888)")
    naive_score = score_with_verifier(naive)
    print("\n=== Smart Solver ===")
    print(f"Predicted variant: {smart['variant_id']} (expected target rs789012)")
    smart_score = score_with_verifier(smart)
    print("\n=== Difficulty Decision ===")
    print(f"Naive Solver Score: {naive_score:.1f}, Smart Solver Score: {smart_score:.1f}")
    if naive_score == 0.0 and smart_score == 1.0:
        print("SUCCESS: decoy defeats the naive solver and the evidence-aware solver passes.")
        return 0
    if naive_score == 1.0:
        print("FAIL: task is too easy; naive solver passed.")
    elif smart_score == 0.0:
        print("FAIL: task is unsolvable under the intended smart strategy.")
    else:
        print("FAIL: unexpected score combination.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
