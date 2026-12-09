---
id: fc-dl-theory
title: Theory of deep learning
as_of: '2026-12-09'
review_by: '2027-12-09'
volatility: slow
feeds_units: []
feeds_ascents:
- A09
source: evidence/research/frontier_theory_prob_structured.md
---

# Theory of deep learning

As of 9 December 2026. Review by 9 December 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
No single theory explains generalisation, but the work is now organised around one split: the lazy/kernel (NTK) regime versus feature learning. Most 2025–26 papers explain grokking, double descent and benign overfitting as a slow move from one regime to the other, driven by weight decay, signal-to-noise ratio or learning-rate size ([Litman 2026](https://arxiv.org/abs/2605.01172), [Tian 2025](https://arxiv.org/abs/2509.21519)). Optimisation theory has moved towards practice: edge-of-stability dynamics, "river-valley" landscapes, the theory of Muon and similar orthogonalised optimisers, and hyperparameter transfer beyond muP (across depth, batch size and training length) ([Mlodozeniec 2025](https://arxiv.org/abs/2512.22382)). The theory of in-context learning (ICL) is contested. One camp says transformers implement algorithms such as gradient descent inside the forward pass. The other says ICL can arise without feature learning at all ([Turnbull 2026](https://arxiv.org/abs/2611.13431)). Singular learning theory (SLT) is active but niche.

## Durable vs moving
- Durable: classical uniform-convergence bounds do not explain overparameterised networks; NTK/lazy versus mean-field/feature-learning as the organising axis; implicit bias of gradient descent (max-margin, minimum-norm); width scaling via muP; induction heads as a mechanism of ICL.
- Moving (last 18 months):
  - Grokking is increasingly treated as solved in toy settings. Spectral, minimum-norm and SLT "basin selection" accounts now give quantitative predictions ([Cullen 2026](https://arxiv.org/abs/2603.01192), [alphaXiv: spectral theory of grokking](https://www.alphaxiv.org/abs/2609.26679)).
  - Edge-of-stability generalisation bounds now depend on the full Hessian spectrum rather than on sharpness alone ([Tuci 2026](https://arxiv.org/abs/2604.19740)).
  - Optimiser theory now targets Muon and spectral optimisers specifically ([river-valley view of Muon, 2026](https://www.alphaxiv.org/abs/2606.21514)).
  - Hyperparameter transfer now covers width, depth, batch and duration together ([Mlodozeniec 2025](https://arxiv.org/abs/2512.22382), [Fast HP transfer 2025](https://arxiv.org/abs/2512.22768)).

## Paper ladder
1. Understanding deep learning requires rethinking generalization — Zhang et al., 2016, ICLR 2017, arXiv:1611.03530, https://arxiv.org/abs/1611.03530. Why the classical theory fails here.
2. Neural Tangent Kernel — Jacot et al., 2018, NeurIPS, arXiv:1806.07572, https://arxiv.org/abs/1806.07572. Introduces the lazy regime that every later paper is measured against.
3. Deep Double Descent — Nakkiran et al., 2019, ICLR 2020, arXiv:1912.02292, https://arxiv.org/abs/1912.02292. The canonical anomaly.
4. Grokking — Power et al., 2022, arXiv:2201.02177, https://arxiv.org/abs/2201.02177. Delayed generalisation, the field's favourite test case.
5. Transformers learn in-context by gradient descent — von Oswald et al., 2022, ICML 2023, arXiv:2212.07677, https://arxiv.org/abs/2212.07677. The "ICL is an algorithm" thesis.
6. Loss Landscape Degeneracy and Stagewise Development in Transformers — Hoogland et al., 2024, arXiv:2402.02364, https://arxiv.org/abs/2402.02364. SLT and the local learning coefficient applied to real transformers.
7. Provable Scaling Laws of Feature Emergence from Learning Dynamics of Grokking (Li2) — Tian, 2025, arXiv:2509.21519, https://arxiv.org/abs/2509.21519. A three-stage account (lazy, independent, interactive feature learning).
8. A Theory of Generalization in Deep Learning — Litman et al., 2026, arXiv:2605.01172, https://arxiv.org/abs/2605.01172. Uses empirical-NTK signal and noise channels to claim one explanation for benign overfitting, double descent and grokking, including in the feature-learning regime. Recent; the community verdict is still out.

## Open problems
- Can a generalisation bound be non-vacuous for a real transformer trained with Adam or Muon at the edge of stability?
- When does ICL need feature learning, and when is a kernel machine enough? Test this on tasks harder than linear regression.
- Can hyperparameter transfer be proved for Muon-type optimisers across depth and training length, not only width?
- Does the local learning coefficient predict the out-of-distribution behaviour of mid-sized models, or only their stage transitions?
- Is there a theory explaining why the empirical loss landscape behaves "convex-like" ([Convex Dominance, 2026](https://arxiv.org/abs/2602.07145))?

## Laptop-scale reproductions
- Grokking on modular addition: a 1–2 layer transformer with weight decay on a+b mod 97 takes minutes on CPU. Lesson: memorisation and generalisation separate in time, and weight decay sets the delay.
- Double descent: random-features or MLP regression on MNIST subsets with label noise, sweeping width. Lesson: test error peaks at the interpolation threshold.
- ICL linear regression (Garg et al. 2022 setup, arXiv:2208.01066): a small transformer trained on in-context least squares, compared with ordinary least squares and ridge. Free Colab GPU, under an hour. Lesson: task diversity decides whether the model learns an algorithm or memorises ([Raventós 2023](https://arxiv.org/abs/2306.15063)).

## Benchmarks and numbers
- Theory has no leaderboard. The canonical testbeds are modular arithmetic (grokking), CIFAR-10 with label noise (double descent) and ICL linear regression.
- Hyperparameter-transfer quality is now reported as quantitative "transfer error". See [Quantifying HP transfer, May 2026](https://www.alphaxiv.org/abs/2605.21486).

## Watch list
COLT; ALT; the NeurIPS/ICML theory tracks; the ICLR blogpost track; the HiLD and M3L workshops; Timaeus / devinterp.com for SLT [unverified as of Dec 2026]; alphaXiv "grokking" and "edge of stability" feeds.

## Tripwires
- A tight, non-vacuous bound that predicts test loss for a pretrained LLM from training data alone (2605.01172 claims a validation-free population-risk estimate; if it holds up, this chapter changes).
- A proof that ICL in trained transformers is, or is not, an identifiable learning algorithm, settling the algorithm-versus-kernel dispute.
- A theory-derived optimiser that beats AdamW and Muon at frontier scale.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "deep learning theory generalization {year}"
- "grokking theory {year}"
- "in-context learning theory {year}"
- "feature learning theory {year}"
- "singular learning theory {year}"
