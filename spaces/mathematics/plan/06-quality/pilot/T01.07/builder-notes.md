# Builder notes T01.07: spec sufficiency

## Guesses, inventions and decisions the brief did not settle

1. Order of P-problems versus proofs. Beats name theorems whose proofs are also problems (well-definedness P2, Fermat P4, CRT P7, decryption in P9, Wilson P5). The spec does not say whether the text proves them after the problem or leaves them to the reader. I posed the problem, then gave the full proof afterward with kernels. P5 (Wilson) is marked (L2) in the leaves-list yet is a "prove" problem; I treated the text as stating it and the reader as proving it, and did not print the proof.
2. P9 mixes two tasks (3^1000 and RSA). I placed it after the RSA scheme so both halves could be done, which delays the cost discussion; I put repeated squaring before it.
3. Scales: the build procedure says "twenty sample items", the task said ten, the spec gives only a gate. I wrote a generator description and ten items. The unit text does not contain the scales; I kept them in solutions.md only. Where they appear to the reader (after which section) is unspecified.
4. Gate placement: conventions say the gate is at the head of the unit; the style guide says the chapter opens on the Hook. I put the gate first and the hook directly after it. The gate answers are in solutions.md.
5. Brackets: "write [a] at first and drop the brackets once the reader is at ease" gave no location. I dropped them at the start of section 3.
6. The sample passage in the style guide is the opening of this very unit. I adapted it with small changes; it is unclear whether verbatim reuse is intended.
7. Euler's function: the spec says "derive the formula for phi; do not announce it", but P4 and the Euler kernel need phi(n) before the CRT. I defined phi as the count of units in section 4 and derived the product formula in section 5.
8. "Order of an element (L2)": I gave the statement and the division-with-remainder proof idea, plus the use for 7^2026. Wilson (L2) is used in section 8 to show -1 is a square when p is 1 mod 4; that is my addition so that "half of this we can prove" is honest.
9. Instrument presets: the number-lab instrument spec was not in the brief, so the parameter names are invented (table columns, toggles). The third preset ("squares and two squares") needs a "sum of two squares" column; I assumed it exists.
10. P6, base 561 "several a": I chose 2,3,5,7,11,13 so that two of them share a factor and fail; the spec does not say which.
11. Next-unit pointer: the ledger needs "one sentence pointing to the next unit", but the brief does not name the unit after T01.07. I pointed to later units named in the removal test (T05.01, T05.04, T03.01, T05.05).
12. Forward references: P4 uses "no zero divisors modulo p" (P2) and the injective-implies-surjective fact (T01.06), both available. The 561 loose end from P6 is closed in section 5 by CRT; the spec did not ask for this but it is the natural payoff.
13. Level marks: statements given without proof are the odd-prime-power square roots of 1 (L1) and the hardness of factoring (L1). The conjecture is marked as not proved. Quadratic reciprocity is mentioned by name only.
14. Words: I used "number system" for Z/n and the product Z/m x Z/n, and "collection" for the Lagrange foreshadowing, avoiding group and ring. The product system Z/m x Z/n is needed for CRT but is not in the spec or the notation table; I introduced it with the notation Z/m x Z/n.
15. Length: unit.md is about 8,400 words including figure blocks, instrument blocks, problems and ledger; the narrative proper is somewhat less.

## Things in the spec that are wrong or hard to do as written

1. Builder note "Do not use the words group or ring" collides with the notation of conventions, where cyclic groups are Z/n and units are written R^x with R a ring; harmless here, but the unit cannot say that (Z/n)^x is a group. Acceptable.
2. The tag NTH-T-002 on P6 and P11 and ALG-T-015 on P7 do not appear in the "covers" list (which has NTH-T-001, NTH-T-004). Either the covers list lacks them or the tags are mistaken. Also P4 and P5 carry DOUBLE-COUNT and P10 EXTREMIZE, which are moves not named in moves_used or moves_introduced.
3. The Hook, "What is the last digit of 7^2026? ... more than seventeen hundred digits" is from the style guide; the brief's beat 1 does not require it. 2026 digits: it is about 1712, checked.
4. Beat 6 says "Example: the four square roots of 1 modulo 15", but P8 mod 105 has eight; consistent, but the spec's "the number of solutions multiplies" needs the prime-power caveat (mod 8 has four roots of 1), which is not mentioned in the spec. Without a caveat the statement "pieces are primes" would be false; I added a short warning.
5. The checklist asks "every L3 theorem has its kernel before and after", but the spec's L3 list has no explicit kernel for the linear-congruence rule, the multiplicativity of phi, the RSA decryption theorem or the solution-count principle. I wrote kernels of at most 25 words for each.
6. The spec asks the unit to "end with RSA" in the Purpose but the arc ends on two squares; the order is consistent with the beats (RSA is beat 7).
7. "Eight map items lose their only home": the covers list holds eight ids; I could not check coverage of SCH-C-005, NTH-C-003..009 because the map was not in the brief. I assumed they are the concepts of congruence, units, field Z/p, Euler function, order, CRT and similar.
8. Time: 12 planned hours; the unit has eleven problems plus scales plus gate. No check possible here.
9. Hint ladders and the three hints are not specified at what depth; I gave three increasingly revealing hints per problem.
