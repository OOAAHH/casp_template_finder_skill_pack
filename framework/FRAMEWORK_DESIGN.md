# CTTI Framework Design

CTTI = CASP Target Template Intelligence.

## Goal

Build a reproducible and high-concurrency framework that converts CASP target FASTA + metadata into ranked structural templates and modeling constraints.

## Core pipeline

```text
Target YAML
  ↓
Parser
  ↓
Query Generator
  ↓
Parallel Adapters
  ├── CASP
  ├── RCSB / PDBe / EMDB
  ├── PubMed / PMC / journal pages
  ├── Rfam / RNAcentral / NCBI
  ├── web search fallback
  └── sequence alignment tools
  ↓
Evidence Normalizer
  ↓
Evidence Graph
  ↓
Template Scorer
  ↓
Human Review Checkpoints
  ↓
Report Generator
```

## Recommended package layout

```text
ctti/
├── cli.py
├── parser/
│   ├── fasta.py
│   ├── casp_metadata.py
│   └── target_relation.py
├── query/
│   ├── generator.py
│   └── spelling_variants.py
├── adapters/
│   ├── casp.py
│   ├── rcsb.py
│   ├── emdb.py
│   ├── pubmed.py
│   ├── pmc.py
│   ├── rfam.py
│   ├── rnacentral.py
│   └── web.py
├── sequence/
│   ├── blast.py
│   ├── nhmmer.py
│   ├── cmsearch.py
│   └── pairwise.py
├── evidence/
│   ├── schema.py
│   ├── normalizer.py
│   ├── graph.py
│   └── dedupe.py
├── scoring/
│   ├── template_score.py
│   ├── state_score.py
│   └── confidence.py
├── reports/
│   ├── markdown.py
│   ├── docx.py
│   └── json_export.py
└── review/
    ├── contradiction_check.py
    └── hallucination_guard.py
```

## CLI shape

```bash
ctti run target.yaml --mode full --format json,md,docx
ctti batch targets/*.yaml --workers 32
ctti compare R2336 R2337s0
ctti score candidates.json --target target_profile.json
ctti report R2350 --format md
```

## MVP modules

Phase 1 should implement:

- `parse_target.py`
- `query_generator.py`
- `rcsb_adapter.py`
- `pubmed_adapter.py`
- `template_scorer.py`
- `markdown_report.py`

Phase 2 should add:

- local motif resolver
- figure/supplement miner
- evidence graph
- docx exporter
- batch/cache layer

Phase 3 should add:

- automatic restraint extraction from mmCIF/PDB
- model-preparation output for RNA/RNP modeling engines
- evals and regression tests using R2334/R2336/R2337s0/R2350

## Human review checkpoints

- After weak-signal extraction.
- After template candidate generation.
- After scoring but before final report.
- Whenever an exact-looking template conflicts with state or chain composition.

## Reproducibility

Every output report should include:

- query strings used
- database endpoints or web pages accessed
- retrieval date
- negative findings
- reason for accepted/rejected templates
