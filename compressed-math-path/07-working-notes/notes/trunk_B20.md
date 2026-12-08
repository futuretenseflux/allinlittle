# Trunk batch B20 report

Units written: T10.01, T10.02, T10.05, T10.06, T10.07, T10.10, T10.11 (files in `04-units/trunk/`).
Validator: 0 errors, 0 warnings. All seven specs run 1,680 to 1,890 words, above the 1,700 target in six cases;
Book 10 units are dense (14 hours, 8 to 12 problems with explicit data), and I cut to below the validator's
1,900 threshold rather than drop map items. Example data in the problems (factorizations mod p, a_p of
y^2=x^3-x, eta-product coefficients, tau(n), continued fraction of sqrt 13, orders mod 7 and 49, point
counts) were checked by computation in this session.

## (a) Map items in my areas, in my units' topics, not claimed

NTH items owned by earlier units (claimed or to be claimed there, not re-claimed here):
- NTH-C-001 to C-007, C-009 (T01.04, T01.07); C-023 finite fields (T05.06); C-024 cyclotomic polynomials,
  irreducibility over Q (T05.08; T10.05 uses factorization mod p but does not prove irreducibility).
- NTH-C-006 is used in T10.07 but already claimed by T01.07.

Not claimed for reasons of level or room:
- NTH-C-019 Legendre's formula for v_p(n!) (L2, freq 1): fits T10.02 as a two-line problem; no room. Builder could add to scales.
- NTH-C-020 primality testing (L1): belongs to T11.06.
- NTH-C-027 integral extensions: taught in T10.04 (other helper).
- NTH-C-035 different, C-056 tame/wild, C-064, T-019 (different via Eisenstein): not in skeleton; ladder NT-A.
- NTH-C-051 S-units (L2): only used implicitly in T10.10's weak Mordell-Weil; not taught as a theorem.
- NTH-C-062 Kummer theory, C-063 Artin-Schreier: not in skeleton; ladder.
- NTH-C-071 unique extension of absolute values, C-072 unramified local extensions, C-073 Eisenstein/totally ramified:
  item level L3 but the skeleton marks local extensions L2; T10.06 teaches them at L2 only.
- NTH-C-074, C-075 Krasner, C-081, T-011 Newton polygons: ladder NT-A.
- NTH-C-077 weak approximation: not in skeleton; no room.
- NTH-C-083 adeles/ideles (L2): skeleton has L1 (T10.02 beat 9); C-084, C-088, C-091, C-093, C-094, C-095, C-097, C-098, C-099, C-127: class field theory proper, ladder NT-A.
- NTH-C-106 Dirichlet L-functions (L3 includes functional equation): T10.07 proves Euler product and continuation to Re s>0, states the functional equation (L2), so not claimed at L3.
- NTH-C-109 class number formula via L(1,chi) (L2): mentioned as second route in T10.07 beat 5, no problem; left unclaimed.
- NTH-C-113 zero-free region, C-114 Perron, C-115 Wiener-Ikehara, C-118 Siegel, C-119, C-120: ladder NT-B (T10.07 uses Newman's proof, which bypasses Perron and Wiener-Ikehara).
- NTH-C-132 Weil pairing (L2): T10.10 only names it (L1).
- NTH-C-148 Galois representations of E, C-161, C-163, C-166, C-168, C-170: L1 items not reached; ladder.
- NTH-C-173 Thue/Roth: Roth stated in T10.01 (L1) but Thue equations not; C-178 function-field analogy (T10.09, other helper); C-179 Kummer regular primes: ladder.
- AGE items: T10.05 claims AGE-C-009, AGE-C-014, AGE-T-007. Not claimed though touched: AGE-C-132 (DVRs and
  places on curves; home T10.04/T10.09), AGE-C-140 (morphisms of curves, ramification; home T10.09),
  AGE-C-085 (Weil divisors in general; home T10.12), AGE-P-022 (used as a tag on T10.05 P8, but projective
  statements belong to T10.09). T10.10 genuinely teaches AGE-C-144 and AGE-P-021 (group law via Pic^0 and
  Weierstrass form by Riemann-Roch) but they are outside my AGE scope; the T10.09 writer or the orchestrator should
  make sure someone claims them.

## (b) Skeleton issues

1. T10.05 requires only [T10.04, T05.08], but its content ("quadratic reciprocity reappears", splitting by the
   Legendre symbol) uses T10.01; T10.01's own `unlocks` line names T10.05. Proposed fix: add T10.01 to T10.05's requires.
   I followed the skeleton.
2. T10.05 also uses norm and trace of field elements, which the skeleton places in T05.09; T05.09 is earlier in
   path order but not in T10.05's prerequisite chain. Same fix: add T05.09, or move norm and trace into T05.08.
3. T10.07 requires [T07.04, T06.07, T05.10] but its proof of ζ(2k) uses T07.06 (partial fractions of cot) and
   its non-vanishing argument for complex χ uses the Dedekind zeta of T10.06. Both are earlier in path order;
   the requires line understates the dependencies.
4. T10.01 at 14 hours carries reciprocity, binary forms, geometry of numbers, continued fractions, Pell and
   Diophantine approximation. Realistic, but tight; if hours slip, move Liouville/Roth to T10.07 or a ladder.
5. T10.06 (14 h) carries both finiteness theorems, Hilbert ramification theory, local extensions and CFT
   statements. It is the densest unit in the batch; 16 hours would be more honest. Alternatively move
   "extensions of Q_p" (beat 8) to ladder NT-A.
6. The skeleton lists TRANSFER among T10.10's moves but no Rosetta stone for T10.10; I used R10 (Hasse bound as
   the Riemann hypothesis for E/F_p). Likewise T10.11 uses R10 for L(E,s). rosetta.md's R10 row could add
   T10.10 and T10.11.
7. keystones.md lists `irrational` returning in T10.01 (continued fractions); the skeleton's T10.01 entry does
   not mention it. I included it (beat 9).
8. NTH-C-008 (structure of (Z/n)^*, primitive roots) has no explicit home in the skeleton; I placed it in
   T10.02 (via the structure of Z_p^*), with primitive roots mod p used in T10.01.

## (c) Mathematical points where I was unsure

- T10.11 beat 8 / P10: θ^4 ∈ M_2(Γ_0(4)) with dim 2 is cited, not proved; builders must give the two
  Eisenstein series explicitly (E_2(z)-2E_2(2z) type combinations, and the 4z one). The quasi-modular E_2
  appears there although level-one weight 2 is zero; the spec flags this through P8 but builders should
  state the combinations carefully.
- T10.05 P8 relies on: units of C[x,y]/(y^2-x^3+x) are constants (proved via the norm to C[x]) and on the
  parity of deg(a^2-b^2(x^3-x)). I checked the argument; the ideal-norm step uses N(f)^2 = c x^2 from f^2 = u x.
- T10.10 beat 5: Hasse is proved modulo two L2 inputs (deg is a positive definite quadratic form; 1-φ separable).
  Claimed NTH-C-134 at L3 on that basis.
- T10.06 P3 asserts h(Q(sqrt -14)) = 4 and Cl cyclic order 3 for Q(sqrt -23), h(Q(sqrt 10)) = 2 [from memory,
  standard table values; consistent with the Minkowski computations sketched].
- T10.10 P11: the group y^2=x^3+2x+2 over F_17 has 19 points (checked by computation).
