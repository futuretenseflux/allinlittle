# Trunk batch B04: T03.01 to T03.07 (Book 3, Linearity)

Specs written in `04-units/trunk/`: T03.01, T03.02, T03.03, T03.04, T03.05, T03.06, T03.07.
Validator: 7 specs, 0 errors, 0 warnings. Word counts 1,459 to 1,808 (T03.01 and T03.07 run
slightly above the 1,700 target; both carry many map items and I preferred completeness).

## (a) Map items in my areas, on my units' topics, not claimed

ALG
- ALG-C-142 generalized eigenspaces and primary decomposition; ALG-C-143 Jordan form; ALG-C-144 rational canonical form; ALG-C-145 similarity classification; ALG-T-032; ALG-T-036; ALG-P-027; ALG-P-028; ALG-C-156 matrix exponential: deferred to T05.07 / T04.12 as instructed. T03.05 proves the coprime-kernel lemma (the first step of primary decomposition) but not generalized eigenspaces.
- ALG-C-147 bilinear forms (includes alternating); ALG-C-148 Sylvester over R, C and finite fields; ALG-C-149 symplectic; ALG-P-030: T03.07 teaches symmetric forms over R fully (claimed ALG-T-035) but not finite fields or alternating forms; belongs to T05.12.
- ALG-C-154, ALG-C-155 tensor, symmetric and exterior powers: T05.12.
- ALG-C-115 exact sequences and splitting: item is for modules (snake, five lemma); T03.03 does the vector-space case only; T05.07/T05.13.
- ALG-C-216, ALG-T-028 universal properties in Grp, Ab, Ring / maps out of tensors and localizations: T05.13 (T03.03 claims only ALG-T-043, verifying a universal property).

SCH
- SCH-C-214 Jordan form awareness: left for T05.07 (deferred by instruction).
- SCH-C-020, SCH-C-021 (Cauchy-Schwarz, triangle inequality), SCH-C-176, SCH-C-177 (dot product, projection), SCH-C-193 (matrices as maps of the plane): taught earlier (T02.03, T02.07); T03.06 generalizes but does not reclaim.
- SCH-C-282 linear ODE systems via eigenvalues: T04.12.

NUM (T09.11 and T09.12 are the natural homes)
- NUM-C-024 pivoting and growth factor; NUM-C-025 backward error of elimination; NUM-C-026 Cholesky (L3 includes cost and backward stability; T03.07 proves existence only); NUM-C-027 triangular systems (backward stability not taught); NUM-C-033, -034, -035 Householder QR, Givens, modified Gram-Schmidt (stability aspects).
- NUM-C-038 Eckart-Young: item is L3, skeleton puts it at L2 in T03.07.
- NUM-C-010 norm equivalence (needs compactness); NUM-C-012 powers converge iff rho<1, Gelfand; NUM-C-013 Neumann series (need limits, Book 4).
- NUM-C-017, -020, -021, -031, -042 to -048 (inverse iteration, QR algorithm, Bauer-Fike, Weyl), NUM-C-049 to -059 (iterative solvers), NUM-T-005, -008, -009, -010, -011, NUM-P-006, -009: T09.11. Several are exercised as problem tags in my units but not claimed.
- NUM-C-092 DFT: T05.10 (T03.06 previews characters of Z/N only).

## (b) Places where the skeleton seems wrong, or hours unrealistic

1. T03.07 "proof by maximizing the Rayleigh quotient" needs the existence of a maximum on the unit sphere, i.e. the extreme value theorem, which is taught in T04.03 (after Book 3). I followed the skeleton and cite it as a forward reference; the alternative algebraic proof (fundamental theorem of algebra, also only proved in T04.03) is a problem. Proposed fix: add to the T03.07 entry "existence of the maximizer cited from T04.03", or move Book 3's spectral theorem proof note accordingly.
2. T03.06 content says "trigonometric polynomials as a preview of Fourier analysis", but there is no integral until T04.06. I used the discrete inner product on functions on Z/N (characters as sampled exponentials), which is fully rigorous. Proposed wording: "characters of Z/N as an orthonormal basis: a finite preview of Fourier analysis".
3. Cast `function-spaces` has debut T04.08 in `cast.md`, but the skeleton lists it in T03.02 and T03.06. Proposed fix: change the debut in cast.md to T03.02.
4. T03.04: computing determinants by elimination is core content, but COMPUTE is not in its moves list. I tagged the beat as CHARACTERIZE (row-operation rules follow from the characterization). Proposed fix: add COMPUTE to T03.04 moves.
5. T03.05 asks for Cayley-Hamilton over an arbitrary field; the triangular-form proof needs algebraic closure (T05.06). I made the adjugate proof (valid over any commutative ring) the main proof and the triangular one a problem. No skeleton change needed, but worth recording.
6. Hours: T03.07 at 12 hours is heavy (spectral theorem, normal maps, positive definiteness, Sylvester, SVD, polar, norms, conditioning, low rank, PCA, pseudoinverse). I would raise it to 14, or move PCA and pseudoinverse to T09.11. T03.01 at 8 hours is fine for an E1 entrant but tight for a reader new to proofs.
7. Convergence statements in T03.05 (power iteration, Markov steady state) precede Book 4's limits; the spec instructs builders to argue via exact formulas $\sum c_i\lambda_i^k v_i$.

## (c) Mathematical points where I was unsure

- ALG-C-139 (determinants, L3) is claimed although the skeleton marks cofactor expansion L2; the spec gives expansion's one-line proof idea (it is alternating multilinear and normalized), so I judged an exam question answerable.
- NUM-C-007 (condition number, perturbation in b and A): the b-perturbation bound is proved; the A-perturbation bound is stated (L2) because it needs a Neumann-series argument. Claim is borderline.
- NUM-C-041 (power method): rate proved via the eigen-expansion for diagonalizable A; the "Rayleigh quotient estimate" part of the item is not explicitly drilled.
- LU with minors (NUM-C-023): stated for invertible A ("LU without swaps iff all leading principal minors nonzero"); for singular A the statement needs care and is not made.
- T03.07 operator norm is defined as a maximum; for the 2-norm and 1-norm the maximizer is explicit, so no compactness is needed, which the spec points out.
- Over C, the Rayleigh perturbation needs both $w$ and $iw$; the beat says so.
