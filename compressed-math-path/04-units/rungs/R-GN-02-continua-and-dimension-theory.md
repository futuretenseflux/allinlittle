---
id: R-GN-02
title: 'Continua and dimension theory'
kind: field
hours: 22
requires: [T07.07, T07.08]
destinations: [D-GN]
moves_used: [COMPACTIFY, CHARACTERIZE, OBSTRUCT, DEFORM, EXTREMIZE, APPROXIMATE]
cast: [circle, cantor-set, monsters, padics]
sources: ['Nadler, Continuum Theory: An Introduction, Marcel Dekker, 1992', 'Hurewicz and Wallman, Dimension Theory, Princeton University Press, 1941', 'Engelking, Theory of Dimensions, Finite and Infinite, Heldermann, 1995', 'Hoehn and Oversteegen, A complete classification of homogeneous plane continua, arXiv:1409.6324', 'Hoehn and Oversteegen, A complete classification of hereditarily equivalent plane continua, arXiv:1812.08846', 'Boronski, Cinc and Oprocha, Beyond 0 and infinity: a solution to the Barge entropy conjecture, arXiv:2105.11133', 'Ammerlaan, Anusic and Hoehn, The Nadler-Quinn problem on accessible points of arc-like continua, arXiv:2407.09677', 'Pearl, Problems from Topology Proceedings, arXiv:math/0312456']
---
# R-GN-02 Continua and dimension theory

## Purpose
A continuum is a compact connected metric space. Continuum theory studies their shapes: arcs, circles, the pseudo-arc, solenoids. Dimension theory asks what dimension means for a wild space. The reader leaves able to work with inverse limits and chain covers, to state the classification of homogeneous plane continua, and to read current papers on continua and their maps.

## Reader arrives knowing
- Compactness, connectedness, product and quotient topologies, Baire category (T07.07, T04.03).
- The fundamental group and covering maps; the Brouwer fixed point theorem proved by no-retraction (T07.03, T07.08).
- The Cantor set as $\{0,1\}^{\mathbb{N}}$ and as $\mathbb{Z}_2$ (cast, T04.03).
- Inverse limits as first seen in the $p$-adic integers and the Cantor set (T04.02, cast).

## Narrative arc
- Hook: draw a continuum that has no arcs in it, no subcontinuum that decomposes, and looks the same at every point. It exists and it is unique: the pseudo-arc.
- Turn: generic constructions by Baire category and crooked chain covers produce it; characterization theorems say what makes it special.
- Payoff: a complete classification of homogeneous plane continua, and the current problems on maps and embeddings of arc-like continua.

## Beats
1. [NEW] Continua: arc, circle, the closed topologist's sine curve, the Knaster continuum. Composants; decomposable and indecomposable continua; an indecomposable continuum has uncountably many pairwise disjoint dense composants (L3 with Baire category). Kernel: each composant is a countable union of nowhere dense proper subcontinua, so by Baire countably many composants cannot fill the continuum.
2. [MOVE:COMPACTIFY] Inverse limits $\varprojlim(X_n,f_n)$ of compacta; the dyadic solenoid as a limit of circles under doubling; arc-like continua as limits of arcs, and the Knaster continuum as the limit of the tent map (L3 on the construction). Chain covers and the notion of a chainable continuum.
3. [MOVE:CHARACTERIZE] The pseudo-arc: hereditarily indecomposable chainable continuum; its existence by a Baire category argument in the space of crooked maps (L2); Bing's theorems that it is homogeneous and unique among hereditarily indecomposable chainable continua (L1-L2) [from memory]. Hoehn-Oversteegen: a non-degenerate homogeneous plane continuum is the circle, the pseudo-arc or the circle of pseudo-arcs (arXiv:1409.6324); the proof goes through the characterization "hereditarily indecomposable with span zero" (L1). The companion result that the arc and the pseudo-arc are the only hereditarily equivalent plane continua (arXiv:1812.08846).
4. [NEW] Dimension: small inductive, large inductive and covering dimension; coincidence for separable metric spaces (L2); the Lebesgue covering theorem $\dim[0,1]^n=n$ via Sperner or Brouwer (L3); Brouwer's characterization of the Cantor set as the compact perfect zero-dimensional metric space (L3); embedding of separable metric $n$-spaces in $\mathbb{R}^{2n+1}$ by genericity (L2).
5. [RETURN:brouwer] Fixed points: the fixed point property for the arc and disc; failure for circle-like continua; a hereditarily indecomposable tree-like continuum without the fixed point property (Minc, arXiv:math/9806092) (L1); whether every non-separating plane continuum has it is a long-standing problem [from memory]. Kernel: Brouwer's theorem is the case of the disc, and the Lebesgue covering lemma is its combinatorial form.
6. [NEW] Cohomological dimension and Cech cohomology: Alexandroff's theorem characterizing $\dim X\le n$ by extension of maps to $S^n$ (L2); cohomological dimension and Alexandroff's problem about infinite-dimensional compacta of finite cohomological dimension, solved by Dranishnikov in 1988 [unverified here]. Shape theory as the homotopy theory of wild compacta (L1).
7. [MOVE:DEFORM] Maps of continua: Barge's entropy conjecture, proved by Boronski, Cinc and Oprocha: for every $r\in[0,\infty]$ some homeomorphism of the pseudo-arc has entropy $r$ (arXiv:2105.11133) (L1). The Nadler-Quinn problem: Ammerlaan, Anusic and Hoehn show every point of an arc-like continuum is accessible in some plane embedding (arXiv:2407.09677) (L1).

