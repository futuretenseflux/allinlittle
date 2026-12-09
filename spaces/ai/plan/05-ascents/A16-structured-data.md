---
id: A16
title: "Structured data: graphs, tables, time series, recommenders"
leaves_after: [U26]
hours: 110
frontier_cards: [fc-graph-geometric, fc-tabular-timeseries-recsys, fc-continual-meta]
as_of: 2026-12-09
---

## Scope
Much of the data that industry and science hold is not text or images but graphs, tables, time-ordered series and logs of who chose what. This Ascent covers learning on graphs, tabular prediction, forecasting and recommendation, and the problem they share: the data arrives over time and the distribution moves, so it also covers continual learning and learning from few examples. Geometric models for atoms are A12's; uncertainty methods in depth are A10's; causal effects of recommendations are A15's.

## What the trunk already gave you
- **U09** (K-TEST): validation, cross-validation, leakage with a planted example. Temporal leakage is its most common form here.
- **U15** (K-LOOKUP): neighbours, kernels, similarity search as a system (m). Retrieval in recommenders is this.
- **U16**: trees, forests, gradient boosting (d, u), precision, recall, calibration. Boosted trees are this field's baseline and need no reteaching.
- **U17**: factorising a ratings table into two small matrices (b). Collaborative filtering starts here.
- **U18**: Laplace approximation (u). EWC is a Laplace prior from the last task.
- **U22** (K-SHARE): sets (m) and message passing on graphs built small (b). B1 starts from this.
- **U23–U25**: recurrent networks, attention, next-token models. Sequential recommenders and tokenised forecasters reuse them unchanged.
- **U26** (K-CACHE named): pretraining, transfer, low-rank adapters, contrastive pairs, foundation models (m). Tabular and forecasting foundation models are this, with synthetic or pooled data as the pretraining set.

## Bridge units

### B1 · What graph networks can and cannot tell apart (8 h)
Must teach:
1. Permutation invariance and equivariance as the design rule (d, recognised from U22).
2. The Weisfeiler–Leman colour-refinement test; message passing is at most as strong as 1-WL; a sum aggregator reaches it (d, b).
3. Over-smoothing and over-squashing (u).
4. Positional and structural encodings, and random features, as ways past 1-WL (b).
5. Homophily versus heterophily; graph transformers and the GPS recipe (m).

Exercises:
- Build 1-WL in the Bench; find two non-isomorphic regular graphs it cannot separate; show a GIN fails on them and succeeds once random features or Laplacian encodings are added. Atoms I1, D4, V2. `cpu-laptop`. Done when the failure and the fix are both shown over ten seeds.
- GCN against MLP against GraphSAGE on Cora and on one heterophilous dataset with PyG. Atoms I6, X1, X4. `cpu-laptop`. Done when the table with seeds shows where aggregation helps and where it hurts, with a one-paragraph explanation.

Cards: GIN, 1-WL test, positional encodings for graphs.

### B2 · Tables and time (10 h)
Must teach:
1. Why tabular data resists deep networks: irregular functions, uninformative features, no symmetry to share (u).
2. A fair comparison protocol: tuned baselines, repeated splits, ensembling, ranking across many datasets (b, recognised from U09).
3. In-context tabular prediction: a transformer pretrained on synthetic tables from a prior, recognised from U26 (K-CACHE) (u).
4. Forecasting: seasonal-naive and exponential-smoothing baselines, rolling-origin backtesting, scaled errors (b).
5. Probabilistic forecasts and the quantile (pinball) loss (d, b); pretrained zero-shot forecasters (u).

Exercises:
- Build rolling-origin backtesting in the Bench with seasonal-naive and simple exponential smoothing; plant a leak (future-scaled features) and catch it. Atoms I1, G4, G1. `cpu-laptop`. Done when the leak is found by a score that is too good and fixed.
- Derive that minimising pinball loss gives a quantile; fit quantile forests on a public series and check empirical coverage. Atoms D3, X4. `cpu-laptop`. Done when nominal and empirical coverage are plotted at five quantiles.

Cards: tabular foundation model, rolling-origin evaluation, quantile forecast.

