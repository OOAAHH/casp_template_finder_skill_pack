# CASP Target Auxiliary Information Checklist

## 1. Target intake

- [ ] Parse target ID.
- [ ] Parse sequence length.
- [ ] Parse raw target name.
- [ ] Parse raw organism.
- [ ] Parse method.
- [ ] Parse additional information.
- [ ] Parse chain/subunit composition if present.
- [ ] Check CASP target list neighborhood.
- [ ] Record sequence type: RNA, DNA, protein, hybrid, complex.

## 2. Abnormal string / organism check

- [ ] Search raw organism string.
- [ ] Search normalized organism spelling.
- [ ] Detect “modified from”, “synthetic”, “mutant”, “variant”, “designed”, “natural variant”.
- [ ] Split organism into source organism + construct type.
- [ ] Record whether unusual wording repeats in papers/PDB/CASP.
- [ ] Keep raw and normalized strings in target profile.

## 3. State and construct check

- [ ] Extract state words: apo, holo, precat, postcat, pre-2s, lariat, RNP, DNA-bound, substrate-bound.
- [ ] Extract construct words: mutant, variant, engineered, selected, chimera, modified.
- [ ] Decide whether the term is a global conformation, local motif, lab construct, or molecule class.
- [ ] Search target name fragments.
- [ ] Search state + organism + length.
- [ ] Search state + family name.

## 4. Alt target / paired target check

- [ ] Check “will be compared with …”.
- [ ] Search adjacent target IDs.
- [ ] Check R/M/H target pairs.
- [ ] Build `target_relation.json` if paired target exists.
- [ ] Mark “none detected” if absent.
- [ ] Distinguish paired state from coincidental neighboring target.

## 5. Chain length and sequence anchoring

- [ ] Search full sequence.
- [ ] Search 5′ 80 nt.
- [ ] Search 3′ 80 nt.
- [ ] Search target name + residue count.
- [ ] Download candidate PDB FASTA.
- [ ] Pairwise-align target to candidate chains.
- [ ] Report identity, coverage, insertion/deletion locations.
- [ ] Flag differences concentrated in local motifs, termini, exons, ligands, or modified bases.

## 6. PDB/EMDB sanity gate

- [ ] Verify PDB title.
- [ ] Verify molecule class.
- [ ] Verify organism.
- [ ] Verify chain type and chain length.
- [ ] Verify method and resolution.
- [ ] Verify primary citation topic.
- [ ] Reject if only PDB ID similarity or fuzzy search ranking supports the hit.

## 7. Local/lab nomenclature resolver

Trigger examples: C7.2, C7.10, C7.34, R(C7.2), Ta.it.I1, P.li.LSUI2.

- [ ] Search exact label alone.
- [ ] Search exact label + RNA family/scaffold.
- [ ] Search exact label + “motif”, “tetraloop receptor”, “in vitro selection”, “chemical mapping”, “Rosetta”, “SWA”, “FARFAR”.
- [ ] Extract motif sequence signature.
- [ ] Align motif signature against target and closest scaffold.
- [ ] Classify label: natural motif, selected motif, clone ID, local mutation, global state, database family, or lab construct.
- [ ] If local motif, keep global scaffold template separate from local motif model.
- [ ] Search supplementary files for model coordinates, probing data, and residue-numbering conversion.

## 8. Literature and figure mining

- [ ] Open primary PDB citation.
- [ ] Record figure numbers for secondary structure.
- [ ] Record figure numbers for construct design.
- [ ] Record figure numbers for ligand/substrate/local motif.
- [ ] Search target-specific mutant/motif paper.
- [ ] Search thesis repositories.
- [ ] Search conference abstracts only as auxiliary evidence.
- [ ] Extract figure-to-constraint mapping.

## 9. Supplement and secondary structure extraction

- [ ] Check supplementary figures.
- [ ] Check supplementary tables.
- [ ] Check downloadable PDB/model files.
- [ ] Check chemical probing data: SHAPE, DMS, CMCT, mutate-map, smFRET, hydroxyl radical footprinting.
- [ ] Check residue-numbering conversion.
- [ ] Extract dot-bracket if available.
- [ ] Extract domain boundaries and tertiary contact annotations.

## 10. Biological rationale check

- [ ] What functional feature is changed or captured?
- [ ] Why this state/mutant/construct?
- [ ] Is the new motif natural, selected, engineered, or random?
- [ ] Does it preserve affinity, specificity, folding stability, activity, or kinetics?
- [ ] Why might this motif be biologically informative or naturally absent?
- [ ] Is the target testing global fold, local motif, or global-local coupling?
- [ ] Does the rationale predict where the model should change?

## 11. Template ranking

- [ ] Tier 0: exact/near-exact global template.
- [ ] Tier 1: same scaffold, different state.
- [ ] Tier 2: local motif/domain template.
- [ ] Tier 3: remote mechanistic analog.
- [ ] Reject: misleading name-only or ID-only hit.
- [ ] Record recommended modeling use for each template.

## 12. Final report

- [ ] Core conclusion.
- [ ] Evidence table.
- [ ] Ranked templates.
- [ ] Secondary/tertiary constraints.
- [ ] Biological rationale.
- [ ] Modeling strategy.
- [ ] Negative findings.
- [ ] Uncertainty notes.
- [ ] References.
