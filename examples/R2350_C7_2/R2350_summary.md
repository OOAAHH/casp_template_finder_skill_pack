# Example: R2350 / Tetrahymena Ribozyme C7.2 Mutant

## Core lesson

`C7.2` is a local/lab motif label, not a global conformational state.

## Target clues

- Target: R2350
- Name: Tetrahymena Ribozyme C7.2 mutant RNA
- Organism: Modified from Tetrahymena thermophila natural variant
- Length: 389 nt
- Method: EM

## Interpretation

R2350 is best treated as:

```text
Tetrahymena group I ribozyme global scaffold
+ C7.2 in vitro-selected GNRA/GAAA tetraloop receptor local mutation
```

## Template strategy

| Tier | Template / Evidence | Role |
|---|---|---|
| Tier 0 | 7EZ0 | Apo L-21 ScaI Tetrahymena ribozyme; global scaffold |
| Tier 0/1 | 7EZ2 | Holo L-16 ScaI; substrate-bound/IGS/P1-P10 state auxiliary |
| Tier 1/2 | 7XD6 | same-system Tet-S2 / exon-containing state auxiliary |
| Local | C7.2 motif literature | local receptor geometry, not full scaffold |

## C7.2 reasoning

C7.2 should trigger the local motif resolver:

- search exact label
- search `C7.2 tetraloop receptor`
- search `R(C7.2)`
- search `C7.2 chemical mapping`
- search `C7.2 SWA Rosetta`
- extract sequence signature `CCUGUAC ... GAUGG`
- align signature to target and WT/Tetrahymena scaffold

## Biological rationale

Why make the C7.2 mutant?

- It tests modularity of RNA tertiary interactions.
- C7.2 is an in vitro-selected receptor with strong/specific binding but noncanonical local geometry.
- It can preserve global folding while changing local receptor structure.
- It tests why some selected motifs work in vitro but are rare/absent in natural RNAs.
- It creates a clean prediction problem: global scaffold known, local motif hard.

## Modeling strategy

1. Use 7EZ0 for global apo scaffold.
2. Use 7EZ2 and 7XD6 for state and exon/substrate auxiliary context.
3. Do not copy WT receptor geometry in the C7.2 region.
4. Remodel local C7.2 receptor using motif-specific figures, SWA/Rosetta models, and DMS/CMCT constraints.
5. Report whether global fold is preserved and where local motif geometry changes.
