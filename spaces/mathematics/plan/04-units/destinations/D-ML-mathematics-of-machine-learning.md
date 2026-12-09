---
id: D-ML
title: 'Mathematics of machine learning'
arxiv: stat.ML, cs.LG
msc: ['68T07', '68Q32', '62']
ladder: [S29, S30, S27, R-ML-01, R-ML-02, R-ML-03, R-ML-04, R-ML-05, F1, F2]
optional: [S28, S34]
hours: 238
as_of: '2026-12'
---
# D-ML Mathematics of machine learning

## Scope
This destination studies machine learning as mathematics: theorems about when and why learning algorithms work. Its main questions are generalization (why do models that fit the training data exactly still predict well), optimization (why does gradient descent on a non-convex loss succeed, and what does it find), approximation (what can a given architecture represent, and at what size), generative modeling (how to sample from a learned distribution, with diffusion models as the leading example) and sequential decision making (bandits and reinforcement learning). A newer thread asks how learning systems can help with mathematics itself.

Neighbors: statistics theory (D-ST), probability (D-PR), optimization and control (D-OC), theoretical computer science (D-CS), information theory (D-IT), numerical analysis (D-NA). The tools are those of probability and analysis; very little of the field uses algebra or geometry beyond linear algebra, though optimal transport (S34) and random matrices (S28) enter.

## The ladder
Trunk prerequisites: T06.10 (martingales), T06.12 (Brownian motion and stochastic calculus), T06.14 (statistics II), T09.13 (optimization), T09.07 (Sobolev spaces).
1. S29 High-dimensional probability and learning theory (22 h). Concentration, chaining, VC dimension, Rademacher complexity and minimax bounds: the common language.
2. S30 Convex optimization and first-order methods (20 h). Gradient descent, acceleration, stochastic gradient, mirror descent and online learning.
3. S27 Stochastic analysis (24 h). Itô calculus, Girsanov and SDEs, required by the diffusion rung.
4. R-ML-01 Generalization: from uniform bounds to interpolation (24 h). PAC-Bayes, stability, double descent, benign overfitting.
5. R-ML-02 Optimization and training dynamics (22 h). Lazy training, mean-field limits, implicit bias, feature learning.
6. R-ML-03 Approximation theory and architectures (20 h). Universal approximation, Barron spaces, deep ReLU rates, depth separation, expressivity of transformers.
7. R-ML-04 Generative models and diffusion (24 h). Score matching, reverse SDE, convergence theory, flow matching.
8. R-ML-05 Online learning, bandits and reinforcement learning (22 h). Regret, UCB, Markov decision processes, policy gradient.
9. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S28 (random matrices and statistical mechanics, which helps with proportional-regime and spin-glass methods); S34 (optimal transport, for Wasserstein gradient flows and flow matching).

## Frontier seed
Dated December 2026. All identifiers were opened unless marked.

