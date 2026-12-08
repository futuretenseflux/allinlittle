---
id: R-PR-02
title: 'Gaussian free field, SLE and Liouville quantum gravity'
kind: field
hours: 26
requires: [T07.05, S27, S28]
destinations: [D-PR]
moves_used: [ENCODE, GLUE, SYMMETRIZE, APPROXIMATE, TRANSFER, LOCALIZE]
cast: [random-walk, gaussian-bell, sphere, hyperbolic-plane]
sources: ['Sheffield, Gaussian free fields for mathematicians, arXiv:math/0312099', 'Lawler, Conformally Invariant Processes in the Plane, Mathematical Surveys and Monographs 114, AMS, 2005', 'Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642', 'Duplantier, Miller and Sheffield, Liouville quantum gravity as a mating of trees, arXiv:1409.7055', 'Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221', 'Gwynne, Random surfaces and Liouville quantum gravity, arXiv:1908.05573']
---
# R-PR-02 Gaussian free field, SLE and Liouville quantum gravity

## Purpose
Two-dimensional statistical mechanics at criticality has scaling limits that are conformally invariant. This rung builds the three objects that describe them: the Gaussian free field, the Schramm-Loewner evolution, and Liouville quantum gravity, and shows how they fit together. Afterwards the reader can read the papers of Miller-Sheffield, Duplantier-Miller-Sheffield, Kupiainen-Rhodes-Vargas and Gwynne-Miller.

## Reader arrives knowing
- Conformal maps, the Riemann mapping theorem, automorphisms of the disc (T07.05).
- Brownian motion, Ito calculus, the Dirichlet problem by exit points (T06.12, S27).
- The Ising and percolation models, the conformal-invariance conjecture and SLE as a statement (S28).
- Gaussian vectors and Hilbert space isometries (T06.05, T06.09).

## Narrative arc
- Hook: A critical percolation interface is a random fractal curve, yet its law is conformally invariant. What one-parameter family of random curves can have that property?
- Turn: Schramm's answer: only SLE, because conformal invariance plus a domain Markov property force the Loewner driving function to be Brownian motion. Then a surprise: random curves and random surfaces are two faces of one object, glued along a field.
- Payoff: the mating-of-trees encoding, the Brownian map as a quantum-gravity surface, the proof of the DOZZ formula.

