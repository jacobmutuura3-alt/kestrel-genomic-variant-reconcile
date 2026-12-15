#!/usr/bin/env bash
set -euo pipefail
mkdir -p /workspace/output
printf '{"variant_id":"rs999888","evidence":"common polymorphism decoy"}\n' > /workspace/output/result.json
bash /tests/test.sh || true
test "$(cat /logs/verifier/reward.txt)" = "0.0"