### Landmark results
- **Neural tangent kernel.** Jacot, Gabriel and Hongler showed that in the infinite-width limit training is kernel gradient descent ([arXiv:1806.07572](https://arxiv.org/abs/1806.07572), NeurIPS 2018). Du, Lee, Li, Wang and Zhai ([arXiv:1811.03804](https://arxiv.org/abs/1811.03804)) and Allen-Zhu, Li and Song ([arXiv:1811.03962](https://arxiv.org/abs/1811.03962)) proved that gradient descent reaches zero training loss for wide networks.
- **Mean-field limits.** Mei, Montanari and Nguyen ([arXiv:1804.06561](https://arxiv.org/abs/1804.06561)), Chizat and Bach ([arXiv:1805.09545](https://arxiv.org/abs/1805.09545)), and Rotskoff and Vanden-Eijnden ([arXiv:1805.00915](https://arxiv.org/abs/1805.00915)) showed two-layer network training is a Wasserstein gradient flow.
- **Interpolation.** Belkin et al. (double descent, [arXiv:1812.11118](https://arxiv.org/abs/1812.11118)); Bartlett, Long, Lugosi, Tsigler (benign overfitting, [arXiv:1906.11300](https://arxiv.org/abs/1906.11300)); Mei and Montanari, random features ([arXiv:1908.05355](https://arxiv.org/abs/1908.05355)). Survey: Bartlett, Montanari and Rakhlin ([arXiv:2103.09177](https://arxiv.org/abs/2103.09177)).
- **Implicit bias and edge of stability.** Soudry et al., max-margin ([arXiv:1710.10345](https://arxiv.org/abs/1710.10345)); Lyu and Li for homogeneous networks ([arXiv:1906.05890](https://arxiv.org/abs/1906.05890)); Chizat and Bach, two-layer logistic loss ([arXiv:2002.04486](https://arxiv.org/abs/2002.04486)); Cohen et al., edge of stability ([arXiv:2103.00065](https://arxiv.org/abs/2103.00065)).
- **Feature learning in high dimension.** Ben Arous, Gheissari and Jagannath, online stochastic gradient descent and the information exponent ([arXiv:2003.10409](https://arxiv.org/abs/2003.10409)); Abbe, Boix-Adsera and Misiakiewicz, merged-staircase property ([arXiv:2202.08658](https://arxiv.org/abs/2202.08658)); Damian, Lee and Soltanolkotabi ([arXiv:2206.15144](https://arxiv.org/abs/2206.15144)); Dandi et al., batch reuse beats information exponents ([arXiv:2402.03220](https://arxiv.org/abs/2402.03220)); Yang and Hu, infinite-width feature learning ([arXiv:2011.14522](https://arxiv.org/abs/2011.14522)).
- **Diffusion models.** Convergence from $L^2$ score error with no smoothness assumption: Chen, Chewi, Li, Li, Salim and Zhang ([arXiv:2209.11215](https://arxiv.org/abs/2209.11215)); Lee, Lu and Tan ([arXiv:2206.06227](https://arxiv.org/abs/2206.06227)); dimension-linear bounds by stochastic localization: Benton, De Bortoli, Doucet and Deligiannidis ([arXiv:2308.03686](https://arxiv.org/abs/2308.03686)); minimax optimality: Oko, Akiyama and Suzuki ([arXiv:2303.01861](https://arxiv.org/abs/2303.01861)); flow matching: Lipman et al. ([arXiv:2210.02747](https://arxiv.org/abs/2210.02747)).
- **In-context learning.** Garg, Tsipras, Liang and Valiant, transformers learn simple function classes in context ([arXiv:2208.01066](https://arxiv.org/abs/2208.01066)); von Oswald et al. ([arXiv:2212.07677](https://arxiv.org/abs/2212.07677)); Zhang, Frei and Bartlett, a convergence proof for one-layer linear attention ([arXiv:2306.09927](https://arxiv.org/abs/2306.09927)).
- **Scaling laws and their theory.** Kaplan et al. ([arXiv:2001.08361](https://arxiv.org/abs/2001.08361)); Hoffmann et al. ([arXiv:2203.15556](https://arxiv.org/abs/2203.15556)); Bahri et al. (PNAS 2024, [arXiv:2102.06701](https://arxiv.org/abs/2102.06701)); Paquette et al., solvable model with four-plus-three phases ([arXiv:2405.15074](https://arxiv.org/abs/2405.15074)).
- **Approximation and expressivity.** Yarotsky ([arXiv:1610.01145](https://arxiv.org/abs/1610.01145)); Telgarsky ([arXiv:1602.04485](https://arxiv.org/abs/1602.04485)); Schmidt-Hieber, Annals of Statistics 2020 ([arXiv:1708.06633](https://arxiv.org/abs/1708.06633)); Merrill and Sabharwal, log-precision transformers ([arXiv:2207.00729](https://arxiv.org/abs/2207.00729)).
- **Reinforcement learning theory.** Jin, Allen-Zhu, Bubeck and Jordan ([arXiv:1807.03765](https://arxiv.org/abs/1807.03765)); Agarwal, Kakade, Lee and Mahajan on policy gradient ([arXiv:1908.00261](https://arxiv.org/abs/1908.00261)); Foster, Kakade, Qian and Rakhlin, the decision-estimation coefficient ([arXiv:2112.13487](https://arxiv.org/abs/2112.13487)).
- **AI for mathematics.** FunSearch: Romera-Paredes et al., Nature 625 (2024) 468-475, published 14 December 2023, new large cap sets. AlphaGeometry: Trinh et al., Nature 625 (2024) 476-482. AlphaProof: Hubert et al., Nature 2025 (DOI 10.1038/s41586-025-09833-y), silver-medal level at the 2024 International Mathematical Olympiad together with AlphaGeometry 2. AlphaEvolve ([arXiv:2506.13131](https://arxiv.org/abs/2506.13131)); and its use on open mathematical problems by Georgiev, Gomez-Serrano, Tao and Wagner ([arXiv:2511.02864](https://arxiv.org/abs/2511.02864)).

### Active programs and open problems
- A theory of feature learning for deep (more than two layers) networks at practical scaling.
- Why scaling laws hold, why their exponents take the values they do, and when they break.
- Convergence theory for diffusion models with discrete state spaces, manifold data, and memorization: when does a diffusion model generalize rather than copy?
- Theory of in-context learning beyond linear regression; what transformers can and cannot learn by gradient descent.
- Optimization with adaptive methods (Adam-type) and with large step sizes, past the edge of stability.
- Sample-optimal exploration in reinforcement learning with function approximation.
- Verification, reproducibility and credit in AI-assisted mathematics; formal proof by learned systems.

### On-ramps
- Bach, Learning Theory from First Principles, MIT Press 2024.
- Roberts, Yaida and Hanin, The Principles of Deep Learning Theory, Cambridge 2022 ([arXiv:2106.10165](https://arxiv.org/abs/2106.10165)).
- Wainwright, High-Dimensional Statistics, Cambridge 2019.
- Lattimore and Szepesvari, Bandit Algorithms, Cambridge 2020; Agarwal, Jiang, Kakade and Sun, Reinforcement Learning: Theory and Algorithms (book draft).
- Lu, A Mathematical Introduction to Diffusion Models ([arXiv:2607.01693](https://arxiv.org/abs/2607.01693), July 2026); Tang and Zhao tutorial ([arXiv:2402.07487](https://arxiv.org/abs/2402.07487)); Chen, Mei, Fan and Wang overview ([arXiv:2404.07771](https://arxiv.org/abs/2404.07771)).
- DeVore, Hanin and Petrova, Neural network approximation ([arXiv:2012.14501](https://arxiv.org/abs/2012.14501)).

### Where the field talks
arXiv stat.ML, cs.LG, math.ST and math.OC. Conferences: COLT, NeurIPS, ICML, ICLR, ALT. Journals: Journal of Machine Learning Research, Annals of Statistics, Foundations of Computational Mathematics, SIAM Journal on Mathematics of Data Science, Information and Inference. Workshops: the Simons Institute programs, IPAM and Oberwolfach.

## F1 Frontier map: instructions for this field
Search arXiv stat.ML, cs.LG and math.ST for the last 12 months (this field moves faster than a year); read the COLT and NeurIPS theory tracks. Check every seed item. Pay particular attention to: the status of the single-author or very recent preprints (unreviewed); any new results on sharper diffusion rates; theory of training with Adam and large step sizes; and the AI-for-mathematics line, where systems and claims change every few months. For AI-for-mathematics threads, read the paper and the problem the system solved, not a press summary. Select six to ten threads, tie each to R-ML-01 through R-ML-05, and say plainly where a technique is beyond the ladder. Problems: reconstruct a theorem from its abstract; for a "scaling law" claim, state what is proved and what is empirical.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Chen et al., Sampling is as easy as learning the score (arXiv:2209.11215). Reproduce the Girsanov step and the final bound for a Gaussian target.
2. Soudry et al., The implicit bias of gradient descent on separable data (arXiv:1710.10345). Reproduce the linear case and the $1/\log t$ rate.
3. Ben Arous, Gheissari and Jagannath (arXiv:2003.10409). Reproduce the sample complexity of online SGD for a degree-three single-index model in a simplified setting.
4. Zhang, Frei and Bartlett, Trained transformers learn linear models in-context (arXiv:2306.09927). Reproduce the global convergence for a one-layer linear attention model.
5. Yarotsky, Error bounds for approximations with deep ReLU networks (arXiv:1610.01145). Reproduce the squaring construction and the Sobolev rate for $d=1$.

Starter exercises:
- Compute the exact diffusion sampling error for a Gaussian mixture target as a function of step size (partly known; check the literature).
- Compare the NTK and mean-field scaling for a toy two-neuron problem and find the crossover (known qualitatively).
- Prove or disprove: the information exponent of $\mathrm{He}_2+\mathrm{He}_4$ is two (the first is easy; the second asks about samples).
- Formulate a version of the max-margin theorem for $\ell_p$ geometry (probably known for coordinate descent; search first).
- Find a family of environments where UCB-style regret and the decision-estimation coefficient differ by a polynomial factor (may be open).

## Honest notes
- The skeleton's sixth field-rung topic, AI for mathematics, has no rung: it is a fast-moving survey of systems, not a body of mathematics a reader can learn in 20 hours, so it is placed in F1 instead.
- The ladder does not reach: learning with graphs and symmetries (geometric deep learning), privacy and fairness, causal representation learning, theory of reinforcement learning from human feedback, clustering and spectral methods, kernel methods beyond R-ML-01, optimal transport methods in depth (S34 optional), and computational learning theory in its complexity form (S33 is not in the ladder; a reader interested in learnability and cryptographic hardness should add it, with D-CS).
- S27 is on the ladder in full rather than "light" (the skeleton's label) because the diffusion rung uses Girsanov and SDE theory directly.
- Verification limits: journal venues for several papers are cited from arXiv numbers only. Nature references for FunSearch and AlphaGeometry were read on PubMed Central; AlphaProof's venue and authors were read on a Google Research page, not on Nature's page (which would not load). The Lu notes, the AlphaEvolve papers and the 2026 items are recent and unreviewed by me; confirm before building on them.