### B3 · Users, streams and drift (9 h)
Must teach:
1. Implicit feedback; candidate retrieval by two towers and nearest-neighbour search, then a ranking model: the cascade (b).
2. Next-item prediction as sequence modelling, recognised from U25 (u); semantic IDs (m).
3. Evaluation: sampled versus full ranking, time-ordered splits (d, u).
4. Continual learning: the stability–plasticity trade-off; replay, EWC as a Laplace prior (d), parameter isolation (m); loss of plasticity as distinct from forgetting (u).
5. Episodic meta-learning: prototypical networks (b), MAML (m); few-shot learning as in-context learning (u).

Exercises:
- Build a two-tower model on MovieLens-100K with a time split; measure recall@50 by full ranking and by sampled ranking. Atoms I5, G4, R4. `cpu-laptop`. Done when the two protocols are shown to rank two models differently, or shown not to over five seeds.
- Split Digits into five class-pair tasks; train naively, with EWC, and with a 200-example replay buffer. Atoms D3, X1, X4. `cpu-laptop`. Done when average accuracy after each task is plotted for all three, with seeds.
- Train prototypical networks episodically on Digits classes 0–4; test five-way one-shot on classes 5–9. Atoms I3, X7. `cpu-laptop`. Done when accuracy with an interval is compared with a nearest-neighbour baseline on raw pixels and the difference is explained.

Cards: two-tower retrieval, SASRec-style sequential recommender, EWC, replay, prototypical network.

## The ladder (seed, dated)

1. **Overcoming catastrophic forgetting in neural networks (EWC)** — Kirkpatrick et al., 2017, PNAS, arXiv:1612.00796, https://arxiv.org/abs/1612.00796. Moved (from plain sequential training): Goal, add a penalty for moving weights that mattered to earlier tasks. Questions: Where does the Fisher term come from? What does EWC assume about tasks? When does replay beat it?
2. **Neural Message Passing for Quantum Chemistry** — Gilmer et al., 2017, ICML, arXiv:1704.01212, https://arxiv.org/abs/1704.01212. Moved (from separate graph-network variants): Shape, one message, update and readout framework. Questions: Which earlier models fit the framework? What did edge features add? What does the readout lose?
3. **How Powerful are Graph Neural Networks?** — Xu et al., 2019, ICLR, arXiv:1810.00826, https://arxiv.org/abs/1810.00826. Moved (from rung 2): Evidence, an expressivity bound tying message passing to 1-WL; Shape, sum aggregation. Questions: Why does mean aggregation lose information? What is GIN's update? Which tasks need more than 1-WL?
4. **Why do tree-based models still outperform deep learning on tabular data?** — Grinsztajn et al., 2022, NeurIPS D&B, arXiv:2207.08815, https://arxiv.org/abs/2207.08815. Moved: Evidence, a controlled benchmark explaining the gap by data properties. Questions: Which three properties? How were datasets chosen? What would overturn the finding?
5. **TabPFN** — Hollmann et al., 2023, ICLR, arXiv:2207.01848, https://arxiv.org/abs/2207.01848. Moved (from per-dataset training): Finder, all training happens before use on synthetic tables; at use, one forward pass in context. Questions: What is the prior? Why is it limited to small tables? What is the cost at use?
6. **Actions Speak Louder than Words (HSTU)** — Zhai et al., 2024, ICML, arXiv:2402.17152, https://arxiv.org/abs/2402.17152. Moved (from feature-engineered ranking): Shape, recommendation as sequence transduction over user actions. Questions: What replaces hand-built features? How is scaling measured? What is still a cascade?
7. **Chronos: Learning the Language of Time Series** — Ansari et al., 2024, TMLR, arXiv:2403.07815, https://arxiv.org/abs/2403.07815. Moved (from per-series models): Shape, values scaled and binned into tokens for a language model; Given, many pooled series. Questions: What does binning lose? How is probabilistic output produced? Against which baselines?
8. **Can Classic GNNs Be Strong Baselines for Graph-level Tasks?** — Luo et al., 2025, ICML, arXiv:2502.09263, https://arxiv.org/abs/2502.09263. Moved (from GraphGPS-style transformers): Evidence, tuned message-passing networks match or beat them. Questions: Which tricks closed the gap? Was tuning equal? What does this mean for claims of new architectures?
9. **RL's Razor: Why Online Reinforcement Learning Forgets Less** — Shenfeld et al., 2025, arXiv:2509.04259, https://arxiv.org/abs/2509.04259. Moved (from rung 1): Evidence, KL from the base model predicts forgetting across fine-tuning methods. Questions: How is KL measured? Why would on-policy data stay close? Could SFT be regularised the same way?
10. **TabICLv2** — Qu et al., 2026, ICML, arXiv:2602.11139, https://arxiv.org/abs/2602.11139. Moved (from rung 5): Given, a redesigned synthetic prior; Finder, a different optimiser for pretraining; an open model. Questions: What changed in the prior? How was the comparison set up? Which datasets still favour trees?

