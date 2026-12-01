# Biological Rationale Checklist

Use this when the target includes a mutant, engineered construct, selected motif, state, ligand, or paired target.

- [ ] What functional feature is changed or captured?
- [ ] Why might the experimentalists make this target?
- [ ] Is the target testing global fold, local motif, active site, ligand binding, or conformational transition?
- [ ] If a mutation is present, what native feature does it replace?
- [ ] Is the introduced feature natural, selected, designed, or random?
- [ ] Does prior literature say it preserves affinity, specificity, folding, activity, or kinetics?
- [ ] Is the feature naturally rare or absent despite working in vitro?
- [ ] What structural change is expected?
- [ ] Which template should preserve global scaffold?
- [ ] Which local evidence should drive remodeling?

Output:

```yaml
biological_rationale:
  feature_changed: canonical tertiary receptor
  introduced_feature: C7.2 selected receptor
  rationale:
    - tests modularity
    - keeps function while changing local geometry
    - probes global-local coupling
  modeling_focus: local receptor geometry within preserved scaffold
```
