# Data Model

## Target profile

```json
{
  "target_id": "R2350",
  "sequence_type": "RNA",
  "sequence_length": 389,
  "raw_name": "Tetrahymena Ribozyme C7.2 mutant RNA",
  "raw_organism": "Modified from Tetrahymena thermophila natural variant",
  "normalized_organism": "Tetrahymena thermophila",
  "construct_type": "C7.2 mutant RNA",
  "method": "EM",
  "additional_information": null,
  "sequence": "..."
}
```

## Evidence item

```json
{
  "evidence_id": "E0001",
  "target_id": "R2350",
  "type": "structure_database",
  "source": "RCSB",
  "source_url": "https://www.rcsb.org/structure/7EZ0",
  "claim": "7EZ0 is Apo L-21 ScaI Tetrahymena ribozyme",
  "evidence_strength": "direct_evidence",
  "retrieved_at": "YYYY-MM-DD",
  "notes": "Use as global scaffold template"
}
```

## Template candidate

```json
{
  "template_id": "7EZ0",
  "source": "RCSB",
  "tier": 0,
  "confidence": 0.92,
  "template_role": "global scaffold template",
  "molecule_class": "RNA ribozyme",
  "organism": "Tetrahymena thermophila",
  "state": "apo L-21 ScaI",
  "chain_match": {
    "target_length": 389,
    "template_chain_length": 387,
    "identity": 0.99,
    "coverage": 0.99
  },
  "recommended_use": "Build global ribozyme scaffold; remodel C7.2 local receptor"
}
```

## Target relation

```json
{
  "target_id": "R2336",
  "related_target_id": "R2337s0",
  "relation_type": "alt_conformation_or_state_pair",
  "evidence": "CASP additional information says compared with R2337s0",
  "modeling_implication": "Use R2337s0/postcat as endpoint reference for R2336/precat"
}
```

## Biological rationale

```json
{
  "target_id": "R2350",
  "feature_changed": "canonical GAAA/11nt receptor-like tertiary contact",
  "introduced_feature": "C7.2 in vitro-selected tetraloop receptor",
  "reason_to_use": [
    "tests RNA tertiary motif modularity",
    "preserves receptor function while changing local geometry",
    "naturally rare/absent despite strong binding"
  ],
  "predicted_modeling_focus": "global scaffold preserved, local receptor geometry remodeled"
}
```
