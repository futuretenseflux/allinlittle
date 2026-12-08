---
id: R-CV-03
title: 'Quasiconformal maps, Teichmuller theory and holomorphic dynamics'
kind: field
hours: 22
requires: [T10.09, T09.07, T09.10]
destinations: [D-CV]
moves_used: [DEFORM, EXTREMIZE, COMPACTIFY, SYMMETRIZE, GLUE]
cast: [sphere, torus, hyperbolic-plane, maps-of-circle]
sources: ['Ahlfors, Lectures on Quasiconformal Mappings (2nd ed., AMS University Lecture Series 38, 2006)', 'Hubbard, Teichmuller Theory and Applications to Geometry, Topology, and Dynamics, vol. 1 (Matrix Editions, 2006)', 'Milnor, Dynamics in One Complex Variable (3rd ed., Princeton, 2006)', 'Carleson and Gamelin, Complex Dynamics (Springer, 1993)', 'Dudko and Lyubich, Local connectivity of the Mandelbrot set at some satellite parameters of bounded type, arXiv:1808.10425']
---
# R-CV-03 Quasiconformal maps, Teichmuller theory and holomorphic dynamics

## Purpose
After this rung the reader can solve the Beltrami equation, describe Teichmuller space and its metric, iterate rational maps and describe their Julia sets, and see how quasiconformal deformation unifies these. It opens the literature on the Mandelbrot set, renormalization, and Teichmuller dynamics.

## Reader arrives knowing
- Riemann surfaces, the Riemann-Hurwitz formula and the Riemann-Roch theorem; the canonical divisor (T10.09).
- Montel's theorem, the Schwarz lemma and automorphisms of the disc (T07.05).
- Sobolev spaces and weak derivatives; the Plancherel theorem (T09.07, T04.10).
- Chaotic dynamics: symbolic dynamics, hyperbolic sets, the doubling map (T09.10).

## Narrative arc
- Hook: a conformal map preserves circles at infinitesimal scale. Relax this to ellipses of bounded eccentricity. The class of such maps is much larger and compact, and a family of them can be steered by a measurable function $\mu$.
- Turn: the Beltrami equation $f_{\bar z}=\mu f_z$ has a solution for every measurable $\mu$ with $\|\mu\|_\infty<1$. The space of such $\mu$ modulo trivial ones is Teichmuller space. The same device deforms rational maps.
- Payoff: Teichmuller's theorem on extremal maps; Sullivan's no-wandering-domains theorem; the structure of the Mandelbrot set.
- Cliffhanger: whether the Mandelbrot set is locally connected, and what orbit closures in moduli space look like.

## Beats
1. [NEW] Quasiconformal maps: the geometric and analytic definitions, the dilatation $K$ and Beltrami coefficient $\mu$ with $K=\frac{1+\|\mu\|_\infty}{1-\|\mu\|_\infty}$ (L2); the Grotzsch problem on rectangles and extremal length (L2). Kernel: Cauchy-Schwarz over a rectangle shows a $K$-quasiconformal map of rectangles changes the aspect ratio by at most $K$.
2. [MOVE:DEFORM] The measurable Riemann mapping theorem: for $\|\mu\|_\infty<1$ there is a quasiconformal solution of $f_{\bar z}=\mu f_z$, unique up to Mobius maps (L2). Proof idea: the Beurling transform $S$ is a Fourier multiplier of modulus one, so $(I-\mu S)^{-1}$ is a Neumann series on $L^2$ for small $\|\mu\|_\infty$; the $L^p$ bounds that reach the whole range are quoted (L1). Holomorphic dependence on parameters (Ahlfors-Bers).
3. [MOVE:SYMMETRIZE] Teichmuller space as classes of Beltrami differentials or of marked complex structures; complex dimension $3g-3$ from Riemann-Roch applied to quadratic differentials (L2); Teichmuller's theorem on extremal maps given by quadratic differentials (L2 statement); the Teichmuller metric; the mapping class group and moduli space. The torus: ${\rm Teich}(T^2)=\mathbb H$ and the group is $SL_2(\mathbb Z)$ (L3, RETURN:torus).
4. [MOVE:COMPACTIFY] Holomorphic dynamics: iteration of a rational map on the Riemann sphere; the Fatou set defined by normality, the Julia set as its complement; Julia set is perfect and repelling cycles are dense in it, from Montel (L2); classification of periodic points and Koenigs linearization (L2); Julia sets of $z^2+c$ (RETURN:sphere).
5. [MOVE:GLUE] The Mandelbrot set as the connectedness locus; hyperbolic components and cycle multipliers (L2); the Douady-Hubbard theorem that it is connected and the MLC conjecture (L1); polynomial-like maps and straightening, a use of the measurable Riemann mapping theorem (L1).
6. [MOVE:DEFORM] Sullivan's theorem: a rational map has no wandering Fatou domains (L2 idea). A wandering domain gives an infinite-dimensional space of invariant Beltrami coefficients; a map of degree $d$ has only finite-dimensional deformations (at most $2d-2$ critical points). Kernel: invariant Beltrami coefficients on the grand orbit of a wandering domain.
7. [NEW] The edge (L1): Dudko-Lyubich on local connectivity at satellite parameters; Avila-Lyubich on Lebesgue measure of Feigenbaum Julia sets; Teichmuller dynamics: the $SL_2(\mathbb R)$ action on moduli of abelian differentials and the Eskin-Mirzakhani-Mohammadi orbit-closure theorem.

