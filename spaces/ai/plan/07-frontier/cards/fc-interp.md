---
id: fc-interp
title: Mechanistic interpretability
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U42
feeds_ascents:
- A03
source: evidence/research/frontier_interp_safety_eval.md
---

# Mechanistic interpretability

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The default toolkit is sparse dictionary learning: SAEs, then transcoders and cross-layer transcoders. These feed attribution graphs that trace prompt-specific circuits through a "replacement model" (Ameisen et al. 2025). Linear probes and steering remain the cheapest tools with practical uses. The field is now split.
- One camp keeps scaling dictionaries, with better transcoders, CLT libraries and automated graph analysis.
- Another camp points out that SAEs lose to simple baselines downstream (GDM 2025), and that many transcoder features are "neurons in disguise" (2026), so native neurons may suffice.
- A third line uses models to read models (activation oracles, natural-language autoencoders) and is growing fast.

In Dec 2026 Anthropic moved away from sparse replacement models toward white-box monitoring and root-cause analysis. The Barez et al. (2026) survey stays neutral between these orientations. URLs for every claim are in the "Moving" bullets below.

## Durable vs moving
**Durable (5+ yrs):**
- The linear representation hypothesis and superposition as the reason neurons are polysemantic. Note that the strong form of universality is contested.
- The difference between correlational evidence (probing, attribution) and causal evidence (patching, ablation, steering), and the rule that a claim needs an intervention behind it.
- Activation patching and path patching as the gold-standard causal tests. Induction heads and IOI-style circuits remain the canonical worked examples.
- Sparse coding and dictionary learning as a mathematical lens (Olshausen & Field lineage).

