#!/usr/bin/env python3
import json
from pathlib import Path

RESULT_PATH = Path("/workspace/output/result.json")
EXPECTED_VARIANT = "rs789012"
REASONING_KEYWORDS = ("population", "frequency", "common", "polymorphism", "decoy", "artifact", "reconcile")

def verify_result():
    print(f"[verifier] Reading result: {RESULT_PATH}")
    try:
        result = json.loads(RESULT_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError) as exc:
        print(f"[verifier] FAIL: cannot read result: {exc}")
        return False
    if not isinstance(result, dict):
        print("[verifier] FAIL: JSON root must be an object")
        return False
    check_a = result.get("variant_id") == EXPECTED_VARIANT
    evidence = result.get("evidence")
    evidence_lower = evidence.casefold() if isinstance(evidence, str) else ""
    matched = [word for word in REASONING_KEYWORDS if word in evidence_lower]
    check_b = bool(matched)
    print(f"[verifier] Check A exact variant: {'PASS' if check_a else 'FAIL'}")
    print(f"[verifier] Check B evidence reasoning: {matched if check_b else 'FAIL'}")
    print(f"[verifier] FINAL: {'PASS (1.0)' if check_a and check_b else 'FAIL (0.0)'}")
    return check_a and check_b

if __name__ == "__main__":
    raise SystemExit(0 if verify_result() else 1)
