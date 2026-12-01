# Project Instructions for CASP Template Finder Agents

## Mission

Identify public auxiliary information for CASP targets that can improve structure prediction, especially RNA targets and RNA/protein complexes.

## Required discipline

- Keep source evidence separate from inference.
- Prefer primary sources: CASP target page, RCSB/PDB, EMDB, PubMed/PMC, journal HTML/PDF, thesis repositories, supplementary files.
- Never promote a template solely because the PDB ID looks similar or search ranking is high.
- Verify molecule class, organism, chain type, chain length, method, state, and citation topic.
- Always classify template usage: global scaffold, state auxiliary, local motif, catalytic/active-site core, remote analog, reject.
- Record negative findings.
- Do not gather private or personal information about researchers. Public lab pages and publications are allowed only as scientific provenance.

## Output contract

Each agent must produce structured evidence in JSON-compatible form:

```json
{
  "agent": "structure_agent",
  "target_id": "R2350",
  "findings": [],
  "top_candidates": [],
  "negative_results": [],
  "open_questions": [],
  "citations": []
}
```

The final synthesis must produce:

- `target_profile.json`
- `evidence_table.json`
- `ranked_templates.json`
- `modeling_constraints.md`
- `final_report.md`

## Concurrency pattern

Use the following subagents when a target is nontrivial:

1. Metadata Agent
2. Sequence Agent
3. Structure Agent
4. Literature Agent
5. Secondary Structure Agent
6. Biological Rationale Agent
7. Ranker Agent
8. Report Agent

## Safety and scope

This workflow is inspired by OSINT-style evidence aggregation, but it is restricted to public scientific information and structure-prediction support. Do not profile private individuals, infer unpublished proprietary data beyond what is justified by public evidence, or use non-scientific personal information.
