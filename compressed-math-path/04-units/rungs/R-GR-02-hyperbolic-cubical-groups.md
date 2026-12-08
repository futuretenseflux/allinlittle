---
id: R-GR-02
title: 'Cube complexes, hyperbolic groups and the virtual Haken theorem'
kind: field
hours: 22
requires: [S19, T05.03, T07.08]
destinations: [D-GR, D-GT]
moves_used: [LOCALIZE, GLUE, EXTREMIZE, OBSTRUCT, ENCODE, TRANSLATE]
cast: [figure-eight, graphs, hyperbolic-plane]
sources: ['Wise, The Structure of Groups with a Quasiconvex Hierarchy, Annals of Mathematics Studies 209, Princeton University Press, 2021', 'Haglund and Wise, Special cube complexes, Geometric and Functional Analysis 17 (2008)', 'Sageev, Ends of group pairs and non-positively curved cube complexes, Proceedings of the London Mathematical Society 71 (1995)', 'Agol (with appendix by Agol, Groves and Manning), The virtual Haken conjecture, arXiv:1204.2810', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Springer, 1999', 'Lyndon and Schupp, Combinatorial Group Theory, Springer, 1977']
---
# R-GR-02 Cube complexes, hyperbolic groups and the virtual Haken theorem

## Purpose
The reader learns the cubical method that settled the virtual Haken conjecture, and the combinatorial group theory around it: small cancellation, combination theorems and quasiconvex subgroups. Afterwards the reader can read papers on virtual specialness, separability and residual properties of hyperbolic groups, and can say which questions about hyperbolic groups remain open.

## Reader arrives knowing
- Cayley graphs, quasi-isometry, Svarc-Milnor, hyperbolic groups with boundary, Bass-Serre theory (S19).
- Free groups, presentations, free products and amalgams (T05.03).
- Fundamental groups of graphs and 2-complexes, covers (T07.08).
- The 3-manifold decompositions and the idea of a hyperbolic structure (S18, if taken).

## Narrative arc
- Hook: Gromov's hyperbolic groups are tame, yet it is unknown whether each one is residually finite. A cube is a polyhedron on which a group acts with simple combinatorics.
- Turn: hyperplanes in a cube complex are two-sided codimension-one objects; a group with enough of them is cubulated, and cubulated groups are as nice as RAAGs.
- Payoff: Agol proved that cubulated hyperbolic groups are virtually special; combined with Wise's hierarchy, every closed hyperbolic 3-manifold has a finite cover containing an embedded incompressible surface and fibering over the circle.
- Cliffhanger: Gromov's question, whether every one-ended hyperbolic group contains a surface group, is open.

## Beats
1. [MOVE:LOCALIZE] (L3) Small cancellation: the $C'(1/6)$ condition, Greendlinger's lemma, Dehn's algorithm and hyperbolicity; Rips's construction (L2) showing hyperbolic groups can carry arbitrary finitely generated quotients. Kernel: a van Kampen diagram has a region with most of its boundary on one relator, which forces linear isoperimetric inequality.
2. [MOVE:GLUE] (L2) Combination theorems: graphs of hyperbolic groups with quasiconvex edge groups (Bestvina-Feighn, statement); quasiconvex subgroups, their finiteness of height, malnormality; relatively hyperbolic groups and Dehn filling (L1).
3. [NEW] (L3) CAT(0) cube complexes: Gromov's link condition, hyperplanes, the median structure; Sageev's construction: a codimension-one subgroup gives an action on a CAT(0) cube complex. Kernel: a wall dividing the Cayley graph defines a hyperplane dual to the cube structure.
4. [MOVE:EXTREMIZE] (L2) Special cube complexes (Haglund-Wise): hyperplane pathologies forbidden; embedding in a right-angled Artin group; consequences: residual finiteness, separability of quasiconvex subgroups, linearity over $\mathbb{Z}$, and large first Betti numbers after finite cover. Why hyperplanes must be embedded, shown by an example.
5. [MOVE:ENCODE] (L2) Wise's quasiconvex hierarchy theorem and the Malnormal Special Quotient Theorem (L1); Agol's theorem that a cubulated hyperbolic group is virtually special (L2 idea: a hierarchy plus a separation argument). The virtual Haken and virtual fibering conjectures as corollaries (L2), through Bergeron-Wise's boundary criterion for cubulation (L1).
6. [MOVE:OBSTRUCT] (L1) What is left: hyperbolic groups with property (T) are not cubulated; whether all hyperbolic groups are residually finite; one-relator groups and Wise's results for those with torsion; Gromov's surface subgroup question; where $L^2$-methods (Kielak, arXiv:1809.09386; Jaikin-Zapirain and Lopez-Alvarez, arXiv:1810.12135) give virtual fibering and the Atiyah conjecture without cubes.
7. [MOVE:TRANSLATE] (L1) Dictionary between cube complexes and 3-manifolds: surfaces correspond to hyperplanes, a hierarchy to successive cutting; and the kinds of manifold this fails for (non-geometric ones, handled separately).

## Problems
**P1** [forge · prove · tags: LOCALIZE] @beat-1 — Prove that a $C'(1/6)$ presentation has a solvable word problem using Greendlinger's lemma. *Why:* the central application of small cancellation.
**P2** [wield · construct · tags: GLUE] @beat-3 — Show that the product of two figure-eights is a nonpositively curved square complex with fundamental group $F_2\times F_2$, and list its hyperplanes. *Why:* an explicit cubulation to use as reference.
**P3** [wield · prove · tags: ENCODE] @beat-4 — Show that a right-angled Artin group on a graph is the fundamental group of a nonpositively curved cube complex and identify its hyperplanes. *Why:* the target of all special embeddings.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Give the Klein bottle a nonpositively curved square structure, show it has a one-sided hyperplane and so is not special, and find a finite cover that is special. *Why:* tells which pathologies the word special removes.
**P5** [connect · explain · tags: GLUE] @beat-5 — Explain how the structure theory in S18 (a hierarchy of the Haken manifold) is mirrored by the quasiconvex hierarchy in the algebra. *Why:* ties 3-manifold topology to group theory.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A proof sketch claims all hyperbolic groups are residually finite because they are cubulated. Identify the false step. *Why:* separates open problems from known results.
**P7** [forge · prove · tags: EXTREMIZE] @beat-3 — Prove that a hyperplane in a CAT(0) cube complex separates it into exactly two components. *Why:* the fact the whole theory uses.

## Leaves the reader with
- Terms: small cancellation, quasiconvex subgroup, malnormal, CAT(0) cube complex, hyperplane, right-angled Artin group, special cube complex, cubulated group, virtually special.
- Results: Greendlinger; Sageev's construction; Haglund-Wise: special groups embed in RAAGs; Wise's hierarchy; Agol: virtual specialness of cubulated hyperbolic groups; virtual Haken and fibering.

## Removal test
D-GR loses the main geometric-group-theory result of the last 15 years and the tools around it; D-GT loses the link from hyperbolic 3-manifolds to groups.

## Builder notes
Wise's book and the Haglund-Wise paper are long; follow Sageev's PCMI notes where available for beat 3, and use Agol's paper with the appendix for beat 5. Do not claim proofs of Wise's theorem; give the structure only.
