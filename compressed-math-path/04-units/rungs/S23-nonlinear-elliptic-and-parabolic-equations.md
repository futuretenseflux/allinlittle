---
id: S23
title: 'Nonlinear elliptic and parabolic equations'
kind: shared
hours: 22
requires: [T09.08]
destinations: [D-AP, D-DG, D-MP, D-AM, D-NA]
moves_used: [LOCALIZE, INDUCT, BOUND, EXTREMIZE, DEFORM, COMPACTIFY]
cast: [string-drum-rod, delta-and-bump, sphere]
sources: ['D. Gilbarg and N. S. Trudinger, Elliptic Partial Differential Equations of Second Order, Classics in Mathematics, Springer, 2001', 'Q. Han and F. Lin, Elliptic Partial Differential Equations, 2nd ed., Courant Lecture Notes 1, AMS, 2011', 'L. A. Caffarelli and X. Cabré, Fully Nonlinear Elliptic Equations, AMS Colloquium Publications 43, 1995', 'M. G. Crandall, H. Ishii and P.-L. Lions, User''s guide to viscosity solutions of second order partial differential equations, Bull. Amer. Math. Soc. 27 (1992), 1-67', 'M. Struwe, Variational Methods, 4th ed., Springer, 2008', 'L. C. Evans, Partial Differential Equations, 2nd ed., Graduate Studies in Mathematics 19, AMS, 2010']
---
# S23 Nonlinear elliptic and parabolic equations

## Purpose
The reader can prove the regularity estimates that make nonlinear equations solvable, and can find solutions by minimization and minimax. Afterwards they can read papers on regularity theory, the calculus of variations, geometric flows (D-DG) and pattern formation (D-AM).

## Reader arrives knowing
- Weak solutions, Sobolev spaces, Rellich compactness (T09.07).
- Interior regularity by difference quotients, maximum principles, Hopf lemma, method of continuity, the direct method (T09.08).
- Harmonic functions, the heat kernel and the mean-value property (T09.05).
- Phase-plane analysis (T09.09).

## Narrative arc
- Hook: to solve a nonlinear equation by continuity one needs estimates that do not depend on the smoothness of the coefficients, because the coefficients are built from the unknown.
- Turn: De Giorgi and Nash showed that bounded measurable coefficients already force Hölder continuity. That one estimate breaks the circle.
- Payoff: Hilbert's nineteenth problem, viscosity solutions for equations with no divergence form, and existence by minimax when no minimizer exists.

## Beats
1. [MOVE:LOCALIZE] Schauder estimates: $\|u\|_{C^{2,\alpha}}\le C(\|Lu\|_{C^\alpha}+\|u\|_\infty)$ for Hölder coefficients; proved for $\Delta$ by the Newtonian potential, for variable coefficients by freezing (L2). Kernel: frozen coefficients give a constant-coefficient problem; the error is small on small balls.
2. [MOVE:INDUCT] De Giorgi-Nash-Moser: weak solutions of $\operatorname{div}(A\nabla u)=0$, $A$ bounded measurable and elliptic, are bounded and Hölder. Moser iteration proved. Kernel: Caccioppoli for powers of $u$ plus Sobolev gains a fixed factor of integrability; iterate on shrinking balls.
3. [RETURN:heat] Harnack inequalities, elliptic (proved) and parabolic with its time lag (L2); oscillation decay gives Hölder continuity; Liouville. Application: Hilbert's nineteenth problem (minimizers of smooth uniformly convex Lagrangians are smooth). Kernel: derivatives of a minimizer solve a divergence-form equation with merely bounded coefficients.
4. [NEW] Viscosity solutions: definition by smooth functions touching from above and below; stability under uniform limits; comparison by doubling variables (L2); Perron existence. Fully nonlinear $F(D^2u)=0$ (L2): Krylov-Safonov Harnack and Evans-Krylov $C^{2,\alpha}$ for concave $F$ stated; Monge-Ampère as the model.
5. [MOVE:EXTREMIZE] Constrained minimization: the first Dirichlet eigenfunction as a minimizer, positive and simple; ground states of $-\Delta u=|u|^{p-1}u$ by minimizing on a constraint; the Lagrange multiplier as an eigenvalue.
6. [MOVE:DEFORM] Mountain pass (Ambrosetti-Rabinowitz) with the Palais-Smale condition, proved by the deformation lemma. Kernel: if no critical level lay between, the flow of $-\nabla J$ would push every path below the pass.
7. [MOVE:COMPACTIFY] Loss of compactness at the critical exponent $2^*=2n/(n-2)$: scaling and translation; Lions' concentration-compactness trichotomy (L2); Pohozaev identity and nonexistence on star-shaped domains; Brezis-Nirenberg (L1).
8. [NEW] Reaction-diffusion: Fisher-KPP traveling waves and minimal speed $2$; comparison principles; Turing instability (L2). Free boundaries (L1): the obstacle problem, $C^{1,1}$ regularity, Caffarelli's classification of free-boundary points; the Stefan problem.

