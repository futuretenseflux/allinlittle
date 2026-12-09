---
id: S03
title: 'Schemes I: morphisms and coherent sheaves'
kind: shared
hours: 24
requires: [T10.12]
destinations: [D-AG, D-NTA, D-AC, D-RT]
moves_used: [GLUE, CHARACTERIZE, LOCALIZE, COMPACTIFY, TRANSLATE]
cast: [integers, gaussian, cubics, projective-plane, finite-fields]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, sections II.2-II.5', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog)', 'Görtz and Wedhorn, Algebraic Geometry I: Schemes, Vieweg+Teubner, 2010', 'Eisenbud and Harris, The Geometry of Schemes, GTM 197, Springer, 2000', 'The Stacks Project, chapters Schemes and Morphisms of Schemes, stacks.math.columbia.edu']
---
# S03 Schemes I: morphisms and coherent sheaves

## Purpose
T10.12 introduced schemes, fiber products, separatedness, properness, Proj and quasi-coherent
sheaves at level L2: the reader can recognize and use them. This rung first raises that material
to working level (L3) on the definitions and standard examples, then adds the vocabulary of
morphisms that every algebraic geometry paper assumes in its first paragraph. Afterwards the
reader can verify that a property is local, check finiteness, separatedness and properness of a
given morphism, compute fibers of families (geometric and arithmetic), and handle closed
subschemes and quasi-coherent sheaves through their modules. S04 and S05 build on this.

## Reader arrives knowing
- Schemes by gluing, $\operatorname{Spec}R$ with its structure sheaf, generic points, nilpotents and the dual numbers (T10.12, L2).
- Fiber products, base change, separated and proper, valuative criteria stated, functor of points (T10.12, L2).
- Quasi-coherent sheaves $\tilde M$, $\mathcal O(d)$, line bundles (T10.12, L2).
- Localization, Noetherian rings, integrality, Krull dimension, DVRs (T10.03, T10.04).
- Varieties, Proj of a polynomial ring, Hilbert polynomial (T10.08).

## Narrative arc
- Hook: $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ and $\operatorname{Spec}k[x,y,t]/(xy-t)\to\mathbb A^1_t$ are both "families"; what do their fibers look like, and which properties do the families have?
- Turn: almost every property is affine-local, checked on rings by the affine communication lemma; the rest (separated, proper) is characterized by maps from spectra of fields and DVRs.
- Payoff: closed subschemes are quasi-coherent ideal sheaves; quasi-coherent sheaves are modules glued; $\mathbb P^n$ is the algebraic compact space and is characterized by its functor of points.

## Beats
1. [MOVE:LOCALIZE] Schemes at working level (L3). The affine communication lemma (kernel: two affine opens meet in opens that are distinguished in both). Properties checked affine-locally: reduced, integral, Noetherian, locally of finite type; irreducible components; the reduced scheme $X_{\mathrm{red}}$.
2. [NEW] Morphisms: quasi-compact, (locally) of finite type, affine, finite, quasi-finite; open and closed immersions. Closed subschemes correspond to quasi-coherent ideal sheaves; reduced induced structure; scheme-theoretic image; embedded points (associated primes from T10.04 revisited).
3. [MOVE:CHARACTERIZE] Fiber products at L3 (universal property, then gluing $\operatorname{Spec}A\otimes_RB$); base change; which properties are stable under base change and composition. Fibers and families: $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ (split, inert, ramified fibers); the family $xy=t$; geometric fibers and why $\operatorname{Spec}\mathbb Q(i)$ is a point but $\operatorname{Spec}\mathbb Q(i)\otimes\mathbb C$ is two.
4. [MOVE:COMPACTIFY] Separated and proper morphisms with the valuative criteria (proved for separatedness, sketched for properness, L2 on the proof, L3 on use). The line with doubled origin; projective morphisms are proper. Kernel ($\mathbb P^n$ proper): scale homogeneous coordinates of a $K$-point so the minimum valuation is zero; then it extends over the DVR.
5. [MOVE:GLUE] Proj of a graded ring in general; $\widetilde{M}$ on Proj and the twisting sheaves $\mathcal O(n)$; closed subschemes of $\mathbb P^n_A$ correspond to saturated homogeneous ideals.
6. [TRANSFER:R6] Quasi-coherent and coherent sheaves in full: $\operatorname{QCoh}(\operatorname{Spec}A)\simeq A$-modules (L3); kernels, cokernels and tensor products; pullback $f^*$ and pushforward $f_*$, their adjunction, and $f_*$ preserving quasi-coherence for quasi-compact quasi-separated $f$; fiber dimension $\dim\mathcal F\otimes k(x)$ is upper semicontinuous (Nakayama); locally free equals coherent with locally constant fiber dimension on a reduced scheme.
7. [MOVE:TRANSLATE] The functor of points revisited: Yoneda; $\mathbb A^n$, $\mathbb G_m$, $\mu_n$, $\mathbb P^n$ (line-bundle quotients of $\mathcal O^{n+1}$) and the Grassmannian as functors; group schemes; $\mu_p$ over $\mathbb F_p$ is a non-reduced point; $T$-points versus points of the underlying space.

