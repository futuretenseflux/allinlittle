# Trunk batch B05: T04.01 to T04.06

Specs written: T04.01, T04.02, T04.03, T04.04, T04.05, T04.06 in `04-units/trunk/`.
`python3 tools/validate.py T04.01 T04.02 T04.03 T04.04 T04.05 T04.06`: 0 errors, 0 warnings.
All six specs are between 1,840 and 1,900 words by the validator's count. That is above the
1,100 to 1,700 target and below the 1,900 warning line. Book 4's units are dense: three of them
introduce two moves or carry a keystone and a Rosetta beat.

## (a) Map items in my areas, on my units' topics, that I did not claim

SCH
- SCH-C-067 ($\lim\sin x/x$), SCH-C-229 (derivatives of trig, exp, log), SCH-C-092, SCH-C-096 (growth hierarchy): these need the analytic exp, log and sin. T04.07 claims them.
- SCH-C-113, SCH-T-036 (Taylor series and error): T04.05 teaches Taylor polynomials and the remainder, and claims SCH-C-114. Series belong to T04.07, which claims both.
- SCH-C-230, SCH-T-040 (implicit differentiation): T04.04 teaches the computation at L2, but T04.09 claims both with the theorem. I claimed only SCH-C-239 (parametric).
- SCH-C-018, SCH-T-044 (partial fractions): integrating them needs log and arctan, so they belong to T04.07. T04.07 does not claim them at present: **an orphan; the T04.07 writer or the orchestrator should pick them up.**
- SCH-P-035 (find a limit of an expression) and SCH-P-040 (choose an integration technique): the techniques are taught in T04.05 and T04.06 (SCH-T-038 and SCH-T-042/043 are claimed), but typical examination items use transcendental functions. Best claimed with T04.07. **Currently orphaned.**
- SCH-C-245 (volumes of revolution) is claimed at L2 as discs and shells inside beat 7 of T04.06.
- SCH-C-111 (p-series) is claimed in T04.06 for rational $p$; real $p$ follows once $x^p$ is differentiable (T04.07).
- SCH-C-247 (Gamma): T04.10.
- SCH-C-021 and SCH-C-008 (triangle inequality, absolute value): earlier units.
- SCH-C-295 and ANA-C-016 (countability): T01.10 already proves that the algebraic numbers are countable. T04.01 only reuses it.

ANA
- ANA-C-002 (convergence and Cauchy sequences in metric spaces, sequential characterization of closure and continuity): claimed in T04.03, where the sequential characterizations live, although convergence itself is taught in T04.02.
- ANA-C-017 (Cantor set and Cantor function): the Cantor set is taught in T04.03 but the Cantor function belongs to T06.01, so it is not claimed here.
- ANA-C-007 (Baire): skeleton puts it in T07.07 and T09.01.
- ANA-C-018, ANA-C-019 to ANA-C-027: T04.07 and T04.08.
- ANA-P-004 (fixed points and ODE solutions): taught for fixed points in T04.03, but T04.08 claims it, with the ODE half. Used as a tag only.
- ANA-T-001 (epsilon/3): used in T04.06 (DENSIFY extension) and tagged there; T04.07 claims it.
- ANA-C-037 (Lagrange multipliers via IFT): T04.09.
- ANA-C-077 (Jensen for integrals and measures): T06.04. T04.05 teaches the finite form only.
- ANA-C-039 (differentiation under the integral sign): T04.10.

NUM
- NUM-C-066 (secant method, L3, freq 6): the skeleton gives it no home in Book 4 or in T09.12's content line. Recommend adding it to T09.12, or to T04.05 as a problem, if hours allow.
- NUM-C-067 (Newton in $\mathbb{R}^n$, L3): T04.05 states it at L2. T09.12 should carry the L3 claim.
- NUM-C-072 (Aitken), NUM-C-068 to NUM-C-071 (quasi-Newton, damping, trust region): ladder NA or T09.12.
- NUM-C-098, NUM-C-099, NUM-C-100, NUM-T-020 (Euler-Maclaurin, Richardson, Romberg): these need an error expansion beyond T04.06's scope. Recommend T09.11, where Gaussian quadrature already lives.
- NUM-C-101, NUM-C-102, NUM-T-019, NUM-P-014 (Gaussian quadrature, maximal-precision rules): T09.11.
- NUM-C-104, NUM-T-021 (numerical differentiation, truncation versus roundoff): needs floating point (T09.11). Recommend T09.11 or T09.12.
- NUM-T-018 (Peano kernel): only the trapezoid kernel is used, in T04.06, and the item is not claimed.

