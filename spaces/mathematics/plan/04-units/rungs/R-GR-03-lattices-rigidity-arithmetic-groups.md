---
id: R-GR-03
title: 'Lattices, rigidity and arithmetic groups'
kind: field
hours: 24
requires: [S10, S19, T08.04]
destinations: [D-GR, D-DS]
moves_used: [SYMMETRIZE, DEFORM, LOCALIZE, COMPLETE, OBSTRUCT, TRANSLATE]
cast: [matrices-2x2, hyperbolic-plane, padics]
sources: ['Margulis, Discrete Subgroups of Semisimple Lie Groups, Springer, 1991', 'Bekka, de la Harpe and Valette, Kazhdan''s Property (T), Cambridge University Press, 2008', 'Witte Morris, Introduction to Arithmetic Groups, Deductive Press, 2015', 'Zimmer, Ergodic Theory and Semisimple Groups, Birkhauser, 1984', 'Fisher, Recent progress in the Zimmer program, arXiv:1711.07089', 'Brown, Fisher and Hurtado, Zimmer''s conjecture: subexponential growth, measure rigidity and strong property (T), arXiv:1608.04995', 'Caprace, Finite and infinite quotients of discrete and indiscrete groups, arXiv:1709.05949']
---
# R-GR-03 Lattices, rigidity and arithmetic groups

## Purpose
The reader learns what a lattice is, why higher-rank lattices are rigid, and how property (T), superrigidity and the congruence subgroup property fit. After it the reader can read papers on the Zimmer program, on expansion and on actions of $SL_n(\mathbb{Z})$, and can say where lattice theory touches hyperbolic 3-manifolds, ergodic theory and profinite groups.

## Reader arrives knowing
- Algebraic groups, arithmetic subgroups, parabolic subgroups (S10).
- Boundary of a hyperbolic space, Bass-Serre trees, amenability (S19).
- Haar measure and homogeneous spaces $G/H$, Lie algebras (T08.04, T06.08).
- $p$-adic numbers (T04.02, T10.02).

## Narrative arc
- Hook: $SL_n(\mathbb{Z})$ is a discrete subgroup of $SL_n(\mathbb{R})$ with a quotient of finite volume. For $n=2$ the group is nearly free; for $n\ge3$ nothing like that is possible.
- Turn: Margulis showed lattices in higher-rank groups are arithmetic, have no non-obvious normal subgroups, and satisfy superrigidity: every homomorphism to an algebraic group extends.
- Payoff: property (T), a representation-theoretic fixed-point property, explains rigidity, gives expanders and underlies the 2016 to 2021 proofs of Zimmer's conjecture.
- Cliffhanger: lattices in rank one (hyperbolic space) are flexible, with non-arithmetic ones and surface groups; so is the profinite world, where Aut($F_n$) now has property (T).

