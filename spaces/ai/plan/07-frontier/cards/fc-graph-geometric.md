---
id: fc-graph-geometric
title: Graph and geometric deep learning
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A16
source: evidence/research/frontier_theory_prob_structured.md
---

# Graph and geometric deep learning

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Message-passing GNNs (MPNNs) remain the workhorse. Carefully tuned classic GNNs match or beat graph transformers on many graph-level benchmarks ([Luo et al., ICML 2025](https://arxiv.org/abs/2502.09263)), which weakens claims that graph transformers make MPNNs obsolete. The highest-impact use is geometric: interatomic potentials and molecules. There, an open debate asks whether hard-wired E(3)/SO(3) equivariance is needed, or whether scale plus learned or augmented symmetry suffices ([Elhag et al. 2025, TransIP](https://arxiv.org/abs/2510.00027)). Graph foundation models are multiplying. Benchmarks show uneven transfer across both topic and format of graphs ([Yu et al. 2026](https://arxiv.org/abs/2603.10033)). Relational-database foundation models, such as KumoRFM-2, claim few-shot results above supervised baselines ([Hudovernik 2026](https://arxiv.org/abs/2604.12596)). Theory is consolidating around Weisfeiler-Leman (WL) expressivity together with spectral views ([Vasileiou 2026](https://arxiv.org/abs/2602.10031)).

## Durable vs moving
- Durable: permutation invariance and equivariance as the design principle; MPNN = 1-WL expressivity bound; over-smoothing and over-squashing; positional and structural encodings; the GDL "5G" blueprint; E(3)-equivariant message passing for atoms.
- Moving (last 18 months):
  - Classic GNNs re-established as strong baselines ([Luo 2025](https://arxiv.org/abs/2502.09263)).
  - Learned, non-architectural equivariance for interatomic potentials ([TransIP](https://arxiv.org/abs/2510.00027); the [Joshi essay "Equivariance is dead, long live equivariance?"](https://chaitjo.substack.com/p/transformers-vs-equivariant-networks)).
  - Relational and tabular foundation models taking over "graph" tasks on databases ([KumoRFM-2](https://arxiv.org/abs/2604.12596); TabPFN-3 reports a RelBench result, [arXiv:2605.13986](https://arxiv.org/abs/2605.13986)).
  - Benchmarks dedicated to graph foundation models ([Yu 2026](https://arxiv.org/abs/2603.10033)).

## Paper ladder
1. Neural Message Passing for Quantum Chemistry — Gilmer et al., 2017, ICML, arXiv:1704.01212, https://arxiv.org/abs/1704.01212. Defines the MPNN framework.
2. How Powerful are Graph Neural Networks? — Xu et al., 2018, ICLR 2019, arXiv:1810.00826, https://arxiv.org/abs/1810.00826. Ties GNN expressivity to 1-WL.
3. E(n) Equivariant Graph Neural Networks — Satorras et al., 2021, ICML, arXiv:2102.09844, https://arxiv.org/abs/2102.09844. The simplest equivariant GNN.
4. Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges — Bronstein et al., 2021, arXiv:2104.13478, https://arxiv.org/abs/2104.13478. The unifying text.
5. Recipe for a General, Powerful, Scalable Graph Transformer (GraphGPS) — Rampášek et al., 2022, NeurIPS, arXiv:2205.12454, https://arxiv.org/abs/2205.12454. The standard graph-transformer recipe.
6. Towards Foundation Models for Knowledge Graph Reasoning (ULTRA) — Galkin et al., 2023, ICLR 2024, arXiv:2310.04562, https://arxiv.org/abs/2310.04562. The first convincing zero-shot graph foundation model.
7. Can Classic GNNs Be Strong Baselines for Graph-level Tasks? — Luo et al., 2025, ICML, arXiv:2502.09263, https://arxiv.org/abs/2502.09263. A reality check on graph transformers.
8. Learning Inter-Atomic Potentials without Explicit Equivariance (TransIP) — Elhag et al., 2025, arXiv:2510.00027, https://arxiv.org/abs/2510.00027. The equivariance-versus-scale debate in one paper.

## Open problems
- At what data scale does hard-wired equivariance stop paying for itself in interatomic potentials, and does learned equivariance hold out of distribution?
- What should a graph foundation model share across graphs whose node features have different meanings?
- Do relational foundation models (KumoRFM, TabPFN-3 on RelBench) make GNN-based relational deep learning unnecessary?
- Can the spectral and message-passing theories be unified into one expressivity measure that predicts benchmark gains ([Vasileiou 2026](https://arxiv.org/abs/2602.10031))?
- How do you build benchmarks where graph structure provably matters (many current ones are solvable by MLPs)?

## Laptop-scale reproductions
- GCN versus MLP versus GraphSAGE on Cora/CiteSeer and on a heterophilous dataset (PyG). Takes minutes on CPU. Lesson: neighbourhood aggregation helps only under homophily.
- An EGNN on QM9 subsets with and without random-rotation augmentation, on free Colab. Lesson: what equivariance buys in sample efficiency.
- A WL-test failure: two non-isomorphic regular graphs that a GIN cannot distinguish, fixed by adding random features or positional encodings. Lesson: the expressivity limits are concrete.

## Benchmarks and numbers
- OGB / OGB-LSC and LRGB remain the standard graph benchmarks. Classic-GNN results on them: https://arxiv.org/abs/2502.09263 (Feb 2025).
- Interatomic potentials: the Matbench Discovery live leaderboard, https://matbench-discovery.materialsproject.org/ (current leader not extracted). Also OMol25, used by TransIP.
- Relational learning: RelBench, https://arxiv.org/abs/2407.20060. KumoRFM-2 claims up to 8% gains over supervised and foundational approaches across 41 benchmarks (Apr 2026, vendor report, https://arxiv.org/abs/2604.12596).
- Graph foundation models: 8 models on 33 datasets, https://arxiv.org/abs/2603.10033 (Feb 2026).

## Watch list
The LoG conference; the GRL/GLFrontiers workshops [unverified for 2026]; KDD; Matbench Discovery; the PyG releases; the RelBench leaderboard; Chaitanya Joshi's and Michael Bronstein's blogs.

## Tripwires
- A general-purpose transformer, with no graph or equivariance bias, topping Matbench Discovery and the molecular-dynamics stability tests at equal compute.
- A single graph foundation model beating per-dataset tuned GNNs zero-shot across OGB.
- Relational or tabular foundation models becoming the default for enterprise graph-shaped prediction, absorbing most of "graph ML".

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "graph foundation model {year}"
- "graph transformer vs GNN {year}"
- "equivariant neural network {year}"
- "interatomic potential learned symmetry {year}"
