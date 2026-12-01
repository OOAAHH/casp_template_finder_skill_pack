# Local / Lab Nomenclature Resolver

Trigger labels include clone-like or lab-specific names such as C7.2, C7.10, C7.34, R(C7.2), IC3, Ta.it.I1, P.li.LSUI2.

## Required steps

- [ ] Search exact label alone.
- [ ] Search exact label plus molecule family.
- [ ] Search exact label plus scaffold organism.
- [ ] Search exact label plus “motif”, “tetraloop receptor”, “in vitro selection”, “chemical mapping”, “SWA”, “Rosetta”, “FARFAR”.
- [ ] Determine whether the label is:
  - [ ] natural motif
  - [ ] selected motif
  - [ ] clone ID
  - [ ] local mutation
  - [ ] global state
  - [ ] database family
  - [ ] lab construct
- [ ] Extract motif sequence signature.
- [ ] Align motif signature to target and scaffold.
- [ ] Identify local coordinates or approximate region.
- [ ] Search figures and supplements.
- [ ] Search for model coordinates or probing data.
- [ ] Decide whether the label affects global scaffold, local motif, or both.

## Output

```yaml
local_nomenclature:
  label: C7.2
  type: in_vitro_selected_tetraloop_receptor
  structural_scope: local_motif
  sequence_signature: CCUGUAC ... GAUGG
  modeling_action: remodel local receptor; keep global scaffold separate
```
