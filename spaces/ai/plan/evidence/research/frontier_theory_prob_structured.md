# Frontier: theory, probabilistic ML, causality, graphs, tabular/time series/recsys, continual & meta-learning

Compiled 9 Dec 2026. Paper metadata (title, first author, date) was checked against the arXiv API for every arXiv id listed. "[unverified]" marks anything not confirmed by search.

---

## 1. Theory of deep learning

### State of play
No single theory explains generalisation, but the work is now organised around one split: the lazy/kernel (NTK) regime versus feature learning. Most 2025–26 papers explain grokking, double descent and benign overfitting as a slow move from one regime to the other, driven by weight decay, signal-to-noise ratio or learning-rate size ([Litman 2026](https://arxiv.org/abs/2605.01172), [Tian 2025](https://arxiv.org/abs/2509.21519)). Optimisation theory has moved towards practice: edge-of-stability dynamics, "river-valley" landscapes, the theory of Muon and similar orthogonalised optimisers, and hyperparameter transfer beyond muP (across depth, batch size and training length) ([Mlodozeniec 2025](https://arxiv.org/abs/2512.22382)). The theory of in-context learning (ICL) is contested. One camp says transformers implement algorithms such as gradient descent inside the forward pass. The other says ICL can arise without feature learning at all ([Turnbull 2026](https://arxiv.org/abs/2611.13431)). Singular learning theory (SLT) is active but niche.

### Durable vs moving
- Durable: classical uniform-convergence bounds do not explain overparameterised networks; NTK/lazy versus mean-field/feature-learning as the organising axis; implicit bias of gradient descent (max-margin, minimum-norm); width scaling via muP; induction heads as a mechanism of ICL.
- Moving (last 18 months):
  - Grokking is increasingly treated as solved in toy settings. Spectral, minimum-norm and SLT "basin selection" accounts now give quantitative predictions ([Cullen 2026](https://arxiv.org/abs/2603.01192), [alphaXiv: spectral theory of grokking](https://www.alphaxiv.org/abs/2609.26679)).
  - Edge-of-stability generalisation bounds now depend on the full Hessian spectrum rather than on sharpness alone ([Tuci 2026](https://arxiv.org/abs/2604.19740)).
  - Optimiser theory now targets Muon and spectral optimisers specifically ([river-valley view of Muon, 2026](https://www.alphaxiv.org/abs/2606.21514)).
  - Hyperparameter transfer now covers width, depth, batch and duration together ([Mlodozeniec 2025](https://arxiv.org/abs/2512.22382), [Fast HP transfer 2025](https://arxiv.org/abs/2512.22768)).

### Paper ladder
1. Understanding deep learning requires rethinking generalization — Zhang et al., 2016, ICLR 2017, arXiv:1611.03530, https://arxiv.org/abs/1611.03530. Why the classical theory fails here.
2. Neural Tangent Kernel — Jacot et al., 2018, NeurIPS, arXiv:1806.07572, https://arxiv.org/abs/1806.07572. Introduces the lazy regime that every later paper is measured against.
3. Deep Double Descent — Nakkiran et al., 2019, ICLR 2020, arXiv:1912.02292, https://arxiv.org/abs/1912.02292. The canonical anomaly.
4. Grokking — Power et al., 2022, arXiv:2201.02177, https://arxiv.org/abs/2201.02177. Delayed generalisation, the field's favourite test case.
5. Transformers learn in-context by gradient descent — von Oswald et al., 2022, ICML 2023, arXiv:2212.07677, https://arxiv.org/abs/2212.07677. The "ICL is an algorithm" thesis.
6. Loss Landscape Degeneracy and Stagewise Development in Transformers — Hoogland et al., 2024, arXiv:2402.02364, https://arxiv.org/abs/2402.02364. SLT and the local learning coefficient applied to real transformers.
7. Provable Scaling Laws of Feature Emergence from Learning Dynamics of Grokking (Li2) — Tian, 2025, arXiv:2509.21519, https://arxiv.org/abs/2509.21519. A three-stage account (lazy, independent, interactive feature learning).
8. A Theory of Generalization in Deep Learning — Litman et al., 2026, arXiv:2605.01172, https://arxiv.org/abs/2605.01172. Uses empirical-NTK signal and noise channels to claim one explanation for benign overfitting, double descent and grokking, including in the feature-learning regime. Recent; the community verdict is still out.

### Open problems
- Can a generalisation bound be non-vacuous for a real transformer trained with Adam or Muon at the edge of stability?
- When does ICL need feature learning, and when is a kernel machine enough? Test this on tasks harder than linear regression.
- Can hyperparameter transfer be proved for Muon-type optimisers across depth and training length, not only width?
- Does the local learning coefficient predict the out-of-distribution behaviour of mid-sized models, or only their stage transitions?
- Is there a theory explaining why the empirical loss landscape behaves "convex-like" ([Convex Dominance, 2026](https://arxiv.org/abs/2602.07145))?

### Laptop-scale reproductions
- Grokking on modular addition: a 1–2 layer transformer with weight decay on a+b mod 97 takes minutes on CPU. Lesson: memorisation and generalisation separate in time, and weight decay sets the delay.
- Double descent: random-features or MLP regression on MNIST subsets with label noise, sweeping width. Lesson: test error peaks at the interpolation threshold.
- ICL linear regression (Garg et al. 2022 setup, arXiv:2208.01066): a small transformer trained on in-context least squares, compared with ordinary least squares and ridge. Free Colab GPU, under an hour. Lesson: task diversity decides whether the model learns an algorithm or memorises ([Raventós 2023](https://arxiv.org/abs/2306.15063)).

### Benchmarks and numbers
- Theory has no leaderboard. The canonical testbeds are modular arithmetic (grokking), CIFAR-10 with label noise (double descent) and ICL linear regression.
- Hyperparameter-transfer quality is now reported as quantitative "transfer error". See [Quantifying HP transfer, May 2026](https://www.alphaxiv.org/abs/2605.21486).

### Watch list
COLT; ALT; the NeurIPS/ICML theory tracks; the ICLR blogpost track; the HiLD and M3L workshops; Timaeus / devinterp.com for SLT [unverified as of Dec 2026]; alphaXiv "grokking" and "edge of stability" feeds.

### Tripwires
- A tight, non-vacuous bound that predicts test loss for a pretrained LLM from training data alone (2605.01172 claims a validation-free population-risk estimate; if it holds up, this chapter changes).
- A proof that ICL in trained transformers is, or is not, an identifiable learning algorithm, settling the algorithm-versus-kernel dispute.
- A theory-derived optimiser that beats AdamW and Muon at frontier scale.

---

## 2. Probabilistic ML and Bayesian methods

### State of play
Amortisation is the main shift. Simulation-based inference (SBI) now uses neural posterior estimation with flow-matching or diffusion posteriors ([Arruda 2025 review](https://arxiv.org/abs/2512.20685), [Dax 2026 intro](https://arxiv.org/abs/2607.21702)). Prior-data fitted networks (PFNs) treat Bayesian prediction itself as in-context learning. Diffusion-based "neural samplers" compete with MCMC for unnormalised densities, but tuned classical MCMC with tempering is still a strong baseline ([Diffusion-based annealed Boltzmann generators, 2026](https://arxiv.org/abs/2601.21026)). Conformal prediction is the default distribution-free wrapper, including for LLM outputs. Bayesian deep learning is used mainly through cheap post-hoc approximations (Laplace, ensembles). Researchers disagree on whether full Bayesian treatment is worth its cost at scale ([Papamarkou 2024 position](https://arxiv.org/abs/2402.00809)). Gaussian processes remain the tool for small data and Bayesian optimisation.

### Durable vs moving
- Durable: ELBO and stochastic VI; HMC/NUTS (Stan, NumPyro, PyMC) as the gold standard for moderate dimensions; GP regression and Bayesian optimisation; exchangeability-based conformal guarantees; deep ensembles as a strong uncertainty baseline.
- Moving (last 18 months):
  - Diffusion and flow-matching posteriors have become standard in SBI ([Arruda 2025](https://arxiv.org/abs/2512.20685)).
  - Amortised-inference software has matured ([BayesFlow 2, 2026](https://arxiv.org/abs/2602.07098)).
  - Neural samplers (adjoint, bridge-matching and one-step drifting samplers) arrived in 2025–26 ([Adjoint Schrödinger Bridge Sampler 2025](https://arxiv.org/abs/2506.22565)).
  - Conformal prediction has been reinterpreted in Bayesian terms ([Snell & Griffiths, ICML 2025](https://arxiv.org/abs/2502.13228)).
  - PFNs are now used for semi-parametric and causal targets ([Debiased PFNs 2026](https://www.alphaxiv.org/abs/2610.28314)).

### Paper ladder
1. Bayesian Deep Learning and a Probabilistic Perspective of Generalization — Wilson & Izmailov, 2020, NeurIPS, arXiv:2002.08791, https://arxiv.org/abs/2002.08791. The case for marginalisation in deep networks.
2. The frontier of simulation-based inference — Cranmer et al., 2019, PNAS 2020, arXiv:1911.01429, https://arxiv.org/abs/1911.01429. The SBI manifesto.
3. Benchmarking Simulation-Based Inference — Lueckmann et al., 2021, AISTATS, arXiv:2101.04653, https://arxiv.org/abs/2101.04653. sbibm, the standard testbed.
4. A Gentle Introduction to Conformal Prediction — Angelopoulos & Bates, 2021, arXiv:2107.07511, https://arxiv.org/abs/2107.07511. The working entry point.
5. Laplace Redux — Daxberger et al., 2021, NeurIPS, arXiv:2106.14806, https://arxiv.org/abs/2106.14806. Practical post-hoc Bayesian deep learning.
6. Position: Bayesian Deep Learning is Needed in the Age of Large-Scale AI — Papamarkou et al., 2024, ICML, arXiv:2402.00809, https://proceedings.mlr.press/v235/papamarkou24b.html. The field's self-assessment.
7. Conformal Prediction as Bayesian Quadrature — Snell & Griffiths, 2025, ICML, arXiv:2502.13228, https://proceedings.mlr.press/v267/snell25a.html. Bridges the frequentist and Bayesian views of uncertainty.
8. Diffusion Models in Simulation-Based Inference: A Tutorial Review — Arruda et al., 2025, TMLR, arXiv:2512.20685, https://arxiv.org/abs/2512.20685. The current SBI toolkit.

### Open problems
- How do amortised posteriors detect and correct for simulator misspecification on real data ([generalised-Bayes NPE 2026](https://arxiv.org/abs/2601.22367))?
- When do diffusion neural samplers actually beat well-tuned parallel tempering or SMC once all density evaluations are counted?
- Can conformal guarantees be made meaningful for open-ended LLM generation, beyond filtering claims ([Mohri & Hashimoto 2024](https://arxiv.org/abs/2402.10978))?
- Is there a cheap Bayesian treatment of LLM fine-tuning (for example Laplace on LoRA) that improves calibration and decisions, not just NLL?
- Are PFN/ICL posteriors calibrated outside the support of their synthetic prior?

### Laptop-scale reproductions
- Split conformal on any sklearn regressor or classifier, checking coverage empirically. Lesson: finite-sample marginal coverage holds without model assumptions.
- NPE with the `sbi` package on the two-moons or SIR task from sbibm, in about 10 minutes on CPU. Lesson: amortisation makes inference instant after training; check with simulation-based calibration.
- Laplace approximation (laplace-torch) on a small MNIST MLP compared with MAP. Lesson: post-hoc Bayes fixes overconfidence out of distribution at little cost.

### Benchmarks and numbers
- sbibm (C2ST across 10 tasks) remains the reference SBI benchmark: https://arxiv.org/abs/2101.04653. No single 2026 leader was confirmed by search.
- MCMC/sampler benchmarks are fragmented. A 2026 gradient-free MCMC benchmark: https://www.alphaxiv.org/abs/2605.30412.
- For conformal methods, the metrics are coverage and set size. There is no central leaderboard.

### Watch list
UAI; AISTATS; the ProbML/AABI symposium; the BayesFlow and `sbi` repos; NeurIPS workshops on SBI and Frontiers of Probabilistic Inference [unverified for 2026]; the Stan and NumPyro forums.

### Tripwires
- Neural samplers consistently beating tuned MCMC on standard molecular Boltzmann targets at equal compute.
- A scalable Bayesian method shown to improve frontier-LLM decision quality, not just calibration, and adopted in production.
- Conformal-style guarantees that remain valid under the distribution shift typical of agentic or LLM deployment.

---

## 3. Causality and causal representation learning

### State of play
Effect estimation (double ML, meta-learners, causal forests) is mature, and practitioners use it routinely. Causal representation learning (CRL) has a substantial identifiability theory: latents become identifiable given multiple environments, interventions or sparsity. The current push is towards finite-sample guarantees and few environments ([Lee 2026](https://arxiv.org/abs/2603.25796)). Real-world successes remain rare. The newest trend is amortised causality: PFN-style transformers pretrained on synthetic structural causal models (SCMs) to estimate effects in context ([Do-PFN](https://arxiv.org/abs/2506.06039), [CausalPFN](https://arxiv.org/abs/2506.07918), both NeurIPS 2025), and "foundation models" for causal discovery ([CDFM 2026](https://arxiv.org/abs/2607.11508)). LLMs are used as priors or experts for building graphs. Whether LLMs reason causally or recite causal facts is still disputed.

### Durable vs moving
- Durable: SCMs and do-calculus; potential outcomes; ignorability and positivity; Markov equivalence and its limits; double/debiased ML; nonlinear ICA non-identifiability without auxiliary information; invariance as a causal signal.
- Moving (last 18 months):
  - PFN-style in-context causal effect estimators ([Robertson 2025](https://arxiv.org/abs/2506.06039), [Balazadeh 2025](https://arxiv.org/abs/2506.07918)).
  - Pretrained causal-discovery models ([CDFM](https://arxiv.org/abs/2607.11508), [TabCausal](https://www.alphaxiv.org/abs/2605.31156)).
  - Finite-sample CRL ([Lee 2026](https://arxiv.org/abs/2603.25796)).
  - Causal abstraction linking interpretability and SCMs ([Unsupervised causal abstractions, 2026](https://www.alphaxiv.org/abs/2606.19594)).
  - LLM-assisted causal discovery ([Imperial 2026](https://www.alphaxiv.org/abs/2602.16481)).

### Paper ladder
1. DAGs with NO TEARS — Zheng et al., 2018, NeurIPS, arXiv:1803.01422, https://arxiv.org/abs/1803.01422. Continuous-optimisation causal discovery, and the cautionary tale that followed it.
2. Challenging Common Assumptions in Unsupervised Disentanglement — Locatello et al., 2018, ICML 2019, arXiv:1811.12359, https://arxiv.org/abs/1811.12359. Shows that unsupervised disentanglement is impossible without inductive bias.
3. Invariant Risk Minimization — Arjovsky et al., 2019, arXiv:1907.02893, https://arxiv.org/abs/1907.02893. Invariance across environments as a route to causation.
4. Variational Autoencoders and Nonlinear ICA: A Unifying Framework (iVAE) — Khemakhem et al., 2019, AISTATS 2020, arXiv:1907.04809, https://arxiv.org/abs/1907.04809. Identifiability from auxiliary variables.
5. Towards Causal Representation Learning — Schölkopf et al., 2021, Proc. IEEE, arXiv:2102.11107, https://arxiv.org/abs/2102.11107. The research agenda.
6. Do-PFN: In-Context Learning for Causal Effect Estimation — Robertson et al., 2025, NeurIPS, arXiv:2506.06039, https://arxiv.org/abs/2506.06039. Amortised effect estimation from synthetic SCMs.
7. CausalPFN — Balazadeh et al., 2025, NeurIPS, arXiv:2506.07918, https://arxiv.org/abs/2506.07918. Turns the in-context approach into a practical effect estimator.
8. Beyond identifiability: Learning causal representations with few environments and finite samples — Lee et al., 2026, arXiv:2603.25796, https://arxiv.org/abs/2603.25796. Moves CRL from asymptotics to sample complexity.

### Open problems
- Do synthetic-SCM-pretrained estimators (Do-PFN, CausalPFN) remain unbiased when the real data violates their prior, for example through hidden confounding?
- Can any CRL method recover known latent causes on a real scientific dataset such as a physics video or cell imaging?
- How should causal-discovery foundation models be evaluated without circular synthetic benchmarks?
- When does an LLM's causal "knowledge" help or hurt a data-driven discovery algorithm?
- Can causal abstraction give testable criteria for when a network's internal variables are causal?

### Laptop-scale reproductions
- PC versus NOTEARS on synthetic linear-Gaussian data with varying variance scaling (causal-learn, gCastle). Lesson: "varsortability" lets continuous methods exploit scale artefacts, so standardise and watch them fail.
- Double ML (DoubleML/EconML) on a semi-synthetic benchmark such as IHDP versus naive regression. Lesson: orthogonalisation removes regularisation bias.
- An iVAE on a toy nonlinear mixture with versus without an auxiliary variable. Lesson: identifiability needs side information.

### Benchmarks and numbers
- CausalBench (single-cell perturbation network inference): https://arxiv.org/abs/2210.17283. A 2026 diagnostic study of where gene regulatory network inference breaks: https://arxiv.org/abs/2605.04930.
- Effect estimation: IHDP, ACIC and RealCause-style semi-synthetic benchmarks. No unified leaderboard was found.

### Watch list
CLeaR; UAI; the causality tracks at NeurIPS and ICML; the Causal Representation Learning workshop [unverified for 2026]; the Tübingen and Amsterdam groups; PyWhy (DoWhy/EconML).

### Tripwires
- A CRL method delivering a verified scientific discovery that others replicate.
- Amortised causal estimators matched or beaten by well-specified double ML in a large real-data audit, or the reverse, a decisive win.
- A formal result showing that LLM training data yields an identifiable causal model.

---

## 4. Graph and geometric deep learning

### State of play
Message-passing GNNs (MPNNs) remain the workhorse. Carefully tuned classic GNNs match or beat graph transformers on many graph-level benchmarks ([Luo et al., ICML 2025](https://arxiv.org/abs/2502.09263)), which weakens claims that graph transformers make MPNNs obsolete. The highest-impact use is geometric: interatomic potentials and molecules. There, an open debate asks whether hard-wired E(3)/SO(3) equivariance is needed, or whether scale plus learned or augmented symmetry suffices ([Elhag et al. 2025, TransIP](https://arxiv.org/abs/2510.00027)). Graph foundation models are multiplying. Benchmarks show uneven transfer across both topic and format of graphs ([Yu et al. 2026](https://arxiv.org/abs/2603.10033)). Relational-database foundation models, such as KumoRFM-2, claim few-shot results above supervised baselines ([Hudovernik 2026](https://arxiv.org/abs/2604.12596)). Theory is consolidating around Weisfeiler-Leman (WL) expressivity together with spectral views ([Vasileiou 2026](https://arxiv.org/abs/2602.10031)).

### Durable vs moving
- Durable: permutation invariance and equivariance as the design principle; MPNN = 1-WL expressivity bound; over-smoothing and over-squashing; positional and structural encodings; the GDL "5G" blueprint; E(3)-equivariant message passing for atoms.
- Moving (last 18 months):
  - Classic GNNs re-established as strong baselines ([Luo 2025](https://arxiv.org/abs/2502.09263)).
  - Learned, non-architectural equivariance for interatomic potentials ([TransIP](https://arxiv.org/abs/2510.00027); the [Joshi essay "Equivariance is dead, long live equivariance?"](https://chaitjo.substack.com/p/transformers-vs-equivariant-networks)).
  - Relational and tabular foundation models taking over "graph" tasks on databases ([KumoRFM-2](https://arxiv.org/abs/2604.12596); TabPFN-3 reports a RelBench result, [arXiv:2605.13986](https://arxiv.org/abs/2605.13986)).
  - Benchmarks dedicated to graph foundation models ([Yu 2026](https://arxiv.org/abs/2603.10033)).

### Paper ladder
1. Neural Message Passing for Quantum Chemistry — Gilmer et al., 2017, ICML, arXiv:1704.01212, https://arxiv.org/abs/1704.01212. Defines the MPNN framework.
2. How Powerful are Graph Neural Networks? — Xu et al., 2018, ICLR 2019, arXiv:1810.00826, https://arxiv.org/abs/1810.00826. Ties GNN expressivity to 1-WL.
3. E(n) Equivariant Graph Neural Networks — Satorras et al., 2021, ICML, arXiv:2102.09844, https://arxiv.org/abs/2102.09844. The simplest equivariant GNN.
4. Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges — Bronstein et al., 2021, arXiv:2104.13478, https://arxiv.org/abs/2104.13478. The unifying text.
5. Recipe for a General, Powerful, Scalable Graph Transformer (GraphGPS) — Rampášek et al., 2022, NeurIPS, arXiv:2205.12454, https://arxiv.org/abs/2205.12454. The standard graph-transformer recipe.
6. Towards Foundation Models for Knowledge Graph Reasoning (ULTRA) — Galkin et al., 2023, ICLR 2024, arXiv:2310.04562, https://arxiv.org/abs/2310.04562. The first convincing zero-shot graph foundation model.
7. Can Classic GNNs Be Strong Baselines for Graph-level Tasks? — Luo et al., 2025, ICML, arXiv:2502.09263, https://arxiv.org/abs/2502.09263. A reality check on graph transformers.
8. Learning Inter-Atomic Potentials without Explicit Equivariance (TransIP) — Elhag et al., 2025, arXiv:2510.00027, https://arxiv.org/abs/2510.00027. The equivariance-versus-scale debate in one paper.

### Open problems
- At what data scale does hard-wired equivariance stop paying for itself in interatomic potentials, and does learned equivariance hold out of distribution?
- What should a graph foundation model share across graphs whose node features have different meanings?
- Do relational foundation models (KumoRFM, TabPFN-3 on RelBench) make GNN-based relational deep learning unnecessary?
- Can the spectral and message-passing theories be unified into one expressivity measure that predicts benchmark gains ([Vasileiou 2026](https://arxiv.org/abs/2602.10031))?
- How do you build benchmarks where graph structure provably matters (many current ones are solvable by MLPs)?

### Laptop-scale reproductions
- GCN versus MLP versus GraphSAGE on Cora/CiteSeer and on a heterophilous dataset (PyG). Takes minutes on CPU. Lesson: neighbourhood aggregation helps only under homophily.
- An EGNN on QM9 subsets with and without random-rotation augmentation, on free Colab. Lesson: what equivariance buys in sample efficiency.
- A WL-test failure: two non-isomorphic regular graphs that a GIN cannot distinguish, fixed by adding random features or positional encodings. Lesson: the expressivity limits are concrete.

### Benchmarks and numbers
- OGB / OGB-LSC and LRGB remain the standard graph benchmarks. Classic-GNN results on them: https://arxiv.org/abs/2502.09263 (Feb 2025).
- Interatomic potentials: the Matbench Discovery live leaderboard, https://matbench-discovery.materialsproject.org/ (current leader not extracted). Also OMol25, used by TransIP.
- Relational learning: RelBench, https://arxiv.org/abs/2407.20060. KumoRFM-2 claims up to 8% gains over supervised and foundational approaches across 41 benchmarks (Apr 2026, vendor report, https://arxiv.org/abs/2604.12596).
- Graph foundation models: 8 models on 33 datasets, https://arxiv.org/abs/2603.10033 (Feb 2026).

### Watch list
The LoG conference; the GRL/GLFrontiers workshops [unverified for 2026]; KDD; Matbench Discovery; the PyG releases; the RelBench leaderboard; Chaitanya Joshi's and Michael Bronstein's blogs.

### Tripwires
- A general-purpose transformer, with no graph or equivariance bias, topping Matbench Discovery and the molecular-dynamics stability tests at equal compute.
- A single graph foundation model beating per-dataset tuned GNNs zero-shot across OGB.
- Relational or tabular foundation models becoming the default for enterprise graph-shaped prediction, absorbing most of "graph ML".

---

## 5. Tabular data, time series and recommender systems

### State of play
Tabular: in-context tabular foundation models now lead the main living benchmark, but how much they lead by is disputed. TabArena found that tuned gradient-boosted trees remain strong, that deep models catch up with ensembling, and that foundation models excel on small data ([Erickson 2025](https://arxiv.org/abs/2506.16791)). Newer releases (TabICLv2, ICML 2026; TabPFN-2.5 and TabPFN-3) claim to top TabArena outright and to scale to about 1M rows ([TabICLv2](https://arxiv.org/abs/2602.11139), [TabPFN-3](https://arxiv.org/abs/2605.13986)). Time series: pretrained zero-shot forecasters (Chronos-2, TimesFM, Moirai 2, Toto) are standard. A 2026 study shows GIFT-Eval cannot statistically separate most of its top 10 ([Sikder 2026](https://arxiv.org/abs/2611.31619)). Recommenders: generative, sequence-transducer recommenders with semantic IDs are deployed at Meta and Kuaishou, and their scaling limits are under study ([Liu, KDD 2026](https://arxiv.org/abs/2509.25522)).

### Durable vs moving
- Durable: gradient-boosted trees (XGBoost, LightGBM, CatBoost) as the strong default; careful validation and ensembling matter more than architecture; seasonal-naive and ETS baselines in forecasting; two-tower retrieval with ranking; collaborative filtering; the temporal-leakage pitfalls.
- Moving (last 18 months):
  - Tabular foundation models reaching about 1M rows and topping TabArena (TabPFN-2.5, [arXiv:2511.08667](https://arxiv.org/abs/2511.08667); TabICLv2; TabPFN-3).
  - Multivariate and covariate-aware zero-shot forecasting ([Chronos-2](https://arxiv.org/abs/2510.15821)).
  - Tabular models doing forecasting ([TabPFN-TS](https://arxiv.org/abs/2501.02945)).
  - Leaderboard-resolution critiques ([Sikder 2026](https://arxiv.org/abs/2611.31619)).
  - Generative recommenders in production ([OneRec](https://arxiv.org/abs/2502.18965)) and LLM-as-recommender scaling ([Liu 2025](https://arxiv.org/abs/2509.25522)).

### Paper ladder
1. Why do tree-based models still outperform deep learning on tabular data? — Grinsztajn et al., 2022, NeurIPS D&B, arXiv:2207.08815, https://arxiv.org/abs/2207.08815. The baseline fact this subfield has had to answer.
2. TabPFN — Hollmann et al., 2022, ICLR 2023, arXiv:2207.01848, https://arxiv.org/abs/2207.01848. Prior-fitted in-context learning for tables.
3. Actions Speak Louder than Words (HSTU) — Zhai et al., 2024, ICML, arXiv:2402.17152, https://arxiv.org/abs/2402.17152. Introduces generative recommenders at trillion-parameter scale.
4. Chronos: Learning the Language of Time Series — Ansari et al., 2024, TMLR, arXiv:2403.07815, https://arxiv.org/abs/2403.07815. Tokenised-LM forecasting.
5. TabArena: A Living Benchmark — Erickson et al., 2025, NeurIPS D&B, arXiv:2506.16791, https://arxiv.org/abs/2506.16791. How to compare fairly.
6. Chronos-2: From Univariate to Universal Forecasting — Ansari et al., 2025, arXiv:2510.15821, https://arxiv.org/abs/2510.15821. Group attention for multivariate and covariate in-context forecasting.
7. TabICLv2 — Qu et al., 2026, ICML, arXiv:2602.11139, https://arxiv.org/abs/2602.11139. An open model, with synthetic-prior design and Muon pretraining.
8. TabPFN-3: Technical Report — Grinsztajn et al., 2026, arXiv:2605.13986, https://arxiv.org/abs/2605.13986. Scales to 1M rows and adds test-time compute (vendor claims).

### Open problems
- What properties of a synthetic prior make a tabular foundation model generalise, and can they be measured?
- On which real datasets (very large, high-cardinality, drifting) do gradient-boosted trees still win, and why?
- How should forecasting leaderboards report uncertainty so that rankings mean something ([Sikder 2026](https://arxiv.org/abs/2611.31619))?
- Do semantic-ID generative recommenders hit a scaling ceiling that LLM-as-recommender approaches avoid?
- How do you handle cold-start and freshness in generative recommenders ([Xu, RecSys 2026](https://arxiv.org/abs/2605.23312))?

### Laptop-scale reproductions
- TabPFN (open checkpoint) versus LightGBM versus logistic regression on 10 small OpenML datasets, CPU, under an hour. Lesson: in-context learning wins on small data, and you can see where the trees catch up.
- Chronos-Bolt or Chronos-2 zero-shot versus seasonal-naive and AutoETS on a few M4/M5 series (the `fev` library). Lesson: the baselines are strong, so report skill scores against them.
- SASRec on MovieLens-1M (arXiv:1808.09781), with a free Colab GPU. Lesson: next-item sequence modelling is the core of generative recommenders, and evaluation protocol (sampled versus full ranking) changes conclusions.

### Benchmarks and numbers
- TabArena (living): at launch, trees were strong and foundation models led on small data (Jun 2025, https://arxiv.org/abs/2506.16791). TabPFN-3-Plus is reported to beat all non-TabPFN models by over 200 Elo on TabArena, a vendor claim (May 2026, https://arxiv.org/abs/2605.13986). TabICLv2 is reported to beat RealTabPFN-2.5 untuned (Feb 2026, https://arxiv.org/abs/2602.11139).
- GIFT-Eval: resolution is 6.8 rank places, and its top 10 holds fewer than two resolvable steps (Nov 2026, https://arxiv.org/abs/2611.31619). fev-bench has 100 tasks, 46 with covariates (https://arxiv.org/abs/2509.26468). TabPFN-TS-3 is reported 2nd on fev-bench (https://arxiv.org/abs/2605.13986).
- Recsys: OneRec reports a +1.6% watch-time gain in Kuaishou production (Feb 2025, https://arxiv.org/abs/2502.18965). LLM-as-recommender is reported up to 20% better than the best semantic-ID generative recommender under scaling (KDD 2026, https://arxiv.org/abs/2509.25522).

### Watch list
The TabArena leaderboard; the GIFT-Eval and fev-bench leaderboards (Hugging Face); KDD; RecSys; the NeurIPS Table Representation Learning workshop [unverified for 2026]; the Prior Labs, AWS (Chronos), Salesforce (Moirai) and Google (TimesFM) blogs; Meta and Kuaishou recsys papers.

### Tripwires
- An independent audit showing that tabular foundation models beat tuned gradient-boosted trees on large (over 1M-row), messy industrial data. The textbook default would flip.
- Time-series benchmarks with enough resolution that one model is clearly best, or evidence that pretraining-test leakage explains the current gains.
- Generative or LLM recommenders fully replacing retrieval-plus-ranking cascades at a major platform, with published ablations.

---

## 6. Continual learning, meta-learning and learning from few examples

### State of play
Few-shot learning is now mostly in-context learning in pretrained models. Classic meta-learning (MAML, prototypical networks) survives as theory and as PFN-style "meta-trained on a prior" models. Continual learning has refocused on LLMs, where it is framed two ways: avoiding forgetting during post-training, and accumulating competence over time. Key 2025 findings:
- On-policy RL forgets less than SFT because it stays KL-close to the base model ([Shenfeld 2025](https://arxiv.org/abs/2509.04259)).
- Sparse memory-layer updates sharply cut forgetting ([Lin 2025](https://arxiv.org/abs/2510.15103)).

Loss of plasticity is established ([Dohare, Nature 2024](https://arxiv.org/abs/2306.13812)), and in LLMs larger models delay it but do not remove it ([Hernandez-Garcia 2026](https://arxiv.org/abs/2606.24752)). Researchers disagree on whether context and memory management is enough or whether weights must change ([Harrington 2026](https://arxiv.org/abs/2607.07847)).

### Durable vs moving
- Durable: the stability-plasticity trade-off; the replay, regularisation (EWC) and parameter-isolation families; task-, domain- and class-incremental settings; the episodic training paradigm; plasticity loss as distinct from forgetting.
- Moving (last 18 months):
  - Continual learning recast for LLM post-training ([RL's Razor](https://arxiv.org/abs/2509.04259)).
  - Self-editing and self-adapting models ([SEAL, Zweiger 2025](https://arxiv.org/abs/2506.10943)).
  - Nested learning and test-time memory architectures ([Google, Nov 2025, NeurIPS 2025](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning)).
  - Sparse memory finetuning ([Lin 2025](https://arxiv.org/abs/2510.15103)).
  - Benchmarks comparing prompt-based, SFT, RL and context-compression methods sequentially ([Harrington 2026](https://arxiv.org/abs/2607.07847)).

### Paper ladder
1. Overcoming catastrophic forgetting in neural networks (EWC) — Kirkpatrick et al., 2016, PNAS 2017, arXiv:1612.00796, https://arxiv.org/abs/1612.00796. The canonical regularisation approach.
2. Model-Agnostic Meta-Learning — Finn et al., 2017, ICML, arXiv:1703.03400, https://arxiv.org/abs/1703.03400. Learning to adapt.
3. Prototypical Networks for Few-shot Learning — Snell et al., 2017, NeurIPS, arXiv:1703.05175, https://arxiv.org/abs/1703.05175. The metric-based few-shot baseline.
4. General-Purpose In-Context Learning by Meta-Learning Transformers — Kirsch et al., 2022, arXiv:2212.04458, https://arxiv.org/abs/2212.04458. Connects meta-learning to ICL.
5. Loss of Plasticity in Deep Continual Learning — Dohare et al., 2023, Nature 2024, arXiv:2306.13812, https://arxiv.org/abs/2306.13812. The second failure mode, with continual backprop as a fix.
6. RL's Razor: Why Online Reinforcement Learning Forgets Less — Shenfeld et al., 2025, arXiv:2509.04259, https://arxiv.org/abs/2509.04259. KL-to-base predicts forgetting.
7. Continual Learning via Sparse Memory Finetuning — Lin et al., 2025, arXiv:2510.15103, https://arxiv.org/abs/2510.15103. An architectural route to learning without forgetting.
8. When Does Continual Learning Require Learning — Harrington et al., 2026, arXiv:2607.07847, https://arxiv.org/abs/2607.07847. Compares in-context and in-weights methods under drift.

### Open problems
- Can a model write new facts into its weights continually, for months, without degrading old ones ([Baseten 2026](https://www.alphaxiv.org/abs/2607.11020))?
- Does the KL-to-base principle give a practical regulariser for SFT that matches RL's retention?
- What scaling law governs the onset of plasticity loss, and do resets or continual backprop fix it in LLMs?
- When is retrieval or context compression strictly better than a weight update, and how do you decide automatically?
- Can meta-learned priors (PFN-style) be updated continually as the deployment distribution drifts?

### Laptop-scale reproductions
- Permuted or split MNIST with naive SGD, then EWC, then a small replay buffer (Avalanche). Lesson: replay is a hard-to-beat baseline.
- Loss of plasticity: continual training on a sequence of relabelled CIFAR-subset tasks, measuring dead units and effective rank, then continual backprop or resets. Free Colab. Lesson: networks lose the ability to learn, not just old knowledge.
- SFT versus on-policy RL forgetting on a tiny LM (for example Qwen-0.5B with LoRA on a toy task), measuring KL to base and the drop on a held-out benchmark. Free Colab, roughly an hour. Lesson: forgetting tracks distribution shift from the base model.

### Benchmarks and numbers
- Sparse memory finetuning: NaturalQuestions F1 drops 89% after full finetuning, 71% with LoRA and 11% with sparse memory finetuning, at equal new-knowledge acquisition (Oct 2025, https://arxiv.org/abs/2510.15103).
- Plasticity loss was observed from 5M to 314M parameters, with onset growing sublinearly with size (Jun 2026, https://arxiv.org/abs/2606.24752).
- Classic continual-learning benchmarks (Split CIFAR-100, CORe50) and few-shot benchmarks (miniImageNet, Meta-Dataset) are largely saturated or retired in frontier work. LLM sequential-benchmark protocols are emerging (https://arxiv.org/abs/2607.07847).

### Watch list
CoLLAs; the NeurIPS and ICLR continual-learning and test-time-adaptation workshops [unverified for 2026]; the Google Research blog (nested learning, Titans); the MIT Improbable AI lab; ContinualAI and Avalanche.

### Tripwires
- A deployed frontier model that updates its weights continually from use, with published retention evidence.
- A proof or decisive empirical result that in-context memory plus retrieval matches weight updates for long-horizon competence. The "continual learning" chapter would become a "memory systems" chapter.
- A scalable fix for plasticity loss adopted in standard pretraining recipes.

---

## Biggest changes since mid-2025

- Tabular foundation models claim the top of TabArena and scale to about 1M rows (TabPFN-2.5, TabICLv2, TabPFN-3): https://arxiv.org/abs/2605.13986, https://arxiv.org/abs/2602.11139
- Zero-shot forecasting went multivariate and covariate-aware (Chronos-2): https://arxiv.org/abs/2510.15821
- A forecasting-leaderboard resolution audit: GIFT-Eval cannot separate most of its top 10: https://arxiv.org/abs/2611.31619
- In-context causal effect estimation (Do-PFN, CausalPFN at NeurIPS 2025) and causal-discovery "foundation models": https://arxiv.org/abs/2506.06039, https://arxiv.org/abs/2607.11508
- Continual learning reframed around LLM post-training; RL forgets less than SFT (RL's Razor): https://arxiv.org/abs/2509.04259
- Architectural continual-learning bets: sparse memory finetuning and Google's nested learning: https://arxiv.org/abs/2510.15103, https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning
- Learned rather than built-in equivariance competitive for interatomic potentials (TransIP on OMol25): https://arxiv.org/abs/2510.00027
- Relational foundation models claim few-shot results above supervised baselines on database tasks (KumoRFM-2): https://arxiv.org/abs/2604.12596
- Grokking and generalisation theory converging on kernel-to-feature-learning transition accounts: https://arxiv.org/abs/2509.21519, https://arxiv.org/abs/2605.01172
- Hyperparameter-transfer theory extended to depth, batch and duration, and to Muon-type optimisers: https://arxiv.org/abs/2512.22382
