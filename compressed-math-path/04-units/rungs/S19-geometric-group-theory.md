---
id: S19
title: 'Geometric group theory'
kind: shared
hours: 20
requires: [T07.08, T08.07]
destinations: [D-GR, D-GT, D-DS, D-MG, D-OA]
moves_used: [TRANSLATE, SYMMETRIZE, BOUND, COMPACTIFY, GLUE, EXTREMIZE, COMPUTE]
cast: [figure-eight, hyperbolic-plane, graphs, matrices-2x2, torus]
sources: ['Löh, Geometric Group Theory: An Introduction, Universitext, Springer, 2017', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Grundlehren 319, Springer, 1999', 'Clay and Margalit (eds.), Office Hours with a Geometric Group Theorist, Princeton University Press, 2017', 'de la Harpe, Topics in Geometric Group Theory, University of Chicago Press, 2000', 'Serre, Trees, Springer, 1980', 'Drutu and Kapovich, Geometric Group Theory, AMS Colloquium Publications 63, 2018', "Bekka, de la Harpe and Valette, Kazhdan's Property (T), Cambridge University Press, 2008"]
---
# S19 Geometric group theory

## Purpose
The reader learns to treat a finitely generated group as a metric space, up to quasi-isometry, and to read algebra from coarse geometry: growth, ends, hyperbolicity, non-positive curvature, actions on trees, amenability and property (T). This opens geometric group theory proper, 3-manifold groups, rigidity of lattices, and the group-theoretic side of dynamics and operator algebras.

## Reader arrives knowing
- Free groups, presentations, amalgamated products, coverings of graphs, Nielsen-Schreier (T07.08).
- Isometries of the hyperbolic plane; tessellations; $SL_2(\mathbb{Z})$ (T02.08, T07.05).
- Curvature, Cartan-Hadamard and Gauss-Bonnet (T08.07).
- Measures and integration, for means and Haar measure (T06.02, T08.04).

## Narrative arc
- Hook: Draw the Cayley graph of $\mathbb{Z}^2$ and of the free group $F_2$: a grid and a tree. From far away, one looks like the plane, the other like the hyperbolic plane. How much of the group does the far view remember?
- Turn: Svarc-Milnor: a group acting nicely on a space looks like that space. So the fundamental group of a closed hyperbolic surface is coarsely $\mathbb{H}^2$, and thin triangles become an algebraic property.
- Payoff: Hyperbolic groups have solvable word problem by Dehn's algorithm; groups acting on trees split as amalgams; non-amenability of $F_2$ is the engine of Banach-Tarski.

## Beats
1. [MOVE:TRANSLATE] Cayley graphs and word metrics; independence of generating set up to bi-Lipschitz equivalence; quasi-isometries; finite-index subgroups and finite kernels do not change the QI class.
2. [MOVE:SYMMETRIZE] The Svarc-Milnor lemma (L3): a proper cocompact isometric action on a proper geodesic space makes the group finitely generated and quasi-isometric to the space. Kernel: a ball whose translates cover gives generators; geodesics are shadowed by words.
3. [MOVE:BOUND] Growth functions; polynomial and exponential growth as QI invariants; Milnor's theorem on growth of fundamental groups of negatively curved manifolds (L2); Gromov's polynomial growth theorem and Grigorchuk's intermediate growth (L1). Ends; Stallings' theorem (L1).
4. [NEW] Gromov hyperbolic spaces: thin triangles; trees, $\mathbb{H}^n$; QI invariance via the Morse lemma for quasi-geodesics (L2). Hyperbolic groups: free, surface and cocompact lattice groups; Dehn's algorithm; linear isoperimetric inequality (L2). The Gromov boundary: a circle for surface groups, a Cantor set for free groups (L2).
5. [MOVE:COMPUTE] Word problem and Dehn functions; the quadratic Dehn function of $\mathbb{Z}^2$; undecidability of the word problem in general (Novikov-Boone, L1).
6. [MOVE:EXTREMIZE] CAT(0) spaces by comparison triangles; Cartan-Hadamard in metric form (L2); the circumcenter fixed point theorem (L3). CAT(0) cube complexes and Gromov's link condition; right-angled Artin groups; special cube complexes and Agol's virtual Haken theorem (L1).
7. [MOVE:GLUE] Bass-Serre theory: graphs of groups; amalgams and HNN extensions act on trees; a group acting on a tree without inversions is the fundamental group of the quotient graph of groups (L2). $PSL_2(\mathbb{Z})\cong\mathbb{Z}/2*\mathbb{Z}/3$.
8. [NEW] Amenability: invariant means, Folner sets, paradoxical decompositions and Tarski's alternative (statement); $\mathbb{Z}^n$ amenable, $F_2$ not. Property (T) (L2): definition by almost invariant vectors, $SL_3(\mathbb{Z})$ has it (statement), (T) implies every action on a tree has a fixed point (L2).

## Problems
**P1** [wield · prove · tags: TRANSLATE] @beat-1 — Show the identity is bi-Lipschitz between word metrics from two finite generating sets, and that inclusion of a finite-index subgroup is a quasi-isometry. *Why:* the invariance that makes the subject coarse.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-2 — Prove the Svarc-Milnor lemma, then deduce that the fundamental group of a closed hyperbolic surface is quasi-isometric to $\mathbb{H}^2$ and $\mathbb{Z}^n$ to $\mathbb{R}^n$. *Why:* the bridge between groups and spaces, built by the reader.
**P3** [wield · compute · tags: BOUND] @beat-3 — For standard generators, show the ball of radius $n$ in $\mathbb{Z}^2$ has $2n^2+2n+1$ elements and in $F_2$ has $2\cdot3^n-1$. Conclude that $\mathbb{Z}^2$ and $F_2$ are not quasi-isometric. *Why:* growth as the first QI invariant.
**P4** [forge · prove · tags: BOUND] @beat-4 — Show that trees are 0-hyperbolic and that $\mathbb{Z}^2$ is not hyperbolic, using large squares. *Why:* the definition tested on its two extreme examples.
**P5** [wield · prove · tags: EXTREMIZE] @beat-6 — Show a bounded subset of a complete CAT(0) space has a unique circumcenter; deduce that a group of isometries with a bounded orbit fixes a point, and that a finite group acting on a tree fixes a vertex or the midpoint of an edge. *Why:* the fixed point theorem behind Bass-Serre theory and property (T).
**P6** [wield · construct · tags: GLUE] @beat-7 — Describe the Bass-Serre tree of $\mathbb{Z}/2*\mathbb{Z}/3$ (vertices of degree 2 and 3) and identify it with the tree dual to the Farey tessellation of $\mathbb{H}^2$ on which $PSL_2(\mathbb{Z})$ acts. *Why:* a splitting read off from geometry.
**P7** [probe · prove · tags: SYMMETRIZE] @beat-8 — Show $\mathbb{Z}$ is amenable using the Folner sets $[-n,n]$ and that $F_2$ is not, by a paradoxical decomposition by first letters of reduced words. *Why:* the dichotomy that separates the figure-eight's group from abelian groups.

## Leaves the reader with
- Terms: Cayley graph, word metric, quasi-isometry, growth function, ends, Gromov hyperbolic, thin triangles, quasi-geodesic, Gromov boundary, Dehn function, CAT(0), cube complex, right-angled Artin group, graph of groups, HNN extension, Bass-Serre tree, amenable, Folner set, paradoxical, property (T).
- Notation: $|g|_S$, $d_S$, $\operatorname{Cay}(G,S)$, $\partial G$, $\beta_S(n)$, $A*_CB$, $A*_C$.
- Results: Svarc-Milnor (translates of a ball cover; words shadow geodesics). Growth is a QI invariant. Morse lemma (L2). Dehn's algorithm for hyperbolic groups (L2). Circumcenter fixed point (uniqueness by strict convexity). Fundamental theorem of Bass-Serre theory (L2). $F_2$ non-amenable (paradoxical decomposition). Gromov, Stallings, Agol (statements).

## Removal test
D-GR loses its central geometric half; D-GT loses the coarse view of 3-manifold groups; D-DS loses amenability and the groups acting in dynamics; D-MG loses quasi-isometric and CAT(0) geometry; D-OA loses amenability and property (T), which classification of group von Neumann algebras uses.

## Builder notes
Löh's book is the main source for beats 1 to 5 and 8, and is written for this reader; Clay-Margalit for pictures and problems; Bridson-Haefliger part II for CAT(0) and part III.H for hyperbolic groups; Serre for beat 7; Bekka-de la Harpe-Valette chapter 1 for property (T). Druţu-Kapovich as the reference for full proofs. At build time check the status of recent work on cubulation and on hyperbolic groups to keep beat 6's L1 statements current.
