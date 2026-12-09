---
id: R-CV-02
title: 'Pluripotential theory, complex Monge-Ampere equations and positivity'
kind: field
hours: 22
requires: [R-CV-01, S08, S07]
destinations: [D-CV]
moves_used: [EXTREMIZE, APPROXIMATE, COMPACTIFY, DEFORM, LINEARIZE, OBSTRUCT]
cast: [sphere, projective-plane, hyperbolic-plane]
sources: ['Demailly, Complex Analytic and Differential Geometry (online book), chapters III and VI', 'Kolodziej, The complex Monge-Ampere equation and pluripotential theory (Mem. Amer. Math. Soc. 178, 2005)', 'Darvas, Geometric pluripotential theory on Kahler manifolds, arXiv:1902.01982', 'Berman, Boucksom, Guedj and Zeriahi, A variational approach to complex Monge-Ampere equations, arXiv:0907.4490', 'Blocki, The complex Monge-Ampere operator in pluripotential theory (lecture notes, Jagiellonian University)']
---
# R-CV-02 Pluripotential theory, complex Monge-Ampere equations and positivity

## Purpose
After this rung the reader can define the complex Monge-Ampere operator on bounded plurisubharmonic functions, state and sketch Yau's solution of the Calabi conjecture, and use the pluripotential and variational approach to singular Kahler metrics. The reader can place recent work on constant-scalar-curvature Kahler metrics and on hyperbolicity on the map.

## Reader arrives knowing
- Plurisubharmonic functions, the $\bar\partial$-method, multiplier ideals (R-CV-01).
- Kahler metrics, the Ricci form, the $\partial\bar\partial$-lemma and Hodge theory (S08, S07).
- Elliptic regularity and Schauder estimates (T09.08, S07).
- The Poincare-Lelong idea from one variable (T07.04) and distributions (T06.07).

## Narrative arc
- Hook: in one variable a subharmonic function has a Laplacian that is a positive measure. In several variables the analog is the Monge-Ampere operator $(dd^cu)^n$, nonlinear in $u$, and it is a measure for bounded psh functions only because of integration by parts (Bedford-Taylor).
- Turn: solving $(\omega+dd^c\varphi)^n=e^f\omega^n$ prescribes the Ricci form of a Kahler metric. Yau's theorem solves it; pluripotential methods make it work for singular right-hand sides.
- Payoff: the Calabi-Yau theorem in outline; Kahler potentials as an infinite-dimensional space with geodesics solving a degenerate Monge-Ampere equation; the route to K-stability.
- Cliffhanger: existence of constant scalar curvature Kahler metrics and the properness conjectures.

