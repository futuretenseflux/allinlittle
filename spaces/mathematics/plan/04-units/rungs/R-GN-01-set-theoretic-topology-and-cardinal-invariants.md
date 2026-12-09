---
id: R-GN-01
title: 'Set-theoretic topology and cardinal invariants'
kind: field
hours: 22
requires: [T07.07, R-LO-02]
destinations: [D-GN]
moves_used: [COMPACTIFY, BOUND, EXTEND, DENSIFY, OBSTRUCT, ENCODE]
cast: [cantor-set, monsters, integers]
sources: ['Engelking, General Topology, Heldermann, 1989', 'Juhasz, Cardinal Functions in Topology: Ten Years Later, Mathematical Center Tracts 123, 1980', 'Hodel, Cardinal functions I, in Handbook of Set-Theoretic Topology, North-Holland, 1984', 'Todorcevic, Partition Problems in Topology, American Mathematical Society, 1989', 'Moore, A solution to the L space problem, J. Amer. Math. Soc. 19 (2006), arXiv:math/0501524', 'Dow and Eisworth, CH and the Moore-Mrowka problem, arXiv:1409.0579', 'Dow, An Efimov space with character less than s, arXiv:2012.02758', 'Pearl, Problems from Topology Proceedings, arXiv:math/0312456']
---
# R-GN-01 Set-theoretic topology and cardinal invariants

## Purpose
General topology asks questions whose answers depend on the axioms: does a space of a given kind exist? This rung teaches the toolkit of cardinal functions, the Cech-Stone compactification and $\beta\mathbb{N}$, and the forcing-flavored constructions that settle such questions. The reader leaves able to read the problem lists and recent papers in set-theoretic topology.

## Reader arrives knowing
- Topological spaces, bases, product and quotient topologies, Hausdorff and compact spaces, Tychonoff's theorem, Urysohn and Tietze (T07.07).
- The Cantor set, the one-point compactification and Baire category (T04.03, T07.07).
- Forcing, Cohen reals, Martin's Axiom, Souslin trees and cardinal characteristics (R-LO-02).
- Ultrafilters, as a Zorn's lemma application (T12.03).

## Narrative arc
- Hook: is there an uncountable space in which every subspace is separable but not every open cover has a countable subcover? Under CH yes; under PFA no; and in the mirror-image question a counterexample exists in ZFC.
- Turn: cardinal functions measure topological size; forcing axioms turn consistent configurations into theorems.
- Payoff: Efimov's problem on compact spaces without convergent sequences, and the Moore-Mrowka problem on countable tightness, both live research.

## Beats
1. [NEW] Cardinal functions: weight, density, Lindelof degree, cellularity, character, tightness, pseudocharacter. The Hewitt-Marczewski-Pondiczery theorem: a product of at most $2^\kappa$ spaces of density at most $\kappa$ has density at most $\kappa$ (L3). Arhangel'skii's theorem $|X|\le 2^{\chi(X)L(X)}$ for Hausdorff $X$, proved by an elementary submodel closing-off (L3 for compact first-countable spaces, L2 in general). Kernel: a countable base at each point plus the Lindelof property let a closing-off argument of length $\omega_1$ build a set of size at most $2^{\chi(X)L(X)}$ that is closed and contains every point.
2. [MOVE:COMPACTIFY] The Cech-Stone compactification $\beta X$ by ultrafilters and by maximal ideals of $C_b(X)$; $\beta\mathbb{N}$ and the remainder $\mathbb{N}^*$; $|\beta\mathbb{N}|=2^{\mathfrak c}$; $\beta\mathbb{N}$ has no nontrivial convergent sequence (L3). Under CH, Parovicenko's theorem characterizes $\mathbb{N}^*$, which then has $2^{\mathfrak c}$ autohomeomorphisms; under the Open Coloring Axiom all of them are trivial (Shelah-Steprans, Velickovic) (L1) [from memory].
3. [NEW] S spaces, L spaces and the Souslin line. A Souslin line gives a ccc non-separable linearly ordered space (L2). S spaces exist under CH, and none exist under PFA (Todorcevic) (L1) [from memory]. Moore proved in ZFC that an L space exists (arXiv:math/0501524), by analyzing oscillations of coherent sequences (L1: the idea only).
4. [MOVE:DENSIFY] Forcing axioms in topology: under $\mathrm{MA}_{\aleph_1}$ the product of ccc spaces is ccc (L2); under PFA every compact Hausdorff space of countable tightness is sequential (the Moore-Mrowka problem; Balogh, Todorcevic; statement and idea) [from memory]. Dow and Eisworth show this assertion is also consistent with CH (arXiv:1409.0579) (L1). Kernel: a forcing axiom lets one pick a point in a countable intersection of dense sets arising from the space.
5. [NEW] Efimov's problem: must an infinite compact Hausdorff space contain a nontrivial convergent sequence or a copy of $\beta\mathbb{N}$? Consistent counterexamples (Efimov spaces) exist under CH and other hypotheses; Dow constructed one from a model where the character is below the splitting number $\mathfrak s$ (arXiv:2012.02758) (L1). A ZFC solution is open [from memory].
6. [MOVE:OBSTRUCT] Where ZFC stops: the Sorgenfrey line, Jones's lemma (a separable normal space has no closed discrete set of size $2^{\aleph_0}$), and the non-normality of the Sorgenfrey plane, using Baire category and cardinality (L3). A map of ZFC theorems versus independent statements in the unit; the problem lists of Pearl as the reading list for the rest.

