---
id: S16
title: 'Commutative algebra II: homological methods'
kind: shared
hours: 20
requires: [T10.04, T07.11, T10.08]
destinations: [D-AC, D-AG, D-CO]
moves_used: [OBSTRUCT, INDUCT, COMPUTE, DUALIZE, DEFORM]
cast: [polynomials, cubics, projective-plane]
sources: ['Bruns and Herzog, Cohen-Macaulay Rings, revised ed., Cambridge Studies in Advanced Mathematics 39, 1998', 'Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, 1986, ch. 6-7', 'Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, GTM 150, Springer, 1995, ch. 15-21', 'Iyengar, Leuschke, Leykin, Miller, Miller, Singh and Walther, Twenty-Four Hours of Local Cohomology, Graduate Studies in Mathematics 87, AMS, 2007', 'Cox, Little and O''Shea, Ideals, Varieties, and Algorithms, 4th ed., Undergraduate Texts in Mathematics, Springer, 2015']
---
# S16 Commutative algebra II: homological methods

## Purpose
The trunk's commutative algebra (T10.03, T10.04) is ideal-theoretic: dimension, integrality,
regularity by tangent spaces. Research in commutative algebra, and much of algebraic geometry
and algebraic combinatorics, uses homological invariants instead: depth, projective dimension,
Koszul homology and local cohomology. Afterwards the reader can test whether a ring is regular,
Cohen-Macaulay or Gorenstein, compute depth and projective dimension, compute local cohomology
of simple rings, and use Gröbner bases to compute all of these in examples.

## Reader arrives knowing
- Krull dimension, height, regular local rings, completion, Artinian rings, length, flatness (L1) (T10.04).
- Noetherian rings, primary decomposition, associated primes, Hilbert basis theorem (T10.03).
- Projective and injective resolutions, Tor, Ext, long exact sequences (T07.11).
- Hilbert polynomials of projective varieties, Bezout via the Koszul sequence (T10.08).

## Narrative arc
- Hook: the twisted cubic and the rational quartic curve in $\mathbb P^3$ are both smooth rational curves, yet their coordinate rings behave differently: one is Cohen-Macaulay and the other is not. What invariant sees this?
- Turn: depth, the length of a maximal regular sequence, is homological: the first non-vanishing Ext against the residue field, or the last non-vanishing Koszul homology.
- Payoff: Auslander-Buchsbaum and Serre's homological characterization of regular rings; Cohen-Macaulay rings as the class where depth equals dimension; local cohomology as the meeting point with sheaf cohomology.

## Beats
1. [NEW] Regular sequences and depth; in a local ring all maximal $M$-regular sequences in $\mathfrak m$ have the same length, $\operatorname{depth}M=\min\{i:\operatorname{Ext}^i(k,M)\ne0\}$ (L3; kernel: induct on the sequence, using $\operatorname{Hom}(k,M/xM)$ and the long exact sequence). Depth is at most dimension.
2. [MOVE:COMPUTE] The Koszul complex $K(x_1,\dots,x_n;M)$; it resolves $R/(x)$ when $x$ is regular (L3); Koszul homology measures depth: $\operatorname{depth}=n-\max\{i:H_i\ne0\}$ (L2). Regular sequences depend on order outside the local case.
3. [MOVE:INDUCT] Minimal free resolutions over local rings; Betti numbers; the Auslander-Buchsbaum formula $\operatorname{pd}M+\operatorname{depth}M=\operatorname{depth}R$ (L3; kernel: induct on projective dimension through a syzygy and the depth lemma). Hilbert's syzygy theorem as a corollary.
4. [NEW] Serre's theorem: a Noetherian local ring is regular if and only if it has finite global dimension (L3 for "only if": the Koszul complex on a regular system of parameters resolves $k$; L2 for "if"). Corollary that was out of reach in T10.04: a localization of a regular local ring is regular.
5. [NEW] Cohen-Macaulay rings and modules: depth equals dimension; unmixedness; CM is local and stable under quotients by regular sequences and under polynomial extension. Examples and non-examples. Gorenstein rings: finite injective dimension; complete intersection implies Gorenstein implies CM. Canonical modules (L2).
6. [MOVE:OBSTRUCT] Local cohomology $H^i_{\mathfrak a}(M)$ as derived functors of $\mathfrak a$-torsion and by the Čech complex; Grothendieck's vanishing and non-vanishing: $H^i_{\mathfrak m}(M)\ne0$ exactly at $i=\operatorname{depth}M$ and $i=\dim M$, and zero outside that range (L2). Local duality (L1). Link to sheaf cohomology on $\operatorname{Proj}$ (preview for S05).
7. [MOVE:DEFORM] Hilbert functions and Hilbert-Samuel multiplicity; Gröbner bases, Buchberger's algorithm, initial ideals; the flat degeneration to the initial ideal preserves the Hilbert function, so computations reduce to monomial ideals; computing syzygies by machine (Macaulay2).