## Beats
1. [NEW] Currents and positivity: positive $(1,1)$-currents; Poincare-Lelong formula $dd^c\log|f|=[Z_f]$ (L3 in one variable, L2 in general); Lelong numbers; Siu's analyticity of upper level sets (L1). Convention: $dd^c=\tfrac i\pi\partial\bar\partial$ so that $dd^c\log|z|=\delta_0$ on $\mathbb C$.
2. [MOVE:APPROXIMATE] The Bedford-Taylor definition of $(dd^cu)^n$ for locally bounded psh $u$ by approximation and integration by parts; continuity under monotone limits; the comparison principle (L2). Kernel: $dd^cu\wedge T$ is well defined as a current for bounded $u$ and closed positive $T$.
3. [MOVE:EXTREMIZE] Extremal functions and envelopes: the pluricomplex Green function, the Siciak-Zaharjuta function, Perron-Bremermann envelopes solve a homogeneous Monge-Ampere equation off the contact set (L2). Kernel: the upper regularization of a supremum of psh functions is psh.
4. [NEW] Yau's theorem: on a compact Kahler manifold the equation $(\omega+dd^c\varphi)^n=e^f\omega^n$ has a solution by the continuity method with $C^0$, $C^2$ and $C^{2,\alpha}$ estimates (L2 outline); Kolodziej's pluripotential $C^0$ estimate for $L^p$ data (L1). Consequence: every Kahler class on a manifold with $c_1=0$ contains a Ricci-flat metric.
5. [MOVE:COMPACTIFY] The variational approach: finite-energy classes, weak solutions and singular Kahler-Einstein metrics (L1); the space of Kahler potentials as an infinite-dimensional symmetric space with the Mabuchi metric, geodesics as solutions of a homogeneous Monge-Ampere equation on a strip (Semmes, Donaldson) (L2 statement); Darvas's metric completion (L1).
6. [MOVE:OBSTRUCT] Positivity and algebraic geometry: nef and big classes, Demailly's regularization (L1); Tian's properness conjectures and constant scalar curvature Kahler metrics (Darvas-Rubinstein, Chen-Cheng) (L1); jet differentials and the hyperbolicity of general hypersurfaces of high degree (Siu, Brotbek, Deng, Demailly) (L1).

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-3 — Show that for a family $u_\alpha$ of psh functions locally bounded above, the upper semicontinuous regularization of $\sup_\alpha u_\alpha$ is psh. *Why:* the foundation of every envelope construction.
**P2** [forge · prove · tags: LINEARIZE] @beat-2 — Show that $u=\log|z|$ on $\mathbb C^n\setminus\{0\}$ is psh with $dd^cu$ the pullback of the Fubini-Study form of $\mathbb P^{n-1}$, so $(dd^cu)^n=0$ off the origin. *Why:* the standard example of a degenerate solution of the Monge-Ampere equation.
**P3** [wield · compute · tags: LINEARIZE] @beat-1 — Check $dd^c\log|z|=\delta_0$ with $dd^c=\tfrac i\pi\partial\bar\partial$ by a Green's formula computation, and compute the Lelong number at $0$ of $\log|z_1^2+z_2^3|$. *Why:* fixes normalizations and a first Lelong number.
**P4** [wield · prove · tags: LINEARIZE] @beat-4 — If $\omega'=\omega+dd^c\varphi$ is Kahler, show ${\rm Ric}(\omega')={\rm Ric}(\omega)-dd^c\log(\omega'^n/\omega^n)$ and deduce that solving $(\omega+dd^c\varphi)^n=e^f\omega^n$ prescribes the Ricci form. *Why:* why the Monge-Ampere equation is a geometric equation.
**P5** [wield · compute · tags: DEFORM] @beat-5 — On $\mathbb C^n$ compute $(i\partial\bar\partial|z|^2)^n=n!\,2^n$ times Lebesgue measure, and find the solution of $\det(u_{j\bar k})=1$ on the unit ball vanishing on the boundary. *Why:* a worked Dirichlet problem for the operator.
**P6** [probe · explain · tags: OBSTRUCT] @beat-6 — Explain why a compact Kobayashi hyperbolic manifold contains no entire curve, and why every smooth quartic surface in $\mathbb P^3$ (a K3 surface) fails to be hyperbolic, given that every projective K3 surface contains a rational curve (Bogomolov-Mumford). *Why:* tests what hyperbolicity conjectures can and cannot say.

## Leaves the reader with
- Terms: positive current, Lelong number, Monge-Ampere operator, envelope, Kahler potential, energy class, Mabuchi geodesic, K-stability (name).
- Results: Poincare-Lelong; Bedford-Taylor operator and comparison principle; Yau's theorem (outline: the continuity method with a priori estimates); the Mabuchi geodesic equation; statements of the properness and Yau-Tian-Donaldson conjectures.

## Removal test
Without it D-CV cannot reach the active research in pluripotential theory; D-DG loses the analytic proof of the Calabi conjecture; D-AG loses the analytic side of K-stability.

## Builder notes
Demailly for beats 1 to 3, Kolodziej and Blocki for the pluripotential approach, Darvas's survey for beats 5 and 6. Pitfall: $dd^c$ normalizations and the difference between locally bounded and general psh functions. Beat 6 must be refreshed from the literature at build time.
