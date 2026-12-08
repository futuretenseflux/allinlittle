---
id: R-AG-05
title: 'Derived categories of coherent sheaves and Hodge structures'
kind: field
hours: 20
requires: [S05, S02, S08, R-AG-01]
destinations: [D-AG]
moves_used: [TRANSLATE, DUALIZE, SPLIT, OBSTRUCT, TRANSFER, CHARACTERIZE]
cast: [projective-plane, torus, cubics, sphere]
sources: ['Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry, Oxford University Press, 2006', 'Macri and Schmidt, Lectures on Bridgeland stability, arXiv:1607.01262', 'Bridgeland, Stability conditions on triangulated categories, Ann. of Math. 166 (2007), arXiv:math/0212237', 'Voisin, Hodge Theory and Complex Algebraic Geometry I and II, Cambridge Studies in Adv. Math. 76 and 77, Cambridge University Press, 2002 and 2003', 'Kuznetsov, Derived categories of cubic fourfolds, in Cohomological and Geometric Approaches to Rationality Problems, Progress in Math. 282, Birkhauser, 2010', 'Huybrechts, Lectures on K3 Surfaces, Cambridge University Press, 2016']
---
# R-AG-05 Derived categories of coherent sheaves and Hodge structures

## Purpose
The reader learns to treat the derived category $D^b(X)$ of coherent sheaves as a geometric invariant and as an object in its own right, and the Hodge structure on cohomology as the invariant that the derived category must respect. Afterwards the reader can read papers on Fourier-Mukai transforms, semiorthogonal decompositions, Bridgeland stability and the rationality of cubic fourfolds.

## Reader arrives knowing
- Derived categories, triangulated categories, derived functors, Ext as Hom in the derived category (S02).
- Coherent sheaves, Ext sheaves, Serre duality, cohomology and base change (S05).
- Hodge decomposition, Lefschetz theorems, the period of a compact Kahler manifold (S08).
- Surfaces: K3 and abelian surfaces, intersection form (R-AG-01).

## Narrative arc
- Hook: two non-isomorphic K3 surfaces can have equivalent derived categories, and so can an abelian variety and its dual. What does $D^b(X)$ remember?
- Turn: Serre duality is a statement about a functor on $D^b(X)$, and the canonical bundle is recoverable from it. If $K_X$ or $-K_X$ is ample, $D^b(X)$ remembers $X$ (Bondal-Orlov); otherwise it need not (Mukai). The cohomology with its Hodge structure is the shadow of $D^b(X)$ that survives.
- Payoff: Fourier-Mukai functors, exceptional collections on projective space, the Mukai lattice of a K3 surface, a Bridgeland stability condition on a curve and on a surface, and the Kuznetsov component of a cubic fourfold, the new object at the center of the rationality question.
- Cliffhanger: the 2025 proof that a very general cubic fourfold is not rational uses invariants built from quantum cohomology and Hodge structures (Katzarkov-Kontsevich-Pantev-Yu, arXiv:2508.05105), not derived categories alone; how it bears on Kuznetsov's conjecture is a question for the frontier map (F1).

