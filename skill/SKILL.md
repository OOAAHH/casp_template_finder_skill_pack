# CASP Template Finder Skill

## Purpose

Identify public auxiliary information for CASP structure prediction targets, with emphasis on RNA targets, RNA/protein complexes, engineered constructs, local motifs, and paired conformational states.

The skill should find and rank:

- exact or near-exact PDB/EMDB templates
- same-system state templates
- subtype/family templates
- local motif/domain templates
- secondary structure and tertiary contact information
- biological rationale and construct logic
- negative findings and reject candidates

## Inputs

Required:

- CASP target ID
- FASTA sequence
- residue count
- raw target name
- raw organism field
- method

Optional:

- additional information
- paired/alt target ID
- known related targets
- user-supplied files

## Required workflow

1. Parse target metadata.
2. Build target profile.
3. Extract weak signals:
   - abnormal spelling
   - state names
   - construct/mutant words
   - local motif labels
   - chain length and subunit composition
   - alt loc / paired target notes
4. Generate query variants.
5. Search CASP target pages and target list neighborhood.
6. Search RCSB/PDB/EMDB for structures.
7. Search PubMed/PMC/journal pages/thesis repositories for literature.
8. Search secondary structure diagrams and supplements.
9. Run sequence/chain-length sanity checks.
10. Resolve local nomenclature if present.
11. Extract biological rationale.
12. Score templates.
13. Produce report and JSON outputs.

## Hard rules

- Separate evidence from inference.
- Never treat a remote analog as an exact template.
- Never trust a PDB ID without verifying title, molecule class, organism, chain length, and citation topic.
- Always record negative findings.
- Always report uncertainty.
- Do not use private personal information. Public scientific provenance only.
- For local motifs, separate global scaffold modeling from local motif modeling.
- For paired targets, build a target-relation map before ranking templates.

## Query generation required patterns

For each target generate:

```text
<target_id>
<raw target name>
<raw organism>
<normalized organism>
<raw target name> <residue count>
<organism> <family/state words>
<sequence prefix 60-100 nt>
<sequence suffix 60-100 nt>
<paired target ID if present>
<local motif label if present>
<local motif label> <family>
<local motif label> chemical mapping
<local motif label> supplementary
```

## Subagent outputs

Every subagent should return JSON-like evidence:

```json
{
  "agent": "literature_agent",
  "target_id": "R2350",
  "findings": [],
  "top_candidates": [],
  "negative_results": [],
  "open_questions": [],
  "citations": []
}
```

## Final report structure

```md
# CASP Target Template Report: <target_id>

## 1. Core conclusion
## 2. Target metadata
## 3. Weak signals extracted
## 4. Paired / alt target relationship
## 5. Exact or near-exact templates
## 6. Ranked template table
## 7. Literature and figure evidence
## 8. Secondary / tertiary constraints
## 9. Biological rationale
## 10. Modeling strategy
## 11. Negative findings and rejected candidates
## 12. References
```

## Template roles

Use these labels consistently:

- `global_scaffold_template`
- `state_auxiliary_template`
- `local_motif_template`
- `catalytic_core_template`
- `protein_or_RNP_auxiliary`
- `remote_mechanistic_analog`
- `reject`

## Expected outputs

- `target_profile.json`
- `evidence_table.json`
- `ranked_templates.json`
- `modeling_constraints.md`
- `final_report.md`
