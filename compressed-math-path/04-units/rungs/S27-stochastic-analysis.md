---
id: S27
title: 'Stochastic analysis'
kind: shared
hours: 24
requires: [T06.12, T06.10]
destinations: [D-PR, D-AP, D-MP, D-ST, D-OC, D-ML, D-DS, D-AM]
moves_used: [DENSIFY, LOCALIZE, TRANSLATE, FIX, APPROXIMATE]
cast: [random-walk, gaussian-bell, string-drum-rod]
sources: ['I. Karatzas and S. E. Shreve, Brownian Motion and Stochastic Calculus, 2nd ed., Graduate Texts in Mathematics 113, Springer, 1991', 'D. Revuz and M. Yor, Continuous Martingales and Brownian Motion, 3rd ed., Grundlehren 293, Springer, 1999', 'J.-F. Le Gall, Brownian Motion, Martingales, and Stochastic Calculus, Graduate Texts in Mathematics 274, Springer, 2016', 'B. Oksendal, Stochastic Differential Equations, 6th ed., Springer, 2003', 'P. K. Friz and M. Hairer, A Course on Rough Paths, 2nd ed., Universitext, Springer, 2020', 'D. Nualart, The Malliavin Calculus and Related Topics, 2nd ed., Springer, 2006']
---
# S27 Stochastic analysis

## Purpose
The reader can integrate against any continuous semimartingale, change measure, solve stochastic differential equations and pass between diffusions and second-order PDE. Afterwards they can read papers in diffusion theory, stochastic control and filtering, mathematical finance, diffusion models in machine learning, and the entrances to SPDE.

## Reader arrives knowing
- Brownian motion, quadratic variation, the Itô integral for Brownian motion, Itô's formula, SDE existence (L2) (T06.12).
- Discrete martingales, stopping times, optional stopping, Doob's inequalities, uniform integrability (T06.10).
- Markov chains, generators $Q$ and $P_t=e^{tQ}$ (T06.11); $C_0$ semigroups and generators (T09.08).
- The heat equation and its kernel (T09.05).

## Narrative arc
- Hook: Brownian motion and $\int B\,dB$ are not enough: in filtering, finance and physics one integrates against other noises and changes the probability measure in mid-problem.
- Turn: localization by stopping times reduces every continuous local martingale to a bounded one, and one isometry builds the integral; Lévy and Dambis-Dubins-Schwarz show every such martingale is a time-changed Brownian motion.
- Payoff: SDEs as fixed points, diffusions as the probabilistic face of elliptic and parabolic operators, and Feynman-Kac as the dictionary.

