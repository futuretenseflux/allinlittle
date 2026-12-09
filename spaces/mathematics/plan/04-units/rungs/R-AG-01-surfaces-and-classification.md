---
id: R-AG-01
title: 'Surfaces and their classification'
kind: field
hours: 20
requires: [S05, S08]
destinations: [D-AG]
moves_used: [OBSTRUCT, DEFORM, CHARACTERIZE, DOUBLE-COUNT, TRANSLATE, EXTREMIZE]
cast: [projective-plane, cubics, torus, sphere]
sources: ['Beauville, Complex Algebraic Surfaces, 2nd ed., LMS Student Texts 34, Cambridge University Press, 1996', 'Barth, Hulek, Peters and Van de Ven, Compact Complex Surfaces, 2nd ed., Springer, 2004', 'Hartshorne, Algebraic Geometry, ch. V', 'Reid, Chapters on Algebraic Surfaces, in Complex Algebraic Geometry (Park City 1993), IAS/Park City Math. Ser. 3, AMS, 1997', 'Huybrechts, Lectures on K3 Surfaces, Cambridge University Press, 2016']
---
# R-AG-01 Surfaces and their classification

## Purpose
The reader meets the one place where classification of varieties is complete: smooth projective surfaces over $\mathbb{C}$. The tools (intersection form, blow-ups, Kodaira dimension) are the same ones that the minimal model program later runs in every dimension, so this rung is the model case for R-AG-04. Afterwards the reader can read surface papers (K3, elliptic and general-type surfaces) and recognize which classes of surfaces any given paper lives in.

## Reader arrives knowing
- Cohomology of coherent sheaves, Serre duality, Riemann-Roch for curves and the statement of Riemann-Roch for surfaces (S05).
- Divisors, linear systems, blowing up, the canonical sheaf and adjunction (S04).
- Hodge decomposition, Kodaira vanishing, Lefschetz theorems on a compact Kahler manifold (S08).
- Curves of genus 0, 1, 2 and their canonical maps (T10.09).

## Narrative arc
- Hook: for curves the genus sorts everything into three kinds (sphere, torus, hyperbolic). How many kinds of surfaces are there, and is there a list?
- Turn: the self-intersection number $C\cdot C$ on a surface is negative for a rigid curve. A $(-1)$-curve can be erased, so every surface has a smallest model, and the question becomes what the smallest models look like.
- Payoff: the Enriques-Kodaira table. Every minimal surface is ruled, or has Kodaira dimension $0$ (K3, Enriques, abelian, bielliptic), or is elliptic, or is of general type.
- Cliffhanger: general-type surfaces are not in a finite list but in moduli spaces we know little about, and in higher dimension the minimal models may not exist as smooth objects (R-AG-04).