## Beats
1. [MOVE:TRANSLATE] $D^b(X)$ as an invariant of $X$; derived functors $Rf_*$, $Lf^*$, $\otimes^L$, $R\mathcal Hom$; the Serre functor $S_X=-\otimes\omega_X[\dim X]$ (L3, from Serre duality in S05); Calabi-Yau categories. Kernel: Serre duality is the statement that $\operatorname{Hom}(A,B)$ and $\operatorname{Hom}(B,A\otimes\omega[n])$ are dual.
2. [MOVE:CHARACTERIZE] Fourier-Mukai functors: kernels on $X\times Y$, composition by convolution; Orlov's representability theorem (statement, L1); Bondal-Orlov reconstruction theorem when $\pm K_X$ is ample (L2, with the point-object argument); derived equivalences of abelian varieties and K3 surfaces: the Mukai lattice and the theorem of Orlov (statement, L2).
3. [MOVE:SPLIT] Semiorthogonal decompositions; exceptional objects and collections; Beilinson's theorem $D^b(\mathbb{P}^n)=\langle\mathcal O,\dots,\mathcal O(n)\rangle$ (L3); Orlov's blow-up and projective bundle formulas (L2); Hirzebruch surfaces, del Pezzo surfaces, the cubic surface.
4. [NEW] Hochschild homology and cohomology; the Hochschild-Kostant-Rosenberg isomorphism (statement, L2); the consequence that a derived equivalence preserves $\sum_{q-p=i}h^{p,q}$ for each $i$ (sums of Hodge numbers along diagonals), and the Hodge structure on the Mukai lattice of a K3 category.
5. [MOVE:OBSTRUCT] Hodge structures: the Hodge structure of weight $k$, polarization, the period domain, variation of Hodge structure and the period map (L2); the Hodge conjecture stated and the known cases (divisors, Lefschetz $(1,1)$, abelian varieties in low dimensions) (L1); the failure of $H^*$ to determine $X$ as the obstruction that the derived category repairs. Mixed Hodge structures and the deformation of singularities (L1).
6. [NEW] Bridgeland stability conditions (L2): central charge $Z$ and heart of a bounded t-structure; stability conditions on a curve and on a K3 surface via tilting; the manifold structure of the stability space (statement of Bridgeland's theorem); wall-crossing for moduli of sheaves (statement of Bayer-Macri on K3, L1).
7. [MOVE:TRANSFER] The Kuznetsov component $\mathcal A_X$ of a cubic fourfold $X\subseteq\mathbb{P}^5$: the decomposition $D^b(X)=\langle\mathcal A_X,\mathcal O,\mathcal O(1),\mathcal O(2)\rangle$; the dictionary with K3 categories (Serre functor $[2]$, Hodge structure of K3 type, the Mukai-type lattice); the conjecture that $X$ is rational iff $\mathcal A_X\simeq D^b(\text{K3})$ (Kuznetsov), and where it stands in light of the recent non-rationality claim (L1).

## Problems
**P1** [wield · compute · tags: DUALIZE] @beat-1 — Compute the Serre functor of $D^b(\mathbb{P}^n)$ and show that $\operatorname{Hom}(\mathcal O,\mathcal O(k)[j])$ is dual to $\operatorname{Hom}(\mathcal O(k),\mathcal O(-n-1)[n-j])$. *Why:* turns Serre duality into the functor that organizes the rung.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that a derived equivalence $D^b(X)\simeq D^b(Y)$ with $X$ Fano forces $\omega_Y^{-1}$ ample, using skyscraper sheaves as point objects. *Why:* the first step of the Bondal-Orlov argument, by hand.
**P3** [wield · prove · tags: SPLIT] @beat-3 — Prove that $\mathcal O,\mathcal O(1),\mathcal O(2)$ is a full exceptional collection on $\mathbb{P}^2$ by computing Ext groups and applying Beilinson's resolution of the diagonal. *Why:* the principal example of a decomposition that is both exceptional and full.
**P4** [wield · compute · tags: TRANSLATE] @beat-4 — Compute the Hochschild homology of $\mathbb{P}^2$ via HKR and compare with the Grothendieck group of the exceptional collection. *Why:* checks that two invariants of the same category agree.
**P5** [probe · explain · tags: TRANSLATE] @beat-4 — Using that Hochschild homology is a derived invariant, show that $\sum_{q-p=i}h^{p,q}$ is a derived invariant, and check this on an abelian surface and its dual. Explain why this does not say that each $h^{p,q}$ is preserved. *Why:* separates what the derived category visibly remembers from what it may forget.
**P6** [wield · compute · tags: DUALIZE] @beat-6 — For a curve of genus $g\ge1$ write down the central charge $Z=-\deg+i\,\mathrm{rk}$ and verify the Harder-Narasimhan property of $\operatorname{Coh}$ with respect to slope stability. *Why:* the smallest example of a stability condition.
**P7** [connect · explain · tags: TRANSFER] @beat-7 — State what a rational cubic fourfold would force on $\mathcal A_X$, using the known examples with a K3 category (Pfaffian cubics), and say what the non-rationality result adds. *Why:* locates the frontier and the logical gap between the two sides.

## Leaves the reader with
- Terms: Fourier-Mukai functor and kernel; Serre functor; exceptional object and collection; semiorthogonal decomposition; Hochschild homology; Hodge structure, period map; stability condition and central charge; Kuznetsov component.
- Results: Serre functor of $D^b(X)$; Bondal-Orlov (statement); Beilinson's collection; HKR (statement); Bridgeland's manifold theorem (statement).
- Moves: TRANSLATE between $X$ and $D^b(X)$; SPLIT as semiorthogonal decomposition; TRANSFER between K3 surfaces and cubic fourfolds.

## Removal test
Without it D-AG readers cannot follow the derived-category and stability literature, nor the Hodge-theoretic and categorical approaches to rationality. D-SG and D-QA readers (Fukaya categories, mirror symmetry) lose the algebro-geometric side.

## Builder notes
Follow Huybrechts, Fourier-Mukai Transforms, chapters 1 to 6 for beats 1 to 4, Voisin for beat 5 and Macri-Schmidt for beat 6. Kuznetsov's paper and Huybrechts's later book on cubic fourfolds (check title and status at build time) for beat 7. At build time check the status of arXiv:2508.05105: it was a preprint when this was written (the arXiv page showed no journal reference), so state its claim as "claimed" until publication is checked. Pitfall: a Fourier-Mukai equivalence preserves Hodge numbers only in the combined sense of beat 4.
