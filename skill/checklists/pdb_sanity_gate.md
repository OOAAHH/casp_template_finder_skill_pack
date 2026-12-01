# PDB / EMDB Sanity Gate

Before accepting any structure candidate:

- [ ] Verify PDB/EMDB title.
- [ ] Verify molecule class.
- [ ] Verify organism/source construct.
- [ ] Verify chain type: RNA, DNA, protein, hybrid.
- [ ] Verify chain length and chain composition.
- [ ] Verify method and resolution/map quality.
- [ ] Verify primary citation topic.
- [ ] Verify state label.
- [ ] Verify ligands/exons/substrates/ions if relevant.
- [ ] Compare with target length and target state.
- [ ] Assign role: global scaffold, state auxiliary, local motif, catalytic core, remote analog, reject.

Reject if:

- the hit only has a similar-looking PDB ID
- molecule class is wrong
- organism and family are unrelated
- no chain matches target type/length
- citation topic is unrelated
