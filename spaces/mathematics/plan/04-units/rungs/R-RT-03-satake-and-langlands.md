---
id: R-RT-03
title: 'The affine Grassmannian, geometric Satake and the Langlands programs'
kind: field
hours: 24
requires: [S10, S09, S36, R-RT-02, T10.02, T10.09]
destinations: [D-RT]
moves_used: [TRANSFER, TRANSLATE, DUALIZE, CHARACTERIZE, LOCALIZE, COMPUTE]
cast: [padics, circle, matrices-2x2, roots-of-unity]
sources: ['Zhu, An introduction to affine Grassmannians and the geometric Satake equivalence, arXiv:1603.05593 (2016)', 'Mirkovic and Vilonen, Geometric Langlands duality and representations of algebraic groups over commutative rings, Ann. of Math. 166 (2007)', 'Gross, On the Satake isomorphism, in Galois Representations in Arithmetic Algebraic Geometry, LMS Lecture Notes 254 (1998)', 'Frenkel, Lectures on the Langlands Program and Conformal Field Theory, arXiv:hep-th/0512172', 'Fargues and Scholze, Geometrization of the local Langlands correspondence, arXiv:2102.13459 (2021)']
---
# R-RT-03 The affine Grassmannian, geometric Satake and the Langlands programs

## Purpose
The reader meets the dual group as a theorem rather than a definition, and learns the three forms of the Langlands correspondence (arithmetic, geometric, and Fargues-Scholze) well enough to read the statements and the introductions of the current papers. This is where representation theory joins number theory and mathematical physics.

## Reader arrives knowing
- Perverse sheaves, $IC$ sheaves and the sheaf-function dictionary (R-RT-02).
- Reductive groups, root data, and the Weil group and Galois representations of a local field at the level of T10.06 (S10, T10.02).
- Curves over a field and function fields as the analog of number fields, Rosetta stone R10 (T10.09).
- Highest weights and the representation ring of a reductive group (S09).

## Narrative arc
- Hook: a Hecke algebra of a $p$-adic group is, after a change of variables, the representation ring of a different group. Why?
- Turn: replace $\mathbb Q_p$ by $\mathbb C((t))$. The $p$-adic double cosets become orbits on an infinite-dimensional variety, and counting points becomes taking stalks of perverse sheaves.
- Payoff: the category of perverse sheaves on the affine Grassmannian is the category of representations of the dual group, as tensor categories (Mirkovic-Vilonen).
- Cliffhanger: the same pattern, applied to the moduli of bundles on a curve, is the geometric Langlands conjecture. It was proved in 2024, and the local arithmetic version is now a statement about sheaves on a moduli stack of bundles on the Fargues-Fontaine curve.

## Beats
1. [MOVE:TRANSFER] The dictionary R9 and R10: local fields $\mathbb Q_p$ and $\mathbb F_q((t))$. Smooth representations of $G(F)$, parahoric and spherical vectors, the spherical Hecke algebra $\mathcal H(G(F),G(\mathcal O))$ and the Satake isomorphism with $R(\hat G)$ (L2: statement and the case $GL_2$ proved; L3: the Cartan decomposition). The dual group $\hat G$ by exchanging roots and coroots. Delta: no geometry yet, only functions.
2. [NEW] The loop group $G(\mathbb C((t)))$, the affine Grassmannian $\mathrm{Gr}_G=G(\mathbb C((t)))/G(\mathbb C[[t]])$ as an ind-scheme, orbits $\mathrm{Gr}^\lambda$ indexed by dominant coweights, closures and dimensions $\langle2\rho,\lambda\rangle$ (L2). $\mathrm{Gr}_{GL_2}$ and $\mathrm{Gr}_{PGL_2}$ drawn by lattices (cast `circle` for loops, `matrices-2x2`).
3. [MOVE:CHARACTERIZE] Geometric Satake: convolution of spherical perverse sheaves and its commutativity constraint by fusion; the fiber functor $H^*$ and Tannakian reconstruction give $\mathrm{Perv}_{G(\mathcal O)}(\mathrm{Gr}_G)\simeq\mathrm{Rep}(\hat G)$ (statement and the roles of semi-smallness and MV cycles; L2). Kernel: a rigid tensor category with an exact faithful fiber functor is representations of a group.
4. [MOVE:COMPUTE] Stalks of $IC_\lambda$ recover Lusztig's $q$-analog of weight multiplicity; $\mathrm{Gr}$ for $SL_2$ computed by hand (L3 for $SL_2$ and $PGL_2$). Coulomb branches as spectra of equivariant homology of $\mathrm{Gr}$-type spaces (Braverman-Finkelberg-Nakajima; L1).
5. [NEW] Local Langlands for $GL_n$: Weil-Deligne parameters, Bernstein-Zelevinsky classification of irreducible smooth representations by segments (L1), and the statement of the correspondence (Harris-Taylor, Henniart; L1). What the Satake isomorphism says on the unramified part (L2).
6. [MOVE:LOCALIZE] The moduli stack $\mathrm{Bun}_G$ of $G$-bundles on a smooth projective curve and uniformization by $\mathrm{Gr}_G$ (L2). Hecke operators as convolution with Satake sheaves; Hecke eigensheaves; the geometric Langlands conjecture in its categorical form, $D(\mathrm{Bun}_G)$ versus ind-coherent sheaves with nilpotent singular support on $\mathrm{LocSys}_{\hat G}$ (Arinkin-Gaitsgory); the 2024 proof by Gaitsgory, Raskin and coauthors and what each of the five papers does (L1).
7. [NEW] Fargues-Scholze: the Fargues-Fontaine curve, $\mathrm{Bun}_G$ for a $p$-adic group, and the semisimple local Langlands correspondence as a categorical statement (L1); relative Langlands duality (Ben-Zvi, Sakellaridis, Venkatesh, 2024) as the next level of generality (L1).

