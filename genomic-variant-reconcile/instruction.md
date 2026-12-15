# Genomic Variant Reconcile

## Biological Assessment

A genomic sample contains several candidate variants. Your task is to identify the single pathogenic driver mutation responsible for the observed disease phenotype.

Examine the supplied `data/input.vcf` and `data/population_panel.csv` and determine which candidate represents the pathogenic driver.

The dataset contains sequencing artifacts, background polymorphisms, and biologically relevant variation. Not every reported variant represents a disease-causing event.

Provide your final determination as a JSON file at:

`/workspace/output/result.json`

The required JSON schema is:

```json
{
  "variant_id": "string",
  "evidence": "string"
}
```

The evidence field must provide a concise biological justification for your determination.

As-of date: 2026-12-16
