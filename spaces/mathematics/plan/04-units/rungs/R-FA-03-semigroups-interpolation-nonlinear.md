---
id: R-FA-03
title: 'Semigroups, interpolation and vector-valued analysis'
kind: field
hours: 22
requires: [S26, S22, T09.03]
destinations: [D-FA]
moves_used: [LINEARIZE, CHARACTERIZE, APPROXIMATE, FIX, TRANSFER]
cast: [exponential, string-drum-rod]
sources: ['Engel and Nagel, One-Parameter Semigroups for Linear Evolution Equations, GTM 194, Springer 2000', 'Pazy, Semigroups of Linear Operators and Applications to Partial Differential Equations, Springer 1983', 'Bergh and Lofstrom, Interpolation Spaces: An Introduction, Springer 1976', 'Hytonen, van Neerven, Veraar and Weis, Analysis in Banach Spaces, Vol. I, Springer 2016', 'Deimling, Nonlinear Functional Analysis, Springer 1985']
---
# R-FA-03 Semigroups, interpolation and vector-valued analysis

## Purpose
The reader learns the operator-side tools: how an evolution equation becomes a one-parameter family of operators, how norms are interpolated, how singular integrals act on Banach-space-valued functions, and how fixed-point methods enter. These tools carry most of the applied reach of functional analysis, and are the bridge to PDE.

## Reader arrives knowing
- Unbounded self-adjoint operators, quadratic forms, perturbation theory (S26).
- Interpolation by Riesz-Thorin and Marcinkiewicz, singular integrals, Fourier multipliers (S22).
- Spectrum, resolvent, compact operators, $e^{tA}$ for matrices (T09.03, exponential).

## Narrative arc
- Hook: the heat equation is $u'=\Delta u$. In what sense is $u(t)=e^{t\Delta}u_0$ a solution when $\Delta$ is unbounded?
- Turn: the right objects are semigroups and their generators, characterized by resolvent bounds.
- Payoff: well-posedness of linear evolution equations; interpolation to get optimal regularity; maximal regularity and vector-valued singular integrals.
- Cliffhanger: the Hilbert transform is bounded on $L^p(X)$ for a Banach space $X$ exactly when $X$ is UMD, a property that is structural, not technical.

## Beats
1. [MOVE:CHARACTERIZE] $C_0$-semigroups and generators (L3): exponential growth bound, generator closed and densely defined, the Hille-Yosida theorem for contraction semigroups, Lumer-Phillips. Kernel: the Yosida approximation $A_\lambda=\lambda A(\lambda-A)^{-1}$ is a bounded operator whose exponentials converge.
2. [MOVE:LINEARIZE] The abstract Cauchy problem (L2): mild and classical solutions, inhomogeneous equations, perturbation by bounded and relatively bounded operators, the Trotter-Kato approximation theorem. Examples: translation, heat and wave semigroups on $L^p$.
3. [NEW] Analytic semigroups (L2): sectorial generators, smoothing, fractional powers; the gap between spectral bound and growth bound; the Gearhart-Pruss theorem on Hilbert space (L1). The heat semigroup on $L^p$ as the model.
4. [MOVE:APPROXIMATE] Interpolation (L3 for the real $K$-method, L2 for the complex method): the $K$-functional, the spaces $(X_0,X_1)_{\theta,q}$, Lions-Peetre; Besov spaces as interpolation spaces of Sobolev spaces; Calderon's complex method and Stein interpolation. Kernel: $K(t,x)=\inf(\|x_0\|_{X_0}+t\|x_1\|_{X_1})$ reduces interpolation of operators to a pointwise inequality.
5. [MOVE:TRANSFER] Vector-valued analysis (L2): Bochner integral and $L^p(X)$, the Radon-Nikodym property, martingale type; UMD spaces and the boundedness of the Hilbert transform on $L^p(X)$ (Burkholder, Bourgain); maximal $L^p$-regularity and operator-valued Fourier multipliers (L1). Say what carries over from scalars and what does not.
6. [MOVE:FIX] Nonlinear functional analysis (L2): Banach and Schauder fixed-point theorems, Leray-Schauder degree, monotone operators (Minty-Browder), semilinear evolution equations by fixed point in $C([0,T];X)$. Pointer to Kadison-Singer and operator-theoretic problems that stay in F1.

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that a bounded operator $A$ generates $e^{tA}$ and that $e^{tA}$ determines $A$ by $\lim_{t\to0}(e^{tA}x-x)/t$. *Why:* the trivial case of the generator correspondence, to be generalized.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Write the heat semigroup on $L^2(\mathbb R)$ as a Fourier multiplier, verify the semigroup law and strong continuity, and identify the domain of its generator. *Why:* a worked $C_0$-semigroup with unbounded generator.
**P3** [probe · counterexample · tags: LINEARIZE] @beat-3 — Exhibit a semigroup on a Hilbert space whose spectral bound is smaller than its growth bound. *Why:* shows spectral conditions alone do not give stability.
**P4** [wield · prove · tags: APPROXIMATE] @beat-4 — Show that $(L^1,L^\infty)_{\theta,p}=L^{q}$ (Lorentz) with $1/q=1-\theta$ and $p=q$ by computing the $K$-functional. *Why:* recovers Marcinkiewicz interpolation as a special case.
**P5** [connect · explain · tags: TRANSFER] @beat-5 — Using that UMD spaces are reflexive (Maurey), explain why $L^1$ and $c_0$ are not UMD, and say which martingale-difference inequality fails. *Why:* the example behind the structural statement.
**P6** [wield · prove · tags: FIX] @beat-6 — Use the Banach fixed point theorem to show local well-posedness of $u_t=\Delta u+f(u)$ on the space of bounded uniformly continuous functions for $f$ Lipschitz. *Why:* a template for semilinear evolution problems.
**P7** [probe · explain · tags: FIX] @beat-6 — State where Schauder's theorem needs compactness and give a continuous self-map of the closed unit ball of $\ell^2$ with no fixed point (Kakutani's example). *Why:* shows what changes without finite dimension.

## Leaves the reader with
- Terms: $C_0$-semigroup, generator, mild solution, analytic semigroup, $K$-functional, interpolation space, Bochner space, UMD, fixed-point degree.
- Results: Hille-Yosida (L3); Trotter-Kato (L2); the $K$-method; Hilbert transform bounded on $L^p(X)$ iff $X$ is UMD (L1); Schauder fixed point.

## Removal test
Without this rung the reader cannot connect the abstract theory to PDE or probability, and the operator-theory half of F1 is closed.

## Builder notes
Engel-Nagel for beats 1 to 3, Bergh-Lofstrom for beat 4, Hytonen et al. for beat 5, Deimling for beat 6. The reader's invariant-subspace curiosity is served by the survey arXiv:2507.21834 (Chalendar and Partington). Distributions in depth (the skeleton's topological vector space topic) are deferred to the optional list and to S26; say so.
