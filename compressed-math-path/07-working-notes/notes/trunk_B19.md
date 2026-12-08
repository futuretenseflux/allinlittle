# Trunk batch B19 report: T09.11, T09.12, T09.13

Files written:
- `04-units/trunk/T09.11-numerical-linear-algebra-and-approximation.md` (10 beats, 12 problems, 117 items claimed)
- `04-units/trunk/T09.12-numerical-solution-of-differential-equations.md` (10 beats, 12 problems, 84 items claimed)
- `04-units/trunk/T09.13-optimization-and-convexity.md` (10 beats, 12 problems, 85 items claimed)

`tools/validate.py T09.11 T09.12 T09.13`: 0 errors, 0 warnings. Bodies are about 1,850 to 1,900 words each, above the 1,100 to 1,700 target but under the validator's 1,900 limit. I could not go lower without cutting kernels or the concrete data that problems need; each unit covers about two semesters of graduate qualifying material.

## Honest summary: what reaches qualifying-exam level, and what does not

The claims assume a reader who did the earlier "computational shadow" units in full. Even so, **12 hours per unit is not realistic** for these claims (see (b)). Read as specs, the units do contain every topic a numerical-analysis or optimization qualifying exam asks about at its map level. A reader who finishes them in 12 hours will be at L2 on much of the L3 material: they will know the theorems and their kernels but will not have drilled them.

Items in my areas that **cannot be reached at their stated level** in these units:
- APM-C-073, APM-C-074, APM-C-075, APM-C-076 (optimal control formulation, Pontryagin, bang-bang, LQR and Riccati; all L2), APM-T-017 and APM-P-011 (Pontryagin and LQR problems, L2). The skeleton puts optimal control at L1, so I followed it. Only APM-C-077 (HJB) and APM-C-078 (Kalman rank), which are L1, are claimed.
- APM-C-054 trust-region methods (L2): treated at L1 only (I claimed NUM-C-071, which is L1).
- NUM-C-147 Chebyshev collocation (L2): not taught (no room). Fourier spectral methods are taught instead.
- APM-C-015 P, NP and NP-completeness (L1): NP-completeness is not defined until T11.07, so I could not claim it.

## (a) Items in my areas, within my units' topics, that I did not claim

| Item | Reason |
|---|---|
| NUM-C-017 Jordan form in matrix powers (L2) | taught in T05.07, which is not on T09.11's prerequisite chain. The $\rho<1$ criterion is proved from triangular form instead. T05.07's spec should claim it. |
| NUM-C-147 Chebyshev collocation (L2) | no room; belongs to ladder NA |
| APM-C-015 complexity context (L1) | needs T11.07 |
| APM-C-054 trust region (L2) | only L1 here; ladder OC or NA |
| APM-C-073 to APM-C-076, APM-T-017, APM-P-011 | optimal control is L1 in the skeleton; see (b) |
| APM-C-061 to APM-C-072, APM-T-013 to APM-T-016, APM-P-008 to APM-P-010 (calculus of variations) | not in my assigned subset of APM. They belong to T08.09, T09.02 and T09.07. |

Items that belong to earlier units but that I **claimed** because one of my units re-teaches them at level, and no other batch has NUM as an area:
- In T09.11: NUM-C-016 (spectral theorem), NUM-C-022 (positive definite matrices), NUM-C-037 to NUM-C-039 (SVD), NUM-C-083 (Weierstrass), NUM-C-096 and NUM-C-097 (Newton-Cotes, trapezoid, Simpson).
- In T09.12: NUM-C-063 and NUM-C-064 (contraction, Newton), NUM-C-091 to NUM-C-094 (Fourier, DFT, FFT), NUM-C-106 to NUM-C-111 (Euler and Runge-Kutta, the T04.12 shadows), NUM-C-137, NUM-C-138 and NUM-C-140 (Lax-Milgram, Cea, $H^1$ and Poincare, the T09.07 material).

The orchestrator may prefer to move these claims to T03.07, T04.06, T04.12, T05.10 and T09.07. If so, nothing in my specs needs to change except the `covers` lists.

## (b) Where the skeleton seems wrong or the hours unrealistic

