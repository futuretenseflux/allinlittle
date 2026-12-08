---
id: S34
title: 'Optimal transport and metric measure spaces'
kind: shared
hours: 20
requires: [T09.13, T08.07, T06.09]
destinations: [D-MG, D-AP, D-PR, D-DG, D-ML, D-OC]
moves_used: [EXTREMIZE, DUALIZE, COMPACTIFY, BOUND, DEFORM, COMPUTE]
cast: [gaussian-bell, random-walk, torus, sphere]
sources: ['Villani, Topics in Optimal Transportation, Graduate Studies in Mathematics 58, AMS, 2003', 'Villani, Optimal Transport: Old and New, Grundlehren 338, Springer, 2009', 'Santambrogio, Optimal Transport for Applied Mathematicians, Progress in Nonlinear Differential Equations and Their Applications 87, Birkhauser, 2015', 'Ambrosio, Gigli and Savare, Gradient Flows in Metric Spaces and in the Space of Probability Measures, 2nd ed., Birkhauser, 2008', 'Figalli and Glaudo, An Invitation to Optimal Transport, Wasserstein Distances, and Gradient Flows, EMS Press, 2021', 'Jordan, Kinderlehrer and Otto, The variational formulation of the Fokker-Planck equation, SIAM Journal on Mathematical Analysis 29 (1998) 1-17', 'Brenier, Polar factorization and monotone rearrangement of vector-valued functions, Communications on Pure and Applied Mathematics 44 (1991) 375-417', 'Lott and Villani, Ricci curvature for metric-measure spaces via optimal transport, Annals of Mathematics 169 (2009) 903-991', 'Sturm, On the geometry of metric measure spaces I and II, Acta Mathematica 196 (2006) 65-131 and 133-177', 'Burago, Burago and Ivanov, A Course in Metric Geometry, Graduate Studies in Mathematics 33, AMS, 2001']
---
# S34 Optimal transport and metric measure spaces

## Purpose
The reader learns the theory of optimal transport: the Monge and Kantorovich problems, duality, Brenier's theorem, the Wasserstein distance and its geodesics, displacement convexity, gradient flows in Wasserstein space, and the functional inequalities that follow. Then the metric side: Gromov-Hausdorff convergence and the synthetic definition of Ricci curvature bounded below. This opens a meeting point of analysis, geometry, probability, statistics and machine learning.

## Reader arrives knowing
- Linear programming duality, Farkas, convex conjugates and the biconjugate theorem, subdifferentials (T09.13).
- Convergence in distribution, tightness and Prokhorov, relative entropy (T06.09).
- Ricci curvature, Jacobi fields, Bishop-Gromov at level L2 (T08.07).
- Weak-star compactness and the direct method (T09.02); push-forward measures (T06.01).

## Narrative arc
- Hook: Move a pile of sand into a hole at least cost. Monge posed it in 1781; there may be no optimal map at all.
- Turn: Allow mass to split (Kantorovich), and the problem becomes an infinite-dimensional linear program with a dual. For quadratic cost the solution is the gradient of a convex function.
- Payoff: The heat equation is the gradient flow of entropy for the Wasserstein distance; Ricci curvature bounded below is equivalent, on manifolds, to convexity of entropy along transport geodesics, which makes sense on any metric measure space and survives limits.

## Beats
1. [MOVE:EXTREMIZE] The Monge problem and its failure (a Dirac cannot be split by a map); couplings and the Kantorovich problem; the discrete case as an assignment problem; existence of optimal plans by tightness and lower semicontinuity.
2. [MOVE:DUALIZE] Kantorovich duality (L2 in general, L3 for finitely supported measures via LP duality); $c$-concave potentials; $c$-cyclical monotonicity of optimal supports; Kantorovich-Rubinstein: $W_1$ as a supremum over 1-Lipschitz functions.
3. [NEW] Brenier's theorem: for quadratic cost and absolutely continuous source the optimal plan is a map $\nabla\varphi$ with $\varphi$ convex, unique (L3 modulo duality); the Monge-Ampere equation (L1); monotone rearrangement in one dimension; Gaussians move by linear maps.
4. [MOVE:COMPACTIFY] The Wasserstein space $P_2$ with $W_2$: a metric; convergence equals weak convergence plus second moments (L2); displacement interpolation as geodesics; Otto's formal Riemannian structure (L2).
5. [MOVE:BOUND] Displacement convexity of entropy (McCann); Brunn-Minkowski by transport (L2); logarithmic Sobolev and Talagrand's inequality $W_2(\mu,\gamma)^2\le2D(\mu\|\gamma)$ for the standard Gaussian (L2); concentration of measure from transport inequalities (L2).
6. [MOVE:DEFORM] Gradient flows in metric spaces by minimizing movements; the Jordan-Kinderlehrer-Otto scheme: Fokker-Planck as the gradient flow of free energy (L2); exponential convergence to equilibrium from convexity.
7. [MOVE:COMPUTE] Entropic regularization and Sinkhorn's algorithm (L1), as used in statistics and machine learning. Gromov-Hausdorff distance; Gromov precompactness under $\operatorname{Ric}\ge K$ and $\dim\le n$ (L2); measured Gromov-Hausdorff convergence; the curvature-dimension condition $CD(K,N)$ of Sturm and Lott-Villani and its stability (L2); RCD spaces (L1).

