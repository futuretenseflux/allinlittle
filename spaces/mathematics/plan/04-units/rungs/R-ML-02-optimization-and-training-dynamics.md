---
id: R-ML-02
title: 'Optimization and training dynamics of neural networks'
kind: field
hours: 22
requires: [S29, S30]
destinations: [D-ML]
moves_used: [LINEARIZE, APPROXIMATE, COMPACTIFY, FIX, BOUND, SPLIT]
cast: [oscillator, function-spaces]
sources: ['Roberts, Yaida and Hanin, The Principles of Deep Learning Theory, Cambridge 2022, arXiv:2106.10165', 'Jacot, Gabriel and Hongler, Neural tangent kernel, NeurIPS 2018, arXiv:1806.07572', 'Chizat and Bach, On the global convergence of gradient descent for over-parameterized models using optimal transport, NeurIPS 2018, arXiv:1805.09545', 'Mei, Montanari and Nguyen, A mean field view of the landscape of two-layer neural networks, PNAS 2018, arXiv:1804.06561', 'Soudry, Hoffer, Nacson, Gunasekar and Srebro, The implicit bias of gradient descent on separable data, JMLR 2018, arXiv:1710.10345', 'Ben Arous, Gheissari and Jagannath, Online stochastic gradient descent on non-convex losses from high-dimensional inference, JMLR 2021, arXiv:2003.10409']
---
# R-ML-02 Optimization and training dynamics of neural networks

## Purpose
Training a neural network is a non-convex optimization that nevertheless succeeds. The reader learns the four mathematical regimes in which this can be proved: lazy (kernel) training, mean-field training, implicit bias at late times, and feature learning in high dimension. After the rung the reader can read the main papers on training dynamics and knows which regime each result lives in.

## Reader arrives knowing
- Gradient descent and its rates for smooth and strongly convex problems, and stochastic gradient descent (S30).
- Concentration, Gaussian matrix bounds, Hermite expansions as used in S29.
- Gradient flows and ODE stability (T04.12); Fourier modes and eigenfunction expansions (T06.06).
- The kernel and random-features pictures of R-ML-01, beat 7.

## Narrative arc
- Hook: the loss of a deep network has saddles and bad regions, yet gradient descent from random initialization reaches zero training loss.
- Turn: widen the network. In one scaling the network barely moves and is a kernel machine (linear model in the parameters); in another the neurons behave as a cloud of particles obeying a gradient flow on measures.
- Payoff: the dichotomy between lazy and feature-learning regimes, and a sample-complexity theorem in the latter: the number of samples a single neuron needs is governed by a Hermite index of the target.

## Beats
1. [NEW] The landscape and its limits. Saddles and strict-saddle escape by perturbed gradient descent (S30 recalled); matrix factorization has no spurious local minima (L2); the lack of such a theorem for general networks.
2. [MOVE:LINEARIZE] Lazy training and the neural tangent kernel. At width $m\to\infty$ with standard scaling, the network's output stays near its linearization at initialization and the tangent kernel is constant. Theorem (Du et al.; Allen-Zhu et al.): for a two-layer ReLU network of width $\mathrm{poly}(n,1/\lambda_0)$ gradient descent converges linearly to zero training loss; kernel at initialization has least eigenvalue $\lambda_0>0$. Kernel: the Jacobian changes by a small relative amount, so the Gram matrix stays positive definite.
3. [NEW] The cost of laziness. The trained network equals kernel regression with the tangent kernel, so no features are learned; generalization is that of kernel methods (link R-ML-01); a rescaling parameter interpolates between lazy and non-lazy training (Chizat-Bach, L2).
4. [MOVE:COMPACTIFY] Mean-field limit. A two-layer network $\frac1m\sum_i a_i\sigma(\langle w_i,x\rangle)$ is a function of the empirical measure of its neurons; as $m\to\infty$ the dynamics converge to a Wasserstein gradient flow (statement, with the propagation-of-chaos idea); global convergence under homogeneity and separation assumptions (Chizat-Bach; Mei-Montanari-Nguyen), L2. Needs the gradient flow on measures, introduced at L1 in S34 if read.
5. [NEW] Implicit bias. Gradient descent on separable data with exponential-tailed loss: the direction converges to the maximum-margin classifier at rate $1/\log t$ (Soudry et al., proof of the linear case); homogeneous networks converge in direction to a KKT point of the margin problem (Lyu-Li, L2); edge of stability: the sharpness hovers near $2/\eta$ (Cohen et al., L1).
6. [NEW] Feature learning in high dimension. Information exponent of a single-index target; online stochastic gradient descent finds the direction after about $d^{k-1}$ samples when the information exponent $k\ge3$ (Ben Arous-Gheissari-Jagannath); the leap complexity of multi-index functions and the merged-staircase property (Abbe et al., L2); reusing batches breaks the information-exponent barrier (Dandi et al., L1).
7. [NEW] Parameterization and transformers. Maximal-update parameterization and hyperparameter transfer (Yang et al., L1); gradient flow for one-layer linear attention on in-context regression converges to a global minimizer that implements a gradient-descent step (Zhang-Frei-Bartlett, L2).