1. **Hours.** T09.11 at 12 hours covers floating point, perturbation theory, direct, least-squares, eigenvalue and Krylov solvers, interpolation, minimax and orthogonal polynomials, and Gaussian quadrature. That is a full graduate semester. A realistic figure is 22 to 26 hours, even with the shadows done. T09.12 is the same (about 22 hours) and T09.13 needs about 18. Proposed fix: split T09.11 into "Numerical linear algebra" (14 hours) and "Approximation and quadrature" (10 hours). Raise T09.12 to 18 hours. Raise T09.13 to 16 hours. If the trunk must stay at 125 units, move Krylov theory (GMRES, Lanczos), stiff integrators and conservation-law schemes to ladder NA, and keep their L1 statements in the trunk.
2. **Order inside T09.12.** The skeleton lists "Solving nonlinear systems: Newton and quasi-Newton" last. I put it first, because implicit methods and BDF need Newton. Same content, new order; the builder notes say so.
3. **Euler-Maclaurin and Richardson extrapolation** (NUM-C-098 at L3, NUM-C-099) are not named anywhere in the skeleton. I placed them in T09.11's quadrature beat. Proposed fix: add them to the skeleton's content line for T09.11.
4. **T09.13 prerequisites.** T09.13 sits after T09.11 and T09.12 in path order but does not require them. I kept T09.13 self-contained: it re-derives steepest descent on quadratics and Newton for minimization briefly. Adding T09.11 to its `requires` line would save about half an hour and allow CG and quasi-Newton to be treated by name.
5. **Optimal control.** The map has 8 optimal-control items, 6 of them at L2, with frequency 0 (all marked "from memory"). The skeleton says L1. I kept L1. If APM qualifying exams matter, add about 2 hours to T09.13 for one worked Pontryagin example (bang-bang minimum time for the double integrator) and the LQR Riccati derivation. Otherwise leave them to ladder OC.
6. **Moves added to `moves_used`.** This is beyond the skeleton's `moves` lines:
   - T09.11: FIX (stationary iteration as a contraction).
   - T09.12: FIX, LINEARIZE (Newton) and TRANSFER (rosetta.md lists T09.12 under R3, which requires a TRANSFER beat).
   - T09.13: LINEARIZE (Newton and interior-point methods).
   All of these moves are introduced earlier in the path. Proposed fix: add them to the skeleton.

## (c) Mathematical points where I was unsure, and what I checked

- **T09.11 P6 (Lauchli matrix, with the rule $\mathrm{fl}(1+\varepsilon^2)=1$).** I computed by hand that classical Gram-Schmidt gives $q_2\cdot q_3=1/2$ and modified Gram-Schmidt gives $q_2\cdot q_3=0$ exactly, with $q_1\cdot q_3=O(\varepsilon)$. Published accounts may round differently; the builder should present this as a computation under the stated rule.
- **T09.11 P1.** The claim of "25% to 100%" relative error depends on how the computed square root rounds near $10^8$, where the spacing is about $1.49\times10^{-8}$. The returned small root is either 0 or about $7.45\times10^{-9}$, against a true value of about $10^{-8}$.
- **T09.12 P11.** The interpolation constant $h/\pi$ uses Poincare-Wirtinger on each element, applied to $(u-I_hu)'$, which has mean zero there. Cea's constant is 1 in the energy norm because the problem is symmetric.
- **T09.12 P8.** The bound $\|A_h^{-1}\|_\infty\le\tfrac18$ uses $\varphi(x)=x(1-x)/2$, for which $A_h\varphi=1$ exactly. Combined with the truncation error $h^2u''''/12$, this gives the global error bound $h^2/96\cdot\max|u''''|$.
- **T09.12 P6.** I verified the order-3 conditions for $y_{n+2}+4y_{n+1}-5y_n=h(4f_{n+1}+2f_n)$ ($C_0$ to $C_3$ vanish, $C_4=1/6$) and the parasitic root $-5$.
- **T09.13 P8, P5, P10 and P12.** I verified the numbers by hand:
  - P8: active set and multipliers $\tfrac23,\tfrac23$.
  - P5: primal $(7/5,0,6/5)$, dual $(7/5,4/5)$, value $51/5$.
  - P10: the exact-line-search iterates $(\kappa\rho^k,(-\rho)^k)$, which agree with the standard textbook example.
  - P12: game value $1/5$ with both optimal strategies $(2/5,3/5)$.
- **Gauss-Seidel kernel.** "Coordinate minimization of the energy" proves convergence for symmetric positive definite matrices, but only after an argument that the energy decrease is bounded below by a multiple of the residual. Builders should not present monotone decrease alone as the proof.
- **Dahlquist equivalence at L3.** The proof of sufficiency (bounded powers of the companion matrix under the root condition, including double roots on the circle being excluded) is the delicate step. The kernel names it, but builders may need to cite it if space is short.
- **T09.12, gate question 3 ("no explicit Runge-Kutta method is A-stable").** True, because the stability function $R$ of an explicit method is a nonconstant polynomial, so it is unbounded on the left half-plane.

No web sources were used; all mathematics is standard textbook material written from knowledge and checked by hand where numbers are quoted.
