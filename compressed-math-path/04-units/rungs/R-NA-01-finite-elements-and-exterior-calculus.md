---
id: R-NA-01
title: 'Finite element methods II and finite element exterior calculus'
kind: field
hours: 22
requires: [T09.12, T09.07, T08.08]
destinations: [D-NA]
moves_used: [LOCALIZE, OBSTRUCT, TRANSLATE, BOUND, COMPUTE, SPLIT]
cast: [torus, string-drum-rod]
sources: ['Brenner and Scott, The Mathematical Theory of Finite Element Methods, 3rd ed., Springer 2008', 'Boffi, Brezzi and Fortin, Mixed Finite Element Methods and Applications, Springer 2013', 'Arnold, Falk and Winther, Finite element exterior calculus: from Hodge theory to numerical stability, Bull. AMS 47 (2010) 281-354, arXiv:0906.4325', 'Arnold, Finite Element Exterior Calculus, SIAM 2018']
---
# R-NA-01 Finite element methods II and finite element exterior calculus

## Purpose
The trunk proved Cea's lemma and built stiffness matrices. This rung makes the reader fluent in the next layer: sharp error theory, error estimators that drive adaptive meshes, mixed methods and their stability condition, and finite element exterior calculus (FEEC), the framework in which discretizations of grad, curl and div are chosen so that topology is preserved. It opens the FEEC and adaptive-FEM literature.

## Reader arrives knowing
- Galerkin's method, Cea's lemma, $H^1$ and Poincare, the assembled stiffness matrix, interpolation estimates (T09.12, T09.07).
- Lax-Milgram and weak formulations of elliptic problems (T09.07).
- Differential forms, $d$, the Hodge star, and the Hodge decomposition on a compact manifold (T08.08).
- The cast: the torus (harmonic forms count holes) and the drum (T04.12, T09.05).

## Narrative arc
- Hook: a standard finite element code for Maxwell's equations returns eigenvalues that do not exist, and refining the mesh does not remove them.
- Turn: the trouble is not accuracy but structure. Grad, curl and div form a complex ($d\circ d=0$), and a discretization that breaks the complex breaks the physics.
- Payoff: choose element spaces that form a subcomplex with bounded projections, and stability and quasi-optimality follow from one abstract theorem.

## Beats
1. [NEW] Beyond Cea. Duality (Aubin-Nitsche) gives the $L^2$ error one power of $h$ more than the energy error when the problem is $H^2$-regular (L3). Kernel: solve the dual problem with the error as data and use Galerkin orthogonality. Inverse estimates and quasi-uniform meshes (L2).
2. [MOVE:LOCALIZE] A posteriori estimation. The error is the dual norm of the residual; Galerkin orthogonality and Clement interpolation localize it to element and edge residuals. Reliability and efficiency (L2). The loop solve, estimate, mark, refine with Dorfler marking; convergence and optimal rates of adaptive methods (L2, statements). Example: the corner singularity $r^{2/3}\sin(2\theta/3)$ on the L-shaped domain.
3. [NEW] Saddle point problems: mixed Poisson, Stokes. The Babuska-Brezzi theorem: coercivity on the kernel plus the inf-sup condition (L3 for the statement and the continuous proof by closed range). Stability is not inherited by subspaces; the Fortin operator criterion (L3). Equal-order elements failing; Taylor-Hood passing (L2).
4. [MOVE:TRANSLATE] The de Rham complex in three dimensions, $H^1\to H(\mathrm{curl})\to H(\mathrm{div})\to L^2$, is the sequence of differential forms $\Lambda^0\to\Lambda^1\to\Lambda^2\to\Lambda^3$. Dictionary: grad, curl, div all become $d$. Lagrange, Nedelec and Raviart-Thomas elements become the spaces $\mathcal P_r\Lambda^k$ and $\mathcal P_r^-\Lambda^k$ (L2); tangential or normal continuity across faces is continuity of the trace of a form.
5. [MOVE:OBSTRUCT] Hilbert complexes: closed range, Poincare inequality, harmonic forms as cohomology (L2). On the torus there are two independent harmonic 1-forms, and the mixed Hodge Laplacian is singular until they are accounted for. The FEEC theorem: a finite element subcomplex with bounded cochain projections gives a stable, quasi-optimal discretization (L2; proof idea: the projection commutes with $d$ so discrete Hodge decomposition mirrors the continuous one).
6. [NEW] What goes wrong without the complex: spurious Maxwell eigenvalues from nodal elements, and discrete compactness as the repair (L2). Elasticity with weak symmetry and other complexes (L1). Names to recognize: discontinuous Galerkin, hybridization, virtual elements, isogeometric analysis (L1).
7. [MOVE:COMPUTE] Solvers that respect the complex: multigrid convergence by the smoothing and approximation properties (L2); the Hiptmair smoother for $H(\mathrm{curl})$ (L1). Counting cost: optimal complexity means work proportional to the number of unknowns.