## Problems
**P1** [forge · prove · tags: TRANSFER] @beat-1 — Prove the Cartan decomposition $GL_2(F)=\bigsqcup_{a\ge b}K\,\mathrm{diag}(\varpi^a,\varpi^b)K$ and show that $\mathcal H(GL_2(F),GL_2(\mathcal O))$ is a ring of the form $\mathbb C[T_1,T_2^{\pm1}]$ and identify it with $R(GL_2)$. *Why:* the arithmetic seed of the whole rung.
**P2** [wield · compute · tags: COMPUTE] @beat-2 — Describe $\mathrm{Gr}_{PGL_2}$ as lattices up to scaling, find the dimensions of $\mathrm{Gr}^\lambda$, and draw the closure order. *Why:* makes the orbit structure concrete before any sheaf is taken.
**P3** [forge · compute · tags: CHARACTERIZE] @beat-3 — For $G=SL_2$, so $\hat G=PGL_2$, show $H^*(IC_{\alpha^\vee})$ has total dimension 3 and the convolution square has total dimension 9, and that it splits into three simple perverse sheaves with total dimensions $5,3,1$. *Why:* geometric Satake in the one case that can be done by hand, matching $V_2\otimes V_2=V_4\oplus V_2\oplus V_0$.
**P4** [wield · compute · tags: COMPUTE] @beat-4 — Show the closure of $\mathrm{Gr}^{\alpha^\vee}$ for $SL_2$ is rationally smooth, so the stalk of $IC_{\alpha^\vee}$ at the base point is one-dimensional, and match this with the zero-weight multiplicity of the adjoint representation. *Why:* connects geometric Satake to the Hecke polynomials of R-RT-01.
**P5** [connect · explain · tags: DUALIZE] @beat-3 — Explain why exchanging roots and coroots cannot be avoided: show $SO_{2n+1}$ and $Sp_{2n}$ have swapped dual groups, and say what that does to the minuscule weights. *Why:* the dual group is forced by the theorem, not chosen.
**P6** [probe · critique · tags: TRANSFER] @beat-6 — A claimed proof of geometric Langlands treats $\mathrm{Bun}_G$ as a smooth variety with only constant sheaves. List three ways $\mathrm{Bun}_G$ differs from a variety and say which one forces nilpotent singular support. *Why:* trains reading of the statement.

## Leaves the reader with
- Terms: spherical Hecke algebra, dual group, loop group, affine Grassmannian, MV cycle, Tannakian category, Hecke eigensheaf, $\mathrm{Bun}_G$, Weil-Deligne representation, Fargues-Fontaine curve.
- Results: the Satake isomorphism; geometric Satake (Mirkovic-Vilonen, 2007); the shape of the geometric Langlands theorem (2024); the shape of the Fargues-Scholze conjecture.

## Removal test
Without it the dual group stays a formal device. The reader cannot read Langlands-type statements in D-NTA, D-AG, D-MP or in representation theory itself.

## Builder notes
Follow Gross and Zhu for beats 1 to 4, Frenkel for beat 6, and only the introductions of the 2024 and Fargues-Scholze papers for beats 6 and 7. Check at build time that the five papers on geometric Langlands (arXiv:2405.03599, 2405.03648, 2409.07051, 2409.08670, 2409.09856) are still correctly described, and whether refereed versions exist.
