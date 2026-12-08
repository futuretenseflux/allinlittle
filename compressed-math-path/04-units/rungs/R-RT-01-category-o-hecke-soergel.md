---
id: R-RT-01
title: 'Category O, Hecke algebras and Soergel bimodules'
kind: field
hours: 22
requires: [S09, S36, T05.11, T07.11]
destinations: [D-RT]
moves_used: [TRANSLATE, DUALIZE, SPLIT, SYMMETRIZE, BOUND, OBSTRUCT]
cast: [small-groups, matrices-2x2, roots-of-unity]
sources: ['Humphreys, Representations of Semisimple Lie Algebras in the BGG Category O, AMS GSM 94 (2008)', 'Bjorner and Brenti, Combinatorics of Coxeter Groups, Springer GTM 231 (2005), ch. 5 and 6', 'Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules, Springer (2020)', 'Kazhdan and Lusztig, Representations of Coxeter groups and Hecke algebras, Invent. Math. 53 (1979)', 'Elias and Williamson, The Hodge theory of Soergel bimodules, Ann. of Math. 180 (2014), arXiv:1212.0791']
---
# R-RT-01 Category O, Hecke algebras and Soergel bimodules

## Purpose
The reader meets the central computable object of modern representation theory, the Kazhdan-Lusztig polynomial, from three sides: as a multiplicity in a category of Lie algebra modules, as a coefficient in a Hecke algebra, and as the size of a graded bimodule. Afterwards the reader can compute small cases by hand, state the Kazhdan-Lusztig conjecture and its algebraic proof by Soergel's method, and read the papers on positivity and on characteristic $p$.

## Reader arrives knowing
- Verma modules, highest weights and the Weyl character formula for a semisimple $\mathfrak g$ (S09).
- Hopf algebras and $U_q(\mathfrak{sl}_2)$ at the level of S36; braid group actions on tensor powers.
- Group algebras, semisimplicity and projective modules over finite-dimensional algebras (T05.11).
- Derived functors, Ext and projective resolutions (T07.11).
- Coxeter and Weyl groups as reflection groups (T08.05), and the cast member `small-groups` ($S_3$, $S_4$).

## Narrative arc
- Hook: how many times does each simple module occur inside a Verma module of $\mathfrak{sl}_3$? A table of small integers appears, and the same table turns up in Schubert varieties and in $S_n$.
- Turn: define the numbers inside the Hecke algebra, as a bar-invariant basis with triangular, degree-bounded coefficients; then show they are dimensions of pieces of a bimodule over a polynomial ring.
- Payoff: positivity of the coefficients becomes a Hodge-theoretic statement (hard Lefschetz), proved for every Coxeter group.
- Cliffhanger: in characteristic $p$ the numbers change with $p$, and the changes are large.

