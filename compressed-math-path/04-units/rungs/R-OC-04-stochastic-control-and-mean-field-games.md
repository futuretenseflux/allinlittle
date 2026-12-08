---
id: R-OC-04
title: 'Stochastic control and mean-field games'
kind: field
hours: 24
requires: [R-OC-03, S27, T06.12]
destinations: [D-OC, D-PR, D-AM]
moves_used: [FIX, DUALIZE, RANDOMIZE, EXTREMIZE, BOUND, LOCALIZE]
cast: [random-walk, gaussian-bell]
sources: ['Fleming and Soner, Controlled Markov Processes and Viscosity Solutions, 2nd ed., Springer 2006', 'Pham, Continuous-time Stochastic Control and Optimization with Financial Applications, Springer 2009', 'Crandall, Ishii and Lions, User’s guide to viscosity solutions of second order partial differential equations, Bull. AMS 27 (1992) 1-67', 'Carmona and Delarue, Probabilistic Theory of Mean Field Games with Applications I and II, Springer 2018', 'Cardaliaguet, Delarue, Lasry and Lions, The master equation and the convergence problem in mean field games, arXiv:1509.02505', 'Peyre and Cuturi, Computational Optimal Transport, arXiv:1803.00567']
---
# R-OC-04 Stochastic control and mean-field games

## Purpose
Add noise to a control problem and the HJB equation becomes second order; add many interacting players and the equation couples to the law of the crowd. This rung teaches controlled diffusions, viscosity solutions as the right notion of solution, optimal stopping, the link with optimal transport (S34), and mean-field games, ending at the master equation and the convergence problem.

## Reader arrives knowing
- Deterministic optimal control, HJB and the viscosity-solution definition (R-OC-03).
- Ito calculus, SDEs, martingales, generators, Feynman-Kac (S27, T06.12).
- Optimal transport at the level of Kantorovich duality (T09.13; S34 helps but is not required).

## Narrative arc
- Hook: an investor chooses what fraction of wealth to hold in a risky asset. The answer is a constant, found by guessing $V(x)=x^{1-\gamma}/(1-\gamma)$ in a nonlinear PDE.
- Turn: when the value function is not smooth, what does the HJB equation mean? Test functions touch the graph from one side and pass the derivatives to a smooth substitute.
- Payoff: with many players, each optimizes against the average of the others; the limit is a forward-backward system coupling a HJB equation to a Fokker-Planck equation.

## Beats
1. [NEW] Controlled diffusions $dX=b(X,\alpha)dt+\sigma(X,\alpha)dW$; strong and weak formulations; the dynamic programming principle (L2, statement and idea: condition on the state at an intermediate time); the HJB equation and the verification theorem by Ito's formula (L3).
2. [MOVE:EXTREMIZE] Solvable cases. Linear-quadratic control with Riccati equation (L3, from R-OC-03 with noise). The Merton problem with power utility: the optimal risky fraction $(\mu-r)/(\gamma\sigma^2)$ (L3).
3. [MOVE:LOCALIZE] Viscosity solutions: definition by test functions at local extrema, consistency with classical solutions, stability under uniform limits (L3); comparison principle and uniqueness (L2; proof idea: double the variables and use the Crandall-Ishii lemma). The value function is the unique viscosity solution (L2).
4. [NEW] Optimal stopping as a free boundary problem: the variational inequality, smooth fit (L2), the perpetual American put in closed form (L3). Backward SDEs and the stochastic maximum principle (L1).
5. [MOVE:DUALIZE] Control and transport. The Benamou-Brenier dynamic formulation of $W_2$; entropic regularization, the Schrodinger bridge and Sinkhorn's algorithm (L2). Transport as a control problem with a terminal law constraint (L2).
6. [MOVE:FIX] Mean-field games. The $N$-player Nash equilibrium; the limit system (HJB backward, Fokker-Planck forward, coupled through $F(x,m)$) (L2). Existence by a fixed-point theorem (L2); uniqueness under Lasry-Lions monotonicity (L3, kernel: integrate the difference of the two solutions against the difference of the measures and use convexity of the Hamiltonian).
7. [NEW] The master equation on the Wasserstein space, the convergence problem (does the $N$-player equilibrium converge to the mean-field one, with what rate?), and propagation of chaos (L1, from Cardaliaguet-Delarue-Lasry-Lions). Mean-field control versus mean-field games (L1-L2). Computational mean-field games and learning (L1).

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Let $V\in C^{1,2}$ solve the HJB equation with terminal condition $g$. Prove by Ito's formula that $V\le J(\alpha)$ for every admissible control, and that equality holds for a maximizer of the Hamiltonian. *Why:* the verification theorem is the template for all HJB arguments.
**P2** [wield · compute · tags: APM-P-011] @beat-2 — Solve the Merton problem with CRRA utility and derive the constant fraction $\pi^*=(\mu-r)/(\gamma\sigma^2)$ by the ansatz $V=f(t)x^{1-\gamma}/(1-\gamma)$. *Why:* the classic closed form and the ansatz method.
**P3** [forge · prove · tags: LOCALIZE] @beat-3 — Show $u(x)=1-|x|$ is a viscosity solution of $|u'|-1=0$ on $(-1,1)$ with $u(\pm1)=0$ and that $|x|-1$ is not. *Why:* the definition used at the one point where it matters.
**P4** [wield · compute · tags: EXTREMIZE] @beat-4 — For the perpetual American put with strike $K$, rate $r$ and volatility $\sigma$, with $\beta=2r/\sigma^2$, derive the exercise boundary $x^*=\beta K/(1+\beta)$ by smooth fit. *Why:* a free boundary problem solved by hand.
**P5** [wield · algorithm · tags: FIX] @beat-5 — Derive the Sinkhorn iteration as alternating scaling $P=\mathrm{diag}(a)K\mathrm{diag}(b)$ with $K=e^{-C/\varepsilon}$, and show the fixed point has the prescribed marginals. *Why:* a fixed-point algorithm for entropic transport.
**P6** [forge · prove · tags: FIX] @beat-6 — Assume $H$ is strictly convex and $F$ satisfies $\int(F(x,m_1)-F(x,m_2))\,d(m_1-m_2)\ge0$ with equality only if $m_1=m_2$. Prove that the mean-field game system has at most one solution. *Why:* the Lasry-Lions uniqueness argument.
**P7** [probe · explain · tags: DUALIZE] @beat-7 — Explain when the mean-field game equilibrium minimizes a social planner's cost, using the case where $F$ is the derivative of a potential, and give an example where the two differ. *Why:* separates equilibrium from optimum in the large-population limit.

## Leaves the reader with
- Terms: controlled diffusion, dynamic programming principle, viscosity solution, comparison principle, smooth fit, Schrodinger bridge, Nash equilibrium, mean-field game system, monotonicity condition, master equation, propagation of chaos.
- Results: the verification theorem; the Merton solution; uniqueness of viscosity solutions (idea); Lasry-Lions uniqueness (kernel above).

## Removal test
Without it, D-OC loses stochastic control and games, D-PR loses the control-theoretic side of diffusion theory, and D-AM loses the mathematics of finance and crowd models.

## Builder notes
Beats 1 to 4 follow Fleming-Soner, Pham and Crandall-Ishii-Lions; beats 6 and 7 follow Carmona-Delarue and the CDLL paper; beat 5 follows Peyre-Cuturi. State, do not prove, the comparison theorem and the master equation results. Check at build time the state of the art on rates of convergence in the convergence problem and on numerical methods for mean-field games.
