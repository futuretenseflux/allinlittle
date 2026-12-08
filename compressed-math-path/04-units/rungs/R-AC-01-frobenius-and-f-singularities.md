---
id: R-AC-01
title: 'Frobenius, tight closure and F-singularities'
kind: field
hours: 22
requires: [S16]
destinations: [D-AC]
moves_used: [LINEARIZE, SPLIT, BOUND, DEFORM, TRANSFER, COMPLETE]
cast: [finite-fields, polynomials, cubics]
sources: ['Ma and Polstra, F-singularities: a commutative algebra approach (book draft), www.math.purdue.edu/~ma326/F-singularitiesBook.pdf', 'Huneke, Tight Closure and Its Applications, CBMS Regional Conf. Ser. 88, AMS, 1996', 'Schwede and Tucker, A survey of test ideals, arXiv:1104.2000', 'Bruns and Herzog, Cohen-Macaulay Rings, rev. ed., Cambridge University Press, 1998', 'Brion and Kumar, Frobenius Splitting Methods in Geometry and Representation Theory, Progress in Math. 231, Birkhauser, 2005', 'Hochster and Huneke, Infinite integral extensions and big Cohen-Macaulay algebras, Ann. of Math. 135 (1992)']
---
# R-AC-01 Frobenius, tight closure and F-singularities

## Purpose
The reader learns the characteristic-$p$ toolkit: Frobenius as a probe of singularities, tight closure and test ideals, and the absolute integral closure $R^+$ as a source of big Cohen-Macaulay algebras. Afterwards the reader can read papers on F-purity, F-regularity, F-signature and Hilbert-Kunz multiplicity, and can follow how these notions are transported to characteristic zero and to mixed characteristic (R-AC-02, R-AC-04).

## Reader arrives knowing
- Depth, Cohen-Macaulay rings, regular sequences, Koszul complexes, local cohomology as defined in S16.
- Regular local rings, completion, the Krull dimension theory of T10.04.
- Finite fields and perfect fields, the Frobenius map $x\mapsto x^p$ as a ring homomorphism in characteristic $p$ (T05.04, T05.06).
- Flatness and Tor (T07.11).

## Narrative arc
- Hook: in characteristic $p$ the $p$-th power map is a ring endomorphism. Does it make $R$ a free module over itself? Kunz: exactly when $R$ is regular. Singularity is a failure of Frobenius to be flat.
- Turn: measure the failure. Ask whether $R\to F_*R$ splits (F-purity), whether every such map splits after twisting (F-regularity), whether tight closure of ideals is trivial. Each is a weakening of regularity, with a geometric meaning in characteristic $0$.
- Payoff: Fedder's criterion for hypersurfaces; F-regular rings are strongly F-regular, Cohen-Macaulay and normal; the F-signature and Hilbert-Kunz multiplicity as numerical invariants; $R^+$ is a big Cohen-Macaulay algebra in characteristic $p$ (Hochster-Huneke), the tool for R-AC-02.
- Cliffhanger: tight closure and test ideals look like multiplier ideals (R-AC-04), but no Frobenius exists in characteristic $0$.