## Problems
**P1** [forge · prove · tags: INDUCT, BOUND] @beat-2 — For a nonnegative subsolution prove the one-step bound $\|u\|_{L^{\chi p}(B_r)}\le(C/(R-r))^{2/p}\|u\|_{L^p(B_R)}$ with $\chi=n/(n-2)$, then sum over radii $R_k\downarrow R/2$ and exponents $p\chi^k$ to bound $\sup_{B_{R/2}}u$. *Why:* the reader builds Moser iteration.
**P2** [probe · counterexample · tags: BOUND] @beat-2 — In one dimension solve $(a u')'=0$ with $a=1$ for $x<0$ and $a=2$ for $x>0$. Show $u$ is Lipschitz but not $C^1$. *Why:* Hölder, not differentiability, is the right conclusion for rough coefficients.
**P3** [wield · prove · tags: BOUND] @beat-3 — Apply Harnack ($\sup\le C\inf$ for nonnegative solutions) to $M-u$ and $u-m$ to get $\operatorname{osc}_{B_{r/2}}u\le\frac{C-1}{C+1}\operatorname{osc}_{B_r}u$, and deduce Hölder continuity and Liouville. *Why:* the standard route from Harnack to regularity.
**P4** [discover · classify · tags: LOCALIZE] @beat-4 — Show $u=1-|x|$ is a viscosity solution of $|u'|-1=0$ on $(-1,1)$ with zero boundary values, and $u=|x|-1$ is not. *Why:* the definition chooses the physically right kink.
**P5** [wield · prove · tags: EXTREMIZE, COMPACTIFY] @beat-5 — Minimize $\int|\nabla u|^2$ on $\{u\in H^1_0(\Omega):\int u^2=1\}$; show a minimizer exists, solves $-\Delta u=\lambda_1u$, and can be taken nonnegative. *Why:* the direct method with a constraint.
**P6** [forge · prove · tags: DEFORM] @beat-6 — For $J(u)=\frac12\int|\nabla u|^2-\frac1{p+1}\int|u|^{p+1}$ on $H^1_0(\Omega)$ with $1<p<(n+2)/(n-2)$, verify the mountain-pass geometry and the Palais-Smale condition. *Why:* existence of a nontrivial solution where no minimizer exists.
**P7** [probe · counterexample · tags: COMPACTIFY] @beat-7 — Show the rescalings $u_\lambda(x)=\lambda^{(n-2)/2}u(\lambda x)$ of a fixed bump keep $\|\nabla u_\lambda\|_2$ and $\|u_\lambda\|_{2^*}$ fixed and converge weakly to $0$ as $\lambda\to\infty$. *Why:* the exact way compactness fails at the critical exponent.
**P8** [wield · model · tags: LINEARIZE] @beat-8 — For traveling waves $u(x-ct)$ of $u_t=u_{xx}+u(1-u)$, linearize at $u=0$ and show nonnegative fronts need $c\ge2$. *Why:* the minimal speed from the phase plane.

## Leaves the reader with
- Terms: Schauder estimate; Moser iteration; Harnack inequality; oscillation lemma; viscosity sub- and supersolution; fully nonlinear and concave operator; Palais-Smale condition; mountain pass; critical Sobolev exponent; concentration-compactness; Pohozaev identity; traveling wave; obstacle problem.
- Notation: $C^{k,\alpha}$, $\operatorname{osc}$, $2^*$, $F(D^2u)$.
- Results: Schauder (freeze coefficients). De Giorgi-Nash-Moser (Caccioppoli plus Sobolev, iterated). Harnack and Hölder (oscillation decays geometrically). Comparison for viscosity solutions (L2). Mountain pass (deformation along $-\nabla J$). Pohozaev nonexistence (multiply by $x\cdot\nabla u$). Krylov-Safonov, Evans-Krylov, concentration-compactness (L2); free-boundary regularity (L1).

## Removal test
D-AP loses regularity theory and the calculus of variations, half of its field rungs. D-DG loses the elliptic and parabolic estimates behind minimal surfaces and geometric flows. D-AM loses reaction-diffusion and traveling waves; D-MP loses variational existence; D-NA loses the regularity that convergence proofs assume.

## Builder notes
Gilbarg-Trudinger chapters 6 and 8 for Schauder and De Giorgi-Nash-Moser; Han-Lin is the gentler text for beats 1 to 3. Crandall-Ishii-Lions for beat 4, Caffarelli-Cabré for the fully nonlinear statements, Struwe for beats 5 to 7, Evans for beat 8. Pitfall: P2 shows a jump coefficient; do not suggest it shows the Hölder exponent can be small (that needs Meyers' two-dimensional example, which the builder may add as an aside).
