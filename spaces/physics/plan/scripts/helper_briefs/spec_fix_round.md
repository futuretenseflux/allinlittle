# Fix round for unit specs

You wrote a batch of unit specs earlier. Since then the plan has been audited and the registry corrected. Revise YOUR units (only yours) so that they pass. Work through these in order.

1. **Registry changes.** Re-read the entries for your units in data/units.yaml: prerequisites, Forms and `teaches` lists have changed in places (prerequisites were added so that every Form a unit uses is forged in one of its ancestors and so that needed knowledge is inherited; a few topics moved between units). Bring each spec into line: every `teaches` item needs a home in Arc and Must contain; every Form listed needs exactly one Rosetta line and no Form not listed may have one; material that left the unit's `teaches` list must leave the spec. Where you had worked around a missing ancestor that is now an ancestor, use it and delete the workaround text. The registry block between the markers is generated: do not edit it.

2. **Audit findings.** Read the entries for your units in 08-quality/results/spec_audit/audit_*.yaml (ancestry, contract, ambiguity, seeds). Fix every `blocking` ancestry item and every `no_home` contract item. For `minor` ancestry items, either remove the dependence or say in Must contain, in one clause, that the unit introduces the item locally. Fix every ambiguity that is real (a builder would stall or guess wrong); ignore ones that are only requests for more detail than a spec should carry. Use the seeds findings to improve the Seed card where one more line would make a Must-contain item rebuildable (limit still seven lines).

3. **Physics findings.** Read 08-quality/results/spec_audit/physics_1.yaml and physics_2.yaml and correct every finding for your units. If you believe a finding is itself wrong, leave the spec as is and say so in your reply with the reason.

4. **Problems.** New rules, from a pilot build: (a) no problem may ask for a result the text is required to derive first; where the text must work a standard case, the problem asks for a variant; (b) every tool a problem needs appears in an earlier beat or the same one, and the `beat` field must agree with the Arc's `[Pn]` marks; (c) an `experiment` states the setup that makes its expected accuracy reachable. Then run the removal test: the file 08-quality/results/validation_report.md lists, under "Problem removal test", problems none of whose techniques is scarce. For each of yours on that list, cut it unless its `why` names an experience no other problem in the plan gives; if you keep it, sharpen the `why`. Aim for 6–8 problems per unit; never fewer than 5; keep exactly three gates, one estimate and one regenerate. Do not renumber surviving problems (ids must stay stable); remove `[Pn]` marks of cut problems from the Arc.

5. **Technique coverage.** The rule is that every technique is practised in at least two different units. Specific assignments for this round are given in your message; satisfy them by retagging an existing problem if it honestly exercises the technique, or by replacing a weak problem. Two techniques were added to data/framework.yaml: T95 (numerical quadrature, root finding and control of numerical error) and T96 (vector and matrix algebra); retag honestly where they apply.

6. **Length.** 700–1,000 words outside the problems block and the registry block. Compactness is still a requirement.

7. **Validate.** Run `python3 scripts/stamp_specs.py` then `python3 scripts/validate.py` from spaces/physics/plan and fix every FAIL or warning naming your units. Other writers are revising other units at the same time; ignore messages about theirs, and do not edit any file except your own unit specs.

Reply with at most 120 words: per unit, problems before → after, the findings you rejected and why, and anything still unresolved.
