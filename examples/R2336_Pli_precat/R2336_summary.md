# Example: R2336 / P.li Group IIB intron precat

## Core lesson

Paired targets and state names can identify the correct template family faster than generic sequence search.

## Target clues

- Target: R2336
- Name: Pli Group IIB intron precat
- Organism: Pylaiella littoralis
- Length: 644 nt
- Method: EM
- Additional: compared with R2337s0

## Relationship to R2337s0

R2336 can be interpreted as:

```text
R2336 = 5′ exon + 622 nt intron + 3′ exon
```

R2337s0 is the postcat 622 nt intron lariat endpoint.

## Template strategy

| Tier | Template | Role |
|---|---|---|
| Tier 0 | 6CHR | P.li.LSUI2 pre-2s / lariat-3′ exon intermediate; primary conformational template |
| Tier 1 | 4DS6 | pre-catalytic active-site analog |
| Tier 1 | 4FAQ / 4FAR | catalytic core / metal geometry analogs |
| Tier 2 | 4R0D / 6CIH | postcat endpoint reference, not primary precat template |

## Skill checks triggered

- state name: precat
- paired target relation
- exon/intron chain decomposition
- chain length check
- state-specific template ranking
- secondary structure and active-site constraints
