# Oracle Notes — Genomic Variant Reconcile

## Evidence
The oracle identifies `rs789012` by reconciling its VCF call with the supplied population panel. It is a passing call with moderate QUAL (25) and a rare population frequency (0.00004). The high-QUAL alternative `rs999888` has frequency 0.15 and is a common polymorphism.

## Working
1. Match VCF variant identifiers to records in the population panel.
2. Exclude the explicitly LowQual noise call.
3. Compare population evidence for the remaining passing calls.
4. Reject common high-frequency polymorphism `rs999888` and select rare candidate `rs789012`.

## Assumptions
The data is synthetic. The decoy is a common polymorphism, and the low-quality call is an artifact candidate. The synthetic clinical annotation is consistent with the intended pathogenic driver.

## Boundaries
The conclusion is limited to the supplied variants and population panel. It is not a clinical interpretation of real patient data.

## Alternatives
- `rs999888`: rejected because its population frequency (0.15) is consistent with a common polymorphism despite its high raw QUAL (99).
- `noise_001`: rejected because it is marked `LowQual`, despite its low population frequency.

## Rubric Map
- `correct_variant`: requires exact `variant_id` value `rs789012`.
- `evidence_reasoning`: requires evidence text to contain at least one approved population/decoy/artifact reasoning keyword.

## Verification
Independent expert verification pending.