## Problems
**P1** [forge · prove · tags: LOCALIZE] @beat-1 — Prove the affine communication lemma and use it to show "Noetherian" and "reduced" can be checked on any one affine cover. *Why:* the reader builds the tool behind every "this property is local" claim.
**P2** [wield · compute · tags: CHARACTERIZE] @beat-3 — Describe the fibers of $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ over $(2)$, $(3)$, $(5)$ and the generic point: how many points, which residue fields, which fibers are reduced. Do the same for $\operatorname{Spec}\mathbb Z[x,y]/(y^2-x^3+x)\to\operatorname{Spec}\mathbb Z$ at $p=2$. *Why:* arithmetic fibers read through the cast.
**P3** [probe · counterexample · tags: COMPACTIFY] @beat-4 — Show the line with doubled origin is not separated using two maps from $\operatorname{Spec}k[t]_{(t)}$; then show that in the plane with doubled origin two affine opens meet in $\mathbb A^2\setminus\{0\}$, which is not affine. *Why:* finds what separatedness rules out.
**P4** [forge · prove · tags: COMPACTIFY] @beat-4 — Prove $\mathbb P^n_{\mathbb Z}\to\operatorname{Spec}\mathbb Z$ satisfies the existence part of the valuative criterion. *Why:* the kernel of properness for projective space, done by hand.
**P5** [wield · compute · tags: TRANSLATE] @beat-2 — For $X=\operatorname{Spec}k[x,y]/(x^2,xy)$ find $X_{\mathrm{red}}$, the irreducible components, the associated primes and the embedded point. *Why:* the simplest scheme that is not a variety in disguise.
**P6** [wield · compute · tags: TRANSLATE] @beat-7 — Show $\mathbb G_m$ represents $T\mapsto\mathcal O(T)^\times$ and $\mu_n$ represents $n$-th roots of 1. Show $\mu_p\otimes\mathbb F_p=\operatorname{Spec}\mathbb F_p[x]/(x-1)^p$, so it has one point but is not $\operatorname{Spec}\mathbb F_p$. *Why:* a group scheme that sets alone cannot see.
**P7** [probe · counterexample · tags: GLUE] @beat-6 — Let $X$ be a disjoint union of countably many copies of $\operatorname{Spec}\mathbb Z$ and $f\colon X\to\operatorname{Spec}\mathbb Z$ the obvious map. Show $f_*\mathcal O_X$ is not quasi-coherent. *Why:* locates the quasi-compactness hypothesis.

## Leaves the reader with
- Terms (L3): affine-local property; reduced, integral, Noetherian scheme; quasi-compact, finite type, affine, finite, quasi-finite morphism; closed immersion; ideal sheaf; scheme-theoretic image; embedded point; geometric fiber; separated; proper; projective morphism; Proj of a graded ring; coherent; pullback; group scheme.
- Notation: $X_{\mathrm{red}}$, $\mathcal I_Z$, $X_{\bar y}$, $\Delta_{X/S}$, $\operatorname{Proj}S_\bullet$, $f^*\mathcal F$, $\mathbb G_m$, $\mu_n$, $\mathbb G_a$, $G(k,n)$ as a functor.
- Results: affine communication lemma (distinguished in both); closed subschemes are quasi-coherent ideal sheaves; valuative criteria (L3 use, L2 proof); $\mathbb P^n$ proper (normalize the minimum valuation); $\operatorname{QCoh}(\operatorname{Spec}A)\simeq\operatorname{Mod}_A$; $f^*\dashv f_*$; upper semicontinuity of fiber dimension (Nakayama).

## Removal test
D-AG and D-NTA cannot read the setup of any paper (morphism properties, families, arithmetic fibers); D-AC loses the geometric reading of modules; D-RT loses the functor-of-points language for flag varieties and group schemes used in S10 and geometric representation theory.

## Builder notes
Vakil is the main source for exercises and pace; Hartshorne II.2-II.5 for compact proofs;
Görtz-Wedhorn for complete statements of stability under base change. Vakil's notes exist in many
dated versions (and may have a published edition by build time); cite the version opened, with
its date, and give section titles rather than numbers. Pitfall: keep
"locally of finite type" and "finite type" distinct (the latter adds quasi-compactness).
