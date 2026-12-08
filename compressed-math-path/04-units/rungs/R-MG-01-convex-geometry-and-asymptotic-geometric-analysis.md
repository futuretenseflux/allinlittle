---
id: R-MG-01
title: 'Convex geometry and asymptotic geometric analysis'
kind: field
hours: 22
requires: [T09.13, T11.05, T06.09, S34]
destinations: [D-MG]
moves_used: [BOUND, COMPACTIFY, DUALIZE, RANDOMIZE, EXTREMIZE]
cast: [sphere, gaussian-bell, circle]
sources: ['Schneider, Convex Bodies: The Brunn-Minkowski Theory, 2nd ed., Cambridge University Press 2014', 'Artstein-Avidan, Giannopoulos and Milman, Asymptotic Geometric Analysis, Part I, AMS 2015', 'Brazitikos, Giannopoulos, Valettas and Vritsiou, Geometry of Isotropic Convex Bodies, AMS 2014', 'Ball, An elementary introduction to modern convex geometry, in Flavors of Geometry, MSRI Publications 31, 1997', 'Klartag and Lehec, Affirmative resolution of Bourgain slicing problem using Guan bound, arXiv:2412.15044', 'Shenfeld and van Handel, The extremals of the Alexandrov-Fenchel inequality for convex polytopes, arXiv:2011.04059']
---
# R-MG-01 Convex geometry and asymptotic geometric analysis

## Purpose
The reader learns the theory of convex bodies in $\mathbb R^n$ and what happens to it as $n\to\infty$, where volume concentrates and universal constants replace dimension-specific formulas. It opens the literature around the slicing problem, the Kannan-Lovasz-Simonovits (KLS) conjecture, Dvoretzky-type theorems and the Alexandrov-Fenchel inequality.

## Reader arrives knowing
- Convex sets, separation, extreme points, polarity at the level of duality (T09.13).
- Brunn-Minkowski and the isoperimetric inequality (T11.05); concentration and log-Sobolev inequalities (S34).
- The central limit theorem and the Gaussian (T06.09).

## Narrative arc
- Hook: in dimension 1000 the unit ball has almost all of its volume within $1/1000$ of the boundary and within about $0.1$ of every equator, yet a convex body of volume one, however lopsided, has a central hyperplane section of area bounded below by one absolute constant. That the bound is independent of dimension was a question of Bourgain from 1986, answered in 2024.
- Turn: convex bodies are controlled by measure concentration and by log-concavity, and the unit ball is the model for both.
- Payoff: the reader can state the slicing problem, the KLS conjecture and the thin-shell conjecture, say how they imply each other, and read how stochastic localization was used.

## Beats
1. [NEW] The Hausdorff metric and Blaschke selection (L3), support functions, mixed volumes and Steiner's formula; Minkowski's theorem on surface-area measures (L1). The isoperimetric inequality returns (the third proof, from Brunn-Minkowski by DUALIZE to support functions).
2. [NEW] The Alexandrov-Fenchel inequality (L2): statement, the case of $n=2$, the idea of the proof via Hodge-Riemann or via elliptic operators. The equality-case problem, and the result of Shenfeld and van Handel for polytopes (L1).
3. [MOVE:BOUND] Concentration of measure on the sphere and in Gauss space (L2): Levy's isoperimetric inequality, concentration of Lipschitz functions, Gaussian isoperimetry. Dvoretzky-Milman: every high-dimensional body has a nearly Euclidean section of dimension $c\log n$, and the Milman proof by concentration plus a net (L2).
4. [NEW] John's ellipsoid and Lowner ellipsoid; isotropic position; volume ratio; Santalo and the reverse Santalo (Bourgain-Milman) inequality (L1).
5. [NEW] Log-concave measures: Prekopa-Leindler (L3 in one dimension, L2 in general), Borell's characterization, isotropic constant $L_K$. The slicing problem is the question whether $L_K\le C$. The chain KLS conjecture $\Rightarrow$ thin shell $\Rightarrow$ slicing (L2 statements, L1 proofs).
6. [MOVE:RANDOMIZE] Stochastic localization (L1-L2): Eldan's idea of continuously tilting a log-concave measure by a random linear function to reach a point mass. Chen's near-resolution of KLS, Klartag's improvement to a polylogarithmic constant, and the resolution of slicing by Guan and Klartag-Lehec. What is still open: KLS itself.
7. [NEW] Algorithms: volume computation in high dimension and the connection of KLS to the mixing time of hit-and-run (L1).

## Problems
**P1** [forge · prove · tags: COMPACTIFY] @beat-1 — Prove Blaschke's selection theorem and the existence of a minimal-width body in a class by compactness. *Why:* the reader owns the compactness step used in every existence proof for bodies.
**P2** [forge · prove · tags: BOUND, EXTREMIZE] @beat-1 — Show that Brunn-Minkowski gives the Euclidean isoperimetric inequality via the Minkowski sum with a ball. *Why:* the third proof of the keystone.
**P3** [wield · compute · tags: BOUND] @beat-3 — Show that for a random point on $S^{n-1}$, the first coordinate is of order $1/\sqrt n$ with probability bounded away from zero and larger than $t/\sqrt n$ with probability at most $e^{-t^2/2}$. *Why:* the first quantitative picture of concentration.
**P4** [forge · prove · tags: BOUND, RANDOMIZE] @beat-3 — Prove that a Lipschitz function on the sphere is within $\varepsilon$ of its median except on a set of measure $2e^{-cn\varepsilon^2}$, assuming Levy's inequality, and deduce the existence of nearly constant sections. *Why:* the engine of Dvoretzky's theorem.
**P5** [forge · prove · tags: BOUND] @beat-5 — Prove Prekopa-Leindler in dimension one and deduce Brunn-Minkowski for sets. *Why:* log-concavity and Brunn-Minkowski are the same inequality.
**P6** [probe · compute · tags: EXTREMIZE] @beat-5 — Compute the volume of the central hyperplane sections of the cube $[-1/2,1/2]^n$ in the direction $(1,\dots,1)/\sqrt n$ and of the section orthogonal to a coordinate, and note that the second is the minimum over all directions (Vaaler). *Why:* the slicing constant at its simplest, with a visible gap in the other direction.
**P7** [connect · explain · tags: DUALIZE] @beat-5 — Explain why the isotropic constant is invariant under invertible linear maps, then compute it for the cube and find its limit for the ball as $n\to\infty$ ($1/\sqrt{12}$ and $1/\sqrt{2\pi e}$). *Why:* the reader sees the constant at the two classical bodies.

## Leaves the reader with
- Terms: Hausdorff metric, mixed volume, support function, isotropic position, log-concave measure, isotropic constant, thin shell, stochastic localization.
- Results: Blaschke selection; Brunn-Minkowski from Prekopa-Leindler; concentration on the sphere; Dvoretzky-Milman (L2); the slicing problem is solved (statement and architecture).

## Removal test
Without this rung D-MG loses its high-dimensional core and its link to D-FA and D-ML (concentration, random sections).

## Builder notes
Follow Artstein-Avidan-Giannopoulos-Milman for beats 3 to 5 and Schneider for beats 1 and 2. For beat 6 present the Klartag-Lehec paper's abstract and structure, not its proofs. Check at build time: the exact state of KLS, the best slicing and thin-shell constants, and whether the slicing result has been published.