**Moving (last 18 months):**
- Transcoders and cross-layer transcoders (CLTs) displaced residual-stream SAEs for circuit work, and open tooling now exists (circuit-tracer, CLT-Forge: https://arxiv.org/abs/2603.21014).
- Doubt about the payoff of SAEs:
  - GDM published negative downstream results and deprioritised SAE research (https://www.buzzsprout.com/2037297/episodes/16965541).
  - SAEs trained on the same data learn different features (Paulo & Belrose, ICLR 2026, cited in https://arxiv.org/abs/2611.08438).
  - Automated interpretability metrics fail to separate trained from random transformers (Heap et al., ICLR 2026, https://openreview.net/forum?id=USyGD0eUod).
- Many transcoder features turn out to be "neuron features" (https://arxiv.org/abs/2610.24521).
- The field turned toward reading activations with LLMs:
  - Activation Oracles (ICML 2026, https://openreview.net/forum?id=DbZjxkZrZm).
  - Natural Language Autoencoders (Anthropic, May 2026, https://transformer-circuits.pub).
  - Anthropic shifted its priorities in Dec 2026 toward monitoring "unverbalized misalignment" (https://transformer-circuits.pub/2026/priorities-update/).
- Feature geometry, or manifolds, matters beyond single directions (Gurnee et al. 2025, "When Models Manipulate Manifolds", listed at https://transformer-circuits.pub).
- Introspection became a research topic of its own (Lindsey, "Emergent Introspective Awareness", Oct 2025, listed at https://transformer-circuits.pub).

## Paper ladder
1. **Toy Models of Superposition**, Elhage et al., 2022, Transformer Circuits Thread. https://transformer-circuits.pub/2022/toy_model/index.html. It sets out the theory of why features outnumber neurons.
2. **Sparse Autoencoders Find Highly Interpretable Features in Language Models**, Cunningham et al., 2023 (ICLR 2024), arXiv:2309.08600. https://arxiv.org/abs/2309.08600. It made the SAE the field's core primitive. (Read Bricken et al. 2023, "Towards Monosemanticity", alongside it.)
3. **Detecting Strategic Deception Using Linear Probes**, Goldowsky-Dill et al., 2025, ICML 2025, arXiv:2502.03407. https://arxiv.org/abs/2502.03407. It shows probes as a practical safety monitor and where they fall short.
4. **Transcoders Beat Sparse Autoencoders for Interpretability**, Paulo, Shabalin & Belrose, 2025, arXiv:2501.18823. https://arxiv.org/abs/2501.18823. It explains why the field moved from SAEs to transcoders.
5. **Circuit Tracing: Revealing Computational Graphs in Language Models**, Ameisen et al., 2025, Transformer Circuits Thread. https://transformer-circuits.pub/2025/attribution-graphs/methods.html. This is the attribution-graph and CLT method. Read it with the companion paper "On the Biology of a Large Language Model" (Lindsey et al. 2025).
6. **MIB: A Mechanistic Interpretability Benchmark**, Mueller et al., 2025, ICML 2025, arXiv:2504.13151. https://arxiv.org/abs/2504.13151. It is the first shared benchmark for circuit localisation and causal-variable methods.
7. **Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers**, Karvonen et al., 2026, ICML 2026. https://openreview.net/forum?id=DbZjxkZrZm. It represents the "models reading activations" turn.
8. **Comparing Sparsified MLPs and Transcoders: Many Transcoder Features Are Neurons in Disguise**, Shabalin & Piotrowski, 2026, NeurIPS 2026 workshop, arXiv:2610.24521. https://arxiv.org/abs/2610.24521. It is a sharp critique of the replacement-model paradigm. Thresholded neurons give a more faithful replacement (lower KL), while transcoders win on reconstruction.
9. **Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety**, Barez et al., 2026, arXiv:2611.08438. https://arxiv.org/abs/2611.08438. It is the most current comprehensive survey and ships with reproduction notebooks.

## Open problems
- When a sparse dictionary feature does not align with a native neuron, does the model actually represent it, or is it an artefact of training? How could you test this across seeds? (https://arxiv.org/abs/2610.24521)
- Can you build an evaluation that distinguishes a correct circuit explanation from a plausible but unfaithful one, given that automated-interp metrics cannot tell trained from random networks? (https://openreview.net/forum?id=USyGD0eUod)
- When do cheap baselines (linear probes, prompting, LLM-based model diffing) match or beat SAE-based methods on a task you care about? (Simple LLM baselines for model diffing: https://arxiv.org/abs/2602.10371)
- Can activation explainers (oracles, NL autoencoders) be checked for faithfulness rather than only for plausibility?
- How do interpretability tools behave on MoE and non-transformer (RNN or SSM) models? Shabalin & Piotrowski recommend against narrow transcoders on MoE models.
- Can probes catch deception or "unverbalized" reasoning that does not appear in the chain of thought? (https://transformer-circuits.pub/2026/priorities-update/)

## Laptop-scale reproductions
1. **Toy model of superposition** (CPU, about 10 min in PyTorch). Train a 5→2→5 ReLU autoencoder on sparse synthetic features and sweep sparsity and importance. Lesson: superposition appears through a phase change once features become sparse enough.
2. **IOI circuit by activation patching on GPT-2 small** (TransformerLens on CPU or free Colab). Patch heads between clean and corrupted prompts and recover the name-mover and S-inhibition heads. Lesson: causal localisation is more than looking at attention maps, and a probe is not the same as a mechanism.
3. **Attribution graph on a small open model** (free Colab GPU). Run `circuit-tracer` (Hanna et al. 2025; referenced in https://arxiv.org/abs/2610.24521) on Gemma-2-2B with public transcoders, for a two-hop factual prompt. Then repeat with thresholded top-k MLP neurons. Lesson: replacement-model faithfulness (KL) and reconstruction (FVU) can diverge.

## Benchmarks and numbers
- **SAEBench** (Karvonen et al., ICML 2025). It is a multi-metric SAE evaluation covering sparse probing, absorption, unlearning and spurious-correlation removal. It is cited in https://arxiv.org/abs/2611.08438. No single number is "the SOTA". The main finding is that proxy metrics such as reconstruction do not predict downstream usefulness.
- **MIB** (Mueller et al., ICML 2025, https://arxiv.org/abs/2504.13151) has circuit-localisation and causal-variable tracks with a public leaderboard. A BlackboxNLP 2025 shared task built on it (https://arxiv.org/abs/2511.18409).
- In Llama-3.1-8B, ablating transcoder "neuron features" for 28 arithmetic neurons drops addition accuracy from 94.3% to 30.6% (Oct 2026, https://arxiv.org/abs/2610.24521).
- Interpretability benchmarks themselves are being questioned in "Are Sparse Autoencoder Benchmarks Reliable?" (2026, https://arxiv.org/pdf/2605.18229).

## Watch list
- Transformer Circuits Thread, including its monthly "Circuits Updates" (https://transformer-circuits.pub)
- Alignment Forum and LessWrong (GDM mech-interp team updates, MATS outputs)
- Neuronpedia (hosted SAEs and transcoders, attribution-graph UI)
- NeurIPS workshop "Interpretability as a Science" (2026), BlackboxNLP, the ICML/ICLR main tracks, and the MIB leaderboard
- EleutherAI interpretability, Goodfire, Transluce, the Apollo Research blogs

## Tripwires
- A demonstration that a full replacement model with near-zero KL to the original can be built at frontier scale, or a proof that sparse dictionaries cannot capture the computation. Either would settle the debate over SAEs and transcoders.
- An interpretability-based monitor catching a real misaligned behaviour in deployment that black-box methods missed, with an independent audit. This would change the "is it useful?" chapter.
- Strong universality confirmed, meaning features transfer across model families. This would turn interpretability from case studies into a reusable science.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "mechanistic interpretability {year}"
- "sparse autoencoder critique {year}"
- "attribution graph circuit tracing {year}"
- "transcoder features {year}"
- "interpretability arithmetic addition LLM {year}"
