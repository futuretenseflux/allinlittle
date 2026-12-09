---
id: D-OC
title: 'Optimization and control'
arxiv: math.OC
msc: ['49', '90', '93']
ladder: [S30, R-OC-01, R-OC-02, R-OC-03, S27, R-OC-04, F1, F2]
optional: [S34]
hours: 194
as_of: '2026-12'
---
# D-OC Optimization and control

## Scope
Optimization asks for the best element of a set; control asks for the best way to steer a system over time. The field has five main strands: nonlinear and nonconvex optimization with variational analysis; combinatorial and integer optimization with semidefinite and sum-of-squares relaxations; control theory (stabilization, optimal control, robustness); stochastic control and games, including mean-field games; and the control of partial differential equations together with shape optimization. Its neighbors are D-NA (algorithms, discretization), D-ML (training dynamics), D-CS and D-CO (algorithms and polytopes), D-PR (diffusions), D-AP (Hamilton-Jacobi equations, viscosity solutions) and D-MG (optimal transport).

The trunk gives convex optimization, LP duality and, only at the level of recognition, Pontryagin's principle and dynamic programming (T09.13). This ladder rebuilds control from there.

## The ladder
A reader who skipped the trunk needs T09.13 (convexity and duality), T09.09 (stability of flows), T03.05 (characteristic polynomial), T11.06 and T11.07 (algorithms and NP-completeness), and T06.12 (Ito calculus).

1. **S30 Convex optimization and first-order methods** (20 h). Rates, acceleration, lower bounds, proximal methods, a first view of nonconvex landscapes.
2. **R-OC-01 Nonlinear optimization and variational analysis** (22 h). Generalized derivatives, Ekeland's principle, SQP, complexity of finding stationary points, the Kurdyka-Lojasiewicz inequality.
3. **R-OC-02 Combinatorial and integer optimization, semidefinite hierarchies** (22 h). Total unimodularity, cutting planes, integer programming in fixed dimension, rounding of semidefinite programs, sum of squares, extension complexity.
4. **R-OC-03 Control theory** (22 h). Controllability, LQR, the maximum principle, dynamic programming, nonlinear controllability, robustness and learning. Starts from the trunk's L1 account of Pontryagin and HJB and proves them.
5. **S27 Stochastic analysis** (24 h). Needed for diffusions, Girsanov, Feynman-Kac.
6. **R-OC-04 Stochastic control and mean-field games** (24 h). HJB, viscosity solutions, optimal stopping, optimal transport and Schrodinger bridges, mean-field games.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: **S34 Optimal transport and metric measure spaces** (20 h), useful for the transport thread of R-OC-04 and for gradient-flow viewpoints. The reader can do the ladder without it.

Total about 194 hours (214 with S34).

## Frontier seed
Identifiers were opened in 2026-10 to 2026-12 unless marked `[unverified]`.

### Landmark results
- **Almost-linear time maximum flow.** Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva, *Maximum flow and minimum-cost flow in almost-linear time*, arXiv:2203.00671 (2022), using an interior-point method driven by approximate minimum-ratio cycles. A deterministic version: van den Brand et al., arXiv:2309.16629 (2023).
- **LP in matrix-multiplication time.** Cohen, Lee and Song, arXiv:1810.07896 (2018): linear programs solved in time about $n^{\omega}\log(n/\delta)$.
- **Faster integer programming.** Reis and Rothvoss, *The subspace flatness conjecture and faster integer programming*, arXiv:2303.14605 (2023): the covering radius of a convex body is within a factor $O(\log^3 2n)$ of the Kannan-Lovasz volume bound, nearly settling Dadush's conjecture and giving a faster randomized algorithm.
- **The Hirsch conjecture fails.** Santos, arXiv:1006.2814, Ann. Math. 176 (2012): a 43-dimensional polytope with 86 facets whose diameter exceeds the Hirsch bound. The polynomial Hirsch question remains open `[from memory]`.
- **Limits of relaxations.** Rothvoss, arXiv:1311.2369: the matching polytope has exponential extension complexity. Lee, Raghavendra and Steurer, arXiv:1411.6317: super-polynomial lower bounds on SDP relaxation size. Barak, Hopkins, Kelner, Kothari, Moitra and Potechin, arXiv:1604.03084: a nearly tight sum-of-squares lower bound for planted clique, introducing pseudo-calibration.
- **Complexity of nonconvex optimization.** Carmon, Duchi, Hinder and Sidford, arXiv:1710.11606: matching lower bounds for finding stationary points, so gradient descent and cubic regularization are worst-case optimal. Jin, Ge, Netrapalli, Kakade and Jordan, arXiv:1703.00887: perturbed gradient descent escapes saddle points at nearly dimension-free cost.
- **Silver stepsizes.** Altschuler and Parrilo, arXiv:2309.07879 (2023): a nonconstant stepsize schedule for gradient descent that accelerates beyond constant stepsizes without momentum; the exponent about 0.79 in the condition number lies between plain and Nesterov-accelerated rates. Check the exact statement before citing.
- **Mean-field games.** Cardaliaguet, Delarue, Lasry and Lions, *The master equation and the convergence problem in mean field games*, arXiv:1509.02505 (2015): well-posedness of the master equation and convergence of $N$-player Nash equilibria to the mean-field limit.
- **Computational optimal transport.** Cuturi, *Sinkhorn distances*, arXiv:1306.0895 (2013), and Peyre and Cuturi, *Computational Optimal Transport*, arXiv:1803.00567.
- **Learning and control.** Dean, Mania, Matni, Recht and Tu, arXiv:1710.01688: sample complexity of LQR with unknown dynamics. Hazan and Singh, *Introduction to online control*, arXiv:2211.09619 (revised 2026).
- **ICM 2026.** Enrique Zuazua gave a Special Section Lecture on control theory, "Machine Learning and Control: Foundations, Advances, and Perspectives" (Philadelphia, July 2026).

