---
id: R-NA-02
title: 'Numerical linear algebra II and randomized methods'
kind: field
hours: 22
requires: [T09.11, S29]
destinations: [D-NA]
moves_used: [SPLIT, BOUND, RANDOMIZE, EXTREMIZE, COMPUTE]
cast: [matrices-2x2, function-spaces]
sources: ['Greenbaum, Iterative Methods for Solving Linear Systems, SIAM 1997', 'Trefethen and Embree, Spectra and Pseudospectra, Princeton 2005', 'Halko, Martinsson and Tropp, Finding structure with randomness, SIAM Review 53 (2011) 217-288, arXiv:0909.4061', 'Martinsson and Tropp, Randomized numerical linear algebra: foundations and algorithms, Acta Numerica 29 (2020), arXiv:2002.01387', 'Higham and Mary, Mixed precision algorithms in numerical linear algebra, Acta Numerica 31 (2022)']
---
# R-NA-02 Numerical linear algebra II and randomized methods

## Purpose
The trunk taught direct solvers and conjugate gradients as minimization over Krylov spaces. This rung turns that into a theory with teeth: how fast Krylov methods converge and why, what preconditioning is trying to do, why nonnormal matrices behave differently from their eigenvalues, and how randomization and low precision change what is cheap. It opens the randomized numerical linear algebra and mixed-precision literature.

## Reader arrives knowing
- Floating point, conditioning, backward stability, LU, QR, SVD, power iteration, the QR algorithm, Lanczos and CG at the level of T09.11.
- Sub-Gaussian concentration, Gaussian random matrices and the Johnson-Lindenstrauss lemma (S29).
- Orthogonal polynomials and Chebyshev points (T09.11).

## Narrative arc
- Hook: a million-by-million matrix has numerical rank 20. How many looks at it do you need to find its range?
- Turn: multiply it by a random matrix. The random sample captures the range with overwhelming probability, and the error is controlled by the tail of the singular values.
- Payoff: low-rank approximation, least squares and kernel methods at the cost of a few matrix products, with theorems rather than folklore.

## Beats
1. [MOVE:EXTREMIZE] Krylov convergence as polynomial approximation. CG error is bounded by the best polynomial with value 1 at 0 on the spectrum; Chebyshev gives $\big(\tfrac{\sqrt\kappa-1}{\sqrt\kappa+1}\big)^k$ (L3). Clustered spectra and superlinear behavior (L2). Kernel: the error is $p(A)e_0$ for the polynomial minimizing its size on the spectrum.
2. [NEW] Nonnormal matrices. GMRES convergence is not controlled by eigenvalues; pseudospectra and the field of values (L2). Example: a Jordan-like block with eigenvalue 1 and huge transient growth. Preconditioning as spectral clustering; incomplete factorization, multigrid and domain decomposition as families (L1-L2).
3. [MOVE:SPLIT] Fast solvers by splitting scales or subdomains: the two-grid analysis by smoothing and approximation properties (L2). Hierarchical and low-rank structure (hierarchical matrices, fast multipole) as the next idea (L1).
4. [MOVE:RANDOMIZE] The randomized range finder. For a Gaussian test matrix $\Omega$ with $k+p$ columns, $\mathbb E\|A-QQ^*A\|_F\le(1+\tfrac{k}{p-1})^{1/2}(\sum_{j>k}\sigma_j^2)^{1/2}$ (L2; proof idea: Gaussian invariance reduces the error to a pseudoinverse of a small Gaussian block). Power iteration and the effect of slow decay; randomized SVD (L3 as an algorithm).
5. [NEW] Sketching for least squares and linear systems: subspace embeddings, sketch-and-precondition, leverage scores (L2). Nystrom approximation and randomly pivoted Cholesky for positive semidefinite and kernel matrices (L2). Trace estimation (Hutchinson) (L2).
6. [MOVE:COMPUTE] Finite precision revisited. Iterative refinement with a lower-precision factorization; why three precisions are used; GMRES-based refinement; what backward error means when the format has 16 bits (L2). Stochastic rounding (L1).
7. [NEW] The software view: why randomized methods enter libraries slowly, RandBLAS and RandLAPACK as a proposal; what is theory and what is engineering (L1).

## Problems
**P1** [forge · prove · tags: NUM-T-009] @beat-1 — Prove the CG bound with the Chebyshev polynomial and compute the iteration count to reduce the error by $10^{-6}$ when $\kappa=10^4$. *Why:* the standard rate, from its kernel.
**P2** [probe · counterexample · tags: NUM-P-008] @beat-2 — Construct a $2\times2$ nonnormal matrix with both eigenvalues equal to 1 for which GMRES stagnates for several steps while a normal matrix with the same eigenvalues converges at once. *Why:* eigenvalues alone do not govern GMRES.
**P3** [wield · estimate · tags: NUM-T-009, SPLIT] @beat-3 — For the 1D Laplacian, compute the Jacobi smoothing factor on each Fourier mode and explain why damped Jacobi kills high frequencies only. *Why:* the SPLIT that makes multigrid work, in one line of algebra.
**P4** [forge · prove · tags: RANDOMIZE] @beat-4 — For $A$ of exact rank $k$ and Gaussian $\Omega$ with $k$ columns, prove that $\mathrm{range}(A\Omega)=\mathrm{range}(A)$ with probability one. Then show what changes with noise in $A$. *Why:* the zero-error case contains the idea behind the finite-error theorem.
**P5** [wield · algorithm · tags: NUM-P-006] @beat-5 — Design sketch-and-precondition for $\min\|Ax-b\|$ with $A\in\mathbb R^{m\times n}$, $m\gg n$: state the sketch size, the preconditioner from a QR of the sketch, and why LSQR then converges in a number of steps independent of $\kappa(A)$. *Why:* the algorithm that made sketching useful in least squares.
**P6** [probe · explain · tags: NUM-P-003] @beat-6 — A solver computes a residual in single precision and the correction in half precision. Say when the iteration converges and what accuracy it can reach. *Why:* ties conditioning to precision.
**P7** [connect · estimate · tags: RANDOMIZE] @beat-4 — Compare the cost of an exact rank-$k$ SVD of a dense $n\times n$ matrix with randomized SVD with one power iteration and estimate when the error bound makes randomization worthwhile. *Why:* turns the theorem into an engineering decision.

## Leaves the reader with
- Terms: pseudospectrum, field of values, preconditioner, range finder, oversampling, subspace embedding, leverage score, Nystrom approximation, iterative refinement.
- Results: the CG rate by Chebyshev (kernel above); the randomized SVD error bound; sketch-and-precondition; refinement as a contraction in a lower-precision inverse.

## Removal test
Without it, D-NA loses randomized and mixed-precision linear algebra, and D-ML, D-ST and D-CS lose the numerical side of large-scale low-rank methods.

## Builder notes
Beats 4 and 5 follow Halko-Martinsson-Tropp and Martinsson-Tropp; beat 1 and 2 follow Greenbaum and Trefethen-Embree; beat 6 follows Higham-Mary. Check the constants in the expected-error bound against the source before stating them. Do not state theorems for structured sketches without citing the exact hypotheses.