## Problems
**P1** [forge · prove · tags: TOP-T-003, LOG-T-026] @beat-1 — Prove that a first-countable compact Hausdorff space has at most $2^{\aleph_0}$ points, by recursion of length $\omega_1$. *Why:* the simplest case of Arhangel'skii's theorem, and the first closing-off argument in topology.
**P2** [forge · prove · tags: TOP-T-007] @beat-1 — Prove the Hewitt-Marczewski-Pondiczery theorem for $2^{\mathfrak c}$: it has a countable dense set. Conclude $\mathbb{R}^{\mathfrak c}$ is separable, but $2^{\kappa}$ is not for $\kappa>\mathfrak c$: a countable set of functions would give two coordinates that agree on it. *Why:* a surprise about products, and the cardinal-arithmetic bridge from R-LO-02.
**P3** [forge · prove · tags: TOP-T-007, COMPACTIFY] @beat-2 — Show that points of $\beta\mathbb{N}$ correspond to ultrafilters on $\mathbb{N}$, and that no sequence of distinct points of $\mathbb{N}^*$ converges. *Why:* the basic structure of $\beta\mathbb{N}$ and the first obstruction used in Efimov's problem.
**P4** [probe · counterexample · tags: TOP-T-005, BOUND] @beat-6 — Show the Sorgenfrey line is Lindelof, separable and first countable, and that the Sorgenfrey plane is not normal. Use the antidiagonal and the fact that $|\mathbb{R}|=2^{\aleph_0}<2^{2^{\aleph_0}}$. *Why:* the standard example that the product of normal spaces need not be normal.
**P5** [probe · classify · tags: TOP-T-004] @beat-3 — Classify each statement as a ZFC theorem, ZFC-refutable, or independent of ZFC, naming a model where relevant: (a) $|\beta\mathbb N|=2^{\mathfrak c}$; (b) $\beta\mathbb{N}$ has no nontrivial convergent sequence; (c) every countably tight compact Hausdorff space is sequential; (d) there is an L space; (e) there is an S space. *Why:* the habit of asking what the axioms decide.
**P6** [wield · compute · tags: TOP-T-004] @beat-1 — For the Cantor cube $2^{\omega_1}$ and the ordinal $\omega_1+1$ compute weight, density, Lindelof degree, cellularity, character and tightness, and say which of these functions never increase under passing to closed subspaces. *Why:* reading a table of cardinal functions on test spaces.

## Leaves the reader with
- Terms: cardinal function, weight, density, cellularity, tightness, character, $\beta X$, remainder, S space, L space, Efimov space, sequential space, Souslin line.
- Results: Hewitt-Marczewski-Pondiczery (counting a dense set); Arhangel'skii's cardinality bound (closing off); $\beta\mathbb{N}$ has no nontrivial convergent sequences; Jones's lemma (cardinality); existence of an L space in ZFC (statement).

## Removal test
D-GN loses its independence results and the language of cardinal invariants; later rungs, including the Cech-Stone remainder in R-GN-03, cannot be read.

## Builder notes
Follow Engelking and Juhasz for beat 1, Walker or Engelking for beat 2, Todorcevic and Pearl for beats 3 to 6; read Moore, Dow-Eisworth and Dow directly for their statements. Check whether Efimov's problem is still open in ZFC and whether a PFA-versus-CH picture for Moore-Mrowka has changed. Pitfall: "compact" in the trunk does not include Hausdorff; say "compact Hausdorff" whenever it is meant.