### Active programs and open problems
- The polynomial Hirsch conjecture and whether LP has a strongly polynomial algorithm. `[from memory]`
- Exactly what acceleration without momentum can achieve (the silver-stepsize thread) and lower bounds for it.
- Whether integer programming in $n$ dimensions can be done in time $2^{O(n)}$; the best known bounds are near $(\log n)^{O(n)}$ per Reis-Rothvoss (check the abstract). `[verify]`
- Sum-of-squares as a universal algorithm for average-case problems, and where it fails (Barak et al.).
- Rates for the convergence problem in mean-field games, games with common noise or with finite state, and numerical methods. `[from memory]`
- Control of PDEs under constraints, and learning-based and data-driven control with guarantees (Zuazua; Hazan-Singh).
- Optimal control of systems with unknown or adversarial dynamics: regret and sample complexity.

### On-ramps
- Boyd and Vandenberghe, *Convex Optimization*, Cambridge 2004; Rockafellar and Wets, *Variational Analysis*, Springer; Nocedal and Wright, *Numerical Optimization*, Springer.
- Schrijver, *Combinatorial Optimization*, Springer; Blekherman, Parrilo and Thomas (eds.), *Semidefinite Optimization and Convex Algebraic Geometry*, SIAM.
- Sontag, *Mathematical Control Theory*, Springer; Coron, *Control and Nonlinearity*, AMS 2007 (for PDE); Henrot and Pierre, *Shape Variation and Optimization*, EMS 2018; Fleming and Soner, *Controlled Markov Processes and Viscosity Solutions*, Springer; Carmona and Delarue, *Probabilistic Theory of Mean Field Games*, Springer.

### Where the field talks
arXiv math.OC (with cs.DS, cs.LG and eess.SY cross-lists); SIAM J. Optimization, SIAM J. Control and Optimization, Math. Programming, Math. of Operations Research, ESAIM COCV; meetings: ISMP, IPCO, CDC, COLT and NeurIPS for learning-theoretic optimization. Exact 2027 dates `[unverified]`.

## F1 Frontier map: instructions for this field
Search arXiv math.OC for the last 24 months and the proceedings of the last ISMP, IPCO, FOCS, STOC and ICM. Cover at least: fast flow and LP algorithms and their data structures; integer programming and flatness; sum-of-squares and hierarchy lower bounds; first-order methods (stepsize design, performance estimation, nonconvex complexity); mean-field games and McKean-Vlasov control; learning and control; control of PDE and shape optimization (this thread has no rung in the ladder: treat it as an extension, using Coron and Zuazua as entry points); optimal transport in optimization. For each thread say what part of the ladder is needed and what is not covered.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Carmon, Duchi, Hinder and Sidford, arXiv:1710.11606. Reproduce: the lower-bound construction for first-order methods in the smooth case.
- Dean, Mania, Matni, Recht and Tu, arXiv:1710.01688. Reproduce: the certainty-equivalence bound for scalar LQR.
- Altschuler and Parrilo, arXiv:2309.07879. Reproduce: the recursive schedule for 2 and 4 steps on quadratics.
- Cardaliaguet, Delarue, Lasry and Lions, arXiv:1509.02505, the introduction and the linear-quadratic example.

Starter exercises:
1. For the scalar LQR, derive an explicit constant in the suboptimality bound as a function of the estimation error, and test it by simulation.
2. Compute the silver stepsize schedule for $2^k$ steps on quadratics and compare with Chebyshev stepsizes.
3. Solve a linear-quadratic mean-field game in closed form and compare with the $N$-player equilibrium for $N=2,\dots,20$.
4. Compute the extension complexity of a small polytope by exhaustive search over nonnegative factorizations, and compare to its facet and vertex counts.
5. Build a stable gradient flow example where the Kurdyka-Lojasiewicz exponent is $1/2$ versus $3/4$ and compare rates.

## Honest notes
- The ladder does not reach: control of PDE (observability inequalities, Carleman estimates), shape optimization and topology optimization, geometric control on manifolds, large-scale stochastic programming, and continuous-time reinforcement learning. They are covered as F1 extensions only.
- Design change from the skeleton: the skeleton lists five field-rung topics; control of PDE and shape optimization was left without a rung, because a 20-hour rung would need a second semester of PDE theory (Carleman estimates, shape derivatives) that no shared rung supplies. Stochastic control and mean-field games were joined in one rung. S34 was made optional.
- The trunk B19 note stated that Pontryagin and LQR were taught only at L1; R-OC-03 therefore proves them for the first time and takes a full 22 hours.
- Not verified: the exact exponent of the Reis-Rothvoss running time (only the flatness bound was read); the statement of the silver-stepsize theorem beyond the abstract summary; 2027 conference dates; all items marked from memory.
