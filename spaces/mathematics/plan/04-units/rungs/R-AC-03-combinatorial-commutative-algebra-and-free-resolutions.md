---
id: R-AC-03
title: 'Combinatorial commutative algebra and free resolutions'
kind: field
hours: 20
requires: [S16]
destinations: [D-AC]
moves_used: [DEFORM, COMPUTE, ENCODE, DOUBLE-COUNT, OBSTRUCT, BOUND]
cast: [polynomials, graphs, solids]
sources: ['Miller and Sturmfels, Combinatorial Commutative Algebra, GTM 227, Springer, 2005', 'Eisenbud, The Geometry of Syzygies, GTM 229, Springer, 2005', 'Peeva, Graded Syzygies, Algebra and Applications 14, Springer, 2011', 'Herzog and Hibi, Monomial Ideals, GTM 260, Springer, 2011', 'Stanley, Combinatorics and Commutative Algebra, 2nd ed., Birkhauser, 1996', 'Eisenbud and Schreyer, Betti numbers of graded modules and cohomology of vector bundles, J. Amer. Math. Soc. 22 (2009), arXiv:0712.1843', 'Ananyan and Hochster, Small subalgebras of polynomial rings and Stillman''s conjecture, arXiv:1610.09268']
---
# R-AC-03 Combinatorial commutative algebra and free resolutions

## Purpose
The reader learns to read a polynomial ideal through its monomial degenerations, and to read its free resolution through numbers. Afterwards the reader can compute with Stanley-Reisner rings, Hilbert series and Betti tables, can use a computer algebra system as an instrument rather than a black box, and can read papers on Boij-Soderberg theory, Stillman's conjecture and the commutative algebra behind the $g$-theorem.

## Reader arrives knowing
- Free resolutions, Betti numbers, projective dimension, Auslander-Buchsbaum, Koszul complex (S16).
- Hilbert functions and the Hilbert series of a graded module, and Grobner bases in the form given in S16.
- Cohen-Macaulay rings and their characterizations by depth (S16).
- Counting with generating functions and Catalan-type bijections (T01.05, T11.01).
- Simplicial complexes and their face numbers (T07.10; Euler characteristic by double counting).

## Narrative arc
- Hook: an ideal of a polynomial ring in many variables is an infinite object, but a finite pattern of exponents, a monomial ideal, is a combinatorial one. A computer can resolve it, and its Betti table reads like a recipe.
- Turn: every ideal degenerates to a monomial ideal with the same Hilbert function and no smaller Betti numbers (upper semicontinuity), so statements about all ideals can be proved or at least bounded on monomial ideals.
- Payoff: Stanley-Reisner rings and Hochster's formula connecting the resolution of a face ring to the topology of the complex; Cohen-Macaulayness of the face ring as a topological condition (Reisner); the face-number counts of spheres packaged in the $h$- and $g$-vectors; the Boij-Soderberg decomposition of Betti tables.
- Cliffhanger: Stillman's question was whether projective dimension is bounded in terms of the degrees of generators alone. The answer, independent of the number of variables, required a new idea (Ananyan-Hochster), and the combinatorial $g$-conjecture was proved only through Kahler-style methods (Adiprasito).

## Beats
1. [MOVE:COMPUTE] Monomial ideals; Hilbert series by inclusion-exclusion; polarization; the Taylor resolution and its minimal subresolutions; the Eliahou-Kervaire resolution for stable ideals (L3); computing a resolution in Macaulay2 or Singular and reading the Betti table (practical). Kernel: the Taylor complex is the simplicial chain complex of the full simplex on the generators, labeled by lcms.
2. [MOVE:DEFORM] Initial ideals and Grobner degenerations: the Hilbert function is preserved; Betti numbers can only go up under degeneration (statement, L2); generic initial ideals and the Bayer-Stillman criterion for regularity (L2); Castelnuovo-Mumford regularity and the Eisenbud-Goto characterization via local cohomology. Kernel: a flat family over $\mathbb{A}^1$ with special fiber the initial ideal, and semicontinuity of Tor. The Eisenbud-Goto regularity conjecture and its refutation (McCullough-Peeva, J. Amer. Math. Soc. 31 (2018)) (L1).
3. [MOVE:ENCODE] Stanley-Reisner rings $k[\Delta]$: face numbers, $f$-vector, $h$-vector, Hilbert series $\sum h_i t^i/(1-t)^d$ (L3); Hochster's formula for Betti numbers in terms of reduced homology of induced subcomplexes (L3 proof); Reisner's criterion for Cohen-Macaulayness; shellable implies CM. Kernel: the multigraded structure turns Tor into simplicial homology of links.
4. [MOVE:DOUBLE-COUNT] The $g$-theorem for simplicial polytopes (Stanley, via the hard Lefschetz theorem on a toric variety, statement and idea, L2) and the $g$-conjecture for spheres, now a theorem of Adiprasito (arXiv:1812.10454), with the Lefschetz property of face rings as the algebraic content (L1 to L2). Delta: Lefschetz without a variety.
5. [NEW] Toric and lattice ideals: binomial ideals from a lattice, normal semigroup rings and Hochster's theorem that normal affine semigroup rings are Cohen-Macaulay (statement); Hilbert polynomial of a lattice polytope (Ehrhart, L2).
6. [MOVE:BOUND] Betti tables as points of a cone: pure resolutions, Boij-Soderberg decomposition and the Eisenbud-Schreyer theorem (statement, L2) with its duality with cohomology tables of vector bundles on projective space (L1); consequences for multiplicity (Huneke-Srinivasan).
7. [MOVE:OBSTRUCT] Stillman's conjecture: bounded projective dimension. The strength of a polynomial and the theorem of Ananyan-Hochster (L1); the later proofs by Erman-Sam-Snowden via big polynomial rings (statement, L1). What it says: the obstruction to a short resolution is a bounded number of "special" generators.