## Problems
**P1** [wield · compute · tags: DEFORM] @beat-1 — For the affine map $f(x,y)=(ax,y)$, $a>1$, compute $f_z$, $f_{\bar z}$, $\mu$, and $K$. *Why:* the dictionary between the two definitions.
**P2** [forge · prove · tags: EXTREMIZE, BOUND] @beat-1 — Let $f$ be $K$-quasiconformal from the rectangle $[0,a]\times[0,1]$ onto $[0,a']\times[0,1]$ sending horizontal sides to horizontal sides. Prove $a'\le Ka$ using Cauchy-Schwarz along horizontal lines and $|f_x|^2\le KJ_f$. *Why:* the Grotzsch argument, the first extremal theorem.
**P3** [forge · prove · tags: DEFORM] @beat-2 — Show that the Beurling transform is a Fourier multiplier of modulus one (up to the convention for $\hat f$), so $\|S\|_{L^2\to L^2}=1$. Deduce that $f_{\bar z}=\mu(1+f_z)$ has a solution in a suitable space when $\|\mu\|_\infty<1$, by a Neumann series. *Why:* the existence theorem, in the case that uses only Plancherel.
**P4** [wield · compute · tags: DEFORM] @beat-3 — The affine stretch $(x,y)\mapsto(x,ty)$ sends the torus $\mathbb C/(\mathbb Z+i\mathbb Z)$ to $\mathbb C/(\mathbb Z+it\mathbb Z)$. Compute its dilatation and the resulting bound on the Teichmuller distance between $\tau=i$ and $\tau=it$, and say why Teichmuller's theorem makes it an equality. *Why:* the simplest Teichmuller geodesic.
**P5** [wield · prove · tags: DYN-T-027] @beat-4 — For $f(z)=z^2+c$ with $|c|>2$ show the Julia set is a Cantor set on which $f$ is conjugate to the shift on two symbols. *Why:* ties the Julia set to the symbolic dynamics of T09.10.
**P6** [wield · compute · tags: COMPUTE] @beat-5 — For $f_c(z)=z^2+c$ find the 2-cycle and its multiplier $4(c+1)$, and show the set of $c$ with an attracting 2-cycle is the disc $|c+1|<1/4$. *Why:* the first hyperbolic component other than the main cardioid.
**P7** [probe · explain · tags: DEFORM] @beat-6 — A rational map of degree $d$ has $2d-2$ critical points. Explain why this bounds the dimension of the space of $f$-invariant Beltrami coefficients supported on the Julia set and on periodic Fatou components, and what a wandering domain would add. *Why:* the structure of Sullivan's proof.

## Leaves the reader with
- Terms: quasiconformal, dilatation, Beltrami coefficient, extremal length, Teichmuller space, quadratic differential, Fatou and Julia sets, hyperbolic component, wandering domain.
- Results: measurable Riemann mapping theorem (kernel: Beurling transform of norm one); Teichmuller's theorem, stated; Montel gives perfect Julia sets with dense repelling cycles; Sullivan's theorem, idea.

## Removal test
Without it D-CV loses its one-variable geometric and dynamical wing; D-DS loses holomorphic dynamics; D-GT and D-GR lose the analytic side of Teichmuller theory.

## Builder notes
Ahlfors for beats 1 and 2, Hubbard for beat 3, Milnor for beats 4 to 6. Pitfall: the definition of $K$ and the factor of 2 in the Teichmuller metric ($\frac12\log K$). Refresh beat 7 at build time.
