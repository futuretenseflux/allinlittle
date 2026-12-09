---
id: R-OC-03
title: 'Control theory: from Pontryagin to robust and learning-based control'
kind: field
hours: 22
requires: [T09.13, T09.09, T03.05]
destinations: [D-OC, D-DS, D-AM]
moves_used: [LINEARIZE, SPLIT, EXTREMIZE, DUALIZE, FIX, BOUND]
cast: [oscillator, matrices-2x2]
sources: ['Sontag, Mathematical Control Theory, 2nd ed., Springer 1998', 'Liberzon, Calculus of Variations and Optimal Control Theory: A Concise Introduction, Princeton 2012', 'Bressan and Piccoli, Introduction to the Mathematical Theory of Control, AIMS 2007', 'Zhou, Doyle and Glover, Robust and Optimal Control, Prentice Hall 1996', 'Dean, Mania, Matni, Recht and Tu, On the sample complexity of the linear quadratic regulator, arXiv:1710.01688', 'Hazan and Singh, Introduction to online control, arXiv:2211.09619']
---
# R-OC-03 Control theory: from Pontryagin to robust and learning-based control

## Purpose
The trunk (T09.13) states Pontryagin's principle and dynamic programming at the level of recognition. This rung rebuilds both with proofs for linear systems, brings the nonlinear theory to a working level, and adds stabilization, robustness and the recent link with learning. After it the reader can read a paper on control, and knows where the optimization and the analysis of ODEs meet.

## Reader arrives knowing
- Pontryagin's principle and the Hamilton-Jacobi-Bellman equation as statements, at L1 (T09.13).
- Stability, Lyapunov functions, linearization at equilibria (T09.09); the matrix exponential and characteristic polynomial (T03.05).
- Convex duality, KKT conditions and quadratic programs (T09.13).

## Narrative arc
- Hook: an inverted pendulum balanced on a cart. The linearization says it can be stabilized; how much control energy does that cost, and what if the model is wrong by ten percent?
- Turn: controllability is a rank condition, optimal control is an extremum in function space, and both have a dual (observability, the costate).
- Payoff: LQR derived from dynamic programming, the maximum principle proved by needle variations, and the first robustness and learning results.

## Beats
1. [NEW] The control system $\dot x=f(x,u)$, admissible controls, reachable sets. For linear systems $\dot x=Ax+Bu$: the controllability Gramian and the Kalman rank condition (L3; kernel: a direction orthogonal to all reachable states is annihilated by $e^{tA}B$, differentiate at 0 and use Cayley-Hamilton). The Hautus test (L2). Observability as the dual statement (DUALIZE) and the Kalman decomposition (L2).
2. [MOVE:SPLIT] Feedback: pole placement for controllable systems (L3 for single input); observers and the separation principle (L2); stabilizability and detectability as the weakest hypotheses needed.
3. [MOVE:EXTREMIZE] The linear-quadratic regulator. Guess $V(x)=x^{\mathsf T}Px$ in the dynamic programming equation to derive the Riccati equation and the feedback $u=-R^{-1}B^{\mathsf T}Px$ (L3). The algebraic Riccati equation, existence of a stabilizing solution under stabilizability and detectability (L2). The Kalman filter as the dual problem and LQG (L2).
4. [MOVE:LINEARIZE] Pontryagin's maximum principle for $\dot x=f(x,u)$, $u\in U$: statement with Hamiltonian, adjoint equation, transversality, maximum condition (L3). Proof idea by needle variations: perturb the control on a tiny interval, the cone of attainable variations of the endpoint is convex, and separation gives the costate (L2). Bang-bang control and the time-optimal double integrator with its switching curve (L3). Filippov existence (L2), singular arcs and abnormal extremals (L1).
5. [NEW] Dynamic programming for nonlinear deterministic control. Value function, dynamic programming principle, HJB equation, verification theorem (L3). The value function is rarely smooth; viscosity solutions defined by test functions (L2, definition only; the full theory is in R-OC-04). Where the value function is smooth, the costate is its gradient (L2).
6. [MOVE:BOUND] Nonlinear controllability and stabilization. Lie brackets, the Chow-Rashevskii theorem and bracket-generating systems (L2); the nonholonomic integrator and Brockett's necessary condition showing that smooth static feedback can fail even when the system is controllable (L2); control Lyapunov functions and Artstein-Sontag (L2); feedback linearization (L1).
7. [NEW] Robustness and learning. Small-gain theorem and the idea of $H_\infty$ control (L2 for the theorem, L1 for the Riccati solution). Learning for control: LQR with unknown dynamics, where estimation error $\varepsilon$ costs $O(\varepsilon^2)$ in suboptimality (L2, statement from Dean et al.); online nonstochastic control with regret bounds (L1). Control and machine learning as a current direction (L1).

