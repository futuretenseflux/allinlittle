---
id: D-NA
title: 'Numerical analysis'
arxiv: math.NA
msc: ['65', '41', '68W']
ladder: [S29, S30, R-NA-01, R-NA-02, R-NA-03, R-NA-04, R-NA-05, F1, F2]
optional: [S23]
hours: 210
as_of: '2026-12'
---
# D-NA Numerical analysis

## Scope
Numerical analysis designs algorithms for problems of continuous mathematics and proves that they work: that the computed answer is close to the true one, at a stated cost, in finite-precision arithmetic. Its main subfields are numerical linear algebra, approximation and quadrature, numerical solution of ordinary and partial differential equations (finite differences, finite elements, spectral and finite volume methods), optimization algorithms, inverse problems and uncertainty quantification, and since about 2017 learning-based solvers. Its neighbors are D-OC (optimization), D-AM (modeling), D-AP (PDE analysis, which supplies the continuous theory), D-ST and D-ML (randomized algorithms and learning), D-DS (long-time behavior of integrators) and D-CS (complexity of algebraic and linear-algebra computations).

The trunk (T09.11 to T09.13) already teaches direct and Krylov solvers, quadrature, ODE and finite-difference theory, and basic finite elements. This ladder starts after that and takes five directions, one rung each.

## The ladder
A reader who skipped the trunk needs T09.11 and T09.12 (numerical linear algebra, ODE and PDE schemes), T09.07 (Sobolev spaces), T09.03 (compact operators), T08.08 (differential forms) and T08.09 (Hamiltonian mechanics).

1. **S29 High-dimensional probability and learning theory** (22 h, light use). Concentration, random matrices, uniform laws. Needed for randomized methods, learning-based solvers and Bayesian inversion.
2. **S30 Convex optimization and first-order methods** (20 h, light use). Rates and nonconvexity. Needed for training-error analysis in R-NA-04.
3. **R-NA-01 Finite element methods II and finite element exterior calculus** (22 h). Aubin-Nitsche, a posteriori estimates and adaptivity, mixed methods and inf-sup, Hilbert complexes and FEEC.
4. **R-NA-02 Numerical linear algebra II and randomized methods** (22 h). Krylov theory, pseudospectra, multigrid theory, randomized range finders and sketching, mixed precision.
5. **R-NA-03 Conservation laws and structure-preserving integration** (22 h). Finite volume and entropy-stable schemes, discontinuous Galerkin, symplectic integrators and backward error analysis.
6. **R-NA-04 High-dimensional approximation and learning-based solvers** (22 h). Widths and the curse of dimensionality, tensor and neural approximation, deep BSDE and multilevel Picard, operator learning.
7. **R-NA-05 Inverse problems and uncertainty quantification** (20 h). Regularization theory, Bayesian inverse problems on function spaces, multilevel Monte Carlo.
8. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: **S23 Nonlinear elliptic and parabolic equations** (22 h) for readers heading to nonlinear PDE solvers; the regularity sections matter for R-NA-01. Not required.

Total about 210 hours.

## Frontier seed
All identifiers below were opened on the dates the search was made (2026-10 to 2026-12) unless marked `[unverified]`.

### Landmark results
- **Finite element exterior calculus.** Arnold, Falk and Winther showed that stable finite element discretizations of the Hodge Laplacian and related systems follow from finite element spaces forming a subcomplex of the de Rham complex with bounded cochain projections. *Finite element exterior calculus: from Hodge theory to numerical stability*, Bull. AMS 47 (2010) 281-354, arXiv:0906.4325.
- **Randomized low-rank approximation.** Halko, Martinsson and Tropp, arXiv:0909.4061 (SIAM Review 2011), gave the randomized range finder with expected-error bounds in terms of the singular value tail. Martinsson and Tropp's Acta Numerica survey, arXiv:2002.01387 (2020), and Murray et al., *Randomized numerical linear algebra: a perspective on the field with an eye to software*, arXiv:2302.11474 (2023), carry it to the present, including the proposed RandBLAS and RandLAPACK libraries.
- **Randomly pivoted Cholesky.** Chen, Epperly, Tropp and Webber, arXiv:2207.06503 (2022): a randomized partial Cholesky algorithm that approximates a positive semidefinite (kernel) matrix with few entry evaluations and nearly optimal low-rank error.
- **Mixed-precision linear algebra.** Higham and Mary, *Mixed precision algorithms in numerical linear algebra*, Acta Numerica 31 (2022): a survey of iterative refinement and other algorithms in which low-precision arithmetic does most of the work.
- **Deep learning for high-dimensional PDEs.** E, Han and Jentzen, arXiv:1706.04702 (2017): the deep BSDE method for 100-dimensional parabolic PDEs. Hutzenthaler, Jentzen, Kruse, Nguyen and von Wurstemberger, arXiv:1807.01212 (2018): multilevel Picard approximation has cost polynomial in dimension for a class of semilinear heat equations, a theorem for a restricted class, in contrast with most neural methods.
- **Operator learning.** Lu, Jin and Karniadakis (DeepONet), arXiv:1910.03193; Li et al. (Fourier neural operator), arXiv:2010.08895; and Kovachki et al., *Neural operator: learning maps between function spaces*, arXiv:2108.08481, which proves universal approximation of continuous operators and gives benchmarks.
- **Computer-assisted proof of fluid blowup.** Chen and Hou, arXiv:2210.07191 (analysis) and arXiv:2305.05660 (rigorous numerics): finite-time singularity for the 2D Boussinesq and 3D axisymmetric Euler equations with smooth data, with the constants verified by rigorous numerical computation. Both preprints were revised in 2026; read the current version.
- **Machine learning with high-precision optimization finds unstable singularities.** Wang et al., *Discovery of unstable singularities*, arXiv:2509.14185 (2025): new unstable blow-up profiles for the porous media and boundary Euler equations, found with machine learning and a high-precision Gauss-Newton optimizer (the abstract page does not say how the profiles are to be used in proofs).
- **Bayesian inverse problems.** Stuart, *Inverse problems: a Bayesian perspective*, Acta Numerica 19 (2010); Dashti and Stuart, arXiv:1302.6989; Cotter, Roberts, Stuart and White, arXiv:1202.0709 (MCMC that does not degrade as the mesh is refined).
- **Recognition at ICM 2026.** The Numerical Analysis and Scientific Computing section included a talk by Nilima Nigam titled "At the Intersection of Numerical Analysis and Spectral Geometry" (Philadelphia, 26 July 2026). Annalisa Buffa, a finite element and isogeometric analysis specialist, was also an invited speaker (section not stated on the page seen).

