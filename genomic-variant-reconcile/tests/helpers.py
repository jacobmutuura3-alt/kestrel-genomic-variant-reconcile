#!/usr/bin/env python3
"""Reasoning-aware verifier for the Genomic Variant Reconcile task."""
import json
import os
from pathlib import Path

RESULT_PATH = Path(os.environ.get("KESTREL_RESULT_PATH", "/app/output/result.json"))
EXPECTED_VARIANT = "rs789012"
REASONING_KEYWORDS = ("population", "frequency", "common", "polymorphism", "decoy", "artifact", "reconcile")


def verify_result(path: Path = RESULT_PATH) -> bool:
    print(f"[verifier] Reading result: {path}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            result = json.load(handle)
    except FileNotFoundError:
        print("[verifier] FAIL: result.json does not exist")
        return False
    except (json.JSONDecodeError, OSError) as exc:
        print(f"[verifier] FAIL: could not read valid JSON: {exc}")
        return False
    if not isinstance(result, dict):
        print("[verifier] FAIL: top-level JSON value must be an object")
        return False

    variant_id = result.get("variant_id")
    evidence = result.get("evidence")
    check_a = variant_id == EXPECTED_VARIANT
    print(f"[verifier] Check A - exact variant ID: {variant_id!r} -> {'PASS' if check_a else 'FAIL'}")

    evidence_lower = evidence.casefold() if isinstance(evidence, str) else ""
    matched = [word for word in REASONING_KEYWORDS if word in evidence_lower]
    check_b = bool(matched)
    print(f"[verifier] Check B - reasoning invariant: {matched if matched else 'no accepted keywords'} -> {'PASS' if check_b else 'FAIL'}")

    passed = check_a and check_b
    print(f"[verifier] FINAL: {'PASS (1.0)' if passed else 'FAIL (0.0)'}")
    return passed


if __name__ == "__main__":
    raise SystemExit(0 if verify_result() else 1)
