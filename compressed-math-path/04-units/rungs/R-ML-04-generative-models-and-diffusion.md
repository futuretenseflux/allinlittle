---
id: R-ML-04
title: 'Generative models and diffusion'
kind: field
hours: 24
requires: [S27, S30]
destinations: [D-ML]
moves_used: [APPROXIMATE, DUALIZE, TRANSLATE, BOUND, FIX, RANDOMIZE]
cast: [gaussian-bell, random-walk]
sources: ['Song, Sohl-Dickstein, Kingma, Kumar, Ermon and Poole, Score-based generative modeling through stochastic differential equations, ICLR 2021, arXiv:2011.13456', 'Chen, Chewi, Li, Li, Salim and Zhang, Sampling is as easy as learning the score, ICLR 2023, arXiv:2209.11215', 'Benton, De Bortoli, Doucet and Deligiannidis, Nearly d-linear convergence bounds for diffusion models via stochastic localization, arXiv:2308.03686', 'Lu, A Mathematical Introduction to Diffusion Models, lecture notes, arXiv:2607.01693', 'Lipman, Chen, Ben-Hamu, Nickel and Le, Flow matching for generative modeling, arXiv:2210.02747', 'Chewi, Log-Concave Sampling, book in preparation (location not checked at writing)']
---
# R-ML-04 Generative models and diffusion

## Purpose
Diffusion models turn the sampling problem into an estimation problem (the score) plus a stochastic differential equation. The reader learns the construction, proves a convergence theorem that needs only an $L^2$ score error, sees what the best known rates are and what is still open, and meets flow matching. The rung is the point where stochastic analysis (S27) enters machine learning.

## Reader arrives knowing
- Itô calculus, stochastic differential equations, Girsanov's theorem and the Fokker-Planck equation (S27).
- Relative entropy, total variation, Pinsker's inequality (T06.09).
- Gradient methods and convexity (S30); Langevin dynamics as the gradient flow of entropy (T06.12, with S34 optional).
- Neural network approximation and generalization (R-ML-01, R-ML-03) in the form of "a learned function with small $L^2$ error".

## Narrative arc
- Hook: to sample from an unknown distribution, noise it into a Gaussian by a simple SDE, then run the time reversal, which depends on one function, the score of the noised data.
- Turn: the guarantee has to hold when the score is learned only in mean square, and the data distribution may have no smoothness or log-concavity. Girsanov turns the approximation error of the score into a bound on the distance of path measures.
- Payoff: a theorem: if the score is learned to $L^2$ error $\varepsilon$ along the path, sampling is $\tilde O(\varepsilon)$-close in total variation after polynomially many steps, for any data law with finite second moment.

## Beats
1. [NEW] Score matching. The score $\nabla\log p$; Hyvarinen's integration-by-parts loss; denoising score matching (Vincent): regress the noise; why the denoiser is the score of the noised law (Tweedie's formula). Kernel: the cross term in the squared error becomes a divergence, as in Stein's lemma of R-ST-01.
2. [MOVE:DUALIZE] The reverse process. Forward Ornstein-Uhlenbeck process $dX=-X\,dt+\sqrt2\,dW$; time reversal (Anderson 1982): the reverse SDE has drift $Y+2\nabla\log p_{T-t}(Y)$; the probability-flow ODE with the same marginals. Derivation from the Fokker-Planck equation. Delta: reversing time dualizes the drift by the score.
3. [MOVE:APPROXIMATE] Discretization and the main theorem. Exponential integrator; sources of error: initialization at the Gaussian, score error, step size. The KL bound by Girsanov applied to path measures (Chen et al.): for any data law with finite second moment, the total variation error is bounded by terms in the score error, step size and mixing time, with polynomial dependence on dimension and no log-concavity assumption. Kernel: Girsanov bounds KL between two SDEs with the same noise by the integrated squared drift difference.
4. [NEW] Sharper rates. Stochastic localization and the dimension-linear bound of Benton et al.: $\tilde O(d/\varepsilon^2)$ steps for KL error $\varepsilon^2$ under finite second moment (statement and idea, L2); probability flow ODE theory (L1); lower bounds and open problems.
5. [NEW] Why diffusion models can work statistically. The score network as a nonparametric estimator; minimax optimality over Besov densities with ReLU networks (Oko-Akiyama-Suzuki, L1); adaptation to low-dimensional structure (L1); memorization versus generalization as an open question.
6. [MOVE:TRANSLATE] Flows and interpolants. Continuity equation, vector fields transporting a base law to the data; flow matching and stochastic interpolants (Lipman; Albergo-Vanden-Eijnden): regress the conditional velocity; diffusion as a special case; connection to optimal transport (S34, L1).
7. [NEW] Guidance, conditioning and inference-time control (L1); GANs and normalizing flows as comparison points (L1); discrete diffusion (L1).

## Problems
**P1** [discover · compute · tags: RANDOMIZE] @beat-2 — For the data law $N(m,\sigma^2)$ in dimension one, solve the forward OU process, write the exact score at time $t$, and simulate the reverse SDE. Compare with the probability flow ODE. *Why:* the exactly solvable case that lets the reader see all pieces.
**P2** [forge · prove · tags: DUALIZE] @beat-2 — Derive the reverse-time drift from the Fokker-Planck equation without invoking Anderson's theorem. *Why:* the proof the reader will reuse.
**P3** [forge · prove · tags: STA-T-024, BOUND] @beat-1 — Prove the identity between the explicit score matching loss and the denoising loss up to a constant. *Why:* Stein's lemma in new clothes.
**P4** [forge · prove · tags: BOUND, APPROXIMATE] @beat-3 — Use Girsanov to bound $\mathrm{KL}$ between two diffusions with the same noise and drifts differing by $\delta_t$ in terms of $\int\mathbb E|\delta_t|^2\,dt$. *Why:* the single inequality the main theorem rests on.
**P5** [wield · estimate · tags: BOUND, FIX] @beat-3 — Bound the error from initializing at $N(0,I)$ instead of the true marginal at time $T$, via the exponential decay of KL along the OU flow. *Why:* the second error term.
**P6** [probe · counterexample · tags: STA-P-030] @beat-3 — Show that without a finite second moment no polynomial bound in $d$ can hold uniformly, and explain what happens for a heavy-tailed target. *Why:* finds the assumption's role.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Write diffusion as a flow-matching problem with a particular interpolant, and identify which choice gives optimal-transport paths for Gaussian data. *Why:* the dictionary between the two frameworks.

## Leaves the reader with
- Terms: score, denoising score matching, forward and reverse process, probability-flow ODE, Tweedie's formula, interpolant, flow matching, stochastic localization.
- Results: reverse-time SDE; diffusion convergence from $L^2$ score error (kernel: Girsanov turns drift error into KL between path measures); dimension-linear step count.

## Removal test
Without this rung D-ML cannot read any recent paper on generative modeling theory; D-PR and D-AP lose their only route to ML sampling.

## Builder notes
Follow Chen et al. for beat 3 in full, Lu's notes for beats 1-2 and the proof structure (opened 2026-12; re-check the version), Chewi's book for Langevin background. This is the fastest-moving topic in D-ML: at build time search arXiv for newer rates (for example for the probability flow ODE and for discrete spaces) and cite only papers opened. Pitfall: the time convention (forward time versus reverse time) differs between papers.
