---
id: S20
title: 'Geometric analysis toolkit'
kind: shared
hours: 22
requires: [S07, T08.07]
destinations: [D-DG, D-AP, D-MG, D-MP]
moves_used: [BOUND, EXTREMIZE, DEFORM, COMPACTIFY, LINEARIZE]
cast: [sphere, hyperbolic-plane, torus, three-sphere]
sources: ['Petersen, Riemannian Geometry, 3rd ed., GTM 171, Springer, 2016', 'Schoen and Yau, Lectures on Differential Geometry, International Press, 1994', 'Colding and Minicozzi, A Course in Minimal Surfaces, Graduate Studies in Mathematics 121, AMS, 2011', 'Chow and Knopf, The Ricci Flow: An Introduction, Mathematical Surveys and Monographs 110, AMS, 2004', 'Topping, Lectures on the Ricci Flow, LMS Lecture Note Series 325, Cambridge University Press, 2006', 'Mantegazza, Lecture Notes on Mean Curvature Flow, Progress in Mathematics 290, Birkhauser, 2011', 'Lee and Parker, The Yamabe problem, Bulletin of the AMS 17 (1987) 37-91', 'Eells and Sampson, Harmonic mappings of Riemannian manifolds, American Journal of Mathematics 86 (1964) 109-160']
---
# S20 Geometric analysis toolkit

## Purpose
The reader learns the standard tools for proving theorems about Riemannian manifolds by PDE: maximum principles and comparison geometry, volume comparison and its consequences, harmonic functions and harmonic maps, the variational theory of minimal surfaces, and the geometric flows (mean curvature and Ricci) at the level of short-time existence and basic estimates. The Yamabe problem and the Einstein constraint equations are met as examples. This opens geometric analysis, comparison geometry, and the analytic side of general relativity.

## Reader arrives knowing
- Curvature, Jacobi fields, Bonnet-Myers, Rauch and Cartan-Hadamard at level L2 (T08.07).
- Geodesics, exponential map, first variation (T08.06).
- Elliptic estimates on manifolds, the Bochner technique, the heat kernel (S07).
- Maximum principles and parabolic equations on domains (T09.05, T09.08).

## Narrative arc
- Hook: A lower bound on Ricci curvature is an inequality about averages. How can such a weak condition control volume, topology and the fundamental group?
- Turn: Along each geodesic from a point, curvature enters a Riccati inequality for the Laplacian of distance; integrate it, and all comparison theorems follow. The same move, BOUND, applied to the right quantity under a flow, controls the flow.
- Payoff: The monotonicity formula for minimal surfaces; Ricci flow shrinks a round sphere to a point in finite time and preserves positive scalar curvature; Schoen-Yau's minimal surface argument that the 3-torus carries no metric of positive scalar curvature.

