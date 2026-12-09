---
id: S07
title: 'Elliptic operators on manifolds and Hodge theory'
kind: shared
hours: 22
requires: [T09.08, T08.08]
destinations: [D-DG, D-AP, D-CV, D-MP, D-SG, D-SP, D-KT]
moves_used: [LINEARIZE, LOCALIZE, BOUND, OBSTRUCT, SPLIT, DENSIFY, APPROXIMATE]
cast: [torus, sphere, circle, function-spaces]
sources: ['Warner, Foundations of Differentiable Manifolds and Lie Groups, GTM 94, Springer, 1983, ch. 6', 'Wells, Differential Analysis on Complex Manifolds, 3rd ed., GTM 65, Springer, 2008, ch. IV', 'Lawson and Michelsohn, Spin Geometry, Princeton University Press, 1989, ch. II and III', 'Roe, Elliptic Operators, Topology and Asymptotic Methods, 2nd ed., Pitman Research Notes in Mathematics 395, Longman, 1998', 'Rosenberg, The Laplacian on a Riemannian Manifold, LMS Student Texts 31, Cambridge University Press, 1997', 'Berline, Getzler and Vergne, Heat Kernels and Dirac Operators, Grundlehren 298, Springer, 1992', 'Petersen, Riemannian Geometry, 3rd ed., GTM 171, Springer, 2016, ch. 9']
---
# S07 Elliptic operators on manifolds and Hodge theory

## Purpose
The reader learns the analysis of linear elliptic operators on compact manifolds: symbols, Sobolev spaces, elliptic estimates and regularity, the Fredholm property, and the proof of the Hodge theorem. Then two of its uses: the Bochner technique, which turns curvature into vanishing theorems, and the heat kernel, which connects spectrum to geometry and leads to the index theorem. This is the analytic base for Kahler geometry, geometric analysis, gauge theory, spectral geometry and index theory.

## Reader arrives knowing
- Sobolev spaces on domains, Rellich, Lax-Milgram, elliptic Fredholm alternative (T09.07).
- Interior regularity by difference quotients, bootstrapping, semigroups (T09.08).
- Forms, Hodge star, codifferential, Hodge Laplacian, Hodge theorem at level L2 (T08.08).
- Fredholm index and its homotopy invariance (T09.03); Fourier transform (T06.07).

## Narrative arc
- Hook: T08.08 stated that each de Rham class has exactly one harmonic representative, and proved it only on tori with Fourier series. On a general compact manifold there are no Fourier series.
- Turn: Locally every elliptic operator looks like its constant-coefficient frozen symbol, which Fourier analysis inverts; patching gives an inverse up to a compact error, and compact errors are harmless.
- Payoff: The Hodge theorem in full; then curvature positivity kills harmonic forms (Bochner), and the heat trace computes the index from local geometry.

