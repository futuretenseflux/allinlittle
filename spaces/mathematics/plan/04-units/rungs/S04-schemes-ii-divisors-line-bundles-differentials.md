---
id: S04
title: 'Schemes II: divisors, line bundles, differentials'
kind: shared
hours: 22
requires: [S03]
destinations: [D-AG, D-NTA]
moves_used: [LINEARIZE, CHARACTERIZE, LOCALIZE, GLUE, OBSTRUCT]
cast: [cubics, projective-plane, gaussian, torus]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, sections II.6-II.8 and III.10', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog), chapters on line bundles, blowing up and differentials', 'Liu, Algebraic Geometry and Arithmetic Curves, Oxford Graduate Texts in Mathematics 6, 2002, ch. 6-7', 'Görtz and Wedhorn, Algebraic Geometry I: Schemes, Vieweg+Teubner, 2010, ch. 11-13']
---
# S04 Schemes II: divisors, line bundles, differentials

## Purpose
The reader learns the geometry of line bundles and differentials: divisors as codimension-one
data, line bundles as maps to projective space, blowing up, and differentials detecting
smoothness, étaleness and ramification. Afterwards they compute Picard groups, embed curves by linear systems, slice by general
hyperplanes, compute canonical sheaves by adjunction, and test morphisms for smoothness.

## Reader arrives knowing
- Morphism properties, closed subschemes, Proj, quasi-coherent sheaves at L3 (S03).
- Weil and Cartier divisors, $\operatorname{Cl}$ and $\operatorname{Pic}$, $\mathcal O(d)$ at L2 (T10.12).
- DVRs, normality, regular local rings, Zariski tangent space (T10.04).
- Curves and Riemann surfaces, genus, Riemann-Roch as $\chi$, Riemann-Hurwitz stated (T10.09, T10.12).
- Blow-ups of points in the plane (T10.08).

## Narrative arc
- Hook: why does $\mathbb P^2$ have one line bundle per degree, but the nodal cubic a whole multiplicative group of degree-zero ones?
- Turn: a map to $\mathbb P^n$ is a line bundle with $n+1$ generating sections; a derivation is a map out of $\Omega$: CHARACTERIZE twice.
- Payoff: adjunction computes canonical sheaves; differentials detect ramification; Riemann-Hurwitz drops out.

