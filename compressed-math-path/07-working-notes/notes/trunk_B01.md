# Trunk batch B01 report (T01.01 to T01.06)

Files: 04-units/trunk/T01.01-counting-and-the-laws-of-arithmetic.md, T01.02-unknowns-algebra-as-arithmetic-with-a-blank.md,
T01.03-new-numbers-negatives-and-fractions.md, T01.04-divisibility-and-the-primes.md, T01.05-induction-and-recursion.md,
T01.06-the-art-of-counting.md. `python3 tools/validate.py T01.01 ... T01.06`: 0 errors, 0 warnings.

## (a) Map items in SCH/NTH/CMB on these topics that I did not claim
- SCH-C-001 (integers, rationals, reals): needs the reals; already claimed by T01.08.
- SCH-T-011 (contradiction or contrapositive), SCH-C-285, SCH-C-288, SCH-C-289, SCH-C-297: contradiction is taught in T01.04 (SCH-C-284 claimed) but contrapositive, connectives, negation and proof-writing conventions belong to T01.10.
- SCH-P-001 (word problems, linear or quadratic): linear in T01.02, quadratic only in T01.08; T01.08 should claim it.
- SCH-C-021 (triangle inequality): T01.03 proves it on the line, but T02.03 claims the general form.
- SCH-C-296 (Peano axioms, recursion on N, L1): belongs with the `machines` cast in T01.10.
- SCH-C-105, SCH-T-034, CMB-C-009, CMB-C-032, CMB-T-008 (second-order linear recurrences): T02.07 (eigenvectors) and T11.01.
- SCH-C-130, CMB-C-019 (generating functions): T11.01. T01.05 only shows the binomial package.
- CMB-C-008 (Catalan, L3, includes the generating function) and CMB-C-015 (ballot numbers, cycle lemma): T01.06 does a first meeting and the reflection principle (CMB-T-034 claimed); the rest is T11.01.
- CMB-C-010 (derangements and phi by sieve, with the 1/e asymptotics): the count is in T01.06 but 1/e needs e (T04.07); T01.11 or T04.07 could finish it.
- CMB-C-055 (graph basics incl. walks, components, isomorphism, L3): T01.06 gives only vocabulary and the handshake lemma (SCH-C-131/132 claimed); T11.02.
- CMB-T-004 (extremal principle, L3 at combinatorics level): EXTREMIZE is introduced in T01.04 but olympiad-level use is T11.03's.
- NTH-T-005 (infinite descent): T01.07 P10 and T01.08.
- NTH-C-019 (p-adic valuation of factorials, LTE): Legendre's formula is T01.04 P9, but LTE is not taught; leave to a later NTH unit.
- SCH-P-019 (compound interest, downstream no): touched only in T01.05 P6, not claimed.

## (b) Where the skeleton seems wrong or tight
1. T01.01 content says "whole numbers as counts", but conventions section 4 avoids "number = a count". I followed the skeleton (numbers arise from counting) and made the unit end with the convention's definition: a number system is anything obeying the laws. Builder note says so. Suggest rewording the skeleton to "whole numbers arise from counting".
2. T01.02 precedes negatives, so its "inequalities and their rules" cannot include the sign-reversal rule; I moved that rule, absolute value and inequality solving to T01.03. Absolute value appears nowhere in the skeleton, yet T04.02 needs it; I added it to T01.03 (SCH-C-008). Suggest adding "absolute value as distance" to the T01.03 skeleton entry.
3. T01.04 uses DOUBLE-COUNT (Legendre's formula for primes in n!), so I added DOUBLE-COUNT to its moves_used (skeleton: none).
4. T01.01 is the first unit, so no connect problem can reach an earlier unit; its connect problem (P4) reaches back to Entry E0 (the school multiplication algorithm).
5. T01.04 comes before square roots (T01.08); the sieve bound is written as p*p <= n and the Euclid cost uses powers of 2, not logarithms.
6. Hours: T01.06 at 10 hours is dense (multinomials, bijections, pigeonhole with Erdos-Szekeres, full inclusion-exclusion, Catalan by reflection); 12 would be more realistic. T01.01 at 8 hours is fine.
7. Definition order chosen for coherence with ENCODE: T01.05 defines binomial coefficients as coefficients of (1+x)^n; T01.06 proves they count subsets (same recursion). This fits the skeleton but builders of T01.11 and T11.01 should know it.

## (c) Mathematical points where I was unsure
- Lamé's bound (T01.05 P11) depends on conventions: with F_1=F_2=1 and k counting every division including the last, k steps force b >= F_{k+1}, a >= F_{k+2}; checked by computer for inputs below 200. Euclid on (F_{n+1},F_n) takes n-1 steps (checked).
- The chord-regions formula 1 + C(n,2) + C(n,4) (T01.06 beat 3) is marked L2; the argument by adding chords one at a time is the intended proof.
- Hilbert numbers (T01.04 P8): 9, 21, 33, 77 are irreducible in {1,5,9,...} and 9*77 = 21*33 = 693 (checked).
- Numerical answers checked by computer: stars and bars 286, 68 (with bound 4); D_5 = 44; surjections 5 onto 3 = 150; 30031 = 59*509; 0.1(36) = 3/22; triangle inequality equality cases; Bezout 21 = 7*462 - 3*1071.