## Reproductions
1. **In-context tables against trees** (rungs 4, 5). The open TabPFN checkpoint against LightGBM and logistic regression on ten small OpenML datasets. `colab-free` (CPU is possible but may exceed ten minutes). Survives: in-context learning wins on small data and trees catch up as rows grow. Does not survive: the million-row claims.
2. **Zero-shot forecasting against baselines** (rung 7). Chronos-Bolt or Chronos-2 against seasonal-naive and AutoETS on a few M4 or M5 series with `fev`. `cpu-laptop`. Survives: the baselines are strong; report skill scores. Does not survive: leaderboard rankings, which the card treats.
3. **Sequential recommendation** (rung 6). SASRec on MovieLens-1M. `colab-free`. Survives: next-item modelling is the core of generative recommenders, and sampled versus full ranking changes conclusions. Does not survive: production-scale scaling.

## Extensions
- On reproduction 1: add twenty pure-noise features. Predict which model suffers most, run, report.
- On reproduction 2: shorten the context from 512 to 64 points. Predict the effect on seasonal series, run, report.
- On reproduction 3: evaluate with a random split instead of a time split. Predict the change in recall, run, report.

## First projects
- **What makes a synthetic prior work?** Open. First experiment: pretrain a tiny in-context tabular model on two priors differing in one property (feature noise, or tree-like functions), test on twenty OpenML sets. Result: which property moves accuracy.
- **Where trees still win.** Open for large, high-cardinality or drifting data. First experiment: one public dataset subsampled from 1K to 100K rows, with and without time drift; TabPFN against LightGBM. Result: a crossover curve.
- **Forecast rankings with uncertainty.** Open ([Sikder 2026](https://arxiv.org/abs/2611.31619)). First experiment: bootstrap over series for three open forecasters and two baselines on a `fev` subset. Result: rank intervals and how many places are resolvable.
- **Benchmarks where structure matters.** Open: many graph benchmarks are solvable by MLPs. First experiment: generate tasks whose label depends on a cycle count; show MLP and GCN fail and an encoding-augmented GIN succeeds. Result: a small benchmark with a proof of why.
- **A KL-to-base regulariser for SFT.** Open: does it match RL's retention? First experiment: a small model fine-tuned with LoRA on a toy task, with and without a KL penalty to the base; measure the drop on a held-out task. Result: forgetting against new-task accuracy.
- **Plasticity loss onset.** Open: how it scales with size. First experiment: B3's Digits tasks relabelled fifty times across three widths, tracking dead units and effective rank, with and without resets. Result: onset against width.

## Watch list
The LoG conference; KDD; RecSys; CoLLAs; GRL/GLFrontiers and Table Representation Learning workshops [unverified for 2026]; TabArena, GIFT-Eval, fev-bench and RelBench leaderboards; PyG releases; Prior Labs, AWS (Chronos), Salesforce (Moirai) and Google (TimesFM) blogs; Meta and Kuaishou recommender papers; Michael Bronstein's and Chaitanya Joshi's blogs. Current numbers are in the three cards.

## Regeneration notes
Re-research: tabular foundation models (TabPFN-2.5 and -3, and audits of their claims), relational foundation models on RelBench (KumoRFM-2), graph foundation models, multivariate forecasters, generative and LLM-based recommenders, and continual learning for language models (sparse memory fine-tuning, nested learning). Tripwires: an independent audit showing foundation models beat tuned trees on large messy industrial tables (B2 item 1 must be rewritten); relational foundation models absorbing graph-shaped prediction (B1 shrinks, a relational item enters); generative recommenders fully replacing cascades with published ablations (B3 item 1 changes); in-context memory plus retrieval shown to match weight updates for long-horizon competence (B3 item 4 becomes memory systems); a scalable plasticity fix adopted in standard pretraining.