## Problems
**P1** [discover · compute · tags: LINEARIZE] @beat-2 — Train two-layer ReLU nets of width $m=10,100,1000,10^4$ on 20 points; measure the relative change of the weights and of the tangent kernel. State how both scale with $m$. *Why:* lets the reader see laziness.
**P2** [forge · prove · tags: FIX, BOUND] @beat-2 — For a two-layer net, show that if the Gram matrix has least eigenvalue $\ge\lambda_0/2$ along the trajectory, gradient flow decays the loss like $e^{-\lambda_0 t}$. Then show the condition persists for large width. *Why:* the proof skeleton of NTK convergence.
**P3** [wield · compute · tags: SPLIT] @beat-3 — Compute the NTK of an infinitely wide two-layer ReLU net on the sphere in terms of arc-cosine kernels and find its eigenvalues by spherical harmonics. *Why:* connects the kernel to Fourier modes.
**P4** [forge · prove · tags: APPROXIMATE] @beat-4 — Show a two-layer network with $m$ neurons trained by gradient flow has output evolving through its empirical measure, and write the PDE the limiting density satisfies. *Why:* derives the mean-field equation.
**P5** [forge · prove · tags: EXTREMIZE, STA-T-029] @beat-5 — On separable data prove the logistic loss gradient descent iterate satisfies $\|w_t\|\to\infty$ and its direction converges to the max-margin direction (linear case). *Why:* the cleanest implicit bias theorem.
**P6** [wield · compute · tags: STA-T-025] @beat-6 — Compute the information exponent of $f(z)=\mathrm{He}_3(z)$ and $f(z)=\mathrm{He}_2(z)+\mathrm{He}_4(z)$ and say what sample size online SGD needs. *Why:* uses Hermite expansions as a diagnosis.
**P7** [probe · counterexample · tags: STA-P-030] @beat-3 — Show a kernel regime network cannot learn a single-index function of degree higher than the kernel's smoothness allows with $n=O(d)$ samples. *Why:* marks where lazy training stops being enough.

## Leaves the reader with
- Terms: neural tangent kernel, lazy training, mean-field limit, Wasserstein gradient flow, implicit bias, max-margin, edge of stability, information exponent, leap complexity.
- Results: linear convergence of wide-network gradient descent (kernel: stability of the Gram matrix); mean-field global convergence; implicit bias to max margin.

## Removal test
Without this rung D-ML cannot read any training-dynamics paper; D-OC and D-ST lose nothing directly.

## Builder notes
Follow Roberts-Yaida-Hanin and Bach's Learning Theory from First Principles for beats 2-3; the original Chizat-Bach and Mei-Montanari-Nguyen papers for beat 4; Soudry et al. for beat 5; Ben Arous et al. and Abbe et al. for beat 6. Pitfall: scaling conventions (NTK, mean-field, muP) differ between papers: fix one at the start of each beat. Refresh beats 6 and 7 at build time; this area moves fastest.
