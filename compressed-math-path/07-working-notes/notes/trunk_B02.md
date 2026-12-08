# Trunk batch B02: T01.08, T01.09, T01.10, T01.11, T02.01, T02.02

All six specs validate with 0 errors and 0 warnings.

## (a) Map items in my areas, on my units' topics, not claimed

SCH
- SCH-C-019 AM-GM (L3): only the two-term case is taught in T01.08; the general case belongs to T04.05 (Jensen).
- SCH-T-012 apply AM-GM / Cauchy-Schwarz: T02.03 already claims it.
- SCH-C-028 completeness, informal: T01.08 assumes that a squeeze catches a number. Claiming the item belongs to T04.01.
- SCH-C-089, SCH-C-092 ($e$, ln and its derivative): $e$ is only named in T01.08 (L1). T04.07 claims both.
- SCH-C-096 growth-rate hierarchy (L3): this needs limits. It belongs to T04.02 or T04.07 (T04.07 claims it).
- SCH-C-026 factoring patterns: T01.02 claims it.
- SCH-C-284, SCH-T-011 proof by contradiction: these are first taught in T01.04. They are used here but not claimed.
- SCH-C-283 direct proof: T01.01 claims it.
- SCH-C-287 counterexamples, SCH-P-050: T01.02 claims these. T01.10 uses them heavily, but I left the claim with T01.02.
- SCH-C-299 axiom of choice awareness: T05.04 or T12.03.
- SCH-C-144 Poisson, SCH-C-145/146 continuous variables and the normal: not in the skeleton for T01.11. They belong to Book 6.
- SCH-C-157, SCH-C-158 correlation and regression; SCH-T-069, SCH-P-028 hypothesis tests: not in the skeleton. These are statistics, so ladder or T06.13.
- SCH-P-026 binomial/normal computation: binomial is covered, normal is not.
- SCH-C-050 radians, SCH-T-024 degree/radian conversion: T02.01 defines angle as arc length (as the conventions require), but T02.04 already claims both. I did not double-claim.
- SCH-C-075 even/odd functions: T02.04 claims it.
- SCH-C-034, SCH-C-035, SCH-C-038, SCH-T-014, SCH-T-015, SCH-P-012 (circle-theorem catalog, quadrilateral taxonomy, constructions, two-column proofs, composite solids): pruned (downstream = no).
- SCH-C-049 non-Euclidean awareness: T02.08.
- SCH-C-039 constructibility: T05.06.
- SCH-C-043 conics by focus and directrix, SCH-T-017, SCH-P-010: only the circle and parabola are covered in T02.02. Ellipse and hyperbola belong to T02.07 (quadratic forms).
- SCH-C-010 2x2/3x3 systems: T02.02 does only 2x2 intersection. T03.01 claims it.
- SCH-C-046 lines and planes in 3D: T02.03 claims it.
- SCH-C-080 rational function graphs and asymptotes: only $1/x$ is covered, so there is no room for this.
- SCH-C-082 IVT intuitive: belongs to T04.03.
- SCH-C-017 FTA statement, SCH-C-168 conjugate pairs: these belong to T02.05.

NTH, ALG
- NTH-T-005 infinite descent (L3; its detail is $x^4+y^4=z^2$): T01.08 does descent for $\sqrt2$ only.
- NTH-C-021 Liouville: belongs to a ladder or T10.01.
- ALG-C-057, ALG-T-011, ALG-P-010 irreducibility criteria: only the rational root test is in T01.09. Eisenstein and reduction mod p belong to T05.05.
- ALG-C-056 Gauss's lemma, ALG-C-073 symmetric polynomials, ALG-C-074 resultants: these belong to T05.05 and T05.06.

PRB
- PRB-C-001 axioms incl. continuity of measure, PRB-C-005 full list of discrete distributions, PRB-C-032 Markov/Chebyshev (L3, general form), PRB-T-022 generating-function methods, PRB-P-019 and PRB-P-022 (recurrence of walks): only the finite or discrete parts are taught in T01.11. These belong to T06.01 to T06.11. T01.11 proves Markov and Chebyshev in the discrete case, but the claim is left to T06.02.

