# Roadmap

## Phase 0: Manual Skill Package

- Compile SKILL.md.
- Compile checklists.
- Compile examples from R2334/R2336/R2337s0/R2350.
- Define JSON schemas.

## Phase 1: MVP CLI

Implement:

- target YAML parser
- query generator
- simple pairwise chain-length checks
- manual candidate JSON input
- template scorer
- Markdown report generator

## Phase 2: Database adapters

Add:

- RCSB search and FASTA retrieval
- PubMed/PMC search
- EMDB lookup
- Rfam/RNAcentral lookup
- cache and retries

## Phase 3: Evidence graph

- Normalize all evidence items.
- Deduplicate citations.
- Build evidence graph linking targets, motifs, organisms, structures, papers, figures, and constraints.
- Add contradiction detection.

## Phase 4: Modeling integration

- Export template graph.
- Export local motif constraints.
- Export secondary structure constraints.
- Export state ensemble hypotheses.
- Prepare inputs for RNA/RNP modeling tools.

## Phase 5: Evaluation

- Use R2334/R2336/R2337s0/R2350 as regression targets.
- Score whether the system recovers the expected key templates and constraints.
- Add negative-hit evals such as misleading PDB-ID-only matches.