## Problems
**P1** [forge · prove · tags: NUM-P-024] @beat-1 — For $-u''=f$ on $(0,1)$ with piecewise linear elements, prove $\|u-u_h\|_{L^2}\le C h\,\|u-u_h\|_{H^1}$ by the duality argument. *Why:* the reader builds the duality step that gains the extra power of $h$.
**P2** [forge · prove · tags: NUM-T-030, LOCALIZE] @beat-2 — In one dimension $u-u_h$ vanishes at the nodes. Use the element-wise Poincare constant $h_K/\pi$ to prove $\|(u-u_h)'\|\le \pi^{-1}\big(\sum_K h_K^2\|f\|_K^2\big)^{1/2}$. *Why:* a fully explicit reliable estimator, the model for all residual estimators.
**P3** [forge · prove · tags: BOUND] @beat-3 — Show that if a bounded operator $\Pi_h\colon V\to V_h$ satisfies $b(v-\Pi_hv,q_h)=0$, then continuous inf-sup implies discrete inf-sup. *Why:* the Fortin criterion is the standard way stability is proved.
**P4** [wield · compute · tags: NUM-T-029] @beat-4 — On a triangle, write the three degrees of freedom of the lowest-order Raviart-Thomas element and prove unisolvence. Do the same for the Nedelec element with edge tangential integrals. *Why:* the dictionary of beat 4 in coordinates.
**P5** [probe · compute · tags: OBSTRUCT] @beat-5 — On the flat torus, list the harmonic 1-forms. Show that the mixed Hodge-Laplace problem for $\Lambda^1$ has a kernel of that dimension, and say what must be added to restore uniqueness. *Why:* cohomology appears as a literal zero eigenspace in a matrix.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A student claims "spurious eigenvalues come from coarse meshes and vanish under refinement". Explain, with the subcomplex property, why they do not. *Why:* separates accuracy from structure.
**P7** [wield · estimate · tags: NUM-T-030, LOCALIZE] @beat-2 — For $u\sim r^{2/3}$ on the L-shaped domain, find the $H^1$ error rate of piecewise linear elements on uniform meshes in terms of the number of unknowns $N$, and the rate adaptive refinement can reach. *Why:* shows why adaptivity is not a luxury.

## Leaves the reader with
- Terms: a priori and a posteriori estimate, reliability, efficiency, Dorfler marking, inf-sup condition, Fortin operator, Hilbert complex, cochain projection, $\mathcal P_r\Lambda^k$, $\mathcal P_r^-\Lambda^k$.
- Results: Aubin-Nitsche (kernel above); Babuska-Brezzi; Fortin criterion; the AFW stability theorem (a subcomplex with bounded cochain projections gives stability and quasi-optimality).

## Removal test
Without this rung, D-NA loses FEEC and adaptive FEM, and D-AM and D-AP lose the language of mixed methods used in computational fluid and electromagnetics.

## Builder notes
Follow Arnold-Falk-Winther for beats 4 to 6 and Boffi-Brezzi-Fortin for beat 3; Brenner-Scott for beat 1. Check that the abstract theorem is stated for Hilbert complexes with bounded cochain projections, not only for polynomial spaces. Do not claim the proof of AFEM optimality; state it and cite. At build time check the current literature on FEEC for nonlinear and evolving geometry, which moves quickly.
