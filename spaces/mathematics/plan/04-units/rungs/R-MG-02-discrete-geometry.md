---
id: R-MG-02
title: 'Discrete geometry: packing, tiling, incidences and rigidity'
kind: field
hours: 22
requires: [T11.05, T11.04, T10.11, T06.07]
destinations: [D-MG, D-CO]
moves_used: [BOUND, TRANSLATE, EXTREMIZE, DUALIZE, DOUBLE-COUNT]
cast: [solids, roots-of-unity, torus]
sources: ['Matousek, Lectures on Discrete Geometry, GTM 212, Springer 2002', 'Conway and Sloane, Sphere Packings, Lattices and Groups, 3rd ed., Springer 1999', 'Cohn, A conceptual breakthrough in sphere packing, Notices of the AMS 64 (2017)', 'Viazovska, The sphere packing problem in dimension 8, arXiv:1603.04246', 'Cohn, Kumar, Miller, Radchenko and Viazovska, The sphere packing problem in dimension 24, arXiv:1603.06518', 'Guth, Polynomial Methods in Combinatorics, AMS University Lecture Series 64, 2016', 'Guth and Katz, On the Erdos distinct distance problem in the plane, arXiv:1011.4105', 'Smith, Myers, Kaplan and Goodman-Strauss, An aperiodic monotile, arXiv:2303.10798']
---
# R-MG-02 Discrete geometry: packing, tiling, incidences and rigidity

## Purpose
The reader learns the main problems of discrete geometry and the three kinds of tool that settled recent ones: Fourier analysis with modular forms, the polynomial method, and computer-assisted proof. It opens the literature on sphere packing and kissing numbers, aperiodic tilings, incidence bounds, and rigidity of frameworks. It is also an optional rung for D-CO.

## Reader arrives knowing
- Convexity, lattice points, Pick and Ehrhart, Szemeredi-Trotter (T11.05).
- Polynomial method: finite-field Kakeya and cap sets (T11.04).
- Fourier transform on $\mathbb R^n$, Poisson summation, the Gaussian as its own transform (T06.07).
- Modular forms and theta functions (T10.11).

## Narrative arc
- Hook: oranges stacked in a pyramid were conjectured by Kepler in 1611 to be the densest packing of balls; a proof appeared in 1998 and a fully computer-verified one in 2014. Yet the densest packings in dimensions 8 and 24 were found by a different route, in 2016, by a short Fourier argument built from modular forms.
- Turn: a packing problem is an extremal problem whose dual is a function with sign conditions; when the dual optimum is exhibited and the primal matches it, one has a proof.
- Payoff: the reader can follow the Cohn-Elkies linear programming bound, the shape of Viazovska's magic function, and the polynomial partitioning argument for distinct distances.

## Beats
1. [NEW] Lattices and packings: density, Minkowski's theorem, Minkowski-Hlawka (L2), lattices $E_8$ and Leech as cast members of discrete geometry. Lower bounds by random lattices, the recent improvements (Campos, Jenssen, Michelen and Sahasrabudhe; Klartag) at a statement level (L1); upper bounds of Kabatiansky-Levenshtein (L1).
2. [MOVE:DUALIZE] The Cohn-Elkies linear programming bound (L2 with proof): a function $f$ on $\mathbb R^n$ with $f\le0$ outside radius $r$, $\hat f\ge0$ and $f(0)=\hat f(0)>0$ bounds the density by $\operatorname{vol}(B_{r/2})$. Kernel: Poisson summation over the lattice turns the sign conditions into an inequality on the number of points.
3. [MOVE:TRANSLATE] Viazovska's solution in dimension 8 and its extension to dimension 24 (L1-L2): the magic function is built from quasi-modular forms as an eigenfunction of the Fourier transform; the kernel is to ask that $f$ vanish at all $\sqrt{2k}$ lengths of $E_8$ and that Fourier transform be $\pm$ itself.
4. [NEW] Kepler's conjecture: Fejes Toth, Hales's proof and the formal verification Flyspeck (L1). The role of computers and what formal verification certifies.
5. [NEW] Tilings: the periodic tilings of the plane (wallpaper groups); Wang tiles and Berger's undecidability (L1); Penrose tilings and cut-and-project (L2); the aperiodic monotile of Smith, Myers, Kaplan and Goodman-Strauss (L1).
6. [MOVE:DOUBLE-COUNT] Incidences and the polynomial method: crossing lemma and Szemeredi-Trotter recalled, polynomial partitioning (L2), Guth-Katz's $\Omega(n/\log n)$ bound on distinct distances (statement and architecture, L1-L2); the connection to Kakeya sets (L1).
7. [NEW] Rigidity: Cauchy's theorem for convex polyhedra (L2 with proof), infinitesimal rigidity, the rigidity matrix, Maxwell counting and Laman's theorem in the plane (L2).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove Minkowski's convex body theorem and use it to show every lattice in $\mathbb R^n$ has a nonzero vector of length at most $2(\det/\omega_n)^{1/n}$. *Why:* the first dimension-free bound on a packing problem.
**P2** [forge · prove · tags: DUALIZE, BOUND] @beat-2 — Prove the Cohn-Elkies bound for lattice packings using Poisson summation. *Why:* the dualization step is reproduced by the reader.
**P3** [wield · compute · tags: COMPUTE, BOUND] @beat-2 — Check that $f(x)=\max(1-|x|,0)$ satisfies the Cohn-Elkies conditions with $r=1$ in dimension 1 (its Fourier transform is $\operatorname{sinc}^2\ge0$) and read off the density bound 1. *Why:* the smallest case where the LP bound is exact, so the reader sees what a magic function does.
**P4** [wield · prove · tags: EXTREMIZE] @beat-5 — Prove by compactness that a finite set of Wang tiles tiles the plane if and only if it tiles every $n\times n$ square, and explain why Berger's undecidability theorem needs aperiodic tile sets to exist. *Why:* the logic of aperiodicity.
**P5** [forge · prove · tags: BOUND, DOUBLE-COUNT] @beat-6 — Prove the Szemeredi-Trotter bound $I(P,L)=O(|P|^{2/3}|L|^{2/3}+|P|+|L|)$ from the crossing lemma. *Why:* the base case that polynomial partitioning generalizes.
**P6** [wield · prove · tags: INDUCT] @beat-7 — Prove Laman's necessary condition $|E|\le2|V|-3$ for subgraphs and rigidity of a triangle-chain framework. *Why:* the counting condition and its inductive construction (Henneberg moves).
**P7** [connect · explain · tags: TRANSLATE] @beat-3 — Count the vectors of $E_8$ of squared length 2, 4 and 6 (240, 2160, 6720) and explain why these theta-series coefficients are the data that the interpolation formula for the magic function must reproduce. *Why:* shows how the magic function is overdetermined.

## Leaves the reader with
- Terms: lattice, packing density, kissing number, linear programming bound, Wang tile, aperiodic tile, polynomial partitioning, rigid framework.
- Results: Minkowski's theorem; Cohn-Elkies bound; Szemeredi-Trotter; Cauchy and Laman (statements); the 8 and 24 dimensional packings (statement and architecture).

## Removal test
Without it D-MG loses packing, tiling and incidence theory, and D-CO's geometry thread.

## Builder notes
Follow Cohn's Notices article for the narrative and Viazovska's paper for the construction. Do not rebuild the full modular form calculus; point to T10.11. Check at build time: new sphere packing lower bounds, kissing number records, and any further aperiodic tile results.
