---
id: R-AP-05
title: 'Homogenization and singular stochastic PDE'
kind: field
hours: 20
requires: [S23, S27]
destinations: [D-AP]
moves_used: [LOCALIZE, RANDOMIZE, SPLIT, APPROXIMATE, FIX, BOUND]
cast: [gaussian-bell, random-walk, string-drum-rod]
sources: ['Armstrong, Kuusi and Mourrat, Quantitative Stochastic Homogenization and Large-Scale Regularity, Grundlehren der mathematischen Wissenschaften 352, Springer, 2019', 'Bensoussan, Lions and Papanicolaou, Asymptotic Analysis for Periodic Structures, North-Holland, 1978', 'Hairer, A theory of regularity structures, Inventiones Mathematicae 198 (2014), arXiv:1303.5113', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Friz and Hairer, A Course on Rough Paths, Universitext, Springer, 2nd edition 2020']
---
# R-AP-05 Homogenization and singular stochastic PDE

## Purpose
Two questions meet here: what does an equation with rapidly oscillating or random coefficients look like on large scales, and what does it mean to solve an equation whose forcing is so rough that the nonlinearity is not defined. The rung teaches periodic homogenization, the stochastic (quantitative) version, and the two modern theories of singular SPDE (regularity structures and paracontrolled distributions) at the level of ideas and one worked model.

## Reader arrives knowing
- De Giorgi-Nash-Moser, Schauder estimates and Harnack inequalities (S23).
- Itô calculus, SDEs, Feynman-Kac, Markov semigroups (S27).
- Distributions and Fourier transform (T06.07), Besov-type function spaces by Littlewood-Paley (S22, optional).

## Narrative arc
- Hook: The effective conductivity of a composite is not the average of the conductivities. What is it, and how fast does a random medium forget its randomness?
- Turn: Corrector equations turn "many scales" into one cell problem. For random media the correctors exist only on average, and a spatial renormalization argument gives their quantitative control.
- Payoff: Rough noise breaks products of distributions. Hairer's regularity structures give a solution theory for the $\Phi^4_3$ stochastic quantization equation and KPZ by expanding a solution locally in a basis of noise-built objects, after renormalization.

## Beats
1. [NEW] Periodic homogenization of $-\nabla\cdot(a(x/\varepsilon)\nabla u^\varepsilon)=f$: two-scale expansion, corrector $\chi$ solving a cell problem, homogenized matrix $\bar a$; convergence by the energy method with oscillating test functions (Tartar). Kernel: weak convergence of the flux and strong convergence of the gradient of the corrector-corrected solution. (L3 in one dimension, L2 in general.)
2. [MOVE:LOCALIZE] Random coefficients: stationarity, ergodicity, the qualitative theorem of Papanicolaou-Varadhan and Kozlov; the corrector is only stationary in its gradient. Rates through subadditive energy quantities and large-scale regularity (Armstrong-Kuusi-Mourrat; Gloria-Otto). (L2.)
3. [MOVE:RANDOMIZE] Large-scale regularity: Liouville property and Schauder-type estimates for $\bar a$-harmonic functions at scales above a random minimal scale. (L1-L2.)
4. [NEW] Why singular SPDE are singular: the additive stochastic heat equation $\partial_tu=\Delta u+\xi$ with space-time white noise $\xi$ has a solution with Hölder regularity $\alpha<(2-d)/2$ in space dimension $d$ (negative for $d\ge2$), so $u^3$ makes no sense for $d\ge2$. Power counting and the notion of subcritical equations. (L2.)
5. [MOVE:APPROXIMATE] Renormalization on the model case: Wick powers; mollify noise at scale $\varepsilon$, add a counterterm $C_\varepsilon u$ and see the limit exist in $d=2$ for $\partial_tu=\Delta u-u^3+\xi$. (L2.)
6. [MOVE:FIX] Regularity structures at the level of ideas: model, modeled distributions, reconstruction theorem, a fixed point in a space of modeled distributions, renormalization group acting on models. Paracontrolled distributions as a Fourier-analytic alternative. The $\Phi^4_3$ and KPZ equations as outputs. (L1-L2.)
7. [NEW] The map: stochastic quantization, universality of KPZ and $\Phi^4$ limits, connections to D-PR and D-MP. (L1.)

## Problems
**P1** [forge · compute · tags: SPLIT] @beat-1 — In one dimension compute the homogenized coefficient of $-(a(x/\varepsilon)u')'=f$ with $a$ periodic and positive, and show it is the harmonic mean of $a$. Why is it not the arithmetic mean? *Why:* the first computation of an effective coefficient, and the cleanest example of non-averaging.
**P2** [wield · prove · tags: BOUND] @beat-1 — Show the harmonic mean is at most the arithmetic mean, with equality only for constant $a$. *Why:* the inequality $\bar a\le\langle a\rangle$ is the shadow of a variational principle.
**P3** [forge · prove · tags: APPROXIMATE] @beat-4 — Show that the stationary solution $Z$ of $\partial_tZ=\Delta Z-Z+\xi$ on $\mathbb T^d$, tested against $\varphi$, has variance $\sum_k|\hat\varphi(k)|^2/\big(2(1+4\pi^2|k|^2)\big)$ and that $Z$ is a function only for $d=1$. *Why:* explains where the dimension threshold comes from.
**P4** [wield · compute · tags: RANDOMIZE] @beat-5 — For $d=2$ with mollified $Z_\varepsilon$, show $\mathbb E[Z_\varepsilon^2]\sim\frac1{4\pi}\log(1/\varepsilon)$ (cut the Fourier sum at $|k|\le1/\varepsilon$), so $Z_\varepsilon^2$ has no limit but the Wick square $Z_\varepsilon^2-\mathbb E[Z_\varepsilon^2]$ does. *Why:* the simplest instance of renormalization.
**P5** [probe · explain · tags: FIX] @beat-6 — Explain why a fixed-point argument for $\partial_tu=\Delta u-u^3+\xi$ in $d=3$ with ordinary Hölder spaces fails, and what the extra ingredient of regularity structures supplies. *Why:* the motivation for the theory.
**P6** [connect · explain · tags: LOCALIZE] @beat-2 — Read the first page of the Armstrong-Kuusi-Mourrat book (or an introduction to their theory) and name the three key quantities used in the renormalization (subadditive energy, corrector, flux). *Why:* orients the reader in the quantitative theory.

## Leaves the reader with
- Terms: corrector, homogenized matrix, stationary and ergodic coefficients, subcritical, Wick power, counterterm, model, reconstruction.
- Results: one-dimensional and periodic homogenization (L2-L3); Wick renormalization in $d=2$ (L2); the statement that regularity structures solve $\Phi^4_3$ (L1).

## Removal test
D-AP loses its stochastic wing; D-PR loses the SPDE bridge and D-NA loses the analysis of multiscale methods.

## Builder notes
Follow Bensoussan-Lions-Papanicolaou for beat 1 and the AKM book for beats 2 and 3. For beats 4 to 6 use Hairer's lecture notes (arXiv:1401.3014) and the original paper; keep to the model case $d=2$ in full. The constant in P4 depends on the noise and Fourier normalization; recompute it in the normalization the unit adopts.
