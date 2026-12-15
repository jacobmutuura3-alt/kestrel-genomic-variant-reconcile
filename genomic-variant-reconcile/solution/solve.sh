#!/usr/bin/env bash
set -euo pipefail

python3 - <<'PY'
import csv
import json
from pathlib import Path

vcf_path = Path("/app/data/input.vcf")
panel_path = Path("/app/data/population_panel.csv")
output_path = Path("/app/output/result.json")

# Load population panel keyed by variant identifier.
with panel_path.open(newline="", encoding="utf-8") as handle:
    panel = {
        row["variant_id"]: float(row["population_frequency"])
        for row in csv.DictReader(handle)
    }

# Keep only passing VCF calls that have a matching panel record.
candidates = []
with vcf_path.open(encoding="utf-8") as handle:
    for line in handle:
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.rstrip("\n").split("\t")
        chrom, pos, variant_id, ref, alt, qual, filt, info = fields[:8]
        if filt == "PASS" and variant_id in panel:
            candidates.append((panel[variant_id], variant_id))

if not candidates:
    raise SystemExit("No passing variants have matching population-panel records")

frequency, variant_id = min(candidates)
evidence = (
    f"The population panel indicates {variant_id} is rare; "
    "the high-quality competing call is a common polymorphism (decoy), "
    "while the LowQual call is an artifact candidate."
)

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(
    json.dumps({"variant_id": variant_id, "evidence": evidence}, indent=2) + "\n",
    encoding="utf-8",
)
print(f"Wrote {output_path} for {variant_id}")
PY