## Beats
1. [MOVE:LINEARIZE] Frobenius functor, $F_*R$, F-finite rings; Kunz's theorem: $R$ is regular iff $F$ is flat (L3). Kernel: if Frobenius is flat, the residue field has finite projective dimension, and Serre's criterion then gives regularity [check Kunz's argument against Ma-Polstra at build time].
2. [MOVE:SPLIT] F-pure and F-split rings; Fedder's criterion for $S/I$ with $S$ regular ($F$-pure iff $(I^{[p]}:I)\not\subseteq\mathfrak m^{[p]}$) (L3); examples: cusp, node, cones over elliptic curves, Stanley-Reisner rings; F-injectivity (L2).
3. [NEW] F-regular, F-rational and F-injective rings and the implications among them; F-regular rings are normal and Cohen-Macaulay (L2); the deformation problem for F-regularity (L1); F-rational rings and rational singularities in characteristic $0$ (L1).
4. [NEW] Tight closure: definition via Frobenius and a test element, colon capturing, Briancon-Skoda (L2); test ideals; $\tau(R)$ as the smallest ideal that behaves like the multiplier ideal. The delta from integral closure: tight closure tests a power of Frobenius.
5. [MOVE:BOUND] Numerical invariants: Hilbert-Kunz multiplicity and its existence (Monsky, statement), F-signature and its characterization of F-regularity (statement, L2); behavior under regular and finite maps. Kernel: both invariants measure how fast the free summands of $F^e_*R$ grow.
6. [MOVE:COMPLETE] The absolute integral closure $R^+$ and the theorem of Hochster-Huneke that $R^+$ is a big Cohen-Macaulay algebra for an excellent local domain of characteristic $p$ (statement, L2; the proof combines colon capturing with the equality of tight closure and plus closure for parameter ideals, due to Smith). Consequences: the direct summand, monomial and canonical element conjectures in characteristic $p$.
7. [NEW] Global side (L1): Frobenius splittings of flag varieties and Schubert varieties (Mehta-Ramanathan); vanishing theorems from splittings; $F$-singularities of the projective cone.

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Prove Kunz's theorem for a regular local ring $R=k[[x_1,\dots,x_d]]$ over a perfect field of characteristic $p$ by showing that $F_*R$ is free over $R$ of rank $p^d$, and show the converse in dimension one. *Why:* the reader forges the equivalence on which the rung stands.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Use Fedder's criterion to decide for which primes $p$ the cusp $y^2=x^3$, the node $xy=0$, and the cone $x^3+y^3+z^3=0$ are F-pure. *Why:* the supersingular versus ordinary dichotomy for an elliptic curve shows up in $p\bmod3$.
**P3** [probe · counterexample · tags: SPLIT] @beat-3 — Show that F-pure rings need not be F-regular, using a cone over an elliptic curve, and find an F-regular ring that is not regular. *Why:* places the three notions at distinct levels.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Prove that in a regular ring all ideals are tightly closed. Then in $k[x,y,z]/(x^3+y^3+z^3)$ with $p\ne3$ show $z^2\in(x,y)^*$ although $z^2\notin(x,y)$ (the classical example; the hint ladder supplies the test element and the degree argument). *Why:* the first nontrivial computation of tight closure.
**P5** [wield · compute · tags: BOUND] @beat-5 — Compute the F-signature of $k[x,y]^{G}$ for $G=\mathbb{Z}/2$ acting by $-1$ and compare with $1/|G|$. *Why:* shows the invariant detecting the order of the finite group in a quotient singularity.
**P6** [connect · explain · tags: TRANSFER] @beat-6 — State the Hochster-Huneke theorem. Explain why a big Cohen-Macaulay module over a regular local ring is flat, and deduce that $R^+$ is flat over a regular local ring $R$ of characteristic $p$. *Why:* sets up the use of $R^+$ in R-AC-02.

## Leaves the reader with
- Terms: Frobenius functor; F-finite; F-pure, F-split; F-regular, F-rational, F-injective; tight closure; test element, test ideal; Hilbert-Kunz multiplicity; F-signature; absolute integral closure $R^+$; big Cohen-Macaulay algebra.
- Results: Kunz (regular iff Frobenius flat); Fedder's criterion; implications among F-singularities; Briancon-Skoda via tight closure (statement); $R^+$ is big CM in characteristic $p$ (statement and idea).
- Moves: LINEARIZE through $F_*$; BOUND by numerical invariants; COMPLETE as passage to $R^+$.

## Removal test
Without it D-AC loses its entire characteristic-$p$ strand, and R-AC-02 and R-AC-04 cannot start. D-AG readers on the minimal model program in positive characteristic and on Frobenius splittings lose the commutative-algebra side.

## Builder notes
Ma-Polstra's book is the primary text (it is a draft; check the current version). Use Huneke for the classical tight-closure picture and Schwede-Tucker for test ideals. Pitfalls: F-finiteness assumptions differ between sources, and the reduction of strongly F-regular versus weakly F-regular must be stated explicitly. Check at build time the status of the deformation of F-regularity (long open for weak F-regularity, known for strong F-regularity with extra hypotheses).