## Beats
1. [MOVE:LINEARIZE] Differential operators between bundles; the principal symbol as the top-order part with $\partial_j$ replaced by $i\xi_j$; ellipticity; symbols of $\Delta$, $d+\delta$, Dirac-type operators; formal adjoints.
2. [MOVE:LOCALIZE] Sobolev spaces $H^s$ on a compact manifold by charts and a partition of unity; independence of choices; Rellich and Sobolev embedding on compact manifolds (L3 from T09.07).
3. [MOVE:BOUND] The elliptic estimate $\|u\|_{s+m}\le C(\|Pu\|_s+\|u\|_s)$ by freezing coefficients (L3 for second order); elliptic regularity; parametrices as inverses modulo smoothing operators (L2).
4. [MOVE:OBSTRUCT] Elliptic operators on closed manifolds are Fredholm on Sobolev spaces; kernels are smooth and finite-dimensional; the index depends only on the homotopy class of the symbol (L2). Kernel: the estimate plus Rellich gives finite kernel and closed range.
5. [MOVE:SPLIT] The Hodge theorem proved: $\Omega^k=\mathcal H^k\oplus d\Omega^{k-1}\oplus\delta\Omega^{k+1}$, $H^k_{dR}\cong\mathcal H^k$; finiteness of de Rham cohomology; Poincare duality through the star.
6. [MOVE:BOUND] The Bochner technique: the Weitzenbock formula $\Delta=\nabla^*\nabla+\operatorname{Ric}$ on 1-forms; positive Ricci curvature forces $b_1=0$, nonnegative forces harmonic 1-forms parallel. Kernel: integrate the formula; every term is nonnegative.
7. [NEW] Clifford algebras and Dirac operators (L2); spin structures stated; the Lichnerowicz formula $D^2=\nabla^*\nabla+\tfrac14\operatorname{scal}$; positive scalar curvature forces no harmonic spinors. The index theorem stated, with S06 if taken.
8. [MOVE:APPROXIMATE] The heat kernel of $\Delta$ on a closed manifold (L2): existence and smoothness, the trace $\sum e^{-t\lambda_j}$, the short-time expansion $(4\pi t)^{-n/2}(\operatorname{vol}+\tfrac t6\int\operatorname{scal}+\dots)$; Weyl's law; the McKean-Singer formula for the index (L2).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-1 — Compute the principal symbol of $d+\delta$ on forms on $\mathbb{R}^n$ (exterior minus interior multiplication by $i\xi$, up to a convention), show its square is $|\xi|^2$, and show that $d$ alone is not elliptic. *Why:* ellipticity checked on the operator the Hodge theorem needs.
**P2** [forge · prove · tags: DENSIFY] @beat-2 — On $T^n$ define $H^s$ by $\sum(1+|k|^2)^s|\hat u(k)|^2$. Prove that $H^{s+\varepsilon}\to H^s$ is compact and that $H^s\subseteq C^0$ for $s>n/2$. *Why:* the two embedding theorems in the case where they are one line of Fourier analysis.
**P3** [forge · prove · tags: BOUND] @beat-3 — On $T^n$ prove that $\Delta u\in H^s$ implies $u\in H^{s+2}$, and identify the kernel and cokernel of $\Delta\colon H^{s+2}\to H^s$. *Why:* elliptic regularity and the Fredholm property in the model case.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Show $d/d\theta\colon H^1(S^1)\to L^2(S^1)$ is Fredholm of index 0, then decide whether $d/dx\colon H^1(\mathbb{R})\to L^2(\mathbb{R})$ has closed range and show it is not Fredholm. *Why:* compactness of the manifold is where the Fredholm property comes from.
**P5** [wield · prove · tags: SPLIT] @beat-5 — From the Hodge decomposition prove that each de Rham class has a unique harmonic representative, that it minimizes the $L^2$ norm in its class, and that $b_k=b_{n-k}$ on a closed oriented manifold. *Why:* the theorem's main consequences, derived.
**P6** [wield · prove · tags: BOUND] @beat-6 — Prove that a closed manifold with $\operatorname{Ric}>0$ has $b_1=0$, and check against $S^n$ and the flat torus. *Why:* the Bochner technique in its first and most quoted case.
**P7** [wield · estimate · tags: APPROXIMATE] @beat-8 — On $\mathbb{R}/\mathbb{Z}$ show by Poisson summation that $\sum_k e^{-4\pi^2k^2t}=(4\pi t)^{-1/2}\sum_m e^{-m^2/4t}$, read off the short-time asymptotics, and deduce Weyl's law $N(\lambda)\sim\sqrt\lambda/\pi$. *Why:* the heat trace sees volume; Weyl's law in the case the reader can check.

## Leaves the reader with
- Terms: principal symbol, elliptic operator, Sobolev space on a manifold, elliptic estimate, parametrix, smoothing operator, Fredholm index, harmonic form, Weitzenbock formula, Clifford algebra, Dirac operator, spin structure, heat kernel, heat trace, Weyl's law.
- Notation: $\sigma_P(x,\xi)$, $H^s(M;E)$, $\|u\|_s$, $\mathcal H^k$, $\nabla^*\nabla$, $D$, $e^{-t\Delta}$, $N(\lambda)$.
- Results: elliptic estimate (freeze coefficients, invert the symbol, absorb errors). Regularity (bootstrap the estimate). Fredholm property (estimate plus Rellich). Hodge theorem (Fredholm alternative for $\Delta$). Bochner vanishing (integrate Weitzenbock). Lichnerowicz. Heat expansion, McKean-Singer and Atiyah-Singer (L2, L1).

## Removal test
D-DG and D-CV lose Hodge theory and Bochner arguments; D-AP loses elliptic theory on manifolds; D-SP loses the heat kernel and Weyl's law on manifolds; D-MP and D-SG lose the Fredholm theory under gauge theory and pseudoholomorphic curves; D-KT loses the analytic side of index theory. S08 and S20 cannot start.

## Builder notes
Warner chapter 6 for beats 2 to 5 (a complete proof of Hodge with minimal machinery); Wells chapter IV for the symbol calculus and parametrices; Roe for beats 7 and 8 (written for this reader); Lawson-Michelsohn chapter II for Clifford algebras; Rosenberg for the heat kernel; Petersen chapter 9 for Bochner. Pitfall: P4 is phrased as a decision; the answer is that the range of $d/dx$ on $H^1(\mathbb{R})$ is dense and not closed. Keep pseudodifferential operators at L2; S26 does them in full.