## Beats
1. [NEW] The BGG category $\mathcal O$ for $\mathfrak{sl}_2$ in full and for $\mathfrak{sl}_3$ by example: Verma modules, simples, the dot action of the Weyl group, blocks, projective covers, BGG reciprocity (L2 in general, L3 for $\mathfrak{sl}_2$). Kernel: projectives have Verma flags, and the flag multiplicities equal composition multiplicities of Verma modules.
2. [MOVE:TRANSLATE] The Hecke algebra $H(W)$ of a Coxeter group, a $q$-deformation of the group algebra, and the Kazhdan-Lusztig basis $C'_w$ with the polynomials $P_{y,w}$. Delta from the group algebra: the bar involution, which exists only after deforming. Kernel: $C'_w$ is the unique bar-invariant element of $q^{-\ell(w)/2}\sum_y \mathbb{Z}[q]\,T_y$ with leading coefficient 1 and $\deg P_{y,w}\le(\ell(w)-\ell(y)-1)/2$ for $y<w$. Compute for $S_3$ and $S_4$ (L3).
3. [NEW] The Kazhdan-Lusztig conjecture: $[M(w\cdot 0):L(y\cdot 0)]$ is read off $P_{y,w}(1)$, up to inversion; translation and wall-crossing functors as the representation-theoretic images of multiplication by $C'_s$ (L2). The two geometric proofs are named here and taken up in R-RT-02.
4. [MOVE:DUALIZE] Soergel's route: the functor $\mathbb V$ from $\mathcal O_0$ to modules over the coinvariant algebra, the Struktursatz and Endomorphismensatz stated, and the resulting reduction of $\mathcal O_0$ to Soergel bimodules over $R=\operatorname{Sym}(\mathfrak h^*)$. Define $B_s=R\otimes_{R^s}R(1)$, Bott-Samelson bimodules, and the indecomposables $B_w$ (L2).
5. [MOVE:SPLIT] The decomposition of Bott-Samelson bimodules into indecomposables mirrors multiplication in the Hecke algebra: $B_sB_s\cong B_s(1)\oplus B_s(-1)$ and $B_sB_tB_s\cong B_{sts}\oplus B_s$ in $S_3$. The character map identifies the split Grothendieck group with $H(W)$ and $B_w$ with $C'_w$ (Soergel's conjecture).
6. [MOVE:BOUND] Elias-Williamson: Soergel's conjecture for all Coxeter groups through Hodge theory of bimodules, hard Lefschetz and the Hodge-Riemann relations (L2: statement and the shape of the induction on rank); positivity of $P_{y,w}$ and monotonicity as corollaries. The diagrammatic Soergel calculus as a presentation by generators and relations (L1).
7. [MOVE:OBSTRUCT] Characteristic $p$: simple modules $L(\lambda)$ of a reductive group over $\overline{\mathbb F}_p$, the Steinberg tensor product theorem, Lusztig's conjecture for $p\ge h$ and Williamson's counterexamples (torsion explosion), the $p$-canonical basis and the Riche-Williamson tilting character formula (L1). The failure is itself the object to compute.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-2 — Verify the existence and uniqueness of $C'_s=q^{-1/2}(T_s+1)$ in rank one, then find $C'_sC'_tC'_s$ in $H(S_3)$ and express it in the $C'$ basis. *Why:* the first hand-made instance of a structure constant, reused in beat 5.
**P2** [wield · compute · tags: TRANSLATE] @beat-2 — Compute every $P_{y,w}$ for $S_4$ and show that exactly two $w$ give a polynomial other than 1, namely $3412$ and $4231$, each with $P=1+q$ on a lower interval. *Why:* the smallest case where the answer is not trivial.
**P3** [forge · prove · tags: DUALIZE] @beat-1 — For $\mathfrak{sl}_2$, write the projective cover of the simple $L(-2)$ as an extension of two Verma modules and check BGG reciprocity. *Why:* the reciprocity statement in the one case small enough to see whole.
**P4** [wield · compute · tags: SPLIT] @beat-5 — Show $B_s\otimes_RB_s\cong B_s(1)\oplus B_s(-1)$ and $B_s\otimes_R B_t\otimes_R B_s\cong B_{sts}\oplus B_s$ for $S_3$ by computing graded ranks. *Why:* this is the categorified Hecke relation; it makes beat 2 visible as a module statement.
**P5** [probe · explain · tags: BOUND] @beat-6 — State what hard Lefschetz says for a Bott-Samelson bimodule and explain why it would force the coefficients of $P_{y,w}$ to be nonnegative. *Why:* connects positivity to a $\mathfrak{sl}_2$-action, the trunk's weight argument.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-7 — Explain in your own words why a bound of the form "Lusztig's formula holds for $p\ge h$" is a statement about all $p$ at once, and what a family of counterexamples with $p$ growing exponentially in the rank rules out. *Why:* separates what the conjecture asserted from what torsion in Soergel bimodules shows.

## Leaves the reader with
- Terms: category $\mathcal O$, dot action, BGG reciprocity, translation and wall-crossing functors, Hecke algebra, Kazhdan-Lusztig basis and polynomials, Soergel bimodule, Bott-Samelson bimodule, $p$-canonical basis, tilting module.
- Results: the Kazhdan-Lusztig conjecture (multiplicities in $\mathcal O_0$ are values of $P_{y,w}$ at 1); Soergel's conjecture and positivity for all Coxeter groups (Elias-Williamson, 2014); Williamson's torsion explosion (2017) kills any uniform polynomial bound on the characteristic for Lusztig's conjecture.

## Removal test
Without it R-RT-02 has no algebraic target for its proofs, and the Soergel-bimodule and $p$-canonical literature, the center of the field's last fifteen years, cannot be read.

## Builder notes
Humphreys for beat 1, Bjorner-Brenti for beat 2, Elias-Makisumi-Thiel-Williamson for beats 4 to 6 (stop at hard Lefschetz). Texts differ on the normalization of $T_s$ (here $(T_s-q)(T_s+1)=0$) and on the inversion in the Kazhdan-Lusztig conjecture; fix one. Do not prove the Elias-Williamson theorem. For beat 7 use the introduction of Williamson, Schubert calculus and torsion explosion (arXiv:1309.5055), and recheck the status of the $p$-canonical conjectures.
