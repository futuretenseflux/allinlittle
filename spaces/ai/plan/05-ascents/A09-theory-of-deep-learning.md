---
id: A09
title: "Theory of deep learning"
leaves_after: [U27]
hours: 90
frontier_cards: [fc-dl-theory]
as_of: 2026-12-09
---

## Scope
Why overparameterised networks trained by gradient methods generalise, how their training dynamics behave, and what mechanisms underlie in-context learning, studied by proof where possible and by controlled toy experiment where not. The reader leaves able to read a COLT or theory-track paper, rebuild its toy setting, and test whether its prediction holds one step outside that setting. Interpretability of trained circuits is A03; Bayesian posteriors and calibration are A10; scaling laws as an engineering tool are A01 and A13.

## What the trunk already gave you
- **U19** (*The bet*): PAC learning for finite classes, shattering, the shape of a generalisation bound, convexity and a convergence rate, the dual view. Not retaught.
- **U21** (*Downhill*): SGD as a noisy slope estimate, Adam, initialisation that preserves signal size, residual paths, curvature and Newton's step.
- **U27** (*Measure it*): double descent seen (b), implicit bias with a linear case derived, lazy versus feature-learning networks and sparse sub-networks met (m), flat versus sharp minima used, the Sum grokking with weight decay and its circles (b), probes and their pitfalls.
- **U15, U18**: kernels, the kernel trick, Gaussian processes, the Laplace approximation.
- **U24–U25, U39**: a transformer built; in-context pattern continuation observed.
- **U44**: reading in three passes, the critique checklist.

The trunk names the organising split of the field (lazy against feature learning) but never derives it. That is the first bridge.

## Bridge units

### B1 · Lazy and rich · 9 h
1. The neural tangent kernel: linearise a network in its knobs around initialisation; derive the kernel for a two-layer network (d).
2. Compute the empirical NTK of a small MLP on the Scatter and track how far it moves during training (b).
3. Output scale and width as the dial between the lazy regime (kernel fixed) and the rich regime (features move) (d, b).
4. Width scaling that keeps feature learning alive: the maximal-update parameterisation, and hyperparameter transfer across width (d, b).
5. Mean-field limits (m).

Exercises
- **E1.** Train MLPs of widths 16 to 4,096 on two moons and plot relative kernel change against width under standard and maximal-update scaling. Atoms I2, X3, V1. `cpu-laptop`. Done when: kernel change falls with width under one scaling and stays put under the other, three seeds.
- **E2.** Fit kernel regression with the initial NTK and compare its test error with the trained network on the Digits. Atoms X1, R4. `cpu-laptop`. Done when: the gap is reported with intervals and a sentence on which regime the network is in.
- **E3.** Sweep learning rate at width 64, then at width 1,024, under both parameterisations. Atoms X6, D5. `colab-free`. Done when: the optimum transfers under one and drifts under the other.

Cards added: neural tangent kernel, maximal-update parameterisation.

