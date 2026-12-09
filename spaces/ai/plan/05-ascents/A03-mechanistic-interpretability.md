---
id: A03
title: "Mechanistic interpretability"
leaves_after: [U42]
hours: 100
frontier_cards: [fc-interp]
as_of: 2026-12-09
---

## Scope
Explaining what a trained network computes in terms of its internal parts: the directions it represents, the components that move information, and the causal paths from input to output. The reader leaves able to read a current interpretability paper, rerun its central intervention on a small open model, and say whether its evidence is correlational or causal and whether it beats a simple baseline. Why networks generalise is A09; interpretability as a safety monitor is shared with A04, which owns the threat models.

The field is divided between scaling sparse dictionaries, doubting them against native neurons and simple baselines, and reading activations with other language models. This Ascent teaches all three and leaves the verdict to evidence.

## What the trunk already gave you
- **U23** (*Lists of numbers*): features as directions in an embedding space, planted as `features-as-directions`.
- **U24–U25**: a transformer built from an empty file; the reader knows every weight matrix by name.
- **U27** (*Measure it*): the Sum's grokked network opened by Fourier analysis, its numbers on circles; linear probes with a random-network control and shuffled labels (b).
- **U42** (*Hidden causes*, *Say it exactly*): superposition built in a toy model (b); a sparse autoencoder (b); attribution; intervening on activations to test a causal claim on the reader's own transformer (b); circuits (u); steering by adding a direction (b); the disputes met. The Sum closed.
- **U44**: reading in three passes, the critique checklist, reproducing small.

Superposition and the plain sparse autoencoder are not retaught. Missing: the algebra of attention circuits, the dictionary methods that followed autoencoders, and a disciplined account of evidence.

## Bridge units

