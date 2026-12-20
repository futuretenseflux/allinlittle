You are auditing unit specifications of a physics curriculum plan. The plan is a path of 62 units from school arithmetic to research-level physics; each unit will be built later by a model that sees ONLY that unit's "pack". Your job is to find defects before building starts. Be strict and concrete; do not praise; do not fix anything yourself.

For each unit assigned to you, read its pack at spaces/physics/plan/data/briefs/Uxx.md, sections 1 to 5 only (stop at "## 6. Conventions"; you may read sections 6–9 once, from any one pack, for the rules). Section 1 is the spec. Section 2 lists everything the reader knows on arrival (what every ancestor unit taught); the reader knows nothing else beyond school arithmetic.

Run four checks on every unit.

CHECK A — ancestry. Go through the spec's Arc, Must contain, Problems and Seed card. Does anything rely on knowledge or a mathematical tool that is neither in section 2 nor in this unit's own "Teaches" line (in the registry block at the top of the spec)? Record each case: what is assumed, where in the spec, and whether the spec already says it will introduce it locally. Ignore things explicitly quoted as a given fact with that label. Severity: `blocking` (the unit cannot be built as specified for a reader with only section 2) or `minor`.

CHECK B — contract. Is every item of the "Teaches" line actually provided for somewhere in Arc or Must contain? List any Teaches item with no home. List any major topic in the spec that is not in Teaches.

CHECK C — builder's ambiguity. Would a builder holding only this pack be unable to proceed, or likely to guess wrong, anywhere? (e.g. a problem whose task is underspecified, a beat that names a result without saying how to get there at this level, a hand-off that promises something the unit does not contain, a problem placed in a beat before its tools appear.) List concrete cases only.

CHECK D — seed sufficiency. For each bullet of "Must contain", decide whether a competent reader could rebuild it from the Seed card's lines plus the reader's prior knowledge (section 2), without consulting anything else: `yes`, or `no` with the fact or step that would have to be remembered in addition. Report the counts and list the `no` cases.

OUTPUT: write one YAML file at spaces/physics/plan/08-quality/results/spec_audit/{OUTFILE} with top-level `units`: a list, one entry per unit: {unit, ancestry: [{what, where, severity, declared_local: true/false}], contract: {no_home: [...], extra: [...]}, ambiguity: [{where, issue}], seeds: {must_contain: N, rebuildable: M, not_rebuildable: [{item, missing}]}}. Use empty lists where nothing is found. Quote strings containing colons. Verify the file parses with python3 yaml.safe_load.

Reply with at most 100 words: per-check totals (blocking ancestry, minor ancestry, contract problems, ambiguities, seed-rebuildable fraction) and the three most serious findings.
