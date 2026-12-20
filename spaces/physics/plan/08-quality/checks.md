# Quality checks: what was run, what it found, what changed

Plan dated 20 December 2026. Global optimality of something this size cannot be proved and is not claimed. What follows is every check that could actually be run, with its numbers. Raw outputs are in `08-quality/results/`. The mechanical checks can be rerun at any time:

```
python3 scripts/stamp_specs.py && python3 scripts/build_coverage.py && python3 scripts/make_tables.py
python3 scripts/validate.py          # writes 08-quality/results/validation_report.md
python3 scripts/make_brief.py --all  # regenerates the builder packs
```

## Summary

| # | Check | Result | What changed because of it |
|---|---|---|---|
| 1 | Mechanical validation of the whole plan | 0 hard failures, 2 warnings | Order, Forms and techniques repaired until it passed |
| 2 | Coverage against an independent inventory of 964 topics | Every item placed: 846 in the trunk (49 of them added after the audit), 118 in Ladders | 49 items added to 29 units' ledgers; 118 assigned to Ladder rungs |
| 3 | Solvability of 72 real qualifying-exam problems | 63 ready, 9 partial, 0 not ready | 7 missing tools added to U10, U18, U20, U39 |
| 4 | Removal tests on units, Forms and problems | No removable unit; 516 problems cut to 477 | 39 problems cut; many rewritten as variants |
| 5 | Forms fit test on 160 random topics, two annotators | 71% carried at least partly, 22% essentially a Form, 22% not carried | The strategy's claim was scaled back |
| 6 | Ancestry: can each unit be built from what its ancestors taught? | About 20 structural faults, then 4 blocking and 337 minor in a full audit | 17 prerequisite changes, 5 topics moved between units, new mechanical check |
| 7 | Spec audit of all 62 units (contract, ambiguity, seeds) | 70 ledger items with no home, 430 ambiguities, 63% of content rebuildable from seed cards | Every spec revised by its writer |
| 8 | Physics review of all 62 specs | 25 findings (10 errors, 10 misleading, 3 ill-posed, 2 convention) | All corrected |
| 9 | Pilot builds and readability test (two half-units, two rounds) | Both fail after two rounds; defects found and halved | Test, conventions, guide, template, pack generator and U02's hours changed |
| 10 | Re-audit of a random eight revised specs | Counts did not fall: 1 blocking, 63 ambiguities, 55% seed-rebuildable | Two specs corrected; the rest recorded as open |

## 1. Mechanical validation

`scripts/validate.py` checks, and fails on any breach of:

- every prerequisite precedes its unit; no cycles;
- each of the 25 Forms is forged exactly once, seeded only before its forge and used only after it; every unit that uses a Form descends from the unit that forged it; each Form is recognised in at least three later units in at least two other Books;
- the Sun question appears in each of Books 0–VIII;
- every spec has the twelve required sections, a parsing problems block, valid problem kinds and technique ids, a `why` for every problem, a Rosetta line for every Form the registry lists, and no register key that does not exist;
- every one of the 96 techniques is practised in at least two different units;
- every benchmark item is located in a unit or Ladder that exists, or excluded with a reason;
- every Ladder has its sections, three to five rungs, parsing problem blocks, valid register keys, and an account of every benchmark item it owes.

Current state: **0 hard failures.** Two warnings: no benchmark item points to U62 (how to enter a research field; no syllabus lists it), and one rung of L11 has no computational or data problem.

Headline figures from the report: 62 units, 1,084 planned hours; 25 Forms forged once and recognised 179 times (7.2 each); 477 problems (estimate 79, derive 214, explain 10, compute 63, experiment 30, data 16, regenerate 61, open 4); 433 seed-card lines; 15 Ladders with 66 rungs and 221 rung problems; 191 register entries, 159 of them cited.

## 2. Coverage

**Method.** Two helpers, forbidden to read the plan, compiled the benchmark from external sources (441 exam-level topics; 523 beyond, rated A or B). Four further helpers, told to be strict and to look for gaps, compared each topic with the `teaches` lists and graded it *named*, *implied* or *gap*.