## Problems
**P1** [probe · counterexample · tags: COMPUTE] @beat-2 — In $k[x,y,z]$ show $x,\ y(1-x),\ z(1-x)$ is a regular sequence but $y(1-x),\ z(1-x),\ x$ is not. Why can this not happen in a local ring? *Why:* finds where regular sequences need the local hypothesis.
**P2** [forge · prove · tags: INDUCT] @beat-3 — Prove the Auslander-Buchsbaum formula for finitely generated modules of finite projective dimension over a Noetherian local ring. *Why:* the reader proves the central homological formula of the rung.
**P3** [wield · compute · tags: COMPUTE] @beat-5 — Compute dimension and depth of $k[x,y]/(x^2,xy)$ and of $k[s^4,s^3t,st^3,t^4]$, localized at the homogeneous maximal ideal. Show neither is Cohen-Macaulay; show $k[s^3,s^2t,st^2,t^3]$ is. *Why:* the classical non-examples, beside the twisted cubic.
**P4** [wield · classify · tags: DUALIZE] @beat-5 — Classify as regular, complete intersection, Gorenstein, Cohen-Macaulay or none: $k[x,y]/(xy)$; $k[x,y,z]/(xy,xz)$; $k[x,y,z,w]/(xz,xw,yz,yw)$; $k[x,y]/(x^2,xy,y^2)$. *Why:* separates the four conditions on small rings.
**P5** [connect · compute · tags: OBSTRUCT] @beat-6 — Compute $H^i_{\mathfrak m}(k[x,y])$ by the Čech complex on $x,y$, and match the graded pieces of $H^2_{\mathfrak m}$ with $H^1(\mathbb P^1,\mathcal O(d))$ from T10.12. *Why:* local cohomology and sheaf cohomology are one computation.
**P6** [wield · compute · tags: DEFORM] @beat-7 — Find the Hilbert-Samuel multiplicity at the origin of the node and the cusp from the cast, and the Hilbert function of $k[x,y,z]/(f)$ for $f$ of degree $d$. *Why:* multiplicity as the leading coefficient, and the cast's singularities measured.
**P7** [wield · algorithm · tags: COMPUTE] @beat-7 — Compute a Gröbner basis of the ideal of the twisted cubic in a graded reverse lexicographic order, its initial ideal, and check that both ideals have the same Hilbert function; then compute the minimal free resolution. *Why:* Buchberger by hand once, and the degeneration principle seen in action.

## Leaves the reader with
- Terms: regular sequence; depth; Koszul complex; minimal free resolution; Betti numbers; projective and global dimension; Cohen-Macaulay; Gorenstein; complete intersection; canonical module (L2); local cohomology; Hilbert-Samuel multiplicity; monomial order; Gröbner basis; initial ideal.
- Notation: $\operatorname{depth}M$, $K_\bullet(x;M)$, $\operatorname{pd}M$, $\operatorname{gldim}R$, $\beta_i$, $H^i_{\mathfrak a}(M)$, $e(R)$, $\operatorname{in}(I)$.
- Results: depth via Ext (induct along the sequence); Koszul resolves regular sequences; Auslander-Buchsbaum (induct through syzygies); Serre's regularity criterion (Koszul resolves $k$); localizations of regular rings are regular; CI implies Gorenstein implies CM; Grothendieck vanishing and non-vanishing (L2); Buchberger's criterion and flat degeneration to the initial ideal (L2).

## Removal test
D-AC loses its basic vocabulary: every field rung (homological conjectures, characteristic-$p$ methods, free resolutions) assumes depth, CM and local cohomology. D-AG loses the algebra behind Serre duality for singular varieties and behind vanishing theorems; D-CO loses the algebraic side of Stanley-Reisner theory.

## Builder notes
Bruns-Herzog ch. 1-3 for beats 1 to 5; Matsumura ch. 6-7 for compact proofs; Eisenbud for the
geometric motivation and Gröbner bases (ch. 15); Twenty-Four Hours for local cohomology. Give a
Macaulay2 transcript for P7. Pitfall: CM for graded rings should be stated for the localization
at the homogeneous maximal ideal, equivalently all localizations.
