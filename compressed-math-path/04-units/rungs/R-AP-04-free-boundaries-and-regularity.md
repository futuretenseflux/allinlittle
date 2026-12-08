---
id: R-AP-04
title: 'Free boundaries, calculus of variations and regularity'
kind: field
hours: 20
requires: [S23, T06.08]
destinations: [D-AP]
moves_used: [LOCALIZE, EXTREMIZE, COMPACTIFY, DEFORM, BOUND, INDUCT]
cast: [delta-and-bump, string-drum-rod, function-spaces]
sources: ['Caffarelli and Salsa, A Geometric Approach to Free Boundary Problems, Graduate Studies in Mathematics 68, AMS, 2005', 'Petrosyan, Shahgholian and Uraltseva, Regularity of Free Boundaries in Obstacle-Type Problems, Graduate Studies in Mathematics 136, AMS, 2012', 'Figalli, Ros-Oton and Serra, Generic regularity of free boundaries for the obstacle problem, arXiv:1912.00714', 'Giusti, Direct Methods in the Calculus of Variations, World Scientific, 2003']
---
# R-AP-04 Free boundaries, calculus of variations and regularity

## Purpose
In many equations the interesting object is a boundary that is itself unknown: where ice meets water, where a membrane touches an obstacle. The rung teaches the obstacle problem as the model, the blow-up and monotonicity method for regularity, and the genericity results of the last decade. Afterwards the reader can read current papers on free boundaries, minimizers of energies and singular sets.

## Reader arrives knowing
- Weak solutions, De Giorgi-Nash-Moser and Schauder estimates (S23, T09.08).
- The direct method and weak lower semicontinuity (T09.02).
- Hausdorff dimension, differentiation of measures (T06.08).

## Narrative arc
- Hook: Stretch a membrane over an obstacle. On the contact set the membrane equals the obstacle; off it the membrane is harmonic. Where is the edge of the contact set, and how rough can it be?
- Turn: The edge is rough only at singular points, which are governed by blow-up limits and a monotonicity formula.
- Payoff: Caffarelli's regularity theory, the structure of singular points, and the theorem of Figalli-Ros-Oton-Serra that, generically, singular points disappear in dimension up to four and are small beyond.

## Beats
1. [NEW] The obstacle problem as a minimization: $\min\int|\nabla u|^2$ subject to $u\ge\varphi$; variational inequality; optimal $C^{1,1}$ regularity of solutions. Kernel: $u$ is harmonic where it is above the obstacle and a quadratic growth bound follows from the minimum property. (L3 for existence, L2 for $C^{1,1}$.)
2. [MOVE:LOCALIZE] Blow-ups: rescale $u_r(x)=u(rx)/r^2$ at a free boundary point and extract a limit; classify limits (half-space solutions or quadratic polynomials). (L2.)
3. [MOVE:BOUND] Monotonicity formulas (Almgren, Weiss), and the dichotomy regular point versus singular point. Kernel: a scale-invariant energy that is non-decreasing in $r$ is constant exactly for homogeneous functions. (L2.)
4. [MOVE:DEFORM] Regular points: Caffarelli's theorem that free boundaries are $C^{1,\alpha}$ near them and then smooth; singular points lie on a stratified set. (L2, statements.)
5. [NEW] Generic regularity: Schaeffer's conjecture and Figalli-Ros-Oton-Serra's result on generic free boundaries and the dimension of singular sets. Outline: perturb the boundary data, use a Lyapunov argument on the cylindrical singular points. (L1-L2.)
6. [NEW] Other free boundary problems: one-phase Bernoulli, Stefan, thin obstacle problem; minimal surfaces as a neighbor (S21). (L1.)

## Problems
**P1** [forge · compute · tags: EXTREMIZE] @beat-1 — In one dimension minimize $\int_{-1}^{1}u'^2$ subject to $u(\pm1)=0$ and $u\ge1-4x^2$. Show the contact set is $[-a,a]$ with $a=1-\sqrt3/2$, that $u$ is linear outside it, and that $u$ is $C^1$ across $\pm a$. *Why:* a concrete minimizer in which the free boundary is two points found by a tangency condition.
**P2** [wield · prove · tags: BOUND] @beat-1 — Check that $u(x)=\tfrac12(x_1^+)^2$ solves $\Delta u=\mathbf 1_{\{u>0\}}$, $u\ge0$, and that it is $C^{1,1}$ but not $C^2$. *Why:* shows that the optimal regularity theorem is sharp.
**P3** [forge · compute · tags: LOCALIZE] @beat-2 — In the plane the radial solution with contact disc of radius $\rho$ is $u=\tfrac{r^2-\rho^2}{4}-\tfrac{\rho^2}{2}\ln\tfrac r\rho$ for $r\ge\rho$. Verify it, compute $u''(\rho)$, and show the blow-up at a boundary point is $\tfrac12((x\cdot e)^+)^2$. *Why:* a worked blow-up that shows the half-space limit.
**P4** [wield · prove · tags: BOUND] @beat-3 — For harmonic $u$ on a ball define $N(r)=r\int_{B_r}|\nabla u|^2\big/\int_{\partial B_r}u^2$. Prove $N$ is nondecreasing and constant exactly when $u$ is homogeneous. *Why:* the monotonicity proof used throughout free boundary theory.
**P5** [probe · explain · tags: DEFORM] @beat-5 — Let $\rho\to0$ in the radial solutions of P3 and show they converge to $|x|^2/4$, whose contact set is a single point (a singular point). Explain why this singular configuration is unstable inside the family, and what generic regularity says about it. *Why:* the meaning of generic regularity, seen in one family.
**P6** [connect · explain · tags: LOCALIZE] @beat-5 — Read the abstract of arXiv:1912.00714 and say what each hypothesis ($n\le4$, generic) is for. *Why:* practice in reading a theorem from its abstract.

## Leaves the reader with
- Terms: obstacle problem, free boundary, contact set, blow-up, frequency function, regular and singular point, generic.
- Results: optimal $C^{1,1}$ regularity (L2); monotonicity formulas (L2); Caffarelli's dichotomy (L2); generic regularity theorem (L1).

## Removal test
D-AP loses regularity theory as practiced after 2010; D-DG and D-MG lose the free boundary viewpoint on minimal surfaces.

## Builder notes
Follow Petrosyan-Shahgholian-Uraltseva for beats 1 to 4 and the FRS paper for beat 5. Do not claim stronger dimension bounds than the abstract states; check recent surveys for any later dimension improvements.
