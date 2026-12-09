# Trunk batch B07 report (T05.01 to T05.06)

Specs written: T05.01-groups, T05.02-groups-in-action, T05.03-building-and-breaking-groups,
T05.04-rings-and-ideals, T05.05-factorization, T05.06-fields-and-their-extensions.
`tools/validate.py T05.01 ... T05.06`: 0 errors, 0 warnings.

## (a) Map items in these topics left unclaimed
- ALG-C-010, ALG-T-008 (Burnside counting): taught in T02.06; only recalled here.
- ALG-C-015 (A_n simple, n>=5, L3) and ALG-P-008 (S_n/A_n properties): skeleton marks A_n for n>=5 as L2; T05.02 proves A_5 in full and outlines the rest. See (b).
- ALG-C-022, ALG-C-023, ALG-P-007 (finite / f.g. abelian classification): stated and used in T05.03, proved in T05.07, which claims them.
- ALG-C-035 (Burnside p^a q^b), ALG-C-037 (wreath), ALG-C-040, ALG-C-041 (transfer, Fitting/Frattini subgroups), ALG-C-044 (monoids), ALG-C-045 (finite subgroups of SO(3)): not in these units' content; belong to T05.11, ladders, or T08.05.
- ALG-C-063 (power series rings): fits T11.01 (formal power series) or T10.04 (DVR).
- ALG-C-064, ALG-C-065 (group/matrix rings, quaternion algebra): T05.10/T05.11.
- ALG-C-073 (symmetric polynomials), ALG-C-074 (resultant, discriminant): neither in the skeleton for T05.04 to T05.06; suggest T05.08 (discriminant of cubic) or T05.09 (general polynomial needs symmetric functions).
- ALG-C-079 (primitive element theorem), ALG-C-084 (normal extensions), ALG-C-101 (transcendence degree): T05.08/T05.09.
- ALG-C-092, NTH-C-024 (cyclotomic polynomials incl. irreducibility over Q): T05.06 teaches Phi_n in Z[x] and its factorization mod p, but irreducibility of Phi_n for composite n belongs to T05.08.
- ALG-C-125, ALG-T-016 (localization of modules, local arguments): T10.03.
- ALG-P-018 (separability or normality): separability half is in T05.06 (P11 tagged); normality in T05.08.
- NTH-P-002 (values of quadratic forms): sums of two squares done in T05.05; general forms need reciprocity (T10.01).
- NTH-T-012 (factor rational primes in O_K): only Z[i] here; T10.05.
- NTH-C-175 (conics, Pythagorean triples): not in skeleton; could be a problem in T05.05 or T10.01.
- NTH-C-007 (Mobius inversion): only quoted (L2) in T05.06 for counting irreducibles; taught in T10.07/T11.01.

## (b) Skeleton issues
- T05.02: A_n simple for n>=5 is L2 in the skeleton but L3 (freq 8) on the map and a standard exam proof. Propose raising to L3; it costs about half an hour.
- T05.01: added DOUBLE-COUNT to moves_used (Lagrange is that move; T01.07's Fermat proof was tagged with it). Not a skeleton change of substance.
- T05.04 is heavy for 12 hours (rings, quotients, prime/maximal, CRT, fractions, localization, local rings, Zorn, nilradical). I added the nilradical and Jacobson radical (map L3, freq 7). Suggest 14 hours, or moving local rings to T10.03.
- T05.06 (12 h) carries extensions, constructions, splitting fields, closure, finite fields, cyclotomic polynomials, primitive roots and separability; suggest 14 hours. Structure of (Z/n)^x was placed here (via cyclic unit groups); it could instead go to T05.07 as an application of the structure theorem.
- T05.08 (another batch) also claims ALG-C-091, ALG-P-016, ALG-P-017; both units genuinely teach them (here: finite fields and degrees; there: Galois correspondence). No conflict, but the orchestrator may want one owner.
- T05.03: the skeleton does not mention classification of groups of order 8 and 12; I added them (ALG-C-033, L3, freq 6) because order 8 needs Q_8 and extensions, which live here.

## (c) Mathematical points to double-check
- T05.03 P6: <a,b | a^{-1}ba=b^2, b^{-1}ab=a^2> trivial; derived by hand (ba=ab^2, ab=ba^2 give ab=a^2b^4, so a=b^{-3}, so they commute, so b=e).
- T05.05 P6: gcd(85, 11+7i) = -9+2i up to units, checked numerically; 11+7i = (-1-i)(-9+2i).
- T05.05 P4: 1013 = 22^2+23^2 and 2026 = 45^2+1^2, checked by hand.
- T05.06 P9: 5 has order 22 mod 23 and 6 is a primitive root mod 41, checked numerically.
- T05.02 P9: uniqueness of the nonabelian group of order pq is argued without cyclicity of (Z/q)^x (at most p roots of x^p=1); the builder note says so.
- T05.05 gate 3: x^4+2x+2 is irreducible over F_3 (no roots, no monic quadratic factorization; checked by exhaustive search).
