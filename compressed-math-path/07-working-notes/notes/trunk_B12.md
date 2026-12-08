# Trunk batch B12: T07.01 to T07.06 (complex analysis and the fundamental group)

Specs written: `04-units/trunk/T07.01` to `T07.06`. All validate with 0 errors and 0 warnings. Body word counts are 1,656 to 1,891 (the validator accepts up to 1,900). Four specs go past the 1,700 target because the CPX exam material is dense. LaTeX tokens inflate the count.

## (a) Map items in my areas that I did not claim
CPX:
- CPX-C-042 Little Picard (map L2): the skeleton gives Picard at (L1) in T07.04, and a proof would need Bloch/Landau or the modular function. I suggest an L2 proof in a CV ladder rung.
- CPX-C-055 Lagrange inversion (L1, freq 0): I did not judge it worth the words. It could be one line in T07.04 or T11.01.
- CPX-C-066 Koebe and the area theorem (L1); CPX-C-074 Marty (L1); CPX-C-092 Hardy spaces (L1); CPX-C-093 Poisson-Jensen (L1); CPX-C-107 three circles (L1); CPX-C-108 Nevanlinna (L1): no room in the hours, so these go to the CV ladder.
- CPX-C-088 subharmonic functions, CPX-C-089 Perron, CPX-C-090 barriers: these belong with T09.05 (Dirichlet problem in general domains). T07.05 has no room.
- CPX-C-106 Phragmen-Lindelof (L2, freq 0): no room. It is a candidate for T09.14 or the ladder.
- CPX-C-113 Pringsheim (L2, freq 1): low value.
- CPX-C-121, CPX-C-122 (functional equation of zeta, PNT link): these belong to T10.07.
- CPX-C-129 addition theorem for p: belongs to T10.10 (group law).
- CPX-C-131 Jacobi elliptic functions and CPX-C-132 theta functions (L1): these belong to T10.11 and T06.07.
- CPX-C-137, CPX-C-140 to CPX-C-145 (maps of Riemann surfaces, Riemann-Hurwitz, genus, Riemann-Roch, hyperelliptic curves, automorphisms): these belong to T10.09. T07.06 gives only the definitions (CPX-C-136 and CPX-C-139 at L2).

TOP (I claimed only what T07.03 genuinely teaches):
- TOP-C-051 classification of covering spaces (L3): T07.03 states it as R5 and proves only the injective half. The full proof is in T07.08, which claims it.
- TOP-C-032 homotopy equivalence, TOP-C-033 retractions: T07.08 has these.
- TOP-C-045 Brouwer in dimension n: T07.10 has this. T07.03 does dimension 2 only.
- TOP-C-056, TOP-T-008, TOP-T-014, TOP-P-006, TOP-P-009, TOP-P-011: these are used as problem tags in T07.03, but T07.08 claims them.
- I share some claims with T07.08's author (TOP-C-014, 035, 037, 050, 052 to 055, 057, TOP-T-015, TOP-T-016, TOP-P-010). Both units teach these items, so the overlap is deliberate. The orchestrator may want to keep one owner per item.

## (b) Where the skeleton seems wrong or the hours look unrealistic
- **T07.05 (12 h)** is the tightest unit. It holds Schwarz and Schwarz-Pick, automorphisms, a stock of conformal maps, Montel, the Riemann mapping theorem with full proof, reflection, and Poisson/Dirichlet/Harnack. Proposed fix: either raise it to 14 h, or move the harmonic-function material (Poisson, Harnack) into T07.02's 14 h. Note that T07.02 already holds the harmonic mean value and maximum principles.
- **T07.06 (14 h)** covers three topics (products and Mittag-Leffler, continuation and Riemann surfaces, elliptic functions and SL2(Z)). It is feasible only with the split given in its builder notes. A 16 h budget would be safer.
- **T07.03** comes before topological spaces (T07.07), so it works in subsets of R^n. That works, but the lifting criterion and the universal cover need local path-connectedness, which the spec states informally. Existence of the universal cover is L2 here, and T07.08 does it in full.
- **T07.04's skeleton** says "the zeta function continued to the right half-plane". I read this as continuation to Re s > 0 with a simple pole at 1 (L2).
- **Little Picard** is a frequent exam item (map L2, freq 4), but the skeleton gives it at L1. That is acceptable for the trunk, but a CV ladder should prove it.
- **DEFORM** is named in T07.02 (beat 3 is tagged [NEW]) and is used by name from T07.03 on. T07.01 avoids the word.

## (c) Mathematical points I was unsure of
- T07.03 P8 rests on two facts: Z^2 has sigma(n) subgroups of index n, so the torus has 3 connected 2-sheeted covers and 4 connected 3-sheeted covers. I am confident of this but did not check it by machine.
- T07.03 P9 matches the Cayley graph of S_3 with Q(cbrt 2, omega). This depends on S_3 having exactly 6 subgroups and on matching the conjugacy classes of order-2 subgroups with the conjugate cube-root fields. I checked it by hand.
- T07.05 P7 gives |g'(0)| = (1+|a|)/(2 sqrt|a|). This is the standard value for the square-root step.
- T07.06 P5 lists orders 1/2 for cos sqrt z and for sum z^n/(n!)^2. I checked both with the coefficient formula for the order.
- T07.06 P11: I reduced tau = (7+i)/10 by hand and reached i in two inversion steps.
- T07.05 P6: the bound for the L^2-normalized family is (pi (1-|z|)^2)^{-1/2}. It comes from the area mean value property plus Cauchy-Schwarz.