## Beats
1. [NEW] Weil divisors on Noetherian integral separated schemes regular in codimension one; principal divisors; $\operatorname{Cl}X$; excision $\mathbb Z\to\operatorname{Cl}X\to\operatorname{Cl}(X\setminus Z)\to0$; $\operatorname{Cl}(\mathbb P^n\times\mathbb P^m)=\mathbb Z^2$.
2. [NEW] Cartier divisors, $\operatorname{CaCl}X\cong\operatorname{Pic}X$ for integral $X$, and $\operatorname{CaCl}=\operatorname{Cl}$ when $X$ is locally factorial (L3; kernel: height-one primes of a UFD are principal, so a Weil divisor is locally one function's divisor). Singular curves: $\operatorname{Pic}^0$ of the node is $\mathbb G_m$, of the cusp $\mathbb G_a$.
3. [MOVE:CHARACTERIZE] Morphisms $X\to\mathbb P^n_A$ are line bundles with $n+1$ generating sections, up to scaling (L3). Linear systems, base points; Veronese and Segre maps as complete linear systems.
4. [NEW] Ample and very ample line bundles; Serre's theorem that $\mathcal F\otimes\mathcal L^{m}$ is globally generated for $m\gg0$ (L2); ampleness is open in families and numerical on curves (degree positive). On a curve, degree $\ge2g+1$ is very ample (stated here, proved in S05). Bertini (L2): for smooth projective $X\subseteq\mathbb P^n$ over algebraically closed $k$, a general hyperplane section is smooth, and irreducible if $\dim X\ge2$ (connectedness from S05). Idea: pairs $(x,H)$ with $H$ tangent at $x$ form a family of dimension at most $n-1$, missing a general $H$. Use: induct on dimension by slicing.
5. [MOVE:GLUE] Blowing up a closed subscheme: $\operatorname{Proj}\bigoplus\mathcal I^n$; universal property (universal for making the inverse image of $\mathcal I$ invertible); exceptional divisor, strict transform; examples revisiting the node and cusp.
6. [MOVE:LINEARIZE] Kähler differentials: the universal derivation; the first and conormal exact sequences; $\Omega_{\mathbb P^n}$ from the Euler sequence $0\to\Omega\to\mathcal O(-1)^{n+1}\to\mathcal O\to0$; the tangent sheaf; $\Omega_{X/k}$ locally free of rank $\dim X$ exactly at smooth points (T10.08's Jacobian criterion).
7. [MOVE:LOCALIZE] Smooth, étale and unramified morphisms (flat, with conditions on fibers and $\Omega_{X/Y}$); étale as algebraic local diffeomorphism; $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ is étale away from $(2)$; Frobenius in characteristic $p$ is ramified everywhere.
8. [RETURN:cubics] The canonical sheaf $\omega_X=\det\Omega_X$; $\omega_{\mathbb P^n}=\mathcal O(-n-1)$; adjunction $\omega_D=(\omega_X\otimes\mathcal O(D))|_D$ (L3; kernel: the conormal sequence of $D$ and taking determinants). Curves revisited: degree of a line bundle, Riemann-Hurwitz from $0\to f^*\Omega_Y\to\Omega_X\to\Omega_{X/Y}\to0$, hyperelliptic curves.

## Problems
**P1** [wield · compute · tags: GLUE] @beat-2 — For the nodal cubic $y^2=x^2(x+1)$ and cuspidal cubic $y^2=x^3$ show $\operatorname{Pic}^0$ is $k^\times$, respectively $(k,+)$. *Why:* the group law of T10.10 degenerating.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-3 — Prove that morphisms $X\to\mathbb P^n_A$ correspond to $(\mathcal L;s_0,\dots,s_n)$ with the $s_i$ generating $\mathcal L$, modulo units. Identify the degree-$d$ Veronese map as the complete linear system $|\mathcal O(d)|$. *Why:* the bridge from line bundles to projective geometry.
**P3** [wield · compute · tags: LINEARIZE] @beat-8 — From the Euler sequence derive $\omega_{\mathbb P^n}=\mathcal O(-n-1)$. By adjunction find $\omega$ of a smooth degree-$d$ surface in $\mathbb P^3$ and of a smooth complete intersection of two quadrics in $\mathbb P^3$. *Why:* the computations everyone uses; quartic surfaces have trivial $\omega$.
**P4** [wield · compute · tags: GLUE] @beat-5 — Blow up $\mathbb A^2$ at the origin. Find the strict transforms of the node and of the cusp, their intersections with the exceptional divisor, and which is smooth. *Why:* recovers T10.08; resolves both cast singularities.
**P5** [probe · counterexample · tags: LOCALIZE] @beat-7 — Show $x\mapsto x^2$ on $\mathbb A^1_k$ is étale away from $0$ when $\operatorname{char}k\ne2$ and is nowhere étale when $\operatorname{char}k=2$. Compute $\Omega_{\mathbb Z[i]/\mathbb Z}$ and find where $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ ramifies. *Why:* ramification read off $\Omega$; inseparability breaks intuition.
**P6** [forge · prove · tags: LINEARIZE] @beat-8 — Prove Riemann-Hurwitz $2g_X-2=n(2g_Y-2)+\sum_P(e_P-1)$ for a separable, tamely ramified morphism of degree $n$ of smooth projective curves. Deduce that $y^2=f(x)$ with $f$ squarefree of degree $2g+2$ has genus $g$. *Why:* a T10.09 statement from differentials.
**P7** [connect · explain · tags: OBSTRUCT] @beat-4 — On an elliptic curve $E$ with origin $O$, show $\mathcal O(O)$ is not globally generated, $\mathcal O(2O)$ is but is not very ample, and $\mathcal O(3O)$ gives the plane cubic. *Why:* the ladder of ampleness on the cast's favorite curve.
**P8** [wield · prove · tags: LINEARIZE] @beat-4 — Show a general plane section $C$ of a smooth degree-$d$ surface $S\subset\mathbb P^3$ is a smooth irreducible plane curve of genus $(d-1)(d-2)/2$, checking the genus by adjunction ($\omega_C=\mathcal O_C(d-3)$). Show tangent planes cut the quadric $xy=zw$ in two lines. *Why:* Bertini's standard use, and why "general" matters.

## Leaves the reader with
- Terms: regular in codimension one; principal divisor; excision sequence; locally factorial; linear system; base locus; globally generated; ample; very ample; general hyperplane section; blow-up of a closed subscheme; exceptional divisor; Kähler differentials; Euler sequence; tangent sheaf; smooth, étale, unramified morphism; canonical sheaf; adjunction; hyperelliptic curve.
- Notation: $\operatorname{div}(f)$, $\operatorname{CaCl}X$, $|D|$, $\operatorname{Bl}_ZX$, $\Omega_{X/Y}$, $T_X$, $\omega_X$, $K_X$.
- Results: $\operatorname{Cl}=\operatorname{CaCl}=\operatorname{Pic}$ on locally factorial integral schemes (height-one primes principal); maps to $\mathbb P^n$ are generated line bundles (pull back coordinates); universal property of blowing up (L2); first and conormal sequences; $\omega_{\mathbb P^n}=\mathcal O(-n-1)$ (Euler sequence); adjunction (conormal determinants); Bertini (L2; tangent hyperplanes form a family too small to fill $\check{\mathbb P}^n$); Riemann-Hurwitz (compare pulled-back differentials).

## Removal test
D-AG loses birational geometry, moduli of curves, ampleness and Bertini; D-NTA loses differentials and ramification on arithmetic schemes, needed for S14 and arithmetic surfaces.

## Builder notes
Hartshorne II.6-II.8 for proofs, Vakil for examples, Liu ch. 6-7 for arithmetic surfaces
and Riemann-Hurwitz in all characteristics. Smooth and étale
need flatness: define it here, explain it in S05. Bertini: Hartshorne II.8.18 and III.7.9; over
a general base-point-free system smoothness needs characteristic 0 (map item AGE-C-057). Pitfall: Weil divisors need "regular in codimension one"; state it.
