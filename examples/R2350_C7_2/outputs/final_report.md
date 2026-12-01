# CASP Target Template Report: R2350

Mode: **offline replay** of the saved R2350 example. No fresh searches, alignments, or structure checks were performed.

## 1. Core conclusion

The saved case supports 7EZ0 as a global scaffold, with separate rebuilding of the C7.2 local receptor. This replay preserves that modeling distinction.

## 2. Target metadata

R2350; Tetrahymena Ribozyme C7.2 mutant RNA; modified from Tetrahymena thermophila natural variant; RNA, 389 residues; EM. Full sequence is in target_profile.json.

## 3. Weak signals extracted

C7.2 is a local motif label; the construct is modified. Length similarity alone cannot resolve local geometry.

## 4. Paired / alt target relationship

No paired target is supplied in this example. Pair relationships were not newly searched.

## 5. Ranked templates

| Tier | Template | Role | Caveat |
|---|---|---|---|
| 0 | 7EZ0 | Global scaffold | Remodel C7.2 receptor |
| 1 | 7EZ2 | State auxiliary | Different construct/chain composition |
| 2 | 7XD6 | State auxiliary | Wild type; different exon/length composition |

Confidence and tiers are copied from the saved case, not newly calculated.

## 6. Literature and figure evidence

The saved summary identifies C7.2 motif-specific literature and chemical mapping as follow-up evidence. Primary figures were not re-examined in this replay (R2350-E2).

## 7. Secondary / tertiary constraints

See modeling_constraints.md. No new residue-level constraints were generated.

## 8. Biological rationale

The saved interpretation is a modular receptor change on a known global scaffold. It remains the case's recorded interpretation, not a fresh experimental confirmation.

## 9. Modeling strategy

Use global scaffold information, remodel the local receptor, then assess state-specific alternatives separately.

## 10. Negative findings and rejected candidates

7XD6 does not contain the C7.2 mutation in the saved candidate description (R2350-E3). No additional candidates were searched or rejected in this replay.

## 11. References

- [Saved input](../R2350_target.yaml)
- [Saved candidate evidence](../R2350_candidates.json)
- [Saved case summary](../R2350_summary.md)
- Primary entry pointers, not newly fetched: RCSB 7EZ0, 7EZ2, 7XD6.
