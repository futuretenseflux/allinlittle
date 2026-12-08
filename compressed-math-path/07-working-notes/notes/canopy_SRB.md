# Canopy batch SRB: notes

Rungs written: S06, S07, S08, S11, S12, S17, S18, S19, S20, S21, S34, S35
(files in `04-units/rungs/`). All pass `tools/validate_canopy.py` with 0 errors and 0 warnings.
Body lengths are about 980 to 1,060 tokens by the validator's count (the count includes LaTeX
tokens), which matches the other helpers' rungs.

## (a) Trunk gaps: what these rungs need that the trunk does not teach

- **Several complex variables** (S08). The trunk's complex analysis is one-variable (T07.01 to
  T07.06). S08 beat 1 teaches the minimum (Cauchy on polydiscs, Hartogs at L1). Consider a
  paragraph in T07.06 or T08.08.
- **Morse homology** (S17). T08.02 has Morse functions, but not the Morse complex. S17 spends a
  page on it before Floer homology.
- **Clifford algebras and spin structures** (S07, S06). Not in the trunk; S07 beat 7 teaches
  them at L2.
- **Rademacher's theorem and Lipschitz calculus** (S21). T06.08 covers one-variable
  differentiation only; S21 proves Rademacher itself.
- **Central extensions of Lie algebras** (Virasoro, S35). Not in T08.04 or T08.05; S35 teaches it.
- **Gromov-Hausdorff distance** (S34, and useful for S19/S20). Not in the trunk; S34 teaches it.
- **Higher homotopy groups and the fibration exact sequence** are only L2 in T07.08. S11 brings
  them to L3, as planned.
- **Hyperbolic 3-space and $PSL_2(\mathbb{C})$.** The trunk has the hyperbolic plane (T02.08,
  T07.05) and space forms (T08.07); S18 relies on the reader extending Mobius maps to the upper
  half-space. That is fine, but builders of T07.05 could mention the extension.
- **Wick's theorem / Gaussian moments.** S35 needs T06.09's multivariate normal, and S35 does not
  list T06.09 in `requires`. In path order T06.09 precedes T08 and T09, so this is harmless, but
  `tools/path.py` would not pull it in for a reader who skips around.

## (b) Possible problems in the canopy skeleton

- **S08 requires S01** for the Dolbeault theorem only. A reader bound for D-DG or D-SG could take
  S08 after S07 with a two-page sheaf primer. Consider making S01 a soft prerequisite.
- **S17 requires S06.** S17 uses S06 only for Chern classes of $(M,\omega)$ and the language of
  bundles. That is correct, but it lengthens the D-SG ladder. Keep it, because Gromov-Witten
  dimension formulas need $c_1$.
- **S11 requires S02**, but only the Serre spectral sequence is used. That is fine.
- **S12's content** includes "$\infty$-topoi and derived geometry (L1)". At 24 hours this is
  already dense. I kept the rung on use rather than foundations, as the skeleton says.
- **S19's "used by"** includes D-OA, for amenability and property (T). That is reasonable. D-MG
  also needs S34 more than S19.
- **S18** does not require T07.05 (Mobius maps), which beat 4 uses. Path order makes it harmless.
  It could be added to `requires`.
- **S35** might also list T06.09 (see above).

## (c) Claims not verified by a source opened in this session

No web research was done. Rungs are not frontier units, and all sources are standard references
written from memory `[from memory]`. I am confident of authors, titles and publishers. The
details most worth checking at build time are:
- Series numbers and years: Löh (Universitext 2017); Drutu-Kapovich (AMS Colloquium
  Publications 63, 2018); Figalli-Glaudo (EMS Press 2021); Purcell (AMS GSM 209, 2020);
  Maggi (CUP Cambridge Studies 135, 2012); Frenkel-Ben-Zvi 2nd ed. (AMS SURV 88, 2004);
  Lurie, Higher Algebra (version date).
- Journal citations: Yau CPAM 31 (1978) 339-411; Eells-Sampson AJM 86 (1964) 109-160;
  Lee-Parker Bull. AMS 17 (1987) 37-91; Brenier CPAM 44 (1991) 375-417; Lott-Villani Annals
  169 (2009) 903-991; Sturm Acta Math 196 (2006); JKO SIAM J. Math. Anal. 29 (1998) 1-17;
  Atiyah Publ. IHES 68 (1988) 175-186; Witten CMP 121 (1989) 351-399; Gromov Invent. Math. 82
  (1985) 307-347; Scott Bull. LMS 15 (1983) 401-487.
- Mathematical facts that builders should double-check: the classification of lens spaces up to
  homeomorphism in S18 P4; the sign of surgery giving the Poincare sphere (stated up to sign);
  the normalization of the instanton bound in S35 P5 (stated with an unspecified constant); the
  current status of the Arnold conjecture over $\mathbb{Z}$ (S17 builder note).
