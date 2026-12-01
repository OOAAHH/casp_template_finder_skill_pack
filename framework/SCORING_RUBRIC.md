# Template Scoring Rubric

## Score components

| Factor | Weight | Notes |
|---|---:|---|
| sequence / chain length match | 25 | exact/near-exact chain length and sequence coverage |
| organism/source construct match | 15 | same species, construct, or engineered source |
| state match | 25 | precat, postcat, apo, holo, RNP, lariat, DNA-bound, substrate-bound |
| molecule/family match | 15 | group I/IIB/IIC intron, ribozyme, RNP, tetraloop receptor |
| literature directness | 10 | directly studies target system or motif |
| secondary/local constraints availability | 5 | figures, dot-bracket, probing, motif model |
| structure quality | 5 | resolution, completeness, ligand/exon/metal presence |

## Tier rules

### Tier 0

Exact or near-exact public template:

- same or nearly same sequence/chain length
- same organism or construct
- same or directly adjacent state
- clear public structure/database evidence

### Tier 1

Same system/scaffold but different construct or state:

- same organism/family
- state useful for comparison
- not exact enough to be the primary model

### Tier 2

Local or subtype template:

- local motif, catalytic core, domain, or same subtype in another organism
- useful for constraints but not full scaffold

### Tier 3

Remote mechanistic analog:

- helps biological interpretation
- should not dominate modeling

### Reject

- PDB ID looks similar but molecule class differs
- search result is name-only without structure relevance
- wrong organism, wrong chain type, wrong state, wrong molecule class

## Mandatory rejection examples

- A respiratory complex protein structure must be rejected for a RNA ribozyme target even if the PDB ID is similar to a true hit.
- A same-family RNA structure must not be Tier 0 if it has extra exons, different state, or no relevant local motif.

## Confidence language

- 0.90–1.00: exact or near-exact template
- 0.75–0.89: strong same-system template
- 0.50–0.74: useful auxiliary or local template
- 0.25–0.49: weak mechanistic analog
- <0.25: reject or cite only as negative finding
