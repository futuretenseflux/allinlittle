# Trunk batch B06: T04.07 to T04.12

Specs written: T04.07, T04.08, T04.09, T04.10, T04.11, T04.12 (validator: 0 errors, 0 warnings).
T04.11 (about 1,810 words) and T04.12 (about 1,770) are above the 1,700 target but inside the validator's limit; both units carry dense content.

## (a) Map items in my areas left unclaimed

SCH
- SCH-C-068 hyperbolic functions (L2): one sentence in T04.07; no problem, so not claimed.
- SCH-C-090, SCH-C-091 logarithm and log laws: belong to T01.08; T04.07 only re-founds them.
- SCH-C-261, SCH-T-054 Lagrange multipliers: belong to T04.05; T04.09 adds the geometric reason (claimed ANA-C-037 instead).
- SCH-T-044 partial fractions, SCH-C-245/SCH-T-049 volumes of revolution: T04.06 or pruned (weak).
- SCH-C-094, SCH-T-032 growth and decay models: belong to T01.08; used in T04.12 P1.

ANA
- ANA-C-026 Stone-Weierstrass: the map says L3; the skeleton says L2, so T04.08 teaches it at L2 and does not claim it. See (b).
- ANA-C-135 normed and Banach spaces (L3): only named in T04.08; belongs to T09.01.
- ANA-P-003 density by Stone-Weierstrass (L3): exercised in T04.08 P4 but not claimed, because the theorem is L2 there.
- ANA-P-005 compact or complete subsets of a metric space: belongs to T04.03; used as a tag in T04.08.
- ANA-C-040 change of variables for diffeomorphisms (Lebesgue): belongs to T06.03.
- ANA-T-015, ANA-T-016, ANA-P-013, ANA-P-015 (Fubini/Tonelli and DCT techniques): their L3 form needs Lebesgue theory, so they belong to T06.02 and T06.03. T04.10 uses them as tags and claims ANA-C-039 (classical conditions).
- ANA-T-017 series-integral interchange by Tonelli: belongs to T06.02; used as a tag in T04.10 P11.

DYN
- DYN-C-011 differentiable dependence and the variational equation (L3): no room; belongs to T09.09 or T08.02.
- DYN-C-013, DYN-C-014: belong to T08.02 or T09.09.
- DYN-C-016 comparison theorems, DYN-C-018 exact equations, DYN-C-017 and DYN-T-004 (the full catalog of first-order types): pruned on purpose. T04.12 teaches only separable and linear equations.
- DYN-C-021 Jordan form and $e^{tA}$ in general, DYN-C-022 real canonical forms in dimension 3, DYN-C-031, DYN-C-032, DYN-C-033: they need Jordan form (T05.07); belong to T09.09.
- DYN-C-023 fundamental matrix, DYN-C-024 Wronskian/Liouville, DYN-C-037 reduction of order: no room; Wronskian is only mentioned. They could be added to T09.03 or T09.09.
- DYN-C-034, DYN-C-035 Frobenius, DYN-C-036 Laplace transform: belong to T09.14 or a ladder.
- DYN-C-054 onward (Lyapunov functions, LaSalle, limit sets, bifurcations): belong to T09.09.
- DYN-T-006 contraction with a weighted norm: not taught. T04.12 gets global existence for linear systems by Gronwall instead.
- DYN-P-006 nonlinear planar system, DYN-P-011 Hamiltonian problem: exercised (T04.12 P9, P10) but the full L3 scope (global portraits, Liouville) belongs to T09.09 and T08.09.

NUM
- NUM-C-111 Runge-Kutta and order conditions (L3): RK4 is stated at L2 and order 2 is checked. Full treatment belongs to T09.12, as do NUM-T-022 and NUM-C-117.
- NUM-C-083 Weierstrass approximation and NUM-P-013: claimed in T04.08.
- Interpolation and quadrature items (NUM-C-074 to NUM-C-104): not part of my units (T04.06 and T09.11).

