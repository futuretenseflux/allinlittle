---
id: R-FA-02
title: 'Local theory of Banach spaces and high-dimensional convex geometry'
kind: field
hours: 22
requires: [R-FA-01, S29, T09.02]
destinations: [D-FA]
moves_used: [RANDOMIZE, DUALIZE, BOUND, EXTREMIZE, SYMMETRIZE]
cast: [function-spaces, gaussian-bell]
sources: ['Milman and Schechtman, Asymptotic Theory of Finite Dimensional Normed Spaces, LNM 1200, Springer 1986', 'Artstein-Avidan, Giannopoulos and Milman, Asymptotic Geometric Analysis, Part I, AMS 2015', 'Pisier, Grothendieck theorem, past and present, Bull. AMS 49 (2012)', 'Brazitikos, Giannopoulos, Valettas and Vritsiou, Geometry of Isotropic Convex Bodies, AMS 2014', 'Klartag and Lehec, arXiv:2412.15044']
---
# R-FA-02 Local theory of Banach spaces and high-dimensional convex geometry

## Purpose
The reader learns to study an infinite-dimensional space through its finite-dimensional subspaces, with dimension as a parameter and constants that do not depend on it. This is where functional analysis meets probability and convexity, and it opens the Bourgain slicing and KLS literature.

## Reader arrives knowing
- Structure of Banach spaces, weak compactness, bases (R-FA-01).
- Concentration of Lipschitz functions, sub-Gaussian bounds, nets, Johnson-Lindenstrauss (S29).
- Duality and convexity in Banach spaces (T09.02).

## Narrative arc
- Hook: every $n$-dimensional normed space is within distance $\sqrt n$ of Euclidean space, yet contains nearly Euclidean sections of dimension growing with $n$.
- Turn: randomness does the work; a random section of a convex body is round.
- Payoff: Dvoretzky-Milman, Grothendieck's inequality, and the statement that every convex body of volume one has a hyperplane section of volume bounded below by a universal constant (Klartag-Lehec 2024).
- Cliffhanger: a proof of slicing uses stochastic localization, which sits in stochastic analysis (S27).

## Beats
1. [NEW] Banach-Mazur distance and the John ellipsoid (L2): the maximal-volume ellipsoid in a symmetric convex body, $d(X,\ell_2^n)\le\sqrt n$. Kernel: a contact-point decomposition of the identity.
2. [MOVE:RANDOMIZE] Dvoretzky-Milman theorem (L3): the Gaussian concentration of a norm on the sphere plus a net argument gives a section of dimension about $\log n$ (times an accuracy factor) that is nearly Euclidean. Kernel: a Lipschitz function on the sphere is almost constant; almost constant on a net means almost constant everywhere.
3. [NEW] Type, cotype, Kahane's inequality (L3 for Hilbert and $L^p$ spaces); Maurey-Pisier: finite representability of $\ell^p$ (L2); what type and cotype say about averages of signs.
4. [MOVE:DUALIZE] Grothendieck's inequality (L3 for one proof, e.g. Krivine's): a bounded bilinear form on $\ell^\infty\times\ell^\infty$ is dominated by a Hilbert-space form up to a universal constant. Consequences: operators from $\ell^1$ to $\ell^2$ are absolutely summing; Pietsch factorization (L2); the cut norm in computer science (L1).
5. [MOVE:SYMMETRIZE] Volume ratio, Brunn-Minkowski via Prekopa-Leindler (L3), Santalo and the reverse Santalo inequality (statement, L1), Milman's $M$-ellipsoid and quotient-of-subspace theorem (L1). Kernel for Prekopa-Leindler: induction on dimension from one dimension.
6. [MOVE:BOUND] Isotropic position and the slicing problem (L2): the slicing constant $L_n$; Bourgain's $O(n^{1/4}\log n)$-type early bounds (L1), Klartag's $\sqrt{\log n}$ (2023), Guan's $\log\log n$ (2024) and the Klartag-Lehec resolution (2024), with the KLS isoperimetric conjecture as the sibling. Idea only: stochastic localization (L1).
7. [NEW] Metric embeddings (L2): Bourgain's embedding of an $n$-point metric space into $\ell_2$ with distortion $O(\log n)$; why $\ell_1$ and $\ell_2$ differ in embeddability, connecting to computer science and to nonlinear FA.

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Find the John ellipsoid of the cube $[-1,1]^n$ and of the cross-polytope, and show that the Banach-Mazur distance from $\ell_\infty^n$ to $\ell_2^n$ is exactly $\sqrt n$. *Why:* a worked case of John's theorem to see the $\sqrt n$ extremes.
**P2** [wield · prove · tags: RANDOMIZE] @beat-2 — Using concentration, show that a random $k$-dimensional section of $\ell_\infty^n$ is $2$-Euclidean for $k\le c\log n$. *Why:* the cleanest instance of Dvoretzky's theorem with explicit dimension.
**P3** [probe · prove · tags: BOUND] @beat-2 — Show that a $2$-Euclidean $k$-dimensional section of $\ell_\infty^n$ forces $n\ge e^{ck}$ (compare volumes of caps), and state Kashin's theorem that $\ell_1^n$ has Euclidean sections of dimension proportional to $n$. *Why:* shows the dimension in Dvoretzky is sharp for some bodies and not for others.
**P4** [wield · prove · tags: DUALIZE] @beat-3 — Use Khinchin's inequality to show that $L^p$ with $2\le p<\infty$ has type 2. *Why:* the standard computation behind type and cotype.
**P5** [forge · prove · tags: DUALIZE] @beat-4 — Derive from Grothendieck's inequality that every bounded operator $\ell^1\to\ell^2$ is $1$-summing. *Why:* the main structural consequence, and a template for factorization arguments.
**P6** [connect · explain · tags: SYMMETRIZE] @beat-5 — Deduce the isoperimetric inequality in $\mathbb R^n$ (volume against Minkowski content) from the Brunn-Minkowski inequality for compact sets. *Why:* returns the isoperimetric keystone in a Banach setting.
**P7** [probe · estimate · tags: BOUND] @beat-6 — Estimate the volume of central hyperplane sections of the volume-one cube (between $1$ and $\sqrt2$) and of the volume-one Euclidean ball (of order $\sqrt n$), and explain why the slicing problem asks for a lower bound. *Why:* calibrates what a universal constant means.

## Leaves the reader with
- Terms: Banach-Mazur distance, John position, Dvoretzky section, type, cotype, Grothendieck constant, isotropic position, slicing constant.
- Results: Dvoretzky-Milman (L3); Grothendieck's inequality (L3); Brunn-Minkowski; slicing holds with a universal constant (Klartag-Lehec, L1).

## Removal test
Without this rung the reader cannot enter the asymptotic-geometric-analysis half of the field, nor the high-dimensional convexity literature that D-MG and D-CS also use.

## Builder notes
Follow Milman-Schechtman for beats 1 to 3, Pisier's survey for beat 4, Artstein-Avidan et al. for beats 5 and 6. The slicing resolution is recent: re-check the status and any published version of arXiv:2412.15044 and 2412.09075 at build time, and state exactly which constants are known. Do not claim the KLS conjecture is solved; verify.
