#!/usr/bin/env bash
set -u
mkdir -p /logs/verifier
if python3 /tests/helpers.py; then
    printf '1.0\n' > /logs/verifier/reward.txt
    exit 0
else
    printf '0.0\n' > /logs/verifier/reward.txt
    exit 1
fi
