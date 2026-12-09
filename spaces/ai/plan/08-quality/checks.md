# Quality checks and their results

Plan dated 9 December 2026.

Eight tests were run on the plan. This file gives each test's question, method, result and what was changed because of it. Where a test failed first time, that is recorded. Raw material for every test is in `evidence/`; the mechanical checks can be rerun with `python3 scripts/check.py`, which writes `check-report.md` beside this file.

| | Test | Kind | Result in one line |
|---|---|---|---|
| T1 | Do the Five Questions fit real methods and papers? | Two independent annotators, random samples, two rounds | Fits about four methods in five; fits non-method work unevenly; annotators agree on what Moved about six times in ten |
| T2 | Does each Key recur enough to earn its place? | Mechanical | All 17 pass after 7 recognition scenes were added; 3 failed first |
| T3 | Do the keystone exercises run on a weak laptop and keep their lesson? | Implemented and timed on one CPU core | 17 experiments run within budget; lesson fully visible in 14, partly in 3 |
| T4 | Is everything in an independent map of AI accounted for? | Independent inventory, strict trace | 1,029 items traced; 18 gaps found and fixed; every weight-3 item in the trunk |
| T5 | Does every unit and exercise justify its place? | Mechanical removal tests | 1 unit flagged and kept with a reason; 0 exercises removable by a weak test |
| T6 | Is the path internally consistent? | Mechanical | 0 failures: order, prerequisites, seeds, cards, ledger |
| T7 | Can a unit be built from its spec alone, and does the readability test catch problems? | Pilot build, cold read, expert read | Built; the builder logged 22 gaps; both reads failed the chapter, as they should have |
| T8 | How large is the compression? | Estimate | About one fifth of the nominal hours of the conventional route; unmeasured |

---

## T1 · Do the Five Questions fit?

**Claim tested.** Every method can be described by five answers, and what a new method contributes can be stated as which answer Moved.

**Method.** The sample was drawn by a seeded random draw, not chosen: 60 items of kind "method" from the independent inventory (20 from each of its three files) and 60 papers dated 2025–2026 from the ladders in the research files (at most two per subfield). Two annotators, Claude Opus and Claude Haiku, each working alone and without web access, filled a card for every item, named the answer that Moved, and rated the fit *clean*, *strained* or *none*, with a note saying what was lost whenever it was not clean. They were told the useful result was an honest count of failures. Files: `evidence/grammar_test/`.

**Round one, 120 items.**