## Beats
1. [NEW] The intersection form on divisors of a surface and numerical equivalence; the Riemann-Roch theorem for surfaces and Noether's formula $12\chi(\mathcal O_X)=K^2+e(X)$ (L2: proof idea by Hirzebruch-Riemann-Roch, see R-AG-02); the Hodge index theorem (L3 proof from Riemann-Roch). Kernel: a divisor with $D\cdot D>0$ has a large linear system, which forces signature $(1,\rho-1)$.
2. [MOVE:OBSTRUCT] Blow-up of a point: $\operatorname{Pic}$ gains a class $E$ with $E\cdot E=-1$ and $K$ changes by $E$. Castelnuovo's contraction criterion: a smooth rational curve with self-intersection $-1$ is contractible. The failure to be minimal is exactly the existence of $(-1)$-curves; minimal models by descent on $\rho$. Kernel: the theorem on formal functions identifies the local ring at the contracted point.
3. [NEW] Ruled and rational surfaces. Birational ruledness, Hirzebruch surfaces, Castelnuovo's rationality criterion ($q=P_2=0$) stated (L2); the Zariski factorization theorem for birational maps of surfaces into blow-ups and blow-downs (L2). Del Pezzo surfaces and the 27 lines on a cubic surface (L3, with the cast `cubics` and `projective-plane`).
4. [NEW] Kodaira dimension from growth of plurigenera $h^0(mK)$; invariants $p_g,q,\chi,K^2$; the Enriques-Kodaira classification as a table (L2: statement and shape of proof, with the case $\kappa=0$ proved by Noether's formula and the Albanese map).
5. [MOVE:CHARACTERIZE] Surfaces with $\kappa=0$: K3 surfaces defined by $K=0$ and $q=0$ and shown to be all deformation equivalent (statement, L2); the period map and the Torelli theorem (L1); Enriques, abelian and bielliptic surfaces by their invariants. Quartic surfaces and Kummer surfaces as examples.
6. [NEW] Elliptic surfaces and Kodaira's table of singular fibers (L2); the canonical bundle formula; elliptic K3 surfaces. Surfaces of general type: Noether inequality, the Bogomolov-Miyaoka-Yau inequality $K^2\le 9\chi$ (statement, with equality for ball quotients, L1), Horikawa-type examples.
7. [MOVE:DEFORM] Number of components and dimension of moduli of surfaces of general type; why the geography of $(K^2,\chi)$ is a lattice-point problem; Kodaira-Spencer and the dimension count $10\chi-2K^2$ at a surface with unobstructed deformations (L1, to be completed in R-AG-03).
8. [NEW] Positive characteristic and non-classical phenomena (L1): quasi-elliptic fibrations, Bombieri-Mumford classification, failure of Kodaira vanishing (Raynaud).

## Problems
**P1** [wield · compute · tags: DOUBLE-COUNT] @beat-1 — On the blow-up of $\mathbb{P}^2$ at $n$ points compute $K^2$ and $e(X)$ and verify Noether's formula. *Why:* the reader sees the formula come out of the blow-up arithmetic, so that it is trusted afterward.
**P2** [forge · prove · tags: EXTREMIZE] @beat-1 — Prove the Hodge index theorem: if $H$ is ample and $D\cdot H=0$ then $D\cdot D\le 0$, with equality only for numerically trivial $D$. *Why:* the reader forges the inequality used throughout the classification.
**P3** [wield · classify · tags: OBSTRUCT] @beat-2 — Classify smooth rational curves of self-intersection $-1$, $0$, $1$ on $\mathbb{P}^2$ blown up at one point and say which can be contracted. *Why:* separates contractible curves from fibers and sections.
**P4** [wield · prove · tags: DOUBLE-COUNT] @beat-3 — On a smooth cubic surface show there are $27$ lines and compute their intersection numbers, using the blow-up model at six points. *Why:* the cast returns, now with the intersection form doing the work.
**P5** [probe · counterexample · tags: CHARACTERIZE] @beat-4 — Show that $p_g=0$ and $q=0$ do not suffice for rationality, using an Enriques surface. *Why:* tests the rationality criterion by dropping the hypothesis $P_2=0$.
**P6** [wield · compute · tags: TRANSLATE] @beat-5 — Show that a smooth quartic in $\mathbb{P}^3$ is a K3 surface by computing $K$ with adjunction and $q$ from the Lefschetz theorem. *Why:* the first K3 example, from tools of S04 and S08.
**P7** [connect · explain · tags: DEFORM] @beat-7 — For surfaces of general type on the Noether line $K^2=2p_g-4$ (Horikawa's double covers), say what the moduli count $10\chi-2K^2$ predicts and compare it with the number of parameters of the branch curve. *Why:* ties the classification to moduli.

## Leaves the reader with
- Terms: minimal surface; $(-1)$-curve; Kodaira dimension; plurigenera; Enriques-Kodaira classification; K3, Enriques, abelian, bielliptic, elliptic surface; geography of surfaces of general type.
- Results: Noether's formula; Hodge index theorem (a positive class forces negativity on its orthogonal complement); Castelnuovo contraction; surfaces have minimal models; the classification table; Bogomolov-Miyaoka-Yau (statement).
- Moves: OBSTRUCT (a negative curve is the failure of minimality), DEFORM (invariants constant in families), CHARACTERIZE (K3 by $K=0$, $q=0$).

## Removal test
Without this rung D-AG loses the worked model of classification and birational geometry, and R-AG-04 must teach minimal models from scratch in dimension $\ge3$. D-CV and D-DG readers lose nothing (not on their ladders).

## Builder notes
Follow Beauville for the main line (it is short and complete in the classification itself), and take Hartshorne ch. V for blow-ups and ruled surfaces. Take K3 surfaces from Huybrechts. Reid's notes give the quickest route to the geography. Check at build time: the statement of Castelnuovo's rationality criterion in positive characteristic; Bombieri-Mumford requires care and may be reduced to a remark. Pitfall: the signature of the intersection form is $(1,\rho-1)$ on the Neron-Severi group, not on $H^2$.