## Beats
1. [MOVE:BOUND] Strong maximum principle on manifolds; Laplacian comparison $\Delta r\le(n-1)\,\mathrm{sn}_k'/\mathrm{sn}_k$ under $\operatorname{Ric}\ge(n-1)k$ via the Riccati inequality (L3, smooth points; Calabi's barrier trick L2).
2. [NEW] Bishop-Gromov volume comparison (L3); Myers again; Milnor's polynomial growth for $\operatorname{Ric}\ge0$ (L2); the Cheeger-Gromoll splitting theorem (statement; proof idea via harmonic Busemann functions, L2).
3. [MOVE:BOUND] Harmonic functions: Yau's gradient estimate and the Liouville theorem for $\operatorname{Ric}\ge0$ (L2). Harmonic maps: energy, tension field, the Bochner formula; Eells-Sampson existence by heat flow into nonpositively curved targets (L2).
4. [MOVE:EXTREMIZE] Minimal submanifolds: first variation gives $H=0$; second variation, Jacobi operator and stability; catenoid, helicoid, the Clifford torus in $S^3$; the monotonicity formula (L3 in $\mathbb{R}^n$). Kernel: test the first variation with the position vector field cut off radially.
5. [NEW] Bernstein's theorem in dimension 2 (L2); Plateau's problem by Douglas and Rado (L1); stable minimal surfaces and positive scalar curvature: the Schoen-Yau argument for $T^3$ (L2 sketch).
6. [MOVE:DEFORM] Mean curvature flow as gradient flow of area; shrinking spheres; avoidance principle; Huisken's theorem on convex hypersurfaces (L1). Ricci flow $\partial_tg=-2\operatorname{Ric}$; short-time existence by DeTurck's trick (L2); evolution of scalar curvature and its maximum principle (L3); Hamilton's theorem on $\operatorname{Ric}>0$ in dimension 3 and Perelman's work (L1).
7. [MOVE:LINEARIZE] The Yamabe problem (L1): the conformal Laplacian, the Yamabe invariant, the Trudinger-Aubin-Schoen solution. The Einstein constraint equations and the conformal method (L1); the positive mass theorem (L1).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Compute $\Delta r$ for the distance from a point in $S^n$, $\mathbb{R}^n$ and $\mathbb{H}^n$, getting $(n-1)\cot r$, $(n-1)/r$, $(n-1)\coth r$; then prove $\Delta r\le(n-1)/r$ at smooth points when $\operatorname{Ric}\ge0$, from the Riccati inequality along geodesics. *Why:* the engine of every comparison theorem in the rung.
**P2** [wield · prove · tags: BOUND] @beat-2 — From Bishop-Gromov, show $\operatorname{vol}B(p,R)/\operatorname{vol}B(p,r)\le(R/r)^n$ when $\operatorname{Ric}\ge0$, and deduce that every finitely generated subgroup of $\pi_1$ of a compact manifold with $\operatorname{Ric}\ge0$ has polynomial growth. *Why:* curvature controls algebra; links to S19.
**P3** [forge · prove · tags: BOUND] @beat-3 — Using the Bochner formula for harmonic maps, show that a harmonic map from a closed manifold with $\operatorname{Ric}\ge0$ to a manifold with sectional curvature $\le0$ is totally geodesic. *Why:* the Bochner technique of S07 for maps.
**P4** [wield · compute · tags: EXTREMIZE] @beat-4 — Show the catenoid and the helicoid are minimal in $\mathbb{R}^3$ and the Clifford torus $S^1(1/\sqrt2)\times S^1(1/\sqrt2)$ is minimal in $S^3$. *Why:* the standard examples, computed.
**P5** [forge · prove · tags: BOUND] @beat-4 — For a minimal $k$-dimensional submanifold $\Sigma$ of $\mathbb{R}^n$, prove that $r^{-k}$ times the area of $\Sigma\cap B_r(x)$ is nondecreasing, and deduce the lower bound $\omega_kr^k$ when $x\in\Sigma$ and $\Sigma$ is properly embedded in $B_r(x)$. *Why:* monotonicity, the basic tool of regularity theory (S21 uses it).
**P6** [wield · compute · tags: DEFORM] @beat-6 — Show that the round sphere of radius $r_0$ under Ricci flow has $r(t)^2=r_0^2-2(n-1)t$, and under mean curvature flow in $\mathbb{R}^{n+1}$ has $r(t)^2=r_0^2-2nt$. What does Ricci flow do to a hyperbolic metric? *Why:* the exact solutions that every estimate is tested against.
**P7** [wield · prove · tags: BOUND] @beat-6 — From $\partial_tR=\Delta R+2|\operatorname{Ric}|^2$ and $|\operatorname{Ric}|^2\ge R^2/n$, show that $\min R$ is nondecreasing and that if $\min R(0)>0$ the flow must become singular by time $n/(2\min R(0))$. *Why:* the maximum principle applied to a flow, in the form Hamilton used.

## Leaves the reader with
- Terms: Laplacian comparison, Riccati inequality, volume comparison, Busemann function, splitting, gradient estimate, harmonic map, tension field, minimal submanifold, Jacobi operator, stability, monotonicity, mean curvature flow, Ricci flow, DeTurck trick, Yamabe invariant, conformal Laplacian, constraint equations, ADM mass.
- Notation: $\mathrm{sn}_k$, $\tau(u)$, $E(u)$, $\vec H$, $L=\Delta+|A|^2+\operatorname{Ric}(\nu,\nu)$, $\partial_tg=-2\operatorname{Ric}$, $Y(M,[g])$.
- Results: Laplacian comparison (Riccati plus Cauchy-Schwarz on the Hessian). Bishop-Gromov (integrate the comparison over spheres). Monotonicity (first variation with the position field). Scalar curvature lower bound under Ricci flow (maximum principle). Yau's estimate, Cheeger-Gromoll, Eells-Sampson, DeTurck (L2). Huisken, Hamilton, Yamabe, positive mass (L1).

## Removal test
D-DG loses its analytic toolkit; D-AP loses the geometric PDEs that are its most visible applications; D-MG loses comparison geometry, which the synthetic theory of S34 abstracts; D-MP loses the geometric side of general relativity.

## Builder notes
Petersen chapters 7 and 9 for beats 1 and 2; Schoen-Yau chapters I to III for beats 1 to 3 and 5; Colding-Minicozzi chapters 1 to 3 for beats 4 and 5; Topping and Chow-Knopf for Ricci flow, Mantegazza for mean curvature flow; Lee-Parker for the Yamabe problem. Pitfall: the distance function is not smooth on the cut locus; state comparison in the barrier sense and do not hide the issue. At build time check recent progress (mean curvature flow singularities, scalar curvature rigidity) for the forward pointers.
