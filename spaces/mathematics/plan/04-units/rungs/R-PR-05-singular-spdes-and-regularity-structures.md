---
id: R-PR-05
title: 'Singular SPDEs and regularity structures'
kind: field
hours: 24
requires: [S27, T09.07, T06.07]
destinations: [D-PR]
moves_used: [LOCALIZE, EXTEND, LINEARIZE, FIX, APPROXIMATE, BOUND]
cast: [string-drum-rod, gaussian-bell, delta-and-bump, random-walk]
sources: ['Hairer, A theory of regularity structures, arXiv:1303.5113', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Friz and Hairer, A Course on Rough Paths, 2nd edition, Springer Universitext, 2020', 'Gubinelli, Imkeller and Perkowski, Paracontrolled distributions and singular PDEs, arXiv:1210.2684', 'Hairer, Solving the KPZ equation, arXiv:1109.6811', 'Hairer and Quastel, A class of growth models rescaling to KPZ, arXiv:1512.07845']
---
# R-PR-05 Singular SPDEs and regularity structures

## Purpose
Many equations from physics are driven by noise so rough that their nonlinearity multiplies distributions. This rung explains why those products are the problem, how rough paths and paracontrolled calculus solve it in the first cases, and how regularity structures solve it in the subcritical class. Afterwards the reader can read Hairer's theory, the KPZ and $\Phi^4_3$ results and the papers on stochastic quantization.

## Reader arrives knowing
- White noise, Brownian motion, Ito integration, SDEs (T06.12, S27).
- Distributions, Fourier transform, Sobolev spaces, the heat kernel (T06.07, T09.07, T09.05).
- Fixed-point arguments for evolution equations (T09.08).
- KPZ equation and the Gaussian free field as objects (R-PR-03, R-PR-02, or the descriptions in S28).

## Narrative arc
- Hook: What is $\xi^2$ when $\xi$ is white noise? In one dimension the heat equation smooths enough to make the square of its solution meaningful; in two, three it does not, and the obvious approximations diverge.
- Turn: Subtract the infinite constant honestly (Wick ordering, renormalization), and show the answer does not depend on how you approximated. The mechanism is local: expand the solution near each point in a few explicit random functions.
- Payoff: the reconstruction theorem and a general existence theory; solutions to KPZ and $\Phi^4_3$ and the first large-scale results that use it.

## Beats
1. [NEW] The problem and the easy case. Besov-Holder spaces $C^\alpha$ for $\alpha\in\mathbb R$ with the Littlewood-Paley characterization (from S22 or defined here); products of $C^\alpha$ and $C^\beta$ exist iff $\alpha+\beta>0$; Schauder estimates (the heat kernel gains two derivatives). The 2D equation $\partial_tu=\Delta u-u^3+\xi$: Wick ordering and the Da Prato-Debussche trick $u=Z+v$ with $Z$ the linear solution. Kernel: $v$ solves a PDE with a more regular right-hand side because $Z^k$ (Wick powers) are well-defined as random distributions. (L3.)
2. [NEW] Subcriticality and power counting: parabolic scaling dimension $d+2$, noise regularity $-(d+2)/2-$, the equation is locally subcritical iff the solution's regularity gain beats the nonlinearity's loss ($d<4$ for $\Phi^4$, all KPZ). Where the Da Prato-Debussche trick stops: KPZ and $\Phi^4_3$ need more. Hopf-Cole as a lucky exception. (L2.)
3. [MOVE:LOCALIZE] Rough paths. Young integration for $\alpha+\beta>1$ by the sewing lemma; controlled paths; the Levy area as the data beyond the path; Ito and Stratonovich as two lifts; continuity of the solution map. Kernel (sewing): dyadic refinement; the error of one halving telescopes to a convergent geometric series when $\alpha+\beta>1$. (L3.)
4. [MOVE:EXTEND] Paracontrolled distributions: the Bony decomposition $fg=f\prec g+f\circ g+f\succ g$ and the commutator estimate; solving the two-dimensional parabolic Anderson model and $\Phi^4_3$ (Catellier-Chouk) by controlling the solution by the noise. Hairer-Quastel and Hairer: KPZ with a general nonlinearity. (L2.)
5. [MOVE:LINEARIZE] Regularity structures: a vector space of abstract symbols graded by homogeneity (polynomials, noise, iterated integrals), a structure group acting by re-centering, models assigning each symbol to a distribution at each point, the reconstruction theorem producing a genuine distribution from a modeled one, and the abstract fixed point. Renormalization: a finite-dimensional group acts on the models and on the equation; the BPHZ model converges (Chandra-Hairer, Bruned-Hairer-Zambotti). (L1-L2; statements and one worked example.)
6. [NEW] Consequences and neighbors. Stochastic quantization: the dynamic $\Phi^4_3$ model has the (renormalized) $\Phi^4_3$ measure as an invariant law, links to constructive field theory (D-MP), global-in-time dynamics; discretizations and universality results such as Hairer-Quastel; the limit of the Ising and Glauber dynamics near criticality. (L1.)

## Problems
**P1** [discover · compute · tags: APPROXIMATE] @beat-1 — Let $\xi_\varepsilon$ be a mollified space white noise on the torus $\mathbb T^2$. Compute the order in $\varepsilon$ of $\mathbb E\xi_\varepsilon(x)^2$, and of $\mathbb E[(\Delta^{-1}\xi_\varepsilon)^2]$ in $d=1,2,3$. *Why:* shows exactly where products fail, and the size of the renormalization constant.
**P2** [probe · counterexample · tags: BOUND] @beat-1 — For $\alpha<0$ exhibit $f\in C^{\alpha}$ and $g\in C^{-\alpha}$ whose mollified product does not converge. *Why:* sharpness of the condition $\alpha+\beta>0$.
**P3** [forge · prove · tags: INDUCT] @beat-3 — Prove the sewing lemma for a function $\Xi$ with $|\delta\Xi_{sut}|\le C|t-s|^\theta$, $\theta>1$, and deduce Young integration of $C^\alpha$ against $C^\beta$ when $\alpha+\beta>1$. *Why:* the engine of all pathwise stochastic analysis.
**P4** [wield · compute · tags: LINEARIZE] @beat-3 — Compute $\int_0^TB\,dB$ in the Ito and Stratonovich senses and the difference between the two rough-path lifts of a Brownian path. *Why:* the Levy area is not determined by the path.
**P5** [wield · compute · tags: LINEARIZE] @beat-2 — Show that $\partial_tu=\Delta u-u^3+\xi$ with space-time white noise on $\mathbb R^d$ has a locally subcritical scaling iff $d<4$, by comparing the regularity $1-d/2$ of the solution with the regularity of $u^3$. *Why:* power counting as the definition of the class.
**P6** [wield · explain · tags: TRANSFER] @beat-4 — Write the product $u\,\partial_xu$ for KPZ's solution as a paraproduct plus resonant term and say which term is ill-defined and why renormalization cancels it. *Why:* the paracontrolled version of the KPZ difficulty.

## Leaves the reader with
- Terms: Besov-Holder space of negative order, Wick power, Da Prato-Debussche trick, sewing lemma, controlled path, paraproduct, resonant product, regularity structure, model, reconstruction theorem, subcriticality, renormalization group.
- Results: product of $C^\alpha$ and $C^\beta$ exists iff $\alpha+\beta>0$; the sewing lemma (kernel: dyadic telescoping); solution of 2D $\Phi^4$ by the Da Prato-Debussche trick; the reconstruction theorem (statement).

## Removal test
Without it, D-PR loses singular SPDE; D-AP loses stochastic PDE and homogenization's rough side; D-MP loses stochastic quantization.

## Builder notes
Beats 1 and 3 are fully proved; beats 4 to 6 follow the introductions of Hairer's papers and of Gubinelli-Imkeller-Perkowski, giving statements and one worked example. Check Hairer's theory against the current literature on algebraic renormalization at build time, and the status of global-in-time results for $\Phi^4_3$.