LOG
- No set-theory (ST) item is claimed. LOG-C-112 (cardinals, Cantor-Bernstein, Hartogs) and LOG-C-116 are T12.03 material. T01.10 states Cantor-Bernstein at L1 only. LOG-C-001 (propositional semantics, L3) belongs to T12.01. T01.10 teaches only working truth tables (claimed as SCH-C-288).

## (b) Skeleton issues

1. **Undeclared prerequisites.**
   - T01.09 needs T01.07: Lagrange interpolation as polynomial CRT, polynomials over $\mathbb{Z}/p$, and Fermat. I added T01.07 to `requires`. It is earlier in the path, so this is harmless.
   - T01.11 needs T01.10: a random variable is a function on outcomes, and it uses preimages and indicators. I added T01.10.
   - Proposed fix: add both to the skeleton.
2. **Angle measure collides with the conventions.** T02.01 lists "angles" while T02.04 lists "angle measured by arc length". The conventions forbid degrees as primitive. T02.01 therefore treats angles synthetically and measures them by arc length once $\pi$ is defined (beat 7), with degrees only as a conversion. T02.04's spec already assumes this.
   - Proposed fix: write "angle measure as arc length" into T02.01's skeleton line, and keep T02.04 for sine and cosine.
3. **T01.11 may need more hours.** It is 10 hours and holds conditional probability, random variables, expectation, variance, the inequalities, the weak law of large numbers, generating functions, RANDOMIZE, the gambler's ruin and data. That needs 10 beats, the maximum.
   - Proposed fix: either raise it to 12 hours, or move "mean, variance and misuse of averages in data" to the statistics ladder.
4. **Unlisted cast members.** T01.11 uses `graphs` (Petersen, $K_n$) for RANDOMIZE. T02.01 uses `fibonacci-catalan` (the 64 = 65 paradox).
   - Proposed fix: add these to the skeleton cast lists. I kept the front matter equal to the skeleton.
5. **Possible extra move.** T02.01 could list DENSIFY in `moves_used`: rectangles with irrational sides are squeezed between rational ones. I followed the skeleton and treated that step under APPROXIMATE.
6. **Formal derivative added to T01.09.** It is not in the skeleton's content line, but R1's "where it breaks" entry needs it, and ALG-C-058 requires it. It also feeds T01.11, where $\mathbb E[X]=G'(1)$.

## (c) Mathematical points to check

- **T01.08 beat 7: existence of the squeezed number.** Existence and uniqueness of the number squeezed between rational powers are assumed (L2) and deferred to T04.01. The gap bound uses $a^{1/n}\le1+(a-1)/n$ (Bernoulli) for $a>1$. Real-exponent laws are stated at L2.
- **T01.08 P10.** This is the classical non-constructive proof. Builders should not claim to know which case holds. (Gelfond-Schneider settles it, but that should not be mentioned beyond L1.)
- **T01.10.** The countability of $\mathbb{Q}$ and of integer polynomials is proved without choice: there are explicit injections into $\mathbb{N}$. The builder note warns against countable unions of countable sets.
- **T01.11: countable sample spaces.** These are used for the geometric distribution and for first-step analysis. First-step analysis assumes $\mathbb E[T]<\infty$ and that the ruin probabilities solve the boundary-value recurrence uniquely. Uniqueness holds for the finite linear system; this is worth one sentence in the build.
- **Numbers checked by computation.**
  - Birthday problem: 0.507.
  - Bayes example: 1/6, then about 0.798 after two independent positives.
  - Gambler's ruin with p = 0.48: 0.221.
  - Coupon collector: 14.7.
  - $\binom{100}{10}2^{-44}\approx0.98<1$.
  - Sicherman dice: verified.
  - Archimedes half-perimeters: $a_{24}=3.1326$, $b_{24}=3.1597$.
  - Shamir shares recover 7.
  - Simpson's-paradox data: verified.
- **T02.01 beat 6.** "The gap shrinks by about a factor 4 per doubling" is asymptotic (L2). The numbers give ratios of 0.24 and 0.25.