**First result (before any repair).** Named 749, implied 48, gap 167. Of the gaps, 48 were topics the auditors judged any physicist should know. The serious clusters were: numerical methods (quadrature, root finding, floating point, linear solvers, random numbers, molecular dynamics); parts of complex analysis (branch cuts, analytic continuation, conformal mapping) and of Fourier analysis (convolution, Parseval, Laplace transform); and scattered single topics (rolling motion, d'Alembert's principle, Gibbs phase rule, ergodic hypothesis, Moseley's law, vorticity, the Lorenz system, POVMs, the Jaynes–Cummings model, differential forms, magnitudes and photometry).

**Repair.** All 48, and one more found later, were added to the ledger of the unit where they belong (`data/coverage_overrides.yaml` lists each). The other 118 gaps, all rated B, were assigned to Ladders, and each Ladder's "Coverage owed" section names the rung that teaches each one.

**Final state.** Table in `02-map/README.md`. All 441 exam topics and all 308 A-rated topics are in the trunk. No benchmark item is excluded.

**How far to trust it.** The benchmark compilers could open only some of the sources they looked for and say so. The grades are a model's reading of one-line ledger entries. "Implied" (48 items) is the soft grade; the auditors themselves flagged a handful as their weakest calls. Coverage of a topic in a ledger says the topic is taught, not that it is taught well.

## 3. Real exam problems

A helper collected 72 problems from posted qualifying exams of four universities (`08-quality/qual_problem_sample.yaml`: 14 mechanics, 16 electromagnetism, 18 quantum, 14 thermal, 10 general) and described each in its own words. A second helper worked out what each solution needs and checked every need against the ledger (`results/qual_solvability.yaml`).

Result: 63 ready, 9 partial, 0 not ready. Quantum mechanics 18 of 18; electromagnetism was weakest at 12 of 16. The nine partial cases named eight missing tools: the Lagrangian of a continuous string; magnetic circuits and force by virtual work; Faraday rotation; the magnetic scalar potential with boundary conditions on **B** and **H**; an intensity-dependent refractive index; Bose integrals and condensation in low dimensions; Landau diamagnetism; and the dark-matter argument (taught, but later than the cut-off used for the test). The first seven were added to U10, U18, U20 and U39.

This shows the tools are present. It does not show a reader could wield them under time pressure.

## 4. Removal tests

**Units.** Three supports were checked for each unit: is it a prerequisite of something; do benchmark items live in it; does it forge or carry a Form. Seven units are leaves (U21, U36, U44, U45, U56, U61, U62); each is justified by the benchmark items it houses (the validation report gives the count per unit) and by the Ladders that start from it. No unit lacks all three supports. No unit was cut; two were re-cut instead: U56 lost compact stars to U58 and shrank from 16 to 12 hours, and U55 lost black-hole thermodynamics to U61.

**Forms.** The recurrence rule (three later units, two other Books) is the removal test for a Form. Two Forms failed it during repairs to the prerequisite graph (F16 and F22 each lost recognitions when units that were not descendants of their forge had to drop them) and were kept only because honest recognitions existed elsewhere (F16 in U48, where tree diagrams are the stationary-phase approximation; F22 in U49, where the classical field is the mean field and loops are fluctuations).

**Problems.** The first drafts had 516 problems, 8.3 per unit. The validator flagged 96 as carrying no technique that is scarce elsewhere. Each writer reviewed their flagged problems under the instruction to cut unless the `why` named a unique experience: 39 were cut (some units also gained a problem to satisfy the two-unit rule for a technique), leaving 477, 7.7 per unit. Fifty-two flagged problems remain on their writers' judgment; the list is in the validation report. They are the next to go if a reader's time is shorter than planned.

## 5. Do the Forms carry physics?

A random sample of 160 of the 964 benchmark topics was given to two independent annotators with only the list of 25 Forms. For each topic: which Form carries it, if any, and whether the topic is essentially that Form applied to a system (A), partly carried but needing substantial content of its own (B), or not carried (N). They were told that forcing a fit would spoil the test.

| | Annotator 1 | Annotator 2 | Both agree |
|---|---|---|---|
| A: essentially a Form | 38 (24%) | 46 (29%) | 35 (22%) |
| B: partly carried | 79 | 75 | |
| N: not carried | 43 (27%) | 39 (24%) | 35 (22%) |
| Carried at all (A or B) | 117 (73%) | 121 (76%) | 113 (71%) |

Agreement on carried versus not: 92.5%, Cohen's κ = 0.80. Where both said carried, they named the same primary Form in 84 of 113 cases and overlapping Forms in 102. Every Form was used at least once; F25 once, F03 and F16 three times each.

The 35 topics neither annotator could attach to a Form are instructive: basic mathematical objects (matrices, coordinate systems, probability distributions), numerical methods (quadrature, Runge–Kutta, Lanczos), instruments and methodology (detectors, systematic errors, the look-elsewhere effect), protocols (teleportation, key distribution), and facts of nature (parity violation, the Hubble law, active galactic nuclei).

**Consequence.** The first draft of the strategy said most of a physics course is re-derivation. The measured statement is: Forms shorten about three-quarters of topics and replace about a quarter; a fifth of physics is tools and facts that must simply be taught. The strategy text now says this, and the uncarried categories were checked against the plan: mathematics is taught in-line, numerical methods were strengthened after the coverage audit, instruments and methodology have U53.

## 6. Ancestry

The plan promises that a unit can be read by someone who knows only what its ancestors taught. Three layers of checking:

1. **Spec writers** were told to respect ancestry strictly and report where the registry made that impossible. They reported about twenty cases: Forms used in units that did not descend from the forging unit (for example F09 in special relativity, which did not depend on the Noether unit), and knowledge available only by canonical order (index notation in Book II, the density matrix before optical Bloch equations, degeneracy pressure in the unit on gravitational waves, thermal and quantum physics in the unit on black holes).
2. **Repairs to the registry:** 17 prerequisite changes; five moves of content (waveguides U20→U22; Hawking radiation U55→U61; compact stars U56→U58; Johnson noise U27→U53; baryogenesis U59→U60); six Form listings dropped where the recognition was not available to that unit's readers.
3. **A mechanical check** was added: a Form may be used only in a descendant of its forge. And **a full audit** of the 62 packs then found 4 blocking and 337 minor cases of a spec relying on something outside its reader's state (blocking: Johnson noise in U27 needing circuits; identical-particle scattering in U37 needing U35; a pion problem in U49 before QCD; an early problem in U18 before its tools). All four were fixed; the minor ones were handled by the writers either by removing the dependence or by declaring that the unit introduces the item.

The cost shows in the routes: because the repairs added edges, the shortest route to cosmology rose from 718 to 952 hours and now passes through stars and the Standard Model. That is honest; the earlier figure was not.

## 7. Spec audit

Four auditors read every pack as a builder would (`results/spec_audit/audit_1–4.yaml`) and reported, across 62 units:

- **Contract:** 70 `teaches` items with no home in the spec (several were items added to the ledger after the spec was drafted; U41 had lost bonding, the transistor and the solar cell), and 150 topics present in specs but absent from the ledger (mostly small tools a unit must introduce).
- **Ambiguity:** 430 places where a builder would stall or guess: underspecified problem tasks, problems placed before their tools, hand-offs promising what the unit did not contain, results named with no route to them at the reader's level.
- **Seeds:** of 591 "must contain" items, 372 (63%) judged rebuildable from the seed card plus prior knowledge. The rest need a remembered fact or step that the card does not hold.

Every spec then went back to its writer with its audit entries, the physics findings, the rules learned from the pilot, and the removal list.

## 8. Physics review

Two expert reviewers read all 62 specs for wrong formulae, numbers and claims (`results/spec_audit/physics_1.yaml`, `physics_2.yaml`): 25 findings in 22 units; 40 units clean. Examples: the low-speed limit of the relativistic Lagrangian given with the wrong sign of the rest-energy term; Mercury's precession said to scale as the square of GM/rc²; superexchange offered as the origin of iron's ferromagnetism; normal modes called orthogonal when unequal masses make them only mass-orthogonal; dimensional estimates of fine and hyperfine structure off by a factor of fifteen; a leapfrog integrator set on a system for which the simple form is not symplectic. All were corrected by the writers, who rejected none.

Twenty-five errors in specs written by a strong model is the base rate to expect in built text too. It is why the builder's procedure ends with an expert read.

## 9. Pilot builds

Full account in `results/pilot_readability.md`. In brief: the first halves of U02 and U29 were built from their packs alone, read cold by a smaller model and checked by an expert model, revised, and read again by fresh instances. Unsolvable problems went from one to none in each; expert-found errors from 5 to 3 and from 6 to 3; neither unit passes. The builders' logs exposed faults in the specs, the pack and the procedure, and those were fixed across the plan.

## 10. Re-audit after the fix round

A fresh auditor, with no access to the earlier audits, re-read a random eight of the revised units (U04, U05, U10, U21, U26, U42, U53, U61; seed 7).

| | Same eight units, first audit | After the fix round |
|---|---|---|
| Blocking dependencies | 0 | 1 (U21: the Gaussian beam had no derivation route; since fixed) |
| Minor dependencies outside the reader's state | 42 | 52 |
| Ledger items with no home in the spec | 10 | 7 |
| Ambiguities a builder might trip on | 59 | 63 |
| Required items rebuildable from the seed card | 50 of 77 (65%) | 48 of 87 (55%) |

The fix round did not lower these counts. Two readings are possible and both are partly true. First, a fresh auditor reads differently and always finds something, exactly as the pilot's cold readers did, so the count measures the auditor's thoroughness as much as the spec's quality; the specific findings of the first audit were addressed (the writers' reports list them), and the second audit's findings are mostly new ones. Second, the specs still contain real defects at about this density: the re-audit found gate problems that ask for what the text has just derived (in U04, U26 and in U05, the exemplar the author wrote, which had not been through the fix round), a data problem whose fallback data cannot support its task (U53), and seed cards that do not reach half of a volatile unit's content (U61). U05 and U21 were corrected after this re-audit; the other findings are in `results/spec_audit/reaudit_sample.yaml` and are **not** fixed.

The practical conclusion is the one the pilot reached from the other side: a spec is not proven until a builder has built from it. The builder's procedure therefore begins with a brief that must account for every term and every problem, and ends with a build log of proposed corrections to the spec. Whether to run another editorial pass over all 62 specs before building, or to let each build correct its own spec, is a decision for the owner (`README.md`).

## What has not been checked

- No human reader. No timing. No retention.
- No Ladder was audited for physics or tested in any way beyond the mechanical checks.
- No reproduction listed in a Ladder, and no experiment or data problem in a spec, was actually carried out, except the arithmetic of U02's pilot.
- The frontier register was not re-verified after it was compiled.
- The seed-card and solvability audits were each done once, by one model.