## (b) Places where the skeleton seems wrong or the hours unrealistic

1. **The functions of Book 1 are not differentiable until T04.07, yet the skeleton places integration technique (T04.06) and Taylor (T04.05) before them.** As a result, T04.04 to T04.06 can only use polynomial, rational and algebraic functions. Scales for differentiation and integration must therefore be split: a first gate here, and the transcendental part in T04.07. I wrote the specs that way. T04.07 must add Scales for transcendental differentiation and integration, partial fractions and trigonometric substitution. Fix: say so explicitly in T04.07's spec, or move "the exponential as solution of $f'=f$" earlier. I recommend the former.
2. **T04.05 teaches Lagrange multipliers before the implicit function theorem.** I made the theorem L2 in T04.05, used it computationally, and deferred the proof to T04.09, which matches the skeleton's "seen geometrically" there. That is fine, but the skeleton should mark it (L2) in T04.05.
3. **T04.06 does not require T04.05.** So the trapezoid error is proved by integration by parts against a kernel, not by Taylor, and Simpson's constant is stated (L2). If T04.05 were added as a prerequisite (it precedes T04.06 in the path order anyway), the error theory could use Taylor directly.
4. **Hours.** T04.03 (12 h) carries open and closed sets, three forms of continuity, compactness with total boundedness, connectedness, the Cantor set, the contraction theorem and a keystone. That is heavy; 14 h is more realistic. T04.06 at 14 h is about right. T04.05 at 10 h is tight with Newton theory included; 12 h is suggested.
5. **APPROXIMATE (T04.02) and DENSIFY (T04.06) were met earlier** (T02.01, T01.08) and are "named" here. I tagged their naming beats `[NEW]` because they are `moves_introduced`. The same holds for FIX in contraction form in T04.03.
6. **T04.01 cast is empty**, so P9 reaches back to T01.08 through real powers. No change needed.

## (c) Mathematical points where I was unsure, or where builders should take care

- T04.01: the order on Cauchy classes must be defined with rational tolerances before reals exist, and the spec says so. The uniqueness of the complete ordered field is kept at L1.
- T04.03: Thomae's function is continuous exactly at the irrationals, which is standard. The equivalence of compactness with "complete and totally bounded" is proved via a Lebesgue number, and I kept that lemma inside the proof.
- T04.04 P5 uses $x^3y/(x^6+y^2)$: every directional derivative at $0$ is $0$, and the value along $y=x^3$ is $\tfrac12$. Checked.
- T04.04 P10: the sign of the mixed partials of $xy(x^2-y^2)/(x^2+y^2)$ depends on the order convention, so the spec tells the builder to state it.
- T04.06 P4: $\mathbf 1_C$ has no left limit at $1/3$, because both Cantor points and removed intervals accumulate there from the left. So it is not regulated but is Darboux integrable. Note also that Thomae's function *is* regulated (all one-sided limits are 0), which is why it was not used as the non-regulated example.
- T04.06 P10: the rule exact for quadratics with nodes $0,1/3,1$ has weight $0$ at $0$ (it is $\tfrac34f(1/3)+\tfrac14f(1)$, a Radau rule) and degree of exactness 2. This is a pleasant surprise for the reader, not an error.
- T04.06 P11: the panel counts 409 (trapezoid) and 20 (Simpson) for $\int_1^2dx/x$ with tolerance $10^{-6}$ follow from the stated bounds.
- T04.05: AM-GM for $n$ numbers is proved by maximizing on the compact simplex rather than by Jensen for $\log$, which is not yet available.
