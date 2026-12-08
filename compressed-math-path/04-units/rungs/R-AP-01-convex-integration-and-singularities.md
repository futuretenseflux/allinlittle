---
id: R-AP-01
title: 'Fluids at the frontier: convex integration and singularity formation'
kind: field
hours: 20
requires: [S24, S23]
destinations: [D-AP]
moves_used: [BOUND, APPROXIMATE, LINEARIZE, FIX, COMPUTE, DEFORM]
cast: [string-drum-rod, monsters, function-spaces]
sources: ['Buckmaster and Vicol, Convex integration and phenomenologies in turbulence, EMS Surveys in Mathematical Sciences 6 (2019), arXiv:1901.09023', 'De Lellis and Szekelyhidi, High dimensionality and h-principle in PDE, Bulletin of the AMS 54 (2017)', 'Isett, A proof of Onsager''s conjecture, arXiv:1608.08301', 'Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'Chen and Hou, Stable nearly self-similar blowup of the 2D Boussinesq and 3D Euler equations with smooth data, arXiv:2210.07191']
---
# R-AP-01 Fluids at the frontier: convex integration and singularity formation

## Purpose
Two opposite surprises define current work on the Euler and Navier-Stokes equations: weak solutions can be wildly non-unique, and smooth solutions can sometimes form singularities. This rung teaches the two machines behind them, convex integration (build solutions by an infinite sequence of small oscillatory corrections) and stability of approximately self-similar profiles (prove a singularity by linearizing around a numerically found profile). Afterwards the reader can read papers on Onsager's conjecture, non-uniqueness for Navier-Stokes, and computer-assisted blow-up.

## Reader arrives knowing
- Leray weak solutions, strong solutions, vorticity and the Beale-Kato-Majda criterion (S24).
- Hölder estimates and the idea of a priori estimates for elliptic and parabolic equations (S23).
- FIX in the contraction and Newton forms, and LINEARIZE (T04.09, T04.05).
- Fourier series and mollification (T06.06, T06.04).

## Narrative arc
- Hook: Onsager (1949) predicted that turbulent flow can dissipate energy with zero viscosity, if the velocity is only Hölder continuous of exponent below one third. For decades this was a physical prediction without a mathematical model.
- Turn: Nash's iteration for isometric embeddings, transplanted to fluids, builds solutions as a limit of corrections whose frequency grows super-exponentially; the error shrinks while the exponent stays just below $1/3$.
- Payoff: Isett's proof of Onsager's conjecture, non-uniqueness of Navier-Stokes weak solutions, and the first computer-assisted proofs of singularities for Euler and non-uniqueness of Leray solutions, with a clear account of what each does and does not say about the smooth Millennium problem.

## Beats
1. [NEW] The two sides of Onsager's conjecture. Weak solutions of Euler on the torus; the Constantin-E-Titi argument: if $v\in C^\alpha$ with $\alpha>1/3$ then energy is conserved (mollify, bound the energy flux by $\ell^{3\alpha-1}$). Kernel: the flux is cubic in $v$ and gains a derivative at scale $\ell$, giving $\ell^{3\alpha-1}\to0$. (L3.)
2. [MOVE:APPROXIMATE] The Euler-Reynolds system: $\partial_t v+\operatorname{div}(v\otimes v)+\nabla p=\operatorname{div}\mathring R$, with $\mathring R$ symmetric and trace free, and the plan to drive $\mathring R\to0$. Building blocks: Beltrami flows, then Mikado flows. One Nash step: add $w$ of amplitude $\|\mathring R\|^{1/2}$ at frequency $\lambda$ so that $w\otimes w$ cancels $\mathring R$ on average; list the error terms (oscillation, transport, Nash) and their sizes. Kernel: high-frequency oscillation averages out, so a large perturbation fixes a stress without changing the weak limit. (L2.)
3. [NEW] From exponent $1/5$ to $1/3$: the role of Isett's gluing (make the solution exactly Euler near a time grid, so the transport error stays small) and of the Buckmaster-De Lellis-Szekelyhidi-Vicol scheme. The h-principle point of view: subsolutions and wild solutions. (L2: statements and architecture, no full proof.)
4. [NEW] Navier-Stokes: viscosity breaks the scaling. Intermittency (concentrating the building blocks in space) as the new ingredient of Buckmaster-Vicol; non-uniqueness of finite-energy weak solutions; why Leray-Hopf non-uniqueness is a different and harder statement. Scaling exercise: energy is supercritical in three dimensions. (L2.)
5. [MOVE:LINEARIZE] Singularity formation. Self-similar ansatz $u=(T-t)^{-r/(1+r)}U\big(x/(T-t)^{1/(1+r)}\big)$ and dynamic rescaling; the profile equation; stability by a weighted energy estimate on the linearized operator, split into a coercive part plus a finite-rank part. Elgindi's finite-time singularity for $C^{1,\alpha}$ velocity; Chen-Hou for smooth data. (L2.)
6. [MOVE:COMPUTE] Computer-assisted proof as a mathematical genre: a numerically computed profile with a rigorously bounded residual; interval arithmetic; what is proved and what is merely checked. The 2025 claims on unstable singularities by machine-learned profiles and on non-uniqueness of Leray-Hopf solutions are read as examples, with the status of each stated (preprint, refereed, verified). (L1-L2.)
7. [NEW] The map of the open region: smooth finite-energy blow-up for Euler in the whole space and for Navier-Stokes is open; Onsager at the borderline $\alpha=1/3$; conservation versus dissipation in $L^p$ scales. (L1.)

## Problems
**P1** [forge · prove · tags: BOUND, APPROXIMATE] @beat-1 — Let $v$ be a weak solution of Euler on $\mathbb T^3$ with $v\in L^3_tC^\alpha_x$, $\alpha>1/3$. Mollify at scale $\ell$ and prove that the energy flux through scale $\ell$ is $O(\ell^{3\alpha-1})$, hence energy is conserved. *Why:* the reader owns the easy half of Onsager, so convex integration is understood as the sharp converse.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Check that $v(x)=(\sin x_3,\cos x_3,0)$ satisfies $\operatorname{curl}v=v$ and is a steady Euler solution with constant pressure. Find another Beltrami field with a different direction of oscillation. *Why:* Beltrami flows are the first building block, and the check shows why oscillation costs nothing in the nonlinearity.
**P3** [forge · prove · tags: APPROXIMATE, FIX] @beat-2 — Let $\lambda_q=2^{2^q}$ and $f_q(x)=\lambda_q^{-\alpha}\cos(\lambda_q x)$. Show $\|f_q\|_{C^\beta}\lesssim\lambda_q^{\beta-\alpha}$ for $0\le\beta\le1$, so $\sum_qf_q$ converges in $C^\beta$ for every $\beta<\alpha$ but the estimate gives no convergence at $\beta=\alpha$. *Why:* the loss of a little regularity at each stage is the price of the iteration, and this is the cleanest model of it.
**P4** [probe · critique · tags: BOUND] @beat-3 — A student says Isett's solutions contradict the energy identity for Euler. Find the step in the derivation of the identity that fails for Hölder exponent below $1/3$. *Why:* locating the failure shows exactly what regularity the identity needs.
**P5** [wield · compute · tags: DEFORM] @beat-5 — Euler is invariant under $u(x,t)\mapsto\lambda^{r}u(\lambda x,\lambda^{1+r}t)$. Derive the self-similar form above, show $\|\nabla u\|_\infty\sim(T-t)^{-1}$ for every $r$, and find the $r$ for which $\|u\|_{L^2}$ is constant in time. *Why:* the blow-up rate is forced by scaling; this tells the reader what a singularity must look like.
**P6** [probe · explain · tags: BOUND] @beat-4 — For Navier-Stokes the scaling is $u\mapsto\lambda u(\lambda x,\lambda^2t)$. Compute how $\|u\|_{L^\infty_tL^p_x}$ scales in three dimensions, find the critical $p$, and say why energy is supercritical. *Why:* explains why weak solutions in the energy class are not expected to be unique or regular by soft methods.
**P7** [connect · explain · tags: COMPUTE] @beat-6 — Read the abstracts of arXiv:2210.07191 and arXiv:2509.25116. For each, state what is proved by hand, what by computer, and what the initial data are. *Why:* the reader practices placing a recent paper on the map from its abstract.

## Leaves the reader with
- Terms: Euler-Reynolds system, Mikado flow, intermittency, gluing, self-similar profile, dynamic rescaling, computer-assisted proof, supercritical.
- Results: Constantin-E-Titi (energy conservation above $1/3$; kernel above); Isett's theorem (non-conservative solutions below $1/3$; L2); Buckmaster-Vicol (non-uniqueness of weak Navier-Stokes solutions; L2); finite-time blow-up for $C^{1,\alpha}$ Euler (Elgindi; L1).

## Removal test
Without it the reader cannot read the current Euler and Navier-Stokes literature; the F1 map for D-AP loses its fluid thread.

## Builder notes
Follow Buckmaster-Vicol (survey) for beats 1 to 4 and De Lellis-Szekelyhidi for the h-principle viewpoint. For beats 5 to 7 read the papers themselves: check status and corrections of arXiv:2210.07191 and arXiv:2509.25116 at build time (both were revised in 2026), and treat claims of Navier-Stokes blow-up with forcing as unrefereed unless confirmed. Do not present any result as solving the Millennium problem.
