---
id: R-OC-01
title: 'Nonlinear optimization and variational analysis'
kind: field
hours: 22
requires: [T09.13, S30]
destinations: [D-OC, D-ML]
moves_used: [EXTREMIZE, LINEARIZE, BOUND, DUALIZE, FIX, COMPACTIFY]
cast: [delta-and-bump, monsters]
sources: ['Rockafellar and Wets, Variational Analysis, Springer 1998', 'Clarke, Optimization and Nonsmooth Analysis, SIAM 1990', 'Nocedal and Wright, Numerical Optimization, 2nd ed., Springer 2006', 'Bertsekas, Nonlinear Programming, 3rd ed., Athena Scientific 2016', 'Carmon, Duchi, Hinder and Sidford, Lower bounds for finding stationary points I, arXiv:1710.11606', 'Jin, Ge, Netrapalli, Kakade and Jordan, How to escape saddle points efficiently, arXiv:1703.00887']
---
# R-OC-01 Nonlinear optimization and variational analysis

## Purpose
Convex theory (S30) is clean because every local minimum is global. Most problems that matter are not convex, and many are not smooth. This rung gives the reader the calculus that survives (generalized derivatives, normal cones, metric regularity), the algorithms that use it (sequential quadratic programming, augmented Lagrangians, trust regions), and a precise sense of what can and cannot be guaranteed without convexity.

## Reader arrives knowing
- KKT conditions and constraint qualifications, Lagrangian duality, Newton and gradient methods with rates (T09.13).
- Subdifferential calculus, Fenchel duality, proximal methods, convergence rates for first-order methods, and a first look at nonconvex landscapes (S30).
- Compactness and the direct method (T09.02).

## Narrative arc
- Hook: $f(x)=|x|$ has no derivative at its minimum, yet 0 is clearly stationary. And $-|x|$ has a kink at a maximum that every convex subgradient rule misses.
- Turn: define derivatives by what they can say about nearby points rather than a formula: subdifferentials as sets, tangent and normal cones as limits.
- Payoff: first-order necessary conditions for general constrained nonsmooth problems, the Ekeland principle for existence without compactness, and the honest rates of algorithms for finding stationary points.

## Beats
1. [NEW] Nonsmooth stationarity: Frechet, limiting (Mordukhovich) and Clarke subdifferentials of locally Lipschitz functions; Clarke's formula by Rademacher's theorem (L2). Tangent and normal cones to nonconvex sets; Fermat's rule $0\in\partial f(\bar x)$ at a local minimum (L3 for the Frechet version).
2. [MOVE:EXTREMIZE] Ekeland's variational principle: an approximate minimizer of a lower semicontinuous function on a complete metric space is an exact minimizer of a perturbed function (L3). Kernel: follow a sequence of nested sets each defined by a descent condition; completeness gives a point in their intersection. Applications to existence, the Caristi fixed point theorem, and the Bishop-Phelps theorem (L2).
3. [MOVE:LINEARIZE] Constraint systems and metric regularity: the Lyusternik-Graves theorem, openness at a linear rate, and Robinson stability of a constraint system under perturbation (L2). Mangasarian-Fromovitz and linear independence qualification; second-order necessary and sufficient conditions on the critical cone (L2).
4. [MOVE:FIX] Algorithms for constrained smooth problems: sequential quadratic programming as Newton on the KKT system and its local quadratic rate (L3 for the equality-constrained case); augmented Lagrangians as a primal-dual fixed point (L2); trust-region and cubic-regularized Newton with global guarantees (L2). Active-set versus interior-point methods in the nonconvex setting (L1).
5. [MOVE:BOUND] Complexity without convexity. Gradient descent finds a point with $\|\nabla f\|\le\varepsilon$ in $O(\varepsilon^{-2})$ iterations (L3). Cubic regularization improves to $O(\varepsilon^{-3/2})$ and the lower bounds of Carmon et al. show that these rates cannot be improved by any method that uses only derivatives of the stated order (L2, statement and idea).
6. [NEW] Saddle points and landscapes: strict saddle property, escape by perturbation, and the poly-log dimension dependence of perturbed gradient descent (L2). Nonconvex problems with benign landscapes (matrix completion, phase retrieval) (L1).
7. [MOVE:COMPACTIFY] Convergence of descent methods for nonsmooth and nonconvex functions via the Kurdyka-Lojasiewicz inequality: bounded sequences converge to critical points for semi-algebraic functions (L2; kernel: the desingularizing function turns function decrease into finite length of the trajectory). Where it fails and what it costs to verify (L1).