### B1 · Circuits in the residual stream · 9 h
1. The residual stream as a shared channel that every layer reads from and writes to; the logit lens (d, b).
2. An attention head factored into a query–key circuit (where to look) and an output–value circuit (what to move), each a low-rank matrix that can be read directly (d).
3. Induction heads: a previous-token head composed with a head that matches on its output; find them in a two-layer attention-only model trained on the Page (b).
4. Activation patching: clean and corrupted runs, noising against denoising, logit difference as the metric (d, b). Path patching, which restricts the patch to one route between components (b).
5. Attribution patching as the first-order Taylor approximation to patching (recognition of U21's curvature scene) (d), and where the approximation fails (u).

Exercises
- **E1.** Train a two-layer attention-only transformer on the Page; plot loss on repeated random token sequences through training and locate the step at which induction heads form. Atoms X5, V1, X4. `colab-free`. Done when: a loss curve with the drop marked and a per-head score of copying on repeats, three seeds.
- **E2.** For one head of that model, compute the output–value circuit's eigenvalues and decide whether it copies. Atoms D5, V1. `cpu-laptop`. Done when: the sign test agrees with an ablation of the head.
- **E3.** Compare attribution patching with full activation patching over every head on 50 prompt pairs. Atoms I2, X1, G4. `colab-free`. Done when: a scatter of the two scores and a sentence naming where they disagree.

Cards added: QK and OV circuits, induction head, path patching, attribution patching.

### B2 · Dictionaries and replacement models · 8 h
1. Transcoders: a sparse dictionary trained to imitate an MLP layer's input-to-output map rather than to reconstruct one point (b). Cross-layer transcoders (m).
2. A replacement model: substitute the dictionaries for the MLPs and measure faithfulness two ways, reconstruction error (fraction of variance unexplained) and the KL divergence of next-token predictions (d, b).
3. Attribution graphs: prompt-specific paths through a replacement model, pruned to the strongest edges (u).
4. Failure modes: feature splitting, absorption, dead features, and different dictionaries from different seeds (u).
5. The native-neuron rival: keep only each MLP's top-*k* neurons per token and score it on the same two measures (b).

Exercises
- **E1.** Train an autoencoder and a transcoder on one MLP layer of the U25 model at matched sparsity; report both faithfulness measures for each and for the top-*k* neuron rival. Atoms I3, X1, X3. `colab-free`. Done when: a three-row table with intervals over three seeds.
- **E2.** Train two dictionaries with different seeds on the same activations and match their features by decoder cosine. Atoms X4, V1, R2. `colab-free`. Done when: the fraction of features with a close partner is reported with a histogram.

Cards added: transcoder, replacement-model faithfulness.

### B3 · What counts as evidence · 7 h
1. Correlational evidence (probes, attributions, feature labels) against causal evidence (patching, ablation, steering), and the rule that a mechanistic claim needs an intervention (recognition of U14's seeing against doing) (u).
2. Interchange interventions: swap one hypothesised variable's value between runs and check the output changes as the hypothesis predicts (d, b).
3. Baselines every claim must face: a randomly initialised network, a linear probe, prompting the model, and a native-neuron version (b).
4. Automated explanations scored by another model, and why such scores can fail to separate trained from random networks (u).

Exercises
- **E1.** Run an automated labelling-and-scoring pipeline on the U25 model's dictionary features and on the same pipeline applied to a randomly initialised copy. Atoms G4, C2, R2. `colab-free`. Done when: both score distributions plotted, and a paragraph on what the gap does and does not license.
- **E2.** Test the U27 claim that the grokked Sum network adds angles, by interchanging the Fourier components of *a* between two inputs. Atoms V2, R4. `cpu-laptop`. Done when: predicted and observed outputs agree on at least 90% of 200 swaps, or the reader states where the claim fails.

Cards added: interchange intervention.

## The ladder (seed, dated)

1. **A Mathematical Framework for Transformer Circuits**, Elhage, 2021, Transformer Circuits Thread, https://transformer-circuits.pub/2021/framework/index.html. *Moved* (from neuron-by-neuron inspection of vision models): Shape of the explanation, single units → linear paths through the residual stream, with heads factored into QK and OV. Questions: Why does an attention-only model admit exact path expansion? What is K-composition? What is lost by dropping MLPs?
2. **Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small**, Wang, 2022, ICLR 2023, arXiv 2211.00593, https://arxiv.org/abs/2211.00593. *Moved*: Evidence, reading weights → path patching on a natural task in a real model, scored for faithfulness, completeness and minimality. Questions: Which head classes did they find? What are backup heads? Which of the three criteria is hardest to meet?
3. **Toy Models of Superposition**, Elhage, 2022, Transformer Circuits Thread, https://transformer-circuits.pub/2022/toy_model/index.html. *Moved*: Shape, one feature per neuron → more features than dimensions when features are sparse. Questions: What controls the phase change? Why do geometric arrangements appear? What does it predict about single neurons?
4. **Sparse Autoencoders Find Highly Interpretable Features in Language Models**, Cunningham, 2023, ICLR 2024, arXiv 2309.08600, https://arxiv.org/abs/2309.08600. *Moved*: Finder, inspection → dictionary learning on activations with a sparsity penalty (read with Bricken, "Towards Monosemanticity", 2023). Questions: How is interpretability measured? What trades against sparsity? What does a feature's label rest on?
5. **Transcoders Beat Sparse Autoencoders for Interpretability**, Paulo, 2025, arXiv 2501.18823, https://arxiv.org/abs/2501.18823. *Moved*: Goal, reconstruct activations → imitate a layer's computation. Questions: Why does imitating the map help circuit work? What does it cost? Which evaluation decides?
6. **Circuit Tracing: Revealing Computational Graphs in Language Models**, Ameisen, 2025, Transformer Circuits Thread, https://transformer-circuits.pub/2025/attribution-graphs/methods.html. *Moved*: Shape, a dictionary per layer → a cross-layer replacement model whose prompt-specific graph is read and then checked by intervention. Questions: What are error nodes? How is the graph pruned? Which claims were confirmed on the original model? Read with Lindsey, "On the Biology of a Large Language Model" (2025).
7. **MIB: A Mechanistic Interpretability Benchmark**, Mueller, 2025, ICML 2025, arXiv 2504.13151, https://arxiv.org/abs/2504.13151. *Moved*: Evidence, case studies → a shared benchmark for circuit localisation and causal-variable methods. Questions: What are the two tracks? Which method families win each? What can the benchmark not test?
8. **Detecting Strategic Deception Using Linear Probes**, Goldowsky-Dill, 2025, ICML 2025, arXiv 2502.03407, https://arxiv.org/abs/2502.03407. *Moved*: Goal, explanation → monitoring: a probe used as a detector in realistic settings. Questions: How were training and test distributions separated? What are the false-positive costs? Where did the probe fail?
9. **Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers**, Karvonen, 2026, ICML 2026, https://openreview.net/forum?id=DbZjxkZrZm. *Moved*: Finder, hand analysis or dictionaries → a language model trained to answer questions about another model's activations. Questions: How is the oracle trained? How is faithfulness, not plausibility, checked? What could the oracle invent?
10. **Comparing Sparsified MLPs and Transcoders: Many Transcoder Features Are Neurons in Disguise**, Shabalin, 2026, NeurIPS 2026 workshop, arXiv 2610.24521, https://arxiv.org/abs/2610.24521. *Moved*: Evidence, dictionaries judged alone → judged against a thresholded-neuron rival on both faithfulness measures. Questions: Which wins on KL and which on reconstruction? Why? What do the authors advise for MoE models?

Side rungs: Barez survey (2611.08438); Heap et al. (https://openreview.net/forum?id=USyGD0eUod); 2605.18229 on SAE benchmarks; Anthropic's priorities update (https://transformer-circuits.pub/2026/priorities-update/). Rungs 7–10 are provisional.

## Reproductions
1. **Induction heads on the Page (rungs 1, 3).** B1-E1 extended to a one-layer control that cannot form them. `colab-free`. Survives: the loss drop on repeats appears only with two layers, at the step the heads form. Does not survive: the link to in-context learning in large models, which rests on further evidence.
2. **The IOI circuit by patching (rung 2).** GPT-2 small through a hooking library on a free GPU or CPU; patch every head between clean and corrupted prompts, then path-patch to recover name-mover and S-inhibition heads. `colab-free`. Survives: causal localisation differs from attention maps; backup heads appear. Does not survive: completeness claims, which need the original's full prompt set.
3. **Attribution graph and the neuron rival (rungs 6, 10).** Run `circuit-tracer` on a two-billion-parameter open model with public transcoders on a two-hop factual prompt; repeat with thresholded top-*k* neurons. `colab-free`. Survives: reconstruction and faithfulness can disagree. Does not survive: claims about cross-layer transcoders, which need dictionaries too large to train here.

## Extensions
- On reproduction 1, remove the position encoding entirely. Predict whether the previous-token head, and so the induction head, still forms; run; report.
- On reproduction 2, replace the logit-difference metric with probability of the correct name. Predict which heads change rank; run; report.
- On reproduction 3, run the same prompt with three paraphrases. Predict how much of the graph is stable; run; report.

## First projects
- **Are dictionary features real?** Open (2610.24521): features not aligned with a neuron may be training artefacts. Train dictionaries with five seeds on one layer; test which recur and whether ablating them changes behaviour. Result: recurrence and ablation effect per class.
- **Faithful or plausible?** Open: automated metrics do not separate trained from random networks. Build three planted circuits in a toy transformer and score explanations of each, correct and plausible-but-wrong. Result: which metric separates them, or none.
- **Cheap baselines against dictionaries.** Open (2602.10371). Pick one downstream task (detect a concept, remove a spurious cue) and compare a dictionary method with a linear probe and with prompting. Result: a table with intervals, positive or negative.
- **Checking an activation explainer.** Open: oracles are judged for plausibility. Plant a known variable by fine-tuning and test whether an explainer reports it and nothing invented. Result: hit and false-report rates.
- **Tools on other backbones.** Open: behaviour on MoE and recurrent or state-space models. Repeat B2-E1 on a small recurrent or MoE model. Result: whether the faithfulness ordering holds.

## Watch list
Transformer Circuits Thread and its monthly updates; Alignment Forum and LessWrong (GDM team, MATS); Neuronpedia; NeurIPS "Interpretability as a Science" workshop, BlackboxNLP, MIB leaderboard; EleutherAI, Goodfire, Transluce and Apollo Research; ICML and ICLR.

## Regeneration notes
Re-research before building: rungs 7–10; whether `circuit-tracer` and public transcoders still run on a free GPU, and for which model; SAEBench and MIB status. Tripwires: a near-zero-KL replacement model at frontier scale, or a proof that sparse dictionaries cannot capture the computation (rewrite B2 around the winner); an interpretability monitor catching real misbehaviour that black-box methods missed, independently audited (B3, A04); strong universality across model families (B2 item 4); activation explainers shown faithful by an accepted test (B3 item 4 becomes a bridge unit).
