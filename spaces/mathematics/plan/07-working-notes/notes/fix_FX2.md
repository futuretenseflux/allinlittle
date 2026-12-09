# Fix FX2: split of T09.11 into T09.11 and T09.16

Files:
- written `04-units/trunk/T09.11-numerical-linear-algebra.md` (9 beats, 12 problems, 80 items, 1,864 words)
- written `04-units/trunk/T09.16-approximation-interpolation-and-quadrature.md` (10 beats, 12 problems, 43 items, about 1,890 words)
- deleted `04-units/trunk/T09.11-numerical-linear-algebra-and-approximation.md`
- `T09.12`: requires is now `[T09.11, T09.16, T09.07, T09.06]`; nothing else changed.
- `python3 tools/validate.py T09.11 T09.16 T09.12`: 0 errors, 0 warnings.

## What moved where

| Old T09.11 | New home |
|---|---|
| Beat 1 (floating point, conditioning, numerical differentiation) | T09.11 beat 1 |
| Beat 2 (norms, eigenvalue perturbation) | T09.11 beats 2 and 3 (split; Jordan-block transient growth added) |
| Beats 3 to 6 (direct, least squares, eigenvalue, stationary) | T09.11 beats 4 to 7 |
| Beat 8 (steepest descent, CG; Arnoldi, GMRES, preconditioning) | T09.11 beat 8 (CG, with Chebyshev $T_k$ introduced as far as CG needs) and beat 9 (Krylov as polynomial approximation: Arnoldi, Lanczos, GMRES, MINRES, preconditioning, randomized methods L1) |
| Beat 7 (interpolation, Chebyshev, splines) | T09.16 beats 1 to 4 (interpolation and Hermite; error and Runge; Chebyshev nodes and Lebesgue constant; splines) |
| Beat 9 (best approximation, orthogonal polynomials) | T09.16 beats 5 (uniform) and 6 (L^2) |
| Beat 10 (quadrature) | T09.16 beats 8 (Newton-Cotes, Peano), 9 (Gauss), 10 (Euler-Maclaurin, Richardson, Romberg, adaptive) |
| (new) | T09.16 beat 7: trigonometric interpolation, aliasing, FFT revisited, spectral accuracy of the periodic trapezoid rule (skeleton content) |

Problems: old P1 to P8 and P10 went to T09.11 (P1 extended with a difference-quotient table; P4 extended with a Gershgorin example). Old P9, P11, P12 went to T09.16 (split and extended into P3, P4, P7, P8, P10, P11). New: T09.11 P3 (rho criterion, Jordan transient, Neumann), P9 (connect: Rayleigh quotient iteration from T03.07), P12 (probe: GMRES on the cyclic shift); T09.16 P1, P2, P5, P6, P9, P12 (connect: Euler-Maclaurin and gamma, harmonic-log). All new numbers were checked by hand or numerically.

Every item claimed by the old spec is claimed by exactly one of the two new specs (NUM-C-104 numerical differentiation stays in T09.11).

## Items newly claimed
- NUM-C-017 Jordan form in powers and non-normal behavior (L2), T09.11. It was unclaimed anywhere. T05.07 comes earlier in the path, so the reader has Jordan form; the rho criterion is still proved from triangular form.
- NUM-T-018 Peano kernel (L2), T09.16 (beat 8, P11).
- NUM-C-092, NUM-C-093, NUM-C-094, NUM-C-095, NUM-P-016 (trigonometric interpolation, aliasing, FFT, periodic trapezoid), T09.16. The skeleton now places this content there. T09.12 still claims them too; the orchestrator may drop them from T09.12's covers (not done here, because only T09.12's requires line was to change).

## Items brought up to map level with the extra room
NUM-C-009 (operation counts), NUM-C-013 (Neumann series, now proved), NUM-C-031 (least-squares sensitivity), NUM-C-040 (Penrose conditions), NUM-C-051 (Young's optimal omega), NUM-C-052 (Richardson optimal parameter), NUM-C-057 (Lanczos), NUM-C-079 (Hermite: existence and error, with P3), NUM-C-080 and NUM-C-081 (splines, with P6), NUM-C-082 (Lebesgue's inequality proved, P5), NUM-C-084, NUM-C-089, NUM-C-090, NUM-C-102, NUM-C-103 now have explicit beats or problems.

## Still below map level, or deviations
- NUM-C-085 equioscillation (map L3): the skeleton says L2 for the proof. Sufficiency and uniqueness are proved; necessity is given as the improvement idea (L2). Claimed, but the necessity half is below L3.
- NUM-C-077 Runge (L3): the mechanism is proved (node polynomial against derivative growth); the exact convergence region is L1.
- NUM-C-103 adaptive quadrature: the skeleton says L1, the map L2. Taught at L2 to keep the old claim; a deviation from the skeleton, noted in the builder notes.
- NUM-C-147 Chebyshev collocation (L2): still unclaimed anywhere; it needs a differential equation, so it belongs to T09.12 or ladder NA.
- `03-path/kernel-ledger.md` still lists the interpolation-error kernel under T09.11 and has no T09.16 entry; regenerate it if it is generated from specs.