## Problems
**P1** [wield · compute · tags: APM-T-007] @beat-1 — Compute the Clarke and the limiting subdifferential of $f(x,y)=|x|-|y|$ at the origin and of $f(x)=-|x|$ at 0, and find which satisfy Fermat's rule at the local maximum. *Why:* shows the difference between the generalized derivatives on the smallest cases.
**P2** [forge · prove · tags: APM-T-006, EXTREMIZE] @beat-2 — Prove Ekeland's principle and derive from it that a lower semicontinuous, bounded below function on a complete metric space whose slope is small near its infimum has an infimum that is approximately a stationary point. *Why:* the reader builds the tool that replaces compactness.
**P3** [probe · counterexample · tags: APM-T-008] @beat-3 — Show that $\min x$ subject to $x^2\le0$ has the minimizer $0$ but no KKT multiplier, because MFCQ fails there. Find the Fritz John multipliers $(\mu_0,\mu_1)$ and see that $\mu_0=0$. *Why:* qualification conditions are not decoration.
**P4** [forge · prove · tags: APM-T-011] @beat-4 — Show that SQP for $\min f(x)$ subject to $c(x)=0$ is Newton's method on the KKT system, and prove local quadratic convergence under LICQ and second-order sufficiency. *Why:* the standard algorithm as a Newton fixed-point.
**P5** [forge · prove · tags: APM-T-010] @beat-5 — For $L$-smooth $f$ bounded below, prove that gradient descent with step $1/L$ satisfies $\min_{j\le k}\|\nabla f(x_j)\|^2\le 2L(f(x_0)-f_*)/(k+1)$, hence $O(\varepsilon^{-2})$ iterations. Then explain why a lower bound for all gradient-based methods needs a hard function and cannot come from this proof. *Why:* the upper bound the lower-bound theorem is measured against.
**P6** [wield · explain · tags: APM-P-006] @beat-6 — For $f(x,y)=x^2-y^2$ find the set of initial points from which gradient descent converges to the saddle, and show that it has measure zero. *Why:* the stable manifold argument behind saddle avoidance.
**P7** [connect · prove · tags: COMPACTIFY] @beat-7 — Verify the Kurdyka-Lojasiewicz inequality at 0 for $f(x)=x^4$ with desingularizer $\varphi(s)=s^{1/4}$, then use it to show finite length of gradient descent iterates. *Why:* the concrete form of the abstract theorem.

## Leaves the reader with
- Terms: Frechet, limiting and Clarke subdifferential, normal cone, metric regularity, MFCQ, critical cone, SQP, augmented Lagrangian, strict saddle, KL inequality.
- Results: Fermat's rule for the Frechet subdifferential; Ekeland's principle (kernel above); local quadratic convergence of SQP; the $\varepsilon^{-2}$ and $\varepsilon^{-3/2}$ complexity rates and the lower-bound statement.

## Removal test
Without it, D-OC loses nonsmooth and nonconvex theory, and D-ML loses the rigorous account of training dynamics and landscapes.

## Builder notes
Beats 1 to 3 follow Rockafellar-Wets and Clarke; 4 follows Nocedal-Wright; 5 and 6 follow the cited papers. Re-check the state of the art on complexity lower bounds; the area has moved since 2017.