## (b) Skeleton problems and proposed fixes
1. Sequencing of elementary functions. T04.04 differentiates only polynomials and rational functions, and T04.06 teaches substitution and integration by parts. T04.07 defines exp, log, sin and cos rigorously and only then derives their derivatives. If T04.06 uses $e^x$ or $\sin$ in its examples, it uses them before they are defined. Fix: T04.06 should restrict its examples, or say plainly that it uses the school facts about these functions and that T04.07 proves them.
2. Cast debut. `string-drum-rod` debuts in T04.12 according to cast.md, but the skeleton already uses it in T04.11, which derives the heat equation for the rod. Fix: change its debut in cast.md to T04.11.
3. Levels. The map has Stone-Weierstrass (ANA-C-026) at L3, but the skeleton has it at L2. I followed the skeleton. Fix: raise it to L3 in T09.01 or T06.06, which need it.
4. Change of variables (T04.10). A full L3 proof for general $C^1$ diffeomorphisms does not fit 10 hours alongside Gamma, Beta, Basel and surface integrals. I specified a full proof for linear maps and polar coordinates, with the cube argument for the general case at L2. Fix: either accept L2 for the general proof, or add 2 hours.
5. Hours for T04.12. 12 hours is tight for modeling, scalar methods, $e^{tA}$, the planar classification, resonance, linearized stability, conserved quantities and convergence of one-step methods. Proposed fix: 14 hours, or move Runge-Kutta entirely to T09.12.
6. Additions not in the skeleton, all small and from the map:
   - Peano's theorem and non-uniqueness, at L2, in T04.08. Peano uses Arzela-Ascoli, which T04.08 already teaches.
   - Abel's theorem at L2 in T04.07.
   - Green's first identity and uniqueness for the Dirichlet problem in T04.11, a preview of the energy method in T09.05.
   - Backward Euler on the test equation in T04.12.
   - The pendulum in T04.12 uses the T04.09 level-set theorem.
7. Moves. T04.09 beat 7 (Lagrange multipliers) is really EXTREMIZE, but the skeleton's moves list for T04.09 has only LINEARIZE and FIX, so I tagged it LINEARIZE. Fix: add EXTREMIZE to T04.09's moves. Similarly, T04.10 beat 3 runs on LINEARIZE, which is not in T04.10's moves list, so I tagged that beat [NEW].

## (c) Mathematical points to check
- T04.07: $\pi$ is defined as twice the least positive zero of the cosine series, using $C(2)<-1/3$ from the alternating tail. Check that the builder proves the tail terms decrease from $2^6/6!$ onward.
- T04.08 P11: $f(4^{-m})=m4^{-m}$ for the van der Waerden function $\sum4^{-k}\varphi(4^kx)$. This shows only non-differentiability at $0$; nowhere-differentiability is stated at L2.
- T04.08 P8: the bound $h=\min(a,b/M)$ for Picard iterates is the classical one. The kernel's "short interval" refers to the plain sup-norm contraction ($hL<1$); the iterate argument gives the larger interval. The builder should present both and not conflate them.
- T04.10 P8: the interchange is justified for $t\ge\delta>0$; the value at $t=0$ comes from the bound $0\le F(t)\le t$.
- T04.10 beat 8 (Calabi's substitution): proving bijectivity of the map from the triangle to the open square needs care. The builder may present it at L2.
- T04.12 beat 7: the bound $\|e^{tA}\|\le Ke^{-\alpha t}$ for general nondiagonalizable $A$ uses triangular form. I state the theorem in $\mathbb{R}^n$ but expect full proofs only for $n=2$ or diagonalizable $A$.
- All numerical answers in the problems were checked by hand: radii $e$ and $2^{-1/3}$; $\sum1/n^4=\pi^4/90$; $(e-1)/2$; $\frac{8\pi}3(2-\sqrt2)$; $8\pi^2$; $2\sqrt2\pi^2$; $12\pi/5$; $3\pi/2$; $\pi+1$; the folium's singular points; $h=1/\sqrt2$; the solvability condition $\lambda\ne3$.
