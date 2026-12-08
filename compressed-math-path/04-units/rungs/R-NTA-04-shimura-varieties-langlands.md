---
id: R-NTA-04
title: 'Shimura varieties and the Langlands program'
kind: field
hours: 26
requires: [S10, S15, S14, R-NTA-01, R-NTA-02, R-NTA-03]
destinations: [D-NTA]
moves_used: [SYMMETRIZE, TRANSLATE, TRANSFER, ENCODE, DUALIZE]
cast: [hyperbolic-plane, matrices-2x2, cubics, torus]
sources: ['Milne, Introduction to Shimura varieties, in Harmonic Analysis, the Trace Formula and Shimura Varieties, Clay Math. Proc. 4, AMS 2005', 'Bump, Automorphic Forms and Representations, Cambridge 1997', 'Harris and Taylor, The Geometry and Cohomology of Some Simple Shimura Varieties, Annals of Math. Studies 151, Princeton 2001', 'Fargues and Scholze, Geometrization of the local Langlands correspondence, arXiv:2102.13459', 'Imai, On the geometrization of the local Langlands correspondence, arXiv:2408.16571 (survey)', 'Gaitsgory and Raskin, Proof of the geometric Langlands conjecture I, arXiv:2405.03599']
---
# R-NTA-04 Shimura varieties and the Langlands program

## Purpose
The reader meets the geometric objects that carry Galois representations of automorphic forms, states the local and global Langlands conjectures and the principle of functoriality, and can describe in a paragraph each what the Fargues-Scholze and geometric Langlands programs achieve.

## Reader arrives knowing
- Reductive groups, root data and Borel-Weil as a statement (S09, S10).
- Adelic automorphic forms for $GL_2$ and Hecke algebras (S15).
- Etale cohomology and Frobenius traces (S14).
- Abelian varieties and their moduli as a motivating family (R-NTA-01); Galois representations and modularity (R-NTA-02); the Fargues-Fontaine curve and diamonds as vocabulary (R-NTA-03).

## Narrative arc
- Hook: modular curves parametrize elliptic curves, and their cohomology carries a Galois action and a Hecke action that match (Eichler-Shimura). Replace $GL_2$ by a larger group and the same match is the heart of Langlands.
- Turn: Langlands phrases it as a dictionary between representations of a reductive group and homomorphisms into its dual. Over function fields the dictionary became a theorem; over $p$-adic fields it is becoming one by geometry on the Fargues-Fontaine curve.
- Payoff: reading the statements of the Langlands correspondences, the Kottwitz conjecture, the Fargues-Scholze construction and the proof of the geometric Langlands conjecture.

## Beats
1. [NEW] Hermitian symmetric domains (the upper half-plane and Siegel space), Shimura data $(G,X)$, the double coset space $G(\mathbb{Q})\backslash X\times G(\mathbb{A}_f)/K$; modular curves, Siegel modular varieties, Shimura curves; canonical models and reflex fields (L2 on statements).
2. [MOVE:SYMMETRIZE] Hecke correspondences as double cosets; Hecke algebras acting on cohomology; Eichler-Shimura relation $T_p=F+p\,F^{-1}$ on reduction (L2); Matsushima's formula connecting cohomology and automorphic forms (L1).
3. [NEW] The dual group and $L$-group; unramified representations and the Satake isomorphism (L2); the Langlands reciprocity conjecture, functoriality, and where each is known: $GL_n$ local (Harris-Taylor, Henniart), Arthur's endoscopic classification (L1).
4. [MOVE:TRANSLATE] The Langlands-Kottwitz method: count points of a Shimura variety modulo $p$, compare with the trace formula; stabilization (L1). The Kottwitz conjecture as a statement.
5. [TRANSFER:R10] Function fields: Drinfeld's shtukas and Lafforgue's theorem for $GL_n$ (L1); geometry as the substitute for the missing trace formula.
6. [NEW] Fargues-Scholze: the stack $\mathrm{Bun}_G$ of $G$-bundles on the Fargues-Fontaine curve; a semisimple $L$-parameter attached to each irreducible smooth representation of $G(F)$ by excursion operators; the categorical conjecture (L1-L2 on statements).
7. [NEW] Geometric Langlands: the conjecture as an equivalence between $D$-modules on $\mathrm{Bun}_G$ and sheaves on the stack of local systems on the dual group; the 2024 proof by Gaitsgory, Raskin and coauthors (L1; verify the series of papers).
8. [RETURN:reciprocity] Artin reciprocity, quadratic reciprocity and Tate's thesis as $GL_1$.

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-2 — Show $\Gamma\operatorname{diag}(1,p)\Gamma$, $\Gamma=SL_2(\mathbb{Z})$, is a disjoint union of $p+1$ single cosets, with representatives $\begin{pmatrix}1&j\\0&p\end{pmatrix}$ and $\begin{pmatrix}p&0\\0&1\end{pmatrix}$. *Why:* the Hecke operator $T_p$ as a double coset.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the genus of $X_0(11)$ and $X_0(37)$ from index, elliptic points and cusps, with answers 1 and 2. *Why:* the modular curve that carries the first elliptic curve of conductor 11.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-3 — Prove that the spherical Hecke algebra of $GL_2(\mathbb{Q}_p)$ with respect to $GL_2(\mathbb{Z}_p)$ is commutative, using transpose as an anti-involution fixing double cosets. *Why:* the Gelfand trick, and the first step to Satake.
**P4** [wield · classify · tags: DUALIZE] @beat-3 — Write the dual groups of $GL_n$, $SL_2$, $PGL_2$ and $Sp_4$. Explain how $\mathrm{Sym}^n$ arises as a representation of the dual of $GL_2$. *Why:* the dual group is how functoriality is formulated.
**P5** [wield · compute · tags: COMPUTE] @beat-2 — For $E\colon y^2+y=x^3-x^2$ count points modulo 2 and 3 and read off $a_2=-2$, $a_3=-1$, matching $\eta(z)^2\eta(11z)^2=q-2q^2-q^3+\cdots$. *Why:* modularity checked on the smallest conductor.
**P6** [connect · explain · tags: TRANSLATE] @beat-8 — Show that automorphic representations of $GL_1$ over $\mathbb{Q}$ are Hecke characters of $\mathbb{A}^\times/\mathbb{Q}^\times$ and recover Dirichlet characters. *Why:* the dictionary at its simplest.

## Leaves the reader with
- Terms: Shimura datum, canonical model, reflex field, Hecke correspondence, $L$-group, $L$-parameter, functoriality, $\mathrm{Bun}_G$.
- Results: Eichler-Shimura relation; Satake isomorphism (unramified Hecke algebra is the representation ring of the dual group); local Langlands for $GL_n$ (statement); the Fargues-Scholze parameter (statement); geometric Langlands as a theorem (statement).

## Removal test
Without it, D-NTA readers have the pieces but no map of the Langlands program: no reason for the shared automorphic and algebraic-group rungs, and no way to place a new paper in it.

## Builder notes
Follow Milne for beats 1 to 4 and Imai's survey (arXiv:2408.16571) before Fargues-Scholze for beat 6. The geometric Langlands series is by Gaitsgory-Raskin and coauthors, papers I to V on arXiv; confirm the final list and journal status at build time. Pitfall: the local Langlands correspondence for general $G$ is not a theorem; state what is known.
