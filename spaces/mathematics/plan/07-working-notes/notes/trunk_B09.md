# Trunk batch B09 report: T06.01 to T06.05

Specs written: T06.01, T06.02, T06.03, T06.04, T06.05 (all validate with 0 errors, 0 warnings).
Claimed items: 23 + 50 + 34 + 26 + 25 = 158 (ANA and PRB).

## (a) Items in my areas, on my units' topics, not claimed
- ANA-C-047 Lebesgue-Stieltjes measures: skeleton places them in T06.08 (T06.01 mentions them at L2 only as an instance of the extension theorem).
- ANA-C-071, ANA-C-072, ANA-P-019, PRB-C-037, PRB-C-048 uniform integrability, Vitali convergence, L^p convergence via UI: skeleton places UI in T06.10 (T06.10 claims PRB-C-037). The analysis-side Vitali theorem (ANA-C-072) seems to have no home; T06.10 should claim it.
- ANA-C-031 improper integrals vs Lebesgue: T04.06 (T06.02 only mentions sin x / x).
- ANA-C-039 differentiation under the integral (concept): T04.10; the DCT technique ANA-T-016 is claimed in T06.02.
- ANA-C-040 change of variables for Lebesgue integrals: T06.08 by skeleton.
- ANA-C-085 polar coordinates: T04.10.
- ANA-C-096 dual of L^infinity: claimed by T09.01 (mentioned at L1 in T06.04 and T06.05).
- ANA-C-097 reflexivity of L^p, ANA-C-101 weak convergence in L^p, ANA-C-165 weak convergence in Hilbert space: T09.01/T09.02 (T06.05 P12 previews).
- ANA-C-126 complex measures, ANA-C-129: T06.08 (dual of C(K)).
- ANA-C-161 trigonometric/Hermite/Legendre systems: claimed by T06.06; Legendre appears in T06.05 P6.
- ANA-C-162 adjoint operators, ANA-C-151, ANA-T-031, ANA-P-018: T09.01.
- PRB-C-002 to PRB-C-005 elementary probability: T01.11.
- PRB-C-010 generating functions: T06.09 / T06.10.
- PRB-C-012 order statistics (L2): no room in T06.03; suggest T06.13 or the Book 6 gauntlet.
- PRB-C-020 distribution functions with Lebesgue decomposition: needs T06.05 plus T06.08; T06.08 should claim.
- PRB-C-024 regular conditional distributions, PRB-C-031 conditional Jensen, PRB-C-083, PRB-C-085, PRB-C-179: T06.10 (T06.10 already claims PRB-C-085 and PRB-C-179, although T06.05 teaches projection and total variance; I did not double-claim).
- PRB-C-042 Hewitt-Savage, PRB-C-058 Kronecker: not in the skeleton; suggest T06.10 (backward martingales / three series).
- PRB-C-043 Kolmogorov maximal inequality: claimed by T06.10 via Doob.
- PRB-C-050, PRB-P-006 modes including convergence in distribution: T06.09.
- PRB-C-054 Cauchy criterion in probability (L2): small; left out for lack of room in T06.02.
- PRB-C-059 Glivenko-Cantelli: T06.14 by skeleton.

## (b) Skeleton concerns
- T06.03 (12 h) is overloaded: product measures, Tonelli/Fubini with counterexamples, independence, laws and densities, infinite products, both Borel-Cantelli lemmas, the zero-one law, weak and strong laws, Monte Carlo. Proposal: 14 h, or move Monte Carlo into scales/T06.11.
- T06.05 (12 h) is overloaded: Hilbert geometry, signed measures with Hahn/Jordan, Radon-Nikodym, L^p duality, conditional expectation. Proposal: 14 h, or move Hahn and Jordan decompositions to T06.08 (which already treats measures as functionals).
- T06.02 at 14 h is realistic but full; Egorov and Lusin could move to T06.08 if pressure grows.
- T06.01 uses the axiom of choice (Vitali) but does not list T05.04 in `requires`; it is earlier in path order, but Entry E3 readers (starting at Book 6) need the bridge to cover Zorn/choice.
- Kolmogorov's maximal inequality is absent from the skeleton (only implicitly via Doob in T06.10); fine, but T06.10 should name it.

## (c) Mathematical points where I was unsure, or that builders should check
- T06.02 Lebesgue criterion: kernel uses upper and lower envelopes; partition endpoints form a null set, which needs saying.
- T06.03: existence of independent sequences is claimed at L3 through binary-digit reshuffling plus quantile transforms, in place of Kolmogorov extension (L2). PRB-C-022 is claimed on that basis.
- T06.03 strong law via Etemadi needs only pairwise independence and identical distribution; the spec says so. The bound sum over k of E[Y_k^2]/k^2 is at most a constant times (1 + E|X_1|).
- T06.04: Young's general convolution inequality is obtained from Riesz-Thorin (stated, L2); an elementary three-factor Holder proof exists and could replace it.
- T06.01 P8: the fat Cantor construction (2^{n-1} intervals of length 4^{-n} at stage n) is well defined because the remaining intervals stay longer than 4^{-n}; total removed is 1/2.
- T06.05 P8 uses the Cantor measure (the law with distribution function equal to the Cantor function), introduced in T06.01 beat 7.