| | Items | Clean, annotator A | Clean, annotator B | Clean by both | Not clean by both |
|---|---|---|---|---|---|
| Standard methods | 60 | 50 | 54 | 49 | 5 |
| Recent papers, all | 60 | 40 | 33 | 29 | 16 |
| Recent papers that are methods (A's typing) | 29 | 24 | 25 | 23 | — |

By type of recent paper, annotator A: benchmarks 9 of 10 clean; analyses and theory 6 of 12; surveys and position pieces 1 of 5; systems and platforms 0 of 4.

Agreement on the first answer named as Moved: 66 of 120 (55%). Agreement that at least one named answer is shared: 101 of 120 (84%).

**What strained, by the annotators' notes.**

1. Contributions whose point is cost (low-precision training, serving design).
2. Work that is about a method without being one: probes, evaluations, analyses of what training instils.
3. Trust of a kind other than "works on unseen cases": privacy guarantees, security against an attacker.
4. Bundles of several independent changes (one named method that is really six).
5. Infrastructure and building blocks whose goal is trivially exactness (automatic differentiation, a matrix factorisation).
6. Standards, platform releases and opinion pieces.
7. Properties of composed systems and trends across model generations.

**Changes made.** A Cost line on the card, and "Moved: Cost" (for 1). A rule for work that is not a method: card the method it is about and name the answer it puts in question; standards, platforms and opinion pieces get no card (for 2 and 6). Several Moved answers may be listed, most important first (for 4).

**Round two, 40 fresh papers, revised scheme.** Drawn from the 98 ladder papers not used in round one.

| | Items | Clean, A | Clean, B | Clean by both |
|---|---|---|---|---|
| All | 40 | 28 | 28 | 23 |
| Methods (A's typing) | 24 | 21 | 18 | 16 |

One item each was rated *no card* and *none*. Agreement on the first answer Moved: 26 of 40 (65%); on any shared answer: 34 of 40 (85%). Annotator A used Cost in 11 rows, B in 4.

**After round two.** The definition of Evidence was widened to cover promises other than generalisation (for 3). This change has not been re-tested.

**Reading of the result.** The scheme describes most methods, old and new, well enough that a careful annotator says nothing important is lost. It is weaker on work that is not a method and it does not describe systems, trends or infrastructure. The Moved line is a useful question to ask of a paper and an unreliable label: two annotators disagree on its leading answer in a third to a half of cases. The revisions did not clearly raise the clean-fit rate on a fresh sample; they made the failures more orderly. The annotators judged recent papers from a one-line description plus their own knowledge, which is a further limit.

---

## T2 · Does each Key recur?

**Rule.** A Key is kept only if specs recognise it in at least four units across at least two Books.

**Result.** All seventeen pass, with 132 recognitions across 45 units. The table is in `check-report.md`, section 4.

**First run.** Three failed: K-EXACT (recognised only in Book VII), K-CACHE (three units), K-SCALE (two units). In each case the idea was present in later units' content and had not been staged as a recognition. Seven recognition scenes were added, to U14, U28, U35, U37, U39, U40 and U41. K-SHARE passes at the minimum of four.

**Reading.** The rule did its job by forcing a decision. The decision taken was to add the scenes. The other defensible decision is to demote K-CACHE and K-SCALE from Keys to themes; that would leave fifteen.

---

## T3 · Do the exercises run on a laptop?

**Method.** Seventeen keystone experiments, each a scaled-down version of an exercise in the trunk, were written as short standalone scripts and run on one thread of a two-core 2.1 GHz Xeon with 7 GB of memory and no GPU. Budget: ten minutes each. Where the first configuration did not show the lesson, up to three more were tried and the failures recorded. Scripts and logs: `evidence/feasibility/`.

| Experiment | Used in | Seconds | Lesson visible | Note |
|---|---|---|---|---|
| A\* against uniform-cost search on weighted mazes | U10 | 0.1 | yes | First maze design showed no advantage; costs were changed |
| Minimax, alpha–beta, Monte Carlo tree search on noughts and crosses | U12 | 3.5 | yes | |
| Value iteration against tabular Q-learning | U32, U33 | 0.9 | yes | Greedy policies agree at 20,000 episodes; values converge more slowly |
| REINFORCE with and without a baseline, pole balancing | U34 | 19 | yes | Three seeds; learning speed measured, variance not |
| DQN with and without the slow copy | U33 | 184 | yes for the ablation, partly for DQN | With the slow copy returns wobble between 101 and 200 |
| Search-guided self-play on noughts and crosses | U35 | 23 | yes | Raw network rises from 7 to 47 draws in 50 against a perfect player; never reaches 50 |
| Diffusion and flow matching on two moons | U30 | 68 | yes | One of the two distance measures tried did not track sample quality |
| Toy superposition, then a sparse autoencoder | U42 | 27 | yes | 20 of 20 features recovered, but only with a strong sparsity penalty; 5 of 20 with a weaker one |
| Bandits: three strategies; EM for a Gaussian mixture | U31, U17 | 0.5 | partly | Textbook optimism rule had the worst regret at this horizon |
| Scalar autodiff engine training a two-layer network | U06, U20 | 83 | yes | 300 steps were not enough; 2,000 were |
| Character-level transformer on names | U24, U25 | 26 to 82 | yes | Validation loss 3.56 to 1.97; mostly novel, name-like samples |
| Delayed generalisation on addition mod 97 | U20, U27 | 99 to 115 | yes | Three of three seeds: training set memorised by step 200, held-out accuracy above 95% between steps 4,100 and 4,900 |
| Sums written as text: trained lengths against longer ones, plain against reversed answers | U25 | 364 to 373 | yes | 98 to 100% exact at trained lengths, 0 of 1,000 at four and five digits; reversed answers reach 95% in 1,000 steps against 3,750. The first configuration destabilised without learning-rate decay |
| Digits: softmax regression, plain network, convolutional network, variational autoencoder | U08, U20, U22, U28 | 12 | yes | Test accuracy 96.0%, 97.8%, 97.1%: the convolutional network does not beat the plain one on 8×8 images |
| Adversarial examples against the digits network | U27 | 3 | yes | At a change of 10% of pixel range accuracy falls to 47%; random changes of that size leave 96% |
| A linear model learns the Sum | U04 | under 1 | yes | Both knobs at 1.000000 by step 200 |
| Loss against model size at four widths | U37 | 113 | partly | Loss falls with size, but the log–log points bend; a straight line fits only loosely |

**Changes made.** The training fraction for the Sum in U20 and U27 was set to the measured 40%. The builder's guide now tells builders to start every exercise from the measured configuration here. Each measured configuration, and each caution, was written into the affected spec as a note. The cautions: the optimism rule in U31 loses at short horizons; the sparse autoencoder in U42 is sensitive to its penalty; the deep Q-network in U33 learns but does not hold a perfect score; the convolutional network in U22 does not beat a plain network on unshifted 8×8 digits, so that comparison must use shifted ones; the scaling curve in U37 bends.

**Not tested.** Anything needing a language model (U38 to U41), the small vision–language model of U41, induction heads and frequency ablation in U42, and all Ascent reproductions. These are listed in `weaknesses.md`.

---

## T4 · Coverage

Method and full results are in `02-map/README.md`. In brief: an inventory of 1,029 items was compiled from textbooks and venue subject areas by helpers who did not see the plan; three other helpers traced each item to the Must-teach entry that carries it, under instruction to be strict.

| Weight | Items | Trunk, derive/build/use | Trunk, meet | Ascent only | Excluded |
|---|---|---|---|---|---|
| 3 | 216 | 211 | 5 | 0 | 0 |
| 2 | 450 | 307 | 27 | 36 | 80 |
| 1 | 363 | 73 | 21 | 100 | 169 |

**First run.** 18 gaps, ten of them weight 3. All were resolved by adding a Must-teach item to a named unit; the list is in `02-map/gaps-found.csv`.

**Limits.** 148 trunk rows carry a tracer's note that part of the item is missing. Weights are one model's judgment. The trace reads specs, not built content.

---

## T5 · Removal

**Units.** For each unit, the number of weight-2 and weight-3 map items that no other unit carries. One unit, U02, carries none, and the prologue carries no map items. Both are kept as scaffolding for readers who start from arithmetic; the reasoning is in `02-map/README.md`. The four units after Book I with the fewest unique items per hour are U27, U28, U35 and U42.

**Exercises.** An exercise is removable if every technique it practises is practised elsewhere and no atom would fall below two practices. By this test none of the 185 is removable. The test is weak: techniques are matched by name. Every one of the 37 atoms is practised at least twice; one (reproduce a published result) was below two on the first run and was fixed by tagging two exercises that are reproductions.

**Each spec** also states its own removal test in words, under "Unlocks and removal test".

---

## T6 · Consistency

`scripts/check.py` enforces, and currently passes with no failures:

- all 45 specs present, each with every required field and section;
- every prerequisite exists and comes earlier in the reading order;
- every exercise is tagged laptop CPU or free cloud GPU (174 and 11);
- every seed planted is harvested later, and a planting unit lies among the harvesting unit's prerequisites;
- the Sum appears in exactly the ten planned units;
- no durable unit references a frontier card; every referenced card exists;
- every Ascent's trunk prerequisites and cards exist.

**First runs.** Drafters and the seed check between them exposed eight missing prerequisite links (for example U34 uses an estimator taught in U28). All were added. Fifteen terms were listed as introduced in two units and were assigned to one. A further sixteen words return in a later unit with a different sense (*temperature*, *value*, *query*, *seed*); the check lists them and builders are told to say so in the text.

---

## T7 · Pilot build and readability test

**Question.** Is a spec enough to build from, and does the readability test discriminate?

**Method.** U06 (*Chains*: the chain rule and a from-scratch automatic-differentiation engine) was chosen because it is hard and was drafted by a helper, not by the plan's author. A builder model was given only the spec, the guide, the conventions, the voice file and the ledger slice, and told to record every place where these were not enough. It produced a 7,400-word chapter, exercises, Bench code, a last page and a build log. A fresh Claude Haiku then read the chapter cold against the ledger slice by the protocol in `readability-test.md`. A fresh Claude Opus read it as an expert with the spec in hand and reran the code. Everything is in `evidence/pilot/`.

**Results.**

| | Result |
|---|---|
| Build | Completed. All four exercises' reference solutions pass their done-when tests, in 0.02, 0.02, 0.10 and 6.0 seconds |
| Builder's log | 22 places where the spec or guide left it guessing |
| Cold read | **Fail.** 14 stuck points: 3 undefined terms or constructs, 2 unjustified steps, 4 references to things the reader has not seen, 3 unsourced numbers, 2 ambiguities. 5 of 5 comprehension questions answered from the chapter; first exercise partly completed |
| Expert read | **Fail.** 2 errors (a figure with a wrong arrow, repeated in the text; a contradiction about one-sided and two-sided slopes), 6 should-fix, 17 minor |

**Reading.** The spec was enough to produce a full chapter with working code. It was not enough to produce a chapter that passes, and the two readers found different things: the cold reader found what a newcomer would trip on (the `+=` shorthand used before it is explained, the word "Key" never defined in the ledger, results quoted with no visible source), the expert found what was wrong. Neither is a surprise for a first draft; the test's value is that it found them without being told where to look.

**Changes made.**

- U06's spec was corrected in eight places (the check method, datasets, a self-contradictory done-when, division, the hand-off, the counting rule, the Python it must teach).
- The builder's guide gained a section of eleven rules that apply to every unit, among them: "provided" means provided by the builder; programming constructs are ledger terms; tolerances and counting rules; what to do when timings contradict a claim.
- A builder pack is now generated for every unit (`data/packs/`), holding the ledger slice, the prerequisite cards and the beat in which each harvested seed was planted. The pilot builder had been unable to see what an earlier unit planted.
- `data/bench_api.md` now records function signatures, which the pilot builder had to guess.
- A voice rule was added: nothing in the narrative points outside what the reader holds.
- "Key" was added to the ledger at U03, where the first one is named.

**Not done.** The pilot chapter was not revised and re-read to a pass, so the loop has been shown to find problems and has not been shown to converge. One unit is a sample of one.

---

## T8 · Size of the compression

An estimate, shown so it can be challenged.

| | Hours | Basis |
|---|---|---|
| Trunk | 358 | Sum of unit estimates; 180 of them exercises |
| One Ascent | 80 to 120 | Estimate in each Ascent file |
| Conventional route to the same breadth | 1,600 to 2,000 | About 13 university courses at a nominal 120 to 150 hours, starting from school algebra |

The ratio is about one to five. None of these figures has been measured on readers. The builder's guide records estimated against actual time for every unit a reader completes, and asks for the remaining estimates to be revised after ten units; that record is the only thing that can turn this row into a result.

---

## What these checks do not establish

- That a human reader learns from the built content, or how long it takes.
- That holding the Keys lets a reader regenerate methods.
- That the durable core will stay durable.
- That any Ascent works.

These are the subject of `weaknesses.md`.
