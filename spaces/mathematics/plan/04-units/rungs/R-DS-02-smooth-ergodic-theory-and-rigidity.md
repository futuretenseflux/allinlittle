---
id: R-DS-02
title: 'Smooth ergodic theory, Lyapunov exponents and rigidity'
kind: field
hours: 22
requires: [R-DS-01, T08.01]
destinations: [D-DS]
moves_used: [LINEARIZE, LOCALIZE, BOUND, SPLIT, COMPACTIFY, RANDOMIZE]
cast: [maps-of-circle, torus, matrices-2x2]
sources: ['Viana, Lectures on Lyapunov Exponents, Cambridge University Press, 2014', 'Barreira and Pesin, Nonuniform Hyperbolicity, Cambridge University Press, 2007', 'Sarig, Symbolic dynamics for surface diffeomorphisms with positive entropy, J. Amer. Math. Soc. 26 (2013)', 'Buzzi, Crovisier and Sarig, Measures of maximal entropy for surface diffeomorphisms, arXiv:1811.02240', 'Fisher, Groups acting on manifolds: around the Zimmer program, arXiv:0809.4849', 'Brown, Fisher and Hurtado, Zimmer''s conjecture: subexponential growth, measure rigidity, and strong property (T), arXiv:1608.04995']
---
# R-DS-02 Smooth ergodic theory, Lyapunov exponents and rigidity

## Purpose
Real systems are hyperbolic only almost everywhere, and only in a weak sense. This rung teaches what survives: Lyapunov exponents and the Oseledets theorem, Pesin's stable manifolds, the entropy formulas of Ruelle, Pesin and Ledrappier-Young, and symbolic dynamics for nonuniformly hyperbolic surface maps. It then meets rigidity: when a large group acts, the action is forced to be algebraic. Afterwards the reader can read Sarig, Buzzi-Crovisier-Sarig, and the Brown-Fisher-Hurtado proof of Zimmer's conjecture.

## Reader arrives knowing
- Hyperbolic sets, shadowing, Markov partitions, equilibrium states, SRB measures (R-DS-01).
- Ergodic theorems, entropy and the Shannon-McMillan-Breiman theorem, measure rigidity as a statement (S31).
- Smooth manifolds, tangent maps, cocycles over them (T08.01).
- Random walks and the strong law (T06.03, T06.11).

## Narrative arc
- Hook: A product of random matrices $A_n\cdots A_1$ grows like $e^{n\lambda}$ for a single number $\lambda$, almost surely. For a smooth map the same is true, along every orbit, with a whole spectrum of exponents.
- Turn: The exponents tell expansion from contraction without any uniform hypothesis, and they bound and sometimes equal entropy. Where exponents are nonzero the picture of R-DS-01 returns, but with constants that vary from orbit to orbit.
- Payoff: countable Markov partitions for surface diffeomorphisms; at most finitely many measures of maximal entropy; and Zimmer's conjecture, where Lyapunov exponents of a cocycle prove that a lattice in a higher-rank group cannot act on a small manifold.