## Beats
1. [NEW] The Gaussian free field $h$ on a planar domain $D$: the Gaussian process with covariance the Dirichlet Green function. It is a distribution, not a function; circle averages $h_\varepsilon(z)$ are Brownian in $\log(1/\varepsilon)$. Markov property: $h=h_{\text{harmonic}}+h_0$ with $h_0$ independent and zero on the boundary. Discrete GFF and its scaling limit. Kernel (Markov): conditional on the values outside $A$, the field inside is harmonic extension plus an independent zero-boundary field. (L3.)
2. [MOVE:ENCODE] Loewner evolution packs a growing slit in $\mathbb H$ into a real function $W_t$ via $\partial_tg_t(z)=2/(g_t(z)-W_t)$. SLE$_\kappa$ is the case $W_t=\sqrt\kappa B_t$. Phase transitions at $\kappa=4$ and $8$ (simple, self-touching, space-filling), dimension $1+\kappa/8$, locality at $\kappa=6$, restriction at $8/3$. Kernel: a conformally invariant random curve with the domain Markov property has independent, stationary, scale-invariant increments of its driving function. (L3 for the Loewner equation and the characterization; L2 for phase properties.)
3. [NEW] Convergence of discrete models: critical percolation interface to SLE$_6$ (Smirnov, via Cardy's formula), Ising to SLE$_3$ (Chelkak-Smirnov), loop-erased random walk to SLE$_2$ (Lawler-Schramm-Werner). Level lines of the GFF are SLE$_4$ (Schramm-Sheffield). Statements and architecture. (L1-L2.)
4. [MOVE:APPROXIMATE] Gaussian multiplicative chaos: $\mu_\gamma(dz)=\lim_{\varepsilon\to0}\varepsilon^{\gamma^2/2}e^{\gamma h_\varepsilon(z)}dz$ for $0\le\gamma<2$. Kernel: for fixed $A$ the approximants are a positive martingale, and uniform integrability holds exactly below the critical value by a truncation (Kahane) argument. Consequence: a random area measure on a field that is not a function. (L2.)
5. [MOVE:GLUE] Liouville quantum gravity: the pair $(D,h)$ modulo conformal maps with $h\mapsto h\circ\phi+Q\log|\phi'|$, $Q=\frac2\gamma+\frac\gamma2$. Quantum wedges and spheres; conformal welding (Sheffield): gluing two independent quantum surfaces along their boundary produces an SLE curve. Mating of trees (Duplantier-Miller-Sheffield): a space-filling SLE on a quantum surface is encoded by a pair of correlated Brownian motions, with correlation $-\cos(\pi\gamma^2/4)$. Delta from the GLUE of T07.07: the glued object carries a field. (L2, statements and architecture.)
6. [MOVE:TRANSFER] The metric. For $\gamma=\sqrt{8/3}$, the quantum surface is the Brownian map of Le Gall and Miermont (Miller-Sheffield, LQG and the Brownian map I-III). For all $\gamma\in(0,2)$ the metric exists and is unique (Ding-Dubedat-Dunlap-Falconet tightness; Gwynne-Miller uniqueness). Dictionary: planar maps with a weight $\leftrightarrow$ $\gamma$-LQG; random-walk bridges $\leftrightarrow$ mating of trees. (L1.)
7. [NEW] Liouville conformal field theory: correlation functions of $e^{\alpha\phi}$ as Gaussian multiplicative chaos integrals; the DOZZ formula for the three-point function (proved by Kupiainen-Rhodes-Vargas) and the conformal bootstrap (Guillarmou-Kupiainen-Rhodes-Vargas). (L1.)

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Show that the circle-average process $t\mapsto h_{e^{-t}}(0)$ of the whole-plane GFF (suitably normalized) is Brownian motion. *Why:* the source of the $\log$-correlated structure behind multiplicative chaos.
**P2** [forge · prove · tags: ENCODE] @beat-2 — Solve the Loewner equation for the driving function $W_t=0$ and for $W_t=c\sqrt{1-t}$ with small $c$; identify the hulls. *Why:* the encoding in two explicit cases.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — With Ito's formula show that $\log g_t'(x)$ and $g_t(x)-W_t$ give the Bessel-type process $X_t=(g_t(x)-W_t)/\sqrt\kappa$, and use it to see that SLE$_\kappa$ hits the real line iff $\kappa>4$. *Why:* the phase transition at 4 from a one-dimensional diffusion.
**P4** [wield · compute · tags: APPROXIMATE] @beat-4 — Compute $\mathbb E[\varepsilon^{\gamma^2/2}e^{\gamma h_\varepsilon(z)}]$ and the second moment of $\mu_\gamma(A)$ for a small ball; for which $\gamma$ is the second moment finite? *Why:* the $L^2$ range $\gamma<\sqrt2$ against the true range $\gamma<2$.
**P5** [connect · explain · tags: TRANSFER] @beat-5 — Check that $\mu_\gamma$ transforms under a conformal map $\phi$ so that area is preserved when $h\mapsto h\circ\phi+Q\log|\phi'|$. Explain where the number $Q$ comes from. *Why:* the coordinate-change rule that makes LQG a surface and not a field.
**P6** [probe · explain · tags: TRANSFER] @beat-6 — Using only the correlation $-\cos(\pi\gamma^2/4)$ of the mating-of-trees pair, say what happens as $\gamma\to0$ and $\gamma\to2$ and interpret each limit. *Why:* the geometry hidden in one number.

## Leaves the reader with
- Terms: GFF, circle average, Loewner chain, SLE$_\kappa$, multiplicative chaos, quantum surface, conformal welding, mating of trees, Brownian map, Liouville CFT.
- Results: the GFF has a Markov property; SLE is the only conformally invariant domain-Markov curve family (kernel: Brownian driving function); multiplicative chaos is nondegenerate for $\gamma<2$ (kernel: martingale plus truncation); welding of LQG surfaces yields SLE (statement).

## Removal test
Without it, D-PR loses conformally invariant models and random geometry; D-MP loses its route to Liouville and constructive field theory; D-CV loses a probabilistic view of conformal maps.

## Builder notes
Follow Berestycki-Powell for beats 1, 4, 5 and Lawler for beat 2. Beats 5 to 7 are architecture: give statements, the picture, and the dictionary, and send the reader to the papers. Normalizations of $\gamma$, $\kappa$ and $Q$ vary; fix $\kappa=\gamma^2$ for curves with $\kappa\le4$ and $\kappa'=16/\gamma^2$ for the dual curves. Check the three Brownian-map papers' current arXiv versions at build time.