## Problems
**P1** [forge · prove · tags: DUALIZE] @beat-1 — Prove the Kalman rank condition via the Gramian, then show observability of $(C,A)$ is controllability of $(A^{\mathsf T},C^{\mathsf T})$. *Why:* the basic theorem, with its duality.
**P2** [wield · compute · tags: APM-P-027] @beat-2 — For the double integrator $\ddot x=u$, find $K$ so that $u=-Kx$ places both closed-loop poles at $-1$, and show that $\dot x_1=x_1,\ \dot x_2=2x_2+u$ (scalar $u$) fails the rank condition and that no feedback stabilizes $x_1$. *Why:* one case where pole placement works and one where the rank condition fails.
**P3** [wield · compute · tags: APM-P-011] @beat-3 — For $\dot x=ax+bu$ with cost $\int_0^\infty(qx^2+ru^2)\,dt$, solve the algebraic Riccati equation, select the stabilizing root and give the closed-loop rate. *Why:* the scalar Riccati equation in closed form.
**P4** [wield · compute · tags: APM-T-017] @beat-4 — For $\ddot x=u$, $|u|\le1$, derive the switching curve $x_1=-\tfrac12x_2|x_2|$ and verify that from $(1,0)$ the minimal time to the origin is 2. *Why:* the standard worked example of the maximum principle.
**P5** [connect · prove · tags: LINEARIZE] @beat-5 — For the minimum-time problem $\dot x=u$, $|u|\le1$, show the value function is $|x|$ and compare the costate given by the maximum principle with $V'$ away from $0$. *Why:* the link between the two approaches.
**P6** [probe · counterexample · tags: APM-P-027] @beat-6 — For $\dot x_1=u_1,\ \dot x_2=u_2,\ \dot x_3=x_1u_2-x_2u_1$, verify controllability by Lie brackets, and use Brockett's condition to show no continuous static feedback makes the origin asymptotically stable. *Why:* controllable does not mean smoothly stabilizable.
**P7** [probe · explain · tags: BOUND] @beat-7 — Explain why certainty-equivalent LQR with estimate $(\hat A,\hat B)$ has suboptimality quadratic in the estimation error, and what changes when the estimate is not stabilizing. *Why:* the quantitative core of learning-based control.

## Leaves the reader with
- Terms: reachable set, controllability Gramian, observer, separation principle, Riccati equation, adjoint (costate), switching curve, value function, bracket-generating, control Lyapunov function, small gain, regret.
- Results: Kalman rank condition (kernel above); LQR by Riccati; the maximum principle with its proof idea; Brockett's condition; the quadratic-in-error suboptimality of certainty equivalence.

## Removal test
Without it, D-OC loses control theory, D-DS loses controlled dynamics, and R-OC-04 and the control-of-PDE part of F1 have no starting point.

## Builder notes
Beats 1 to 3 follow Sontag, 4 and 5 follow Liberzon and Bressan-Piccoli, 6 follows Sontag, 7 follows Zhou-Doyle-Glover and the cited papers. Do not prove the maximum principle in full for a general $U$; give the needle-variation proof for the unconstrained endpoint case. Learning and control moves fast; recheck the results of 2022 to 2026 at build time.
