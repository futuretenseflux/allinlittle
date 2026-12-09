---
id: A12
title: "AI for science"
leaves_after: [U41]
hours: 100
frontier_cards: [fc-ai-science]
as_of: 2026-12-09
---

## Scope
AI for science uses learned models to predict, simulate and propose things about the physical world: molecular structure, materials, weather, and increasingly whole research loops run by agents. Its distinctive problems are symmetry in 3-D data, emulating expensive simulators, evaluation that does not leak the future, and the fact that the final evidence is an experiment, not a test set. Graph learning in general is A16; generative modelling methods are A06; uncertainty methods are A10; agent harnesses are A02.

## What the trunk already gave you
- **U22** (K-SHARE): translation equivariance (d) and message passing built small (b). B1 extends both to rotations in 3-D.
- **U18**: Gaussian processes and calibration at *use*. A10's B2 is the place to deepen GPs if a project needs them.
- **U29–U30**: flows, the score, diffusion and flow matching (b). Structure-generating diffusion is this on coordinates.
- **U35** (K-CACHE): search with a learned guide.
- **U36**: compounding error when a model consumes its own outputs. Autoregressive emulators fail this way.
- **U37** (K-SCALE): counting compute; general methods versus built-in knowledge, the live debate about equivariance.
- **U39–U40**: generate-then-check, tool-using agents. "AI scientist" systems are these with a laboratory or simulator as the checker.
- **U41**: structure prediction, weather and materials met as cards. This Ascent takes them to *build* and *use*.
- **U44**: reading and critiquing claims; essential where the evidence is proprietary.

## Bridge units

### B1 · Symmetry in three dimensions (9 h)
Must teach:
1. Rotations, translations, reflections and permutations as groups; invariant versus equivariant outputs (energy versus forces) (d).
2. Distance-based invariant message passing, and what it cannot see (chirality) (d).
3. An E(n)-equivariant layer that updates coordinates as well as features (b).
4. Interatomic potentials: forces as the negative slope of a learned energy, by automatic differentiation (d, b).
5. Built-in equivariance versus augmentation with random rotations (u); higher-order (spherical-harmonic) features (m).

Exercises:
- Build an EGNN layer in the Bench; test equivariance numerically by rotating the input. Atoms I3, G2, D5. `cpu-laptop`. Done when rotated outputs match to 1e-5 and a planted bug (coordinates updated with unnormalised directions) is caught by the same test.
- Fit energies and forces of a small Lennard-Jones cluster with an invariant model and with a plain MLP plus rotation augmentation, at three training sizes. Atoms X1, X6, X4. `cpu-laptop`. Done when force error against training size is plotted for both, with seeds.

Cards: EGNN, learned interatomic potential.

### B2 · Emulating a simulator (8 h)
Must teach:
1. Learning one step of a simulator and rolling it out; error growth recognised from U36 (b).
2. Baselines that every emulator must beat: persistence, climatology, the simulator at lower resolution (b).
3. Skill scores; ensembles; the continuous ranked probability score as a proper scoring rule (d, b).
4. Data from reanalysis and simulation archives, and what a model trained on them inherits (m); meshes on the sphere (m).

Exercises:
- Simulate springs-and-masses on the Scatter; train a message-passing one-step model; roll out 200 steps. Atoms I5, X5, V1. `cpu-laptop`. Done when rollout error against horizon is plotted against persistence and the point where the model loses to persistence is reported.
- Derive CRPS for a Gaussian forecast; build an ensemble of five one-step models and score it. Atoms D2, X4, C2. `cpu-laptop`. Done when ensemble CRPS is compared with the best single member and the spread–skill relationship is plotted.

Cards: autoregressive emulator, ensemble forecast.

### B3 · Splits, loops and trust (8 h)
Must teach:
1. Splits that measure generalisation: time split, sequence- or structure-similarity split, scaffold split (d, b).
2. Confidence scores against real error (pLDDT-style) (u).
3. Evaluator-driven program search: a language model mutates programs, an automatic scorer selects, recognised from U10's evolutionary search and U39's generate-then-check (b).
4. Active learning: choose the next experiment by expected gain, recognised from U31 (u).
5. Auditing an autonomous research claim: what was checked, by whom, and against what prior literature (u).

Exercises:
- On a public molecular property set, compare random and scaffold splits for a fingerprint model. Atoms G4, X1, R2. `cpu-laptop`. Done when the gap between the two test errors is reported with seeds and explained.
- Build a mini evolutionary loop where a free-tier model mutates a Python bin-packing heuristic and a scorer selects. Atoms S4, I3, X3. `cpu-laptop`. Done when best score against generation is plotted for two scorers, one of which leaks the test instances, and the leak is visible.

Cards: evaluator-driven program search, active learning (meet).

## The ladder (seed, dated)