### B2 · The dynamics of descent · 8 h
1. Implicit bias beyond U27's linear case: gradient descent on logistic loss over separable data converges in direction to the maximum-margin solution (d).
2. Sharpness, the top Hessian eigenvalue, computed by power iteration on Hessian–vector products (b).
3. The stability threshold 2/*η* for a quadratic (d) and the edge of stability, where sharpness rises to it and hovers (b).
4. The full Hessian spectrum, estimated by Lanczos, and why one number undersells it (u).
5. Learning dynamics in stages: plateaus and sudden drops in a two-layer linear network (d, b).

Exercises
- **E1.** Train an MLP on the Digits with full-batch descent at three step sizes and plot sharpness against 2/*η*. Atoms I1, X5, V1. `cpu-laptop`. Done when: the hovering is visible at each step size.
- **E2.** Derive the stagewise learning curve of a two-layer linear network from small initialisation, then confirm by simulation. Atoms D3, R4. `cpu-laptop`. Done when: predicted and observed plateau times agree within a factor of two.

Cards added: edge of stability, max-margin implicit bias.

### B3 · Bounds that say something, and in-context learning · 8 h
1. PAC-Bayes: a bound in terms of KL between a posterior over knobs and a prior; optimise it directly on a small network to get a non-vacuous number (d, b).
2. Compression bounds: a model that can be described in few bits generalises (m).
3. Singular learning theory's local learning coefficient as an effective parameter count, estimated by sampling near a minimum (m, u).
4. In-context learning as an algorithm: one linear attention layer can implement one step of gradient descent on in-context least squares (d).
5. Task diversity decides whether a transformer learns an algorithm or memorises tasks (u).

Exercises
- **E1.** Compute a PAC-Bayes bound for a small MLP on a binary Digits task and compare with the U19 counting bound. Atoms D4, I3. `cpu-laptop`. Done when: the PAC-Bayes bound is below one and the counting bound is not.
- **E2.** Construct the weights of a linear attention layer that performs one gradient step on in-context regression, and check its output against the closed form. Atoms D5, I2, G2. `cpu-laptop`. Done when: the two agree to numerical precision.

Cards added: PAC-Bayes bound, in-context learning as gradient descent.

## The ladder (seed, dated)

1. **Understanding deep learning requires rethinking generalization**, Zhang, 2016, ICLR 2017, arXiv 1611.03530, https://arxiv.org/abs/1611.03530. *Moved* (from U19's uniform-convergence bounds): Evidence, a bound on capacity → a randomisation test showing the same network fits random labels. Questions: Which explanations does the test rule out? What does explicit regularisation account for? What question does it leave for later rungs?
2. **Neural Tangent Kernel**, Jacot, 2018, NeurIPS, arXiv 1806.07572, https://arxiv.org/abs/1806.07572. *Moved*: Shape, a nonlinear network → a linear model in its knobs, exact in the infinite-width limit; Finder, training becomes kernel regression. Questions: What makes the kernel constant? What is lost by the linearisation? Under which scaling does it hold?
3. **Deep Double Descent**, Nakkiran, 2019, ICLR 2020, arXiv 1912.02292, https://arxiv.org/abs/1912.02292. *Moved*: Evidence, test error measured across width, epochs and sample count together, with a peak at the interpolation threshold. Questions: What is "effective model complexity"? Why does label noise sharpen the peak? When can more data hurt?
4. **Grokking**, Power, 2022, arXiv 2201.02177, https://arxiv.org/abs/2201.02177. *Moved*: Evidence, test accuracy tracked far past perfect training fit; Given, small algorithmic datasets. Questions: Which knob sets the delay? How does training fraction change it? What did U27's circles add to this paper's account?
5. **What Can Transformers Learn In-Context?**, Garg, 2022, arXiv 2208.01066, https://arxiv.org/abs/2208.01066. *Moved*: Given, whole regression tasks inside the prompt; Evidence, comparison with least squares and ridge on held-out functions. Questions: What is the training distribution of tasks? Which baselines are optimal? How does the model behave out of distribution?
6. **Transformers learn in-context by gradient descent**, von Oswald, 2022, ICML 2023, arXiv 2212.07677, https://arxiv.org/abs/2212.07677. *Moved*: Shape, an explicit weight construction showing attention can carry out descent steps. Questions: Which layer type does the construction need? How close are trained weights to it? What would refute it?
7. **Loss Landscape Degeneracy and Stagewise Development in Transformers**, Hoogland, 2024, arXiv 2402.02364, https://arxiv.org/abs/2402.02364. *Moved*: Evidence, the local learning coefficient tracked through training to mark developmental stages. Questions: What does the coefficient measure that parameter count does not? How is it estimated? Do stages line up with behavioural changes?
8. **Provable Scaling Laws of Feature Emergence from Learning Dynamics of Grokking**, Tian, 2025, arXiv 2509.21519, https://arxiv.org/abs/2509.21519. *Moved*: Evidence, a three-stage account (lazy, independent, interactive feature learning) with predicted scaling, replacing description by derivation. Questions: What triggers each stage? Which predictions are testable on modular addition? Which assumptions are strongest?
9. **A Theory of Generalization in Deep Learning**, Litman, 2026, arXiv 2605.01172, https://arxiv.org/abs/2605.01172. *Moved*: Shape of explanation, separate stories for benign overfitting, double descent and grokking → one account through empirical-NTK signal and noise channels, claimed to hold with feature learning. Questions: What are the two channels? What is the validation-free risk estimate? Which experiment would most cheaply test it?

Side reading: Raventós 2023 (2306.15063) on task diversity; Mlodozeniec 2025 (2512.22382) on hyperparameter transfer beyond width; Turnbull 2026 (2611.13431) on in-context learning without feature learning; Tuci 2026 (2604.19740) on edge-of-stability bounds. Rungs 8–9 are provisional; rung 9's verdict is still out.

## Reproductions
1. **Grokking delay against weight decay (rung 4).** One-layer transformer or MLP on (*a* + *b*) mod 59, the Sum's format from U20, full batch, five weight-decay values, two seeds each. `cpu-laptop` (use mod 97 and `colab-free` for the full curve). Survives: memorisation and generalisation separate in time, and weight decay sets the delay. Does not survive: precise delay constants, which depend on optimiser details.
2. **Double descent on the Digits (rung 3).** Random-features regression with 10% label noise, sweeping feature count through the number of training points. `cpu-laptop`. Survives: the peak at the interpolation threshold and its sharpening with noise. Does not survive: epoch-wise double descent, which needs deeper networks and CIFAR-10.
3. **In-context linear regression (rungs 5–6).** A small transformer trained on in-context least squares in dimension 5, compared with least squares and ridge; vary the number of distinct pretraining tasks. `colab-free`. Survives: a transition from task memorisation to algorithm-like behaviour as diversity rises. Does not survive: claims about large language models.

## Extensions
- On reproduction 1, replace AdamW with SGD at matched final training loss. Predict whether grokking survives; run; report.
- On reproduction 2, add a ridge penalty tuned by cross-validation. Predict what happens to the peak; run; report.
- On reproduction 3, make the in-context inputs non-Gaussian (heavy-tailed). Predict whether the model tracks least squares or ridge; run; report.

## First projects
- **ICL beyond linear regression.** Open: when in-context learning needs feature learning and when a kernel machine suffices. Train on in-context sparse parity or two-layer-network tasks, freeze the attention layers in one arm. Result: a task boundary where frozen models fail.
- **Testing Litman et al. cheaply.** Their account (2605.01172) is untested by others. Compute the claimed signal and noise channels on reproduction 1 or 2 and check whether they predict the observed curve. Result: agreement, or a documented failure on a canonical testbed.
- **Hyperparameter transfer across training length.** Open for Muon-type optimisers. Sweep learning rate at three training lengths for small GPTs on the Page under AdamW and Muon. Result: a transfer-error table.
- **Does the learning coefficient predict shift?** Open: whether the local learning coefficient predicts out-of-distribution behaviour or only stage transitions. Estimate it across checkpoints of a Digits CNN and correlate with error on shifted Digits. Result: a correlation with intervals, or none.
- **Why landscapes look convex-like** (2602.07145). Measure loss along straight lines between checkpoints for small MLPs of rising width. Result: the width at which barriers vanish.

## Watch list
COLT and ALT; NeurIPS and ICML theory tracks; the ICLR blogpost track; HiLD and M3L workshops; Timaeus and devinterp.com for singular learning theory [unverified as of Dec 2026]; alphaXiv feeds on grokking and edge of stability.

## Regeneration notes
Re-research before building: community reception of rung 9; whether grokking is now regarded as solved in toy settings (spectral and minimum-norm accounts, Cullen 2026, 2603.01192); theory of Muon and spectral optimisers; the in-context learning dispute. Tripwires that change bridge units: a tight non-vacuous bound predicting test loss for a pretrained LLM from training data alone (rewrite B3 item 1); a proof settling whether in-context learning in trained transformers is an identifiable algorithm (rewrite B3 items 4–5); a theory-derived optimiser beating AdamW and Muon at frontier scale (add to B2).