## Beats
1. [NEW] Cocycles and exponents. Kingman's subadditive ergodic theorem; the Furstenberg-Kesten theorem for $\frac1n\log\|A_n\cdots A_1\|$; the Oseledets multiplicative ergodic theorem: a measurable splitting $E_1\oplus\dots\oplus E_k$ and exponents $\lambda_1>\dots>\lambda_k$ with $\frac1n\log\|Df^nv\|\to\lambda_i$. Kernel (Kingman route): $a_{n+m}\le a_n+a_m\circ f^n$ for $\log\|\cdot\|$ of a product. Proof of Oseledets for $2\times2$ cocycles. (L3 for Kingman, L2 for Oseledets.)
2. [MOVE:LINEARIZE] Nonuniform hyperbolicity and Pesin theory. Lyapunov charts in which the dynamics looks uniformly hyperbolic with a varying loss; Pesin sets on which constants are uniform (MOVE:LOCALIZE: exhaust the full measure set by compact pieces); the stable manifold theorem along almost every orbit; absolute continuity. (L2.)
3. [MOVE:BOUND] Entropy and exponents. Ruelle's inequality $h_\mu(f)\le\int\sum\lambda_i^+\,d\mu$; Pesin's formula with equality when $\mu$ is SRB (absolutely continuous on unstable manifolds); Ledrappier-Young: $h_\mu=\sum\lambda_i^+\gamma_i$ with $\gamma_i$ the dimension of the measure along the $i$th unstable direction, so dimension, entropy and exponents are tied. Kernel (Ruelle): cover an $n$-ball by the image of a small ball using the exponents. (L2.)
4. [NEW] Surface diffeomorphisms. Sarig's theorem: a $C^{1+\varepsilon}$ surface diffeomorphism of positive entropy is conjugate, off a set of small measure, to a countable-state topological Markov shift. Consequence (Buzzi-Crovisier-Sarig): a $C^\infty$ surface diffeomorphism with positive topological entropy has finitely many ergodic measures of maximal entropy, at most one in the transitive case. The role of $C^\infty$ (Yomdin's theory). (L1-L2.)
5. [MOVE:RANDOMIZE] Random products and simplicity. Furstenberg's theorem: a nonelementary random product in $SL_2(\mathbb R)$ has $\lambda_1>0$ via a stationary measure on the projective line; Lyapunov exponents of cocycles over hyperbolic base maps; what "simple spectrum" means and why it is proved for Teichmuller flow (R-DS-05). (L2.)
6. [NEW] Rigidity. The Zimmer programme (Fisher's survey): actions of lattices in higher-rank simple groups on compact manifolds. Zimmer's cocycle superrigidity; Brown-Fisher-Hurtado: a smooth action of a lattice in $SL_n(\mathbb R)$, $n\ge3$, on a compact manifold of dimension $<n-1$ has finite image (cocompact lattices in arXiv:1608.04995; non-uniform lattices in arXiv:2105.14541 and earlier work on $SL_n(\mathbb Z)$ [regularity hypotheses to be checked at build time]). Architecture: Lyapunov exponents, the Ledrappier-Young formula, measure rigidity (S31) and strong property (T). Extensions to non-uniform lattices (BFH 2021). (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove that for a stationary sequence of positive reals with $a_{n+m}\le a_n+a_m\circ f^n$ and ergodic $f$, $a_n/n$ converges a.s. (Kingman) in the special case of bounded $a_1$, and deduce the existence of $\lambda_1$. *Why:* the subadditive route to exponents.
**P2** [wield · compute · tags: LINEARIZE] @beat-1 — Compute the Lyapunov exponents of the cat map, of the cocycle $x\mapsto\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and of a diagonal random product with i.i.d. entries. *Why:* three computable cases, and the dependence on the base measure.
**P3** [forge · prove · tags: BOUND] @beat-3 — Prove the Ruelle inequality for a $C^1$ map of the circle (one exponent), and check it against the doubling map and the tent map. *Why:* the simplest case of the key entropy inequality.
**P4** [probe · counterexample · tags: LOCALIZE] @beat-2 — The Pesin set $\Lambda_\ell$ is compact but the orbit leaves it infinitely often; give a map (an intermittent one) where the exponent is $0$ almost everywhere for Lebesgue measure and explain what breaks. *Why:* nonuniform hyperbolicity requires the nonzero exponent hypothesis.
**P5** [wield · compute · tags: RANDOMIZE] @beat-5 — For the random product of two matrices in $SL_2(\mathbb R)$ chosen with probability $\frac12$, estimate $\lambda_1$ numerically and compare with the Furstenberg formula $\int\log\|Ax\|\,d\nu(x)\,d\mu(A)$ for a computed stationary measure $\nu$. *Why:* an exponent as an integral against a stationary measure.
**P6** [probe · construct · tags: SYMMETRIZE] @beat-6 — Show that $SL_n(\mathbb Z)$ acts on $\mathbb{RP}^{n-1}$ with infinite image, and on $\mathbb T^n$, so the bound $\dim M<n-1$ cannot be improved. *Why:* sharpness of the dimension bound in the Zimmer programme.

## Leaves the reader with
- Terms: cocycle, Lyapunov exponent, Oseledets splitting, Pesin set, Lyapunov chart, unstable manifold of a point, SRB measure, Ledrappier-Young formula, countable Markov shift, Zimmer programme, higher-rank lattice.
- Results: Kingman and Furstenberg-Kesten; Oseledets (statement and $2\times2$ proof); Ruelle's inequality and Pesin's formula; finiteness of measures of maximal entropy for $C^\infty$ surface diffeomorphisms.

## Removal test
Without it, D-DS loses the nonuniformly hyperbolic and rigidity half of the field; D-GR loses the Zimmer programme; D-NTB loses the Lyapunov-exponent and cocycle input to homogeneous dynamics.

## Builder notes
Follow Viana for beats 1-3 and 5, Barreira-Pesin for Pesin theory, Fisher's survey for beat 6. Beats 4 and 6 are statements with architecture; check Sarig's current framework (inverse limit versions, Lima-Sarig) and the BFH extensions at build time.