## Beats
1. [NEW] (L3) Lattices: definition via Haar measure and covolume, unimodularity; $SL_2(\mathbb{Z})$ in $SL_2(\mathbb{R})$ through its fundamental domain in $\mathbb{H}$; Mahler compactness and reduction theory (L2); Borel-Harish-Chandra: arithmetic groups are lattices (statement); Margulis arithmeticity (statement).
2. [MOVE:DEFORM] (L2) Rigidity in the order of strength: Weil local rigidity ($H^1(\Gamma,\mathfrak g)=0$ implies no deformation), Mostow rigidity (recalled from S18, with the boundary-map proof idea), Margulis superrigidity and normal subgroup theorem (statements, with the amenability and ergodicity ingredients as the two halves).
3. [MOVE:SYMMETRIZE] (L2) Property (T): definition by fixed vectors, Kazhdan's theorem for $SL_n(\mathbb{Z})$, $n\ge3$ (proof in detail for $n\ge3$ via relative property and bounded generation, L2); consequences: finite abelianization, expanders, finite generation. Aut($F_n$) has property (T) for $n\ge5$ (Kaluba-Kielak-Nowak, arXiv:1812.03456; computer-assisted) as a frontier statement (L1).
4. [MOVE:COMPLETE] (L2) The congruence subgroup property: profinite completion of an arithmetic group versus the congruence completion; $SL_n(\mathbb{Z})$ for $n\ge3$ has it (Bass-Milnor-Serre; statement) and $SL_2(\mathbb{Z})$ fails it because it is virtually free (proof). Kernel: virtually free groups have uncountably many finite-index subgroups indexed by a free quotient.
5. [MOVE:LOCALIZE] (L2) $S$-arithmetic groups and Bruhat-Tits trees: lattices in $SL_2(\mathbb{Q}_p)$; Burger-Mozes construction of simple lattices in products of trees (statement; see Caprace); Gromov-Piatetski-Shapiro non-arithmetic hyperbolic manifolds by interbreeding.
6. [MOVE:TRANSLATE] (L1) Zimmer's program: cocycle superrigidity, and the conjecture that a lattice in a simple Lie group of real rank $r\ge2$ acting on a compact manifold of dimension less than $r$ has finite image (the case of $SL_n(\mathbb{Z})$ proved by Brown, Fisher and Hurtado, arXiv:1608.04995; non-uniform lattices in arXiv:2105.14541). Why the proof needs strong property (T) and measure rigidity, and how it uses S31 if taken.
7. [MOVE:OBSTRUCT] (L1) Thin groups and expansion: Bourgain-Gamburd spectral gap for random walks; relation to the sum-product phenomenon (S32 optional); the open question of whether $SL_n(\mathbb{Z})$ is the only lattice for $n\ge3$ amenable to such arguments.

## Problems
**P1** [discover · compute · tags: SYMMETRIZE] @beat-1 — Show a fundamental domain for $SL_2(\mathbb{Z})$ on $\mathbb{H}$ and compute its hyperbolic area. *Why:* the first lattice, computed by hand.
**P2** [forge · prove · tags: DEFORM] @beat-2 — Prove that $H^1(SL_n(\mathbb{Z}),\mathbb{R}^k)=0$ for the trivial module when $n\ge3$ using finite abelianization. *Why:* the most elementary rigidity statement.
**P3** [wield · prove · tags: SYMMETRIZE] @beat-3 — Prove that a group with property (T) has finite abelianization and is finitely generated. *Why:* the first two uses of the definition.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Show that $SL_2(\mathbb{Z})$ has non-congruence subgroups of finite index, by projecting to a free subgroup. *Why:* the contrast with $n\ge3$.
**P5** [wield · compute · tags: LOCALIZE] @beat-5 — Describe the quotient of the Bruhat-Tits tree of $SL_2(\mathbb{Q}_p)$ by $SL_2(\mathbb{Z}[1/p])$ and read off its structure as an amalgam. *Why:* the standard $S$-arithmetic example.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Show Mostow rigidity fails in dimension 2 by a count of parameters of Teichmuller space (see R-GT-01). *Why:* where rigidity stops.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — State the Brown-Fisher-Hurtado theorem for $SL_n(\mathbb{Z})$ and explain why dimension $n-1$ is sharp, using the action on $\mathbb{RP}^{n-1}$. *Why:* shows exactly what the theorem does and does not claim.

## Leaves the reader with
- Terms: lattice, covolume, arithmetic group, rank, superrigidity, property (T), Kazhdan constant, congruence subgroup property, $S$-arithmetic, thin group.
- Results: Margulis (statements); Kazhdan for $SL_n(\mathbb{Z})$; failure of CSP for $SL_2(\mathbb{Z})$; Zimmer's conjecture for $SL_n(\mathbb{Z})$ (statement).

## Removal test
D-GR loses lattices and rigidity, its link to Lie theory and dynamics; D-DS loses the algebraic side of the Zimmer program.

## Builder notes
Follow Witte Morris for beats 1 to 4, Bekka-de la Harpe-Valette for beat 3, Fisher's survey for 6. Check that the statements about Aut($F_n$) with n=5 and all n at least 5 are matched to the paper's abstract before citing authors for each case [partly from memory]. Verify the current status of the full Zimmer conjecture for all higher-rank lattices.