## Problems
**P1** [forge · prove · tags: COMPUTE] @beat-1 — Prove that the Taylor complex of a monomial ideal is exact and compute its Betti numbers for $(x^2,xy,y^2)$ and for $(xy,yz,zx)$, comparing with the minimal resolution. *Why:* the reader builds the first resolution and sees minimality fail.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Using Macaulay2 or Singular, resolve the ideal of the twisted cubic and of the $2\times2$ minors of a generic $2\times3$ matrix, and explain the Betti table. *Why:* the first use of the computer as an instrument, with a table the reader must interpret.
**P3** [wield · compute · tags: ENCODE] @beat-3 — Compute the Hilbert series and Betti numbers of the Stanley-Reisner ring of the boundary of a pentagon and of the 5-cycle with a chord by Hochster's formula. *Why:* topology of induced subcomplexes read off resolutions.
**P4** [forge · prove · tags: ENCODE] @beat-3 — Show that a simplicial complex has Cohen-Macaulay face ring in the case of a $1$-dimensional complex iff it is connected, and show that a triangulated disc has a Cohen-Macaulay face ring that is not Gorenstein. *Why:* the two sides of Reisner's criterion in the easiest cases.
**P5** [wield · compute · tags: DOUBLE-COUNT] @beat-4 — Compute the $h$-vector of the boundary of the octahedron and of the icosahedron and verify the Dehn-Sommerville relations and the $g$-theorem inequalities. *Why:* the solids of the cast return as face numbers.
**P6** [probe · compute · tags: DEFORM] @beat-2 — With Macaulay2 compare the Betti tables of the ideal of $2\times2$ minors of a generic $2\times3$ matrix and of its initial ideals for degrevlex and for lex, and report where the inequality is strict. Explain with semicontinuity. *Why:* shows that degeneration can lose information; the builder must verify the example before use.
**P7** [connect · explain · tags: BOUND] @beat-6 — Write the Betti table of $k[x,y]/(x^2,xy^2,y^3)$ as a positive rational combination of the pure Betti tables with degree sequences $(0,2,4)$ and $(0,3,4)$. *Why:* the first Boij-Soderberg decomposition.

## Leaves the reader with
- Terms: monomial ideal; Taylor and Eliahou-Kervaire resolutions; initial ideal; Castelnuovo-Mumford regularity; Stanley-Reisner ring; $f$-, $h$-, $g$-vector; shellable, Cohen-Macaulay complex; toric ideal; pure resolution; Betti table; Boij-Soderberg cone; strength.
- Results: Hochster's formula; Reisner's criterion; $g$-theorem (statement); semicontinuity of Betti numbers; Boij-Soderberg decomposition (statement); Stillman's conjecture (statement).
- Moves: COMPUTE as an experimental method; DEFORM to monomial ideals; ENCODE through Hilbert series.

## Removal test
Without it D-AC loses the combinatorial and computational strand, and D-CO readers on algebraic combinatorics and matroids (where this rung is optional) lose the algebra of face rings.

## Builder notes
Miller-Sturmfels is the main text for beats 1, 3, 5; Eisenbud's Geometry of Syzygies for beats 2, 6, 7. Beat 4 draws on Stanley's book for the $g$-theorem and cites Adiprasito for the sphere case (check whether any gap or later corrections have been noted). Macaulay2 or Singular is required; the builder should script exercises. Pitfall: Betti numbers depend on the field in the topological examples (the face ring of $\mathbb{RP}^2$ triangulations is the standard case).
