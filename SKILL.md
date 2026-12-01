---
name: casp-template-finder
description: Use when investigating public templates, literature, sequence relationships, local motifs, or modeling constraints for CASP targets, especially RNA and RNA/protein complexes.
---

# CASP Template Finder

Find public scientific evidence for structure prediction. Separate source observations, derived inference, hypotheses, and negative results.

## Setup and capabilities

Install the **whole repository** as one skill folder; this file is the only entry point. Resolve relative resource paths from this file's directory, not the user's working directory. Write outputs in the user's project, outside the installed skill.

Live investigation needs web search and primary-page/file retrieval, local file access, and Python 3.10+ for the helpers. Alignment claims need an available sequence/structure alignment tool or supplied alignment with provenance. The agent environment supplies these capabilities. Declare unavailable capabilities and unperformed checks in the report. With only saved sources, label the work **offline replay**; do not claim fresh searches or verified alignments.

Install [requirements.txt](requirements.txt) in a virtual environment for the validator. Maigret and `utils/casp_target_maigret.py` are optional external components, not bundled dependencies. Their absence does not block this workflow. Reuse only public scientific leads from supplied exports; do not scan personal accounts.

## Default execution

Use one agent sequentially. Use the [specialist prompts](skill/prompts/) only if the user requests delegation and the environment supports it.

1. **Intake.** Follow the [target checklist](skill/checklists/target_intake.md). Preserve the raw metadata and sequence using the [input template](templates/target_profile_template.yaml) and [schema](skill/schemas/target_profile.schema.json). Use explicit `unknown` for missing textual metadata. The sequence field contains residues without FASTA headers, gaps, or chain separators. For multi-chain targets, prepare each chain separately and describe assembly relationships in the report. Preserve the supplied alphabet; do not silently drop residues or change T/U. Resolve sequence/count discrepancies before searching.
2. **Queries.** Follow the [weak-signal checklist](skill/checklists/weak_signal_checklist.md). Include raw labels, spelling variants, organism/family/state, length, sequence ends, paired/alt target IDs, and local motif labels. [query_generator.py](scripts/query_generator.py) drafts queries; it does not search. Add target-specific variants and map paired-target relationships before ranking.
3. **Evidence.** Search the CASP page and neighboring records, RCSB/PDB/EMDB, PubMed/PMC, journals, theses, figures, and supplements. Record source URLs, retrieval dates when known, observations, and strength using the [evidence item schema](skill/schemas/evidence.schema.json). Record failed searches with query/scope. An unavailable search is unperformed, not a negative result. A shared library constant, clone label, or Maigret lead remains a hypothesis until stronger sequence/structure evidence supports it.
4. **Sanity checks.** Apply the [PDB gate](skill/checklists/pdb_sanity_gate.md): molecule class, organism, chain type/length, method, state, citation topic, and sequence correspondence. Retain rejected candidates. Resolve local labels with the [motif checklist](skill/checklists/local_motif_nomenclature.md); use the [rationale checklist](skill/checklists/biological_rationale.md) for construct/function hypotheses.
5. **Rank by supported use.** Follow the [rubric](framework/SCORING_RUBRIC.md) and [candidate schema](skill/schemas/template_candidate.schema.json). Explicitly assign role, tier, confidence, evidence, caveats, and use. [template_scorer.py](scripts/template_scorer.py) only sorts/displays supplied candidates; it does not score evidence or read `configs/scoring.yaml`. High confidence cannot upgrade an analog into an exact/global template. Separate global scaffold reuse from local motif remodeling.
6. **Deliver.** Write all five files below, review the [final checklist](skill/checklists/final_report_checklist.md), and run validation. Manually review biological conclusions, sources, and coverage after format checks.

## Output contract

| File | Contents |
|---|---|
| `target_profile.json` | Input-schema profile; residue count matches sequence. |
| `evidence_table.json` | JSON **array** of evidence items, following the [table schema](skill/schemas/evidence_table.schema.json). |
| `ranked_templates.json` | Object following the [ranking schema](skill/schemas/ranked_templates.schema.json), including target ID, candidates, rejects, uncertainties, and modeling strategy. |
| `modeling_constraints.md` | Supported constraints with evidence references; uncertain regions and remodeling needs. |
| `final_report.md` | Follow the [report template](templates/final_report_template.md): metadata, paired targets, templates, literature, constraints, rationale, strategy, negatives, sources, and live/offline status. |

Structured target IDs must agree. **An empty `ranked_templates` list is valid** when no usable template is supported: record why, search scope, uncertainty, and next modeling steps. Never fill a table with guessed templates. The [ranking template](templates/ranked_templates_template.json) starts empty. `final_report.schema.json` is for an optional JSON report; no sixth output is required.

From the installed skill directory, substitute the user's absolute input/output paths:

```bash
python scripts/validate_artifacts.py --target /path/to/target.yaml
python scripts/query_generator.py /path/to/target.yaml
# After researching and writing all five files:
python scripts/validate_artifacts.py --outputs /path/to/target-results
```

Validation checks schemas including local references, sequence symbols/count, matching output target IDs, and five nonempty files. It does not verify Markdown claims, source accuracy, or search completeness.

## Regression examples

- [R2350](examples/R2350_C7_2/outputs/final_report.md): the saved case uses 7EZ0 as global scaffold while requiring C7.2 receptor remodeling. State auxiliaries do not remove that caveat.
- [R2345](examples/R2345_R10C03/outputs/final_report.md): a shared library prefix supports source-family context, not identity, confirmed function, or a structural template. Retain empty ranking and negatives.

These are offline replays, not fresh database verification. Do not reuse their conclusions for new targets without checking the evidence.

## Boundaries

Use public scientific information only. Public lab pages and publications provide scientific provenance, not permission to profile researchers. Do not infer unpublished proprietary information from personal data. Keep failed searches and rejected candidates visible. Never promote a PDB ID without checking its entry and relevant chains.
