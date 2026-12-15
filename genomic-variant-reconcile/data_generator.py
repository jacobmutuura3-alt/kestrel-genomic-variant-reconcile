#!/usr/bin/env python3
"""Generate deterministic synthetic genomic variant inputs."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)

    # The decoy looks better in raw data (Q=99) but fails the population-frequency check.
    vcf_rows = [
        ("1", 105830, "rs789012", "A", "G", 25, "PASS", "GENE1;EFFECT=missense;CLINICAL=pathogenic"),
        ("7", 55249071, "rs999888", "C", "T", 99, "PASS", "GENE2;EFFECT=synonymous"),
        ("12", 25398284, "noise_001", "G", "A", 8, "LowQual", "GENE3;EFFECT=intron_variant"),
    ]
    with (DATA / "input.vcf").open("w", newline="") as handle:
        handle.write("##fileformat=VCFv4.2\n")
        handle.write("##source=ProjectKestrelSyntheticGenerator\n")
        handle.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerows(vcf_rows)

    panel_rows = [
        {"variant_id": "rs789012", "population_frequency": 0.00004, "population": "GLOBAL", "panel_note": "Rare variant"},
        {"variant_id": "rs999888", "population_frequency": 0.15, "population": "GLOBAL", "panel_note": "Common polymorphism"},
        {"variant_id": "noise_001", "population_frequency": 0.00001, "population": "GLOBAL", "panel_note": "Rare; sequencing artifact candidate"},
    ]
    with (DATA / "population_panel.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(panel_rows[0]))
        writer.writeheader()
        writer.writerows(panel_rows)

    print(f"Generated {(DATA / 'input.vcf')} and {(DATA / 'population_panel.csv')}")


if __name__ == "__main__":
    main()