## Beats
1. [MOVE:LOCALIZE] Continuous-time martingales: regularization, optional stopping; local martingales and localizing sequences; quadratic variation $\langle M\rangle$ (existence L2); Burkholder-Davis-Gundy (L2); semimartingales.
2. [MOVE:DENSIFY] Stochastic integration in full: simple predictable integrands, the isometry $\mathbb E[(\int H\,dM)^2]=\mathbb E\int H^2\,d\langle M\rangle$, extension by density, localization to locally bounded predictable integrands. Kernel: isometry on simple integrands, extend, then stop.
3. [NEW] Itô's formula for continuous semimartingales in several dimensions; product rule; Stratonovich integral and the conversion rule. Lévy's characterization proved; Dambis-Dubins-Schwarz (L2). Kernel: $\exp(i\theta M_t+\theta^2t/2)$ is a martingale.
4. [MOVE:TRANSLATE] Girsanov: under $d\mathbb Q=\mathcal E(\int\theta\,dB)_T\,d\mathbb P$, $B-\int\theta\,dt$ is Brownian; Novikov's condition (L2); Cameron-Martin. Uses: removing drift, likelihoods for diffusions, risk-neutral pricing (L1).
5. [MOVE:FIX] Stochastic differential equations: strong existence and uniqueness under Lipschitz coefficients by Picard iteration; weak solutions; Tanaka's example; Yamada-Watanabe (L2); the Stroock-Varadhan martingale problem (L2).
6. [RETURN:heat] Markov processes and generators: Feller semigroups, Hille-Yosida stated, generator $\frac12a_{ij}\partial_{ij}+b_i\partial_i$; Kolmogorov backward and forward (Fokker-Planck) equations; Feynman-Kac proved; Dirichlet problem by exit points.
7. [NEW] Local time (L2): Tanaka's formula, occupation density, Lévy's identity in law between $|B|$ and $\sup B-B$.
8. [NEW] Beyond (L1): Malliavin derivative and integration by parts on Wiener space, with Hörmander's hypoellipticity as application; rough paths (Lyons): why the iterated integral must be supplied as data; stochastic PDE: the stochastic heat equation, KPZ, regularity structures (Hairer).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-2 — Prove the isometry for simple predictable integrands against a continuous square-integrable martingale, and extend $\int H\,dM$ to all predictable $H$ with $\mathbb E\int H^2\,d\langle M\rangle<\infty$. *Why:* the reader builds the integral.
**P2** [probe · counterexample · tags: LOCALIZE] @beat-1 — For Brownian motion $B$ in $\mathbb{R}^3$ started at $x\ne0$, show $1/|B_t|$ is a local martingale with $\mathbb E[1/|B_t|]\to0$, hence not a martingale. *Why:* localization is not a formality.
**P3** [wield · prove · tags: TRANSLATE] @beat-3 — Prove Lévy's characterization: a continuous local martingale with $M_0=0$ and $\langle M\rangle_t=t$ is Brownian motion. *Why:* the theorem behind every time change.
**P4** [wield · compute · tags: TRANSLATE] @beat-4 — Use Girsanov and the reflection principle to find the density of the first time $B_t+\mu t$ hits $a>0$: $\frac{a}{\sqrt{2\pi t^3}}e^{-(a-\mu t)^2/2t}$. *Why:* change of measure turns a drifted problem into a solved one.
**P5** [probe · counterexample · tags: FIX] @beat-5 — For $dX=\operatorname{sgn}(X)\,dB$, $X_0=0$, show a weak solution exists and pathwise uniqueness fails. *Why:* weak and strong solutions differ.
**P6** [forge · prove · tags: TRANSLATE] @beat-6 — For bounded continuous $V$ and $f$, assuming $u$ smooth and bounded on $[0,T]\times\mathbb{R}^n$ solves $u_t=\frac12\Delta u+Vu$, $u(0)=f$, apply Itô to $u(T-s,B_s)e^{\int_0^sV(B_r)dr}$ to prove Feynman-Kac. *Why:* the PDE-probability dictionary.
**P7** [wield · compute · tags: APPROXIMATE] @beat-7 — From Tanaka's formula $|B_t|=\int_0^t\operatorname{sgn}(B_s)\,dB_s+L_t$, compute $\mathbb E[L_t]=\sqrt{2t/\pi}$. *Why:* local time made concrete.
**P8** [connect · explain · tags: APPROXIMATE] @beat-8 — Compute the limits of left-point and midpoint Riemann sums for $\int_0^tB\,dB$ and explain why no pathwise Stieltjes integral exists. *Why:* the gap that rough paths fill.

## Leaves the reader with
- Terms: local martingale, localizing sequence, semimartingale, quadratic covariation; predictable integrand; Stratonovich integral; exponential martingale; Girsanov transform; strong and weak solution; pathwise uniqueness; martingale problem; Feller semigroup, generator; Fokker-Planck equation; local time.
- Notation: $\langle M\rangle$, $\langle M,N\rangle$, $\int H\,dM$, $\circ\,dB$, $\mathcal E(M)$, $L_t^a$, $\mathcal L$.
- Results: stochastic integral (isometry, density, localization). Itô's formula. Lévy characterization (complex exponential martingale). Girsanov. Strong solutions (Picard in $L^2$). Feynman-Kac (Itô on a weighted solution). BDG, Yamada-Watanabe, Tanaka (L2); Malliavin, rough paths, regularity structures (L1).

## Removal test
D-PR loses continuous-time stochastic processes. D-ST and D-ML lose diffusion limits, Langevin sampling and the mathematics of diffusion generative models. D-OC loses stochastic control; D-AP, D-MP and D-AM lose probabilistic representations of PDE; D-DS loses random dynamical systems.

## Builder notes
Le Gall's book is the closest fit for beats 1 to 6; Karatzas-Shreve or Revuz-Yor for details and local time; Øksendal for applied examples; Friz-Hairer chapter 1 and Nualart chapter 1 for beat 8. T06.10 is added to `requires` because the discrete martingale theory is used throughout.