### Active programs and open problems
- Provable guarantees for learning-based PDE solvers: approximation, generalization and especially optimization error. A method that certifies its own error is rare. `[from memory]`
- Randomized numerical linear algebra moving from papers into standard libraries, and its behavior in low precision. (Murray et al.)
- Structure preservation beyond Hamiltonian ODEs: complexes for elasticity and relativity, and structure-preserving schemes for fluids. `[from memory]`
- Computer-assisted proofs for PDE singularities, and machine learning as a source of candidate profiles (Chen-Hou; Wang et al.).
- Mesh-independent algorithms and solvers for Bayesian inverse problems in high dimension, including operator-learning surrogates. `[from memory]`
- Whether neural networks can beat classical methods in cost, training included, on non-high-dimensional problems. This is an empirical question with mixed evidence. `[from memory]`

### On-ramps
- Trefethen and Bau, *Numerical Linear Algebra*, SIAM 1997; Brenner and Scott, *The Mathematical Theory of Finite Element Methods*, Springer; Hairer, Lubich and Wanner, *Geometric Numerical Integration*, Springer; LeVeque, *Finite Volume Methods for Hyperbolic Problems*, Cambridge.
- Arnold, *Finite Element Exterior Calculus*, SIAM 2018.
- Acta Numerica surveys, the best on-ramp in this field: those named above, and Cohen-DeVore (2015) on high-dimensional parametric PDEs.
- Berner, Grohs, Kutyniok and Petersen, *The Modern Mathematics of Deep Learning*, arXiv:2105.04026.

### Where the field talks
arXiv math.NA and cs.NA cross-lists; Numerische Mathematik, SIAM J. Numer. Anal., Math. Comp., IMA J. Numer. Anal., Found. Comput. Math., Acta Numerica. Meetings: ICIAM and SIAM CSE; the Foundations of Computational Mathematics conference. Dates for 2027 meetings `[unverified]`.

## F1 Frontier map: instructions for this field
Search arXiv math.NA for the last 24 months, plus the proceedings of the latest ICM and ICIAM and the most recent Acta Numerica volumes. Cover at least these threads: finite element exterior calculus and its extensions; randomized and mixed-precision linear algebra; structure-preserving and entropy-stable methods; operator learning and physics-informed methods, separating theorem from benchmark; computer-assisted proofs in PDE; Bayesian inversion in function space. Check that the Chen-Hou and Wang et al. results still stand, and look for independent confirmations. For each thread give the standing theorem, the tool, and whether the ladder prepares the reader for it.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Arnold, Falk and Winther, arXiv:0906.4325 (FEEC), sections 1 to 3 and the abstract stability theorem. Reproduce: the proof for the 1D complex and the 2D Hodge Laplacian with the lowest-order elements.
- Halko, Martinsson and Tropp, arXiv:0909.4061, the Gaussian error bound. Reproduce: the expected-error bound for Gaussian test matrices.
- Cotter, Roberts, Stuart and White, arXiv:1202.0709. Reproduce: the pCN acceptance computation and a numerical comparison with random-walk Metropolis.
- Hutzenthaler et al., arXiv:1807.01212, restricted to the Feynman-Kac and multilevel Picard construction.

Starter exercises (all believed to be within reach; none searched for novelty):
1. Implement lowest-order Nedelec elements in 2D and show spurious modes appear for nodal elements on the square Maxwell eigenproblem.
2. Compare randomized SVD with one and two power iterations on matrices with polynomial and exponential singular value decay and tabulate when the error bound is sharp.
3. For a harmonic oscillator and symplectic Euler, compute the modified Hamiltonian to order $h^4$ and check numerically.
4. Compare the cost of a tuned multigrid solver and a trained neural operator for Poisson problems with random coefficients, counting training.
5. Find a smooth, ill-conditioned case where residual-based physics-informed training reaches small loss but large solution error.

## Honest notes
- The ladder does not reach: deep spectral methods and hp-finite elements; boundary element and fast multipole methods; numerical methods for stochastic PDE; compressed sensing and imaging; numerical algebraic geometry; the full theory of high-order DG; verified computing beyond what is touched in F1.
- Design change from the skeleton: the skeleton lists "inverse problems and uncertainty quantification" together with high-dimensional methods; they were separated into two rungs (R-NA-04 and R-NA-05) because their prerequisites differ. S23 was made optional, because only its regularity material is used.
- The hours are a planning estimate. The trunk batch B19 note puts T09.11 and T09.12 at about twice their stated 12 hours; a reader who finished those units quickly should add time here.
- Not verified: the 2026 conference schedule, the claims about open problems marked from memory, and the exact section of the Buffa talk at ICM 2026. The Chen-Hou preprints have newer versions than the ones summarized; their final published status was not checked.
