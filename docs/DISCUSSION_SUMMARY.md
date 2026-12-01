# Discussion Summary: Building a CASP Target Template-Finding Skill

## 1. Core insight

CASP target auxiliary information is often hidden in weak signals rather than in a single BLAST/PDB hit. The workflow should preserve and exploit signals such as:

- abnormal organism spelling
- target state names: precat, postcat, apo, holo, RNP, lariat, DNA-bound
- paired target / alt loc / alt conformation notes
- chain length and chain composition
- local/lab nomenclature: C7.2, Ta.it.I1, P.li.LSUI2
- paper figures and legends
- supplementary secondary structure information
- biological rationale for mutation/construct/state

The skill should act like a scientific evidence-intelligence workflow: collect clues, normalize them, connect them, rank templates, and produce modeling constraints.

## 2. Why separate framework and skill

### Framework

The framework is the runnable system:

- parsers
- query generation
- database adapters
- sequence alignment
- evidence normalization
- scoring
- report generation
- cache and batch runners

### Skill

The skill is the agent instruction layer:

- checklists
- subagent prompts
- hard rules
- schema contracts
- examples
- failure modes

In short:

```text
Skill = how to think and verify.
Framework = how to run at scale.
```

## 3. General target workflow

```text
Input FASTA + metadata
  ↓
Target profile
  ↓
Weak-signal extraction
  ↓
Parallel search agents
  ├── CASP metadata
  ├── structure databases
  ├── sequence/domain databases
  ├── literature and figures
  ├── secondary structure/supplements
  └── biological rationale
  ↓
Evidence normalization
  ↓
Template scoring and tiering
  ↓
Modeling recommendation
```

## 4. Template tier concepts

- **Tier 0**: exact or near-exact template, same construct/state or very close state.
- **Tier 1**: same system/scaffold, different state or construct.
- **Tier 2**: same family/subtype, different organism.
- **Tier 3**: remote mechanistic analog.
- **Reject**: misleading name-only or ID-only hit.

## 5. Case-derived lessons

### R2334 / TaitIntron RNP

- Abnormal spelling `Thermoanerobacter italicus` led to literature with the same spelling.
- `TaitIntron` likely maps to `Ta.it.I1` group IIC intron.
- The strongest provenance points to Robart Lab / Ta.it.I1 group IIC intron RNP work.
- No exact public PDB was found; use group IIC RNP templates and Ta.it.I1 secondary structure.

### R2336 / P.li Group IIB intron precat

- R2336 is paired with R2337s0.
- It consists of 5′ exon + 622 nt intron + 3′ exon.
- 6CHR is a key pre-2s / lariat-3′ exon intermediate template.
- 4R0D/6CIH are postcat endpoint references, not the primary precat template.

### R2337s0 / P.li Group IIB intron postcat

- 4R0D is an almost exact public template: P.li group IIB intron lariat, 622 nt.
- 6CIH is a post-catalytic cross-check template.
- Chain length and state name effectively solve the template discovery.

### R2350 / Tetrahymena C7.2 mutant

- `C7.2` is a local motif/lab nomenclature, not a global state.
- It maps to an in vitro-selected GNRA/GAAA tetraloop receptor.
- Global scaffold: 7EZ0 / 7EZ2 / 7XD6.
- Local motif constraints: Costa & Michel C7.2 sequence signature; SWA/Rosetta and DMS/CMCT validation.
- Biological rationale: test modularity and compatibility of artificial selected receptor in a full Tetrahymena ribozyme scaffold.

## 6. What the final skill must capture

- Search both raw strings and normalized/corrected strings.
- Treat target name fragments as scientific clues.
- Separate global scaffold templates from local motif constraints.
- Extract figure and supplement information.
- Look for biological motivation, not just structural similarity.
- Preserve uncertainty and negative evidence.