## Problems
**P1** [discover · counterexample · tags: TOP-T-005] @beat-1 — Show the closed topologist's sine curve is a continuum that is not path connected and not locally connected, and find all its subcontinua. *Why:* creates the need for composants and for notions beyond path connectivity.
**P2** [forge · prove · tags: TOP-T-003] @beat-1 — In an indecomposable continuum prove that each composant is dense and that distinct composants are disjoint; use Baire to show there are uncountably many. *Why:* the structure theorem every later example is checked against.
**P3** [wield · construct · tags: COMPACTIFY] @beat-2 — Construct the dyadic solenoid as $\varprojlim(S^1,z\mapsto z^2)$ and as $(\mathbb{R}\times\mathbb{Z}_2)/\{(n,-n)\}$. Show it is a compact connected abelian group that is not path connected. *Why:* the cast's circle and 2-adic integers meet in the first nontrivial inverse limit.
**P4** [forge · prove · tags: TOP-T-013, EXTREMIZE] @beat-4 — Prove $\dim[0,1]^2\ge2$ from Brouwer's fixed point theorem: show any fine open cover of the square has a point lying in three members. *Why:* the keystone returns as the proof that the plane is not one-dimensional.
**P5** [forge · prove · tags: CHARACTERIZE, TOP-T-006] @beat-4 — Prove that a nonempty compact metric space that is perfect and has a base of clopen sets is homeomorphic to the Cantor set. *Why:* a characterization that makes the Cantor set a universal zero-dimensional object.
**P6** [probe · explain · tags: OBSTRUCT] @beat-3 — Show the arc is not homogeneous and, using planarity, explain why the torus is not on the Hoehn-Oversteegen list although it is homogeneous. *Why:* seeing what each word of the classification theorem excludes.

## Leaves the reader with
- Terms: continuum, composant, indecomposable, hereditarily indecomposable, inverse limit, chainable, arc-like, tree-like, pseudo-arc, solenoid, span, covering dimension, cohomological dimension, accessible point.
- Results: composants of an indecomposable continuum (Baire); the Lebesgue covering theorem (Brouwer); Brouwer's characterization of the Cantor set (back-and-forth on clopen partitions); the Hoehn-Oversteegen classification (statement and strategy).

## Removal test
D-GN loses continuum theory, its classification theorems and its current problems; D-DS loses the pseudo-arc and solenoids as dynamical examples; D-AT loses shape-theoretic examples.

## Builder notes
Follow Nadler for beats 1 to 3, Hurewicz-Wallman and Engelking for beats 4 and 6, and the cited papers for 3, 5 and 7. Check Pearl's problem list for the status of the fixed point problem for non-separating plane continua and of Lewis's question. Pitfall: hereditarily indecomposable, indecomposable and "decomposable but not locally connected" are easily confused; draw the examples.
