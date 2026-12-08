# Canopy notes, batch G11 (D-CO, D-MG)

Files: rungs R-CO-01..04, R-MG-01..04; destinations D-CO, D-MG. Validator: 0 errors, 0 warnings.

## (a) Trunk gaps
- R-MG-02 (sphere packing) needs Poisson summation on R^n and theta functions: T06.07 and T10.11 are required; check T06.07 teaches Poisson summation and T10.11 theta series of lattices (E8, Leech).
- R-CO-02 beat 6 (Chow ring of a matroid) uses Chow/Stanley-Reisner rings and Poincare duality / hard Lefschetz as formal algebra; trunk has no explicit unit on graded Artinian Gorenstein rings. S16 (optional) partly covers it.
- R-CO-04 needs contour integration with Hankel contours (T07.02/T07.04 should suffice) and the Kasteleyn/Pfaffian method (no trunk unit teaches Pfaffians; builder must include a short derivation).
- R-MG-04 uses Lie brackets and Frobenius-style flow arguments (T08.04 / T08.02) and Johnson-Lindenstrauss (S29 teaches it; fine).
- R-MG-03 beat 1 duplicates part of S34 (Gromov-Hausdorff convergence). Keep short if S34 is thorough.

## (b) Skeleton comments
- D-CO field-rung topic "discrete and high-dimensional convex geometry" is not a combinatorics on-ramp; I replaced it with R-CO-03 (spectral/structural graph theory and interlacing) and R-CO-04 (enumeration and sampling), and offered R-MG-02 as an optional rung. "Enumerative, analytic and statistical-physics methods" was kept as R-CO-04.
- D-CO lists S33 as optional; S33 expanders overlap R-CO-03 beat 1.
- D-MG: S19 kept optional rather than required. S34 requires T09.13 in skeleton; fine.
- R-MG-02 is tagged destinations [D-MG, D-CO] although D-CO lists it only as optional.

## (c) Unverified or from memory
- Verified on arXiv (API or abs page): all arXiv ids cited in D-CO and D-MG, plus 2407.19026, 1804.07128, 2001.07911, 2011.04059, 2507.12926 (via abs pages). 2206.15373 only title seen.
- ICM 2026 prizes (Hong Wang Fields; Oveis Gharan Abacus) from the Simons Foundation report, opened.
- [from memory]: June Huh Fields Medal 2022; Huh ICM 2022 article title; kissing-number and Hadwiger-Nelson statuses; Brass-Moser-Pach; Erdos Problems and Open Problem Garden links not opened; Cohn-Elkies Annals 157 (2003); Bourgain 1985 Israel J.; Pansu 1989; Lee-Naor/Khot-Vishnoi attribution of the Goemans-Linial counterexample (flagged in R-MG-04 beat 6).
- Exact constants (Kelley-Meka exponent, sunflower bound form, Marton constants, Leng-Sah-Sawhney) deliberately not stated.
- Frontier items I could not settle: whether KLS is still open at the dated state; later improvements of the union-closed constant; kissing-number records (AlphaEvolve and others, searched, not opened).
