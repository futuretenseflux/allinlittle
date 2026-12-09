---
id: fc-alt-paradigms
title: Alternative paradigms
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents: []
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# Alternative paradigms

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
These approaches have very different levels of traction.
- **State-space / linear-recurrent models** are mainstream as components. Many 2025–26 production models use hybrids of linear-attention or SSM layers with full attention, e.g. Qwen3-Next and Qwen3.5, Kimi Linear, Nemotron 3 ([Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)). Mamba-3 was an ICLR 2026 oral ([ICLR](https://www.iclr.cc/virtual/2026/oral/10010353)).
- **JEPA** has strong lab backing: V-JEPA 2, LeJEPA, and LeCun's AMI Labs, which raised about $1.03B in March 2026 ([TNW](https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion)). It has no frontier-scale result yet.
- **Energy-based models** are a revived niche (Energy-Based Transformers, ICLR 2026 oral, [ICLR](https://iclr.cc/virtual/2026/oral/10008833)).
- **Neuromorphic / spiking** has scalable hardware but lacks a "killer app" ([IEEE Spectrum](https://spectrum.ieee.org/neuromorphic-computing-2671121824)).
- **Biologically plausible learning** is mainly academic, though predictive coding now trains 100+ layer networks ([NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7ea5ad70c984262c064ee9859f7e5f56-Abstract-Conference.html)).
- **Continuous-time models** (neural ODEs, liquid networks) remain a smaller community.

## Durable vs moving
- Durable: linear recurrences / SSMs as a constant-memory alternative to attention; self-supervised prediction in latent space (avoiding pixel or token reconstruction); energy functions as a unifying view of inference; local learning rules and the credit-assignment problem; event-driven sparse computation for energy efficiency.
- Moving: hybrids (about 3:1 linear-to-full attention) have replaced pure SSMs as the deployment form ([Raschka](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)). Mamba-3 adds complex-valued state and MIMO decoding ([arXiv 2603.15569](https://arxiv.org/html/2603.15569)).
- Moving: JEPA training is getting simpler and more principled, e.g. LeJEPA's isotropic-Gaussian regulariser that drops heuristics ([arXiv 2511.08544](https://arxiv.org/abs/2511.08544)). Video world models are used for robot planning (V-JEPA 2, [arXiv 2506.09985](https://arxiv.org/abs/2506.09985)).
- Moving: energy-based "System 2" verification at inference (EBT, [arXiv 2507.02092](https://arxiv.org/abs/2507.02092)).
- Moving: spiking-style LLMs converted from or trained alongside transformers (SpikingBrain, [arXiv 2509.05276](https://arxiv.org/abs/2509.05276)).

## Paper ladder
1. Self-supervised learning from images with a joint-embedding predictive architecture (I-JEPA) — Assran et al., 2023, arXiv 2301.08243 — https://arxiv.org/abs/2301.08243 — the first JEPA at scale.
2. Mamba: linear-time sequence modeling with selective state spaces — Gu & Dao, 2023, arXiv 2312.00752 — https://arxiv.org/abs/2312.00752 — input-dependent SSMs.
3. Neuromorphic computing at scale — Kudithipudi et al., 2025, Nature 637 — https://ideas.repec.org/a/nat/nature/v637y2025i8047d10.1038_s41586-024-08253-8.html — the field's own roadmap and review.
4. μPC: scaling predictive coding to 100+ layer networks — Innocenti et al., 2025, NeurIPS / arXiv 2505.13124 — https://arxiv.org/abs/2505.13124 — biologically plausible learning at depth.
5. V-JEPA 2: self-supervised video models enable understanding, prediction and planning — Assran et al., 2025, arXiv 2506.09985 — https://arxiv.org/abs/2506.09985 — JEPA as a world model for robot planning.
6. Energy-based transformers are scalable learners and thinkers — Gladstone et al., 2025, arXiv 2507.02092 / ICLR 2026 oral — https://arxiv.org/abs/2507.02092 — EBMs with scaling claims.
7. LeJEPA: provable and scalable self-supervised learning without the heuristics — Balestriero & LeCun, 2025, arXiv 2511.08544 — https://arxiv.org/abs/2511.08544 — theory-grounded JEPA objective.
8. Mamba-3: improved sequence modeling using state space principles — Lahoti et al., 2026, ICLR / arXiv 2603.15569 — https://arxiv.org/html/2603.15569 — current SSM frontier.

## Open problems
- Can a JEPA-style world model beat a generative video model on downstream planning at equal compute, measured on a shared benchmark?
- What is the best ratio and placement of SSM/linear layers versus full attention, and why do hybrids recover the retrieval ability that pure SSMs lose?
- Can energy-based inference-time verification beat best-of-N sampling with a learned reward model at equal FLOPs?
- Is there a task where neuromorphic hardware wins on energy per correct answer against a quantised GPU/NPU baseline, end to end?
- Can predictive coding or forward-only learning match backprop on transformer training, not just CNNs and MLPs?

## Laptop-scale reproductions
- Train a tiny Mamba/S4 versus a tiny transformer on selective-copy and associative-recall synthetic tasks (CPU or free Colab). Lesson: where SSMs fail at recall and why hybrids help.
- An I-JEPA / LeJEPA-style objective on CIFAR-10 with a small ViT, evaluated by linear probe (free Colab, under an hour for a few epochs). Lesson: latent prediction and collapse prevention.
- Train an SNN with surrogate gradients (snnTorch) on MNIST or N-MNIST and count spikes or synaptic operations. Lesson: accuracy versus sparsity trade-off.
- (Alternative) Predictive coding versus backprop MLP on MNIST. Lesson: inference-time equilibrium costs.

## Benchmarks and numbers
- Mamba-3 (1.5B): SISO variant +0.6 average downstream accuracy over Gated DeltaNet; MIMO adds +1.2 (Mar 2026): https://arxiv.org/html/2603.15569
- AMI Labs seed round about $1.03B for JEPA / world-model research (Mar 2026): https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion
- Predictive coding trained on networks of 100+ layers (NeurIPS 2025): https://arxiv.org/abs/2505.13124
- There is no shared leaderboard across these paradigms. Their traction shows mainly in adoption: hybrid SSMs in released LLMs ([Raschka](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)) and serving support ([vLLM](https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/)).

## Watch list
ICLR / NeurIPS / ICML (SSM and self-supervised learning tracks); Tri Dao and Albert Gu blogs (e.g. https://tridao.me/blog/2026/mamba3-part1/); Meta FAIR and AMI Labs releases; Telluride and NICE neuromorphic workshops, Intel Neuromorphic Research Community, SpiNNcloud; COSYNE and NeurIPS NeurAI workshops for biologically plausible learning; Raschka's architecture gallery.

## Tripwires
- A frontier-competitive LLM ships with no full-attention layers at all (pure SSM or linear recurrence).
- A JEPA / AMI Labs world model clearly beats generative world models on a public embodied-planning benchmark at frontier scale.
- A neuromorphic system serves a production LLM workload at an order-of-magnitude lower energy per token, independently measured.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "JEPA world model {year}"
- "energy-based model {year}"
- "neuromorphic spiking {year}"
- "state-space model {year}"
- "biologically plausible learning {year}"