## Problems
**P1** [discover · counterexample · tags: EXTREMIZE] @beat-1 — Show no map pushes $\delta_0$ to $\tfrac12\delta_{-1}+\tfrac12\delta_1$, and describe all couplings of the two. *Why:* creates the need for Kantorovich's relaxation.
**P2** [wield · algorithm · tags: COMPUTE] @beat-1 — Show transport between two uniform $n$-point measures is a linear program over doubly stochastic matrices, and by Birkhoff-von Neumann has an optimal plan that is a permutation. *Why:* Monge and Kantorovich agree in the discrete case; LP from T09.13 at work.
**P3** [forge · prove · tags: DUALIZE] @beat-2 — For finitely supported measures, prove that the support of an optimal plan is $c$-cyclically monotone; for quadratic cost show this is cyclical monotonicity and, by Rockafellar's theorem (stated), lies in the subdifferential of a convex function. *Why:* the route from optimality to Brenier's convex potential.
**P4** [wield · compute · tags: EXTREMIZE] @beat-3 — In one dimension show the optimal map for any convex cost is $F_\nu^{-1}\circ F_\mu$, and that $W_2(N(m_1,\sigma_1^2),N(m_2,\sigma_2^2))^2=(m_1-m_2)^2+(\sigma_1-\sigma_2)^2$. *Why:* the explicit cases every claim is checked against.
**P5** [wield · prove · tags: BOUND] @beat-5 — For $\mu_t$ the law of $(1-t)X+tT(X)$ with $T(x)=ax+b$, $a>0$, show the entropy $\int\rho_t\log\rho_t$ equals $\int\rho_0\log\rho_0-\log((1-t)+ta)$, a convex function of $t$. *Why:* displacement convexity where the computation is one line.
**P6** [connect · compute · tags: DEFORM] @beat-6 — Do one JKO step for the heat equation within centered Gaussians: minimize $W_2^2/(2\tau)$ plus entropy over $N(0,s^2)$, starting from $N(0,s_k^2)$. Show $s^2-s\,s_k=\tau$, and that as $\tau\to0$ the variance grows at rate 2, as for $\partial_t\rho=\Delta\rho$. *Why:* the heat equation recovered as a gradient flow by hand.
**P7** [probe · counterexample · tags: COMPACTIFY] @beat-7 — Show the flat tori $\mathbb{R}^2/(\mathbb{Z}\times\varepsilon\mathbb{Z})$ converge in the Gromov-Hausdorff sense to a circle as $\varepsilon\to0$, so dimension can drop under limits with $\operatorname{Ric}=0$; explain why the measures must be renormalized for measured convergence. *Why:* why synthetic curvature must carry a dimension parameter and a measure.

## Leaves the reader with
- Terms: transport map, coupling, transport plan, Kantorovich duality, $c$-concave, cyclical monotonicity, Brenier map, Monge-Ampere equation, Wasserstein distance, displacement interpolation, displacement convexity, Talagrand inequality, logarithmic Sobolev inequality, minimizing movement, JKO scheme, entropic regularization, Gromov-Hausdorff distance, measured Gromov-Hausdorff convergence, curvature-dimension condition, RCD space.
- Notation: $T_\#\mu$, $\Pi(\mu,\nu)$, $W_p$, $P_2(X)$, $\mu_t$, $D(\mu\|\nu)$, $d_{GH}$, $CD(K,N)$.
- Results: existence of optimal plans (tightness plus lower semicontinuity). Discrete duality (LP). Cyclical monotonicity of optimal supports (reroute along a cycle). Brenier (cyclical monotonicity plus Rockafellar). One-dimensional transport by quantiles. JKO (L2). Gromov precompactness and stability of $CD(K,N)$ (L2).

## Removal test
D-MG loses the synthetic theory of curvature, its central current topic; D-AP loses Wasserstein gradient flows; D-PR loses transport inequalities and concentration; D-DG loses the transport characterization of Ricci bounds; D-ML and D-OC lose Wasserstein distances, Sinkhorn and the transport view of generative models.

## Builder notes
Figalli-Glaudo for beats 1 to 4 and 6 (shortest complete path); Villani 2003 for beats 1 to 5 with many exercises; Santambrogio for the applied and computational side (beat 7, Sinkhorn); Ambrosio-Gigli-Savare for gradient flows in full; Villani 2009 part III with Sturm and Lott-Villani for beat 7; Burago-Burago-Ivanov for Gromov-Hausdorff. Pitfall: Talagrand's constant depends on the normalization of relative entropy and of the Gaussian; state the standard Gaussian case only.