1. **Highly accurate protein structure prediction with AlphaFold** — Jumper et al., 2021, Nature, https://www.nature.com/articles/s41586-021-03819-2. Moved (from physics-based folding and earlier networks): Shape, end-to-end coordinates with equivariant structure modules; Given, sequence alignments plus the PDB. Questions: What do the alignments contribute? How is confidence predicted? Which CASP split guards against leakage?
2. **Learning skillful medium-range global weather forecasting (GraphCast)** — Lam et al., 2023, Science, arXiv:2212.12794, https://arxiv.org/abs/2212.12794. Moved (from numerical weather prediction): Finder, a learned one-step map on a mesh, rolled out; Given, reanalysis. Questions: Why a multi-mesh? How is rollout trained? What are the evaluation baselines?
3. **De novo design of protein structure and function with RFdiffusion** — Watson et al., 2023, Nature, https://www.nature.com/articles/s41586-023-06415-8. Moved (from rung 1): Goal, generate new structures rather than predict given ones; Finder, diffusion recognised from U30. Questions: What is noised? How is a design conditioned on a target? What fraction was tested in the lab?
4. **Towards an AI co-scientist** — Gottweis et al., 2025, arXiv:2502.18864, https://arxiv.org/abs/2502.18864. Moved: Given, the literature and a research goal; Finder, many model instances generating and ranking hypotheses by tournament. Questions: What is the tournament's scoring rule? Which claims were tested experimentally? What would count as failure?
5. **Boltz-2** — Passaro et al., 2025, bioRxiv 10.1101/2025.06.14.659707, https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/. Moved (from rung 1): Shape, co-folding of proteins with ligands plus an affinity head; open weights. Questions: What is affinity compared against? How was the test split built? Where does it fail?
6. **AlphaEvolve** — Novikov et al., 2025, arXiv:2506.13131, https://arxiv.org/abs/2506.13131. Moved (from FunSearch-style search): Shape, whole programs evolved; Evidence, automatic evaluators. Questions: What sets the limits of discovery? How are evaluators protected from exploitation? Which results are checkable by you?
7. **Skillful joint probabilistic weather forecasting from marginals (FGN)** — first author [unverified], 2025, arXiv:2506.10772, https://arxiv.org/abs/2506.10772. Moved (from rung 2): Goal, a proper score on marginals that yields joint ensembles. Questions: Why train on marginals? How are joint statistics checked? What is the cost per member?
8. **Kosmos: an AI scientist for autonomous discovery** — Mitchener et al., 2025, arXiv:2511.02824, https://arxiv.org/abs/2511.02824. Moved (from rung 4): Finder, long autonomous runs of analysis and literature search; Evidence, an external audit of statements. Questions: How was accuracy of statements judged? What would independent replication require? Which findings were novel?

## Reproductions
1. **Structure prediction confidence** (rungs 1, 5). ESMFold or Boltz-2 inference on a few small proteins with known PDB structures; compare TM-score with predicted confidence. `colab-free`. Survives: confidence tracks error, imperfectly. Does not survive: complexes and novel folds at scale.
2. **A small weather emulator** (rung 2). A small graph network on a coarse WeatherBench 2 ERA5 subset predicting 500 hPa geopotential 24 h ahead, against persistence and climatology. `colab-free`. Survives: emulators beat persistence at short range and baselines decide the story. Does not survive: absolute skill and long rollouts.
3. **Mini-AlphaEvolve** (rung 6). A free-tier model mutates bin-packing or cap-set heuristics, with an automatic scorer. `cpu-laptop`. Survives: the evaluator, not the model, sets what can be discovered. Does not survive: problems whose evaluation is slow or physical.

## Extensions
- On reproduction 1: mutate one residue at a time across a hydrophobic core. Predict whether confidence drops, run, report.
- On reproduction 2: train with one-step loss versus a four-step rollout loss. Predict which wins at 72 h, run, report.
- On reproduction 3: give the scorer fewer test instances. Predict how much the evolved heuristic overfits, run, report.

## First projects
- **Leak-resistant evaluation of AI-scientist output.** Open: benchmarks reward rediscovery. First experiment: twenty findings from papers published after a model's cutoff; ask an agent to rediscover them from pre-cutoff data and score novelty against the literature. Result: a small, dated benchmark and its failure modes.
- **Out-of-distribution co-folding.** Open: how far co-folding generalises from training ligands. First experiment: split a public protein–ligand set by ligand similarity to training data; plot open-model error against similarity. Result: an error-versus-distance curve.
- **Calibrating ensembles for extremes.** Open: ERA5 has few extremes. First experiment: in B2's emulator or a coarse ERA5 subset, compare spread–skill on the top 1% of events versus all. Result: a calibration gap for extremes, with seeds.
- **Cheap evaluators in a discovery loop.** Open: can a fast surrogate stand in for a slow evaluator? First experiment: mini-AlphaEvolve where a learned surrogate scores most candidates and the true scorer scores the top few. Result: discovery rate against true-scorer budget.
- **Auditing a long autonomous analysis.** Open: experts cannot read 42,000 lines. First experiment: plant five errors in an agent-produced analysis of a public dataset; test which audit strategy finds most in two hours. Result: a recall table per strategy.

## Watch list
CASP and CAPRI rounds; WeatherBench 2 and ECMWF ML scorecards; Matbench Discovery; bioRxiv; Nature and Science; Google DeepMind, Isomorphic, IPD (Baker lab), MIT Jameel Clinic, FutureHouse/Edison and Microsoft Research AI for Science blogs; NeurIPS AI4Science and GEM workshops. Current numbers are in `fc-ai-science`.

## Regeneration notes
Re-research: open versus closed co-folding engines (IsoDDE claims cannot be checked), all-atom design (RFdiffusion3), operational weather ensembles, and autonomous research agents with independent audits. Confirm rung 7's first author. Tripwires: an AI-designed drug candidate passing Phase II with clear attribution; an agent's discovery independently replicated with no human-chosen hypothesis (B3 item 5 becomes a full unit); ML models replacing physics-based prediction as a major centre's primary forecast (B2's baselines section changes); a transformer with no symmetry bias leading interatomic benchmarks at equal compute (B1 item 5 moves to *build*).
