Counts: mathematical errors 0 serious / 3 minor; spec misses 1 (minor); style rating 4/5.

# Audit of T01.07 Clock arithmetic (unit.md, solutions.md)

## 1. Mathematics

Method: every numerical claim in the chapter and in solutions.md was recomputed in Python (last digits and digit count of 7^2026, inverses, gate answers, P3, P6 residues for 2,3,5,7,11,13 mod 561, P8 list, 5^13 mod 23, P9 chain, RSA values n=3233, d=2753, c=2790, the p+q and p-q recovery, all ten scale items, the P11 prime lists, the 3x5 grid of Figure 2). All agree with the text. Every proof (equivalence relation, remainder characterization, well-definedness, units theorem, linear congruences, Fermat/Euler shuffle, order, CRT, multiplicativity of phi, 561 argument, RSA, mod-4 and mod-3 impossibility, Wilson product for p = 1 mod 4) was read step by step and holds.

Serious errors: none.

Minor errors or overstatements:
1. Section 2: "every law of arithmetic that holds for integers holds for classes." Overstated (cancellation, order laws and "ab=0 implies a=0 or b=0" fail, and the text itself next lists cancellation). Correction: "every identity, such as the commutative, associative and distributive laws, holds for classes."
2. Section 8: "one third of the road to the conjecture". The fraction is unsupported. Correction: "the first step of the road" (the existence of a square root of -1 modulo p).
3. End of section 2: "it is the whole difference." Section 3 shows only that primes have no zero divisors and composites do. Correction: "it is the difference between a field and a system with zero divisors."

Not errors, but worth noting: the RSA kernel says "Euler's theorem modulo each prime" while the proof uses Fermat (the special case, so consistent).

## 2. Spec fidelity

Beats 1 to 8 are all present in the spec order (sections 1 to 8; beat 4 precedes beat 5, and phi's formula is derived, not announced, in section 5). Hook, Stakes, Turn, Payoff and Cliffhanger match the spec text. The five gate questions are verbatim in substance and answered in solutions.md. Figures 1 and 2 and the three number-lab presets appear. Builder notes are obeyed: no "group" or "ring", no Z_n, brackets dropped after section 2, no key sizes or padding, the converse is stated as a conjecture.

Problems: P1 to P11 are all present at their marked beats (P1 b1, P2 b2, P3 b3, P4 to P6 b4, P7 b5, P8 b6, P9 b7, P10 and P11 b8). Solutions give three hints, a solution and a "taught" sentence for each, and the scales have ten sample items.

L3 results and kernels (each 25 words or fewer): well-definedness, units, linear congruences, Euler/Fermat, CRT, multiplicativity of phi, solution-count multiplication, RSA decryption. All have a stated kernel, restated after the proof. Wilson and order are marked L2 as the spec requires.

Misses:
1. Beat 1 says remainders of sums and products depend only on the remainders of the parts. Section 1 only says the reader "trusted" this and defers the statement to section 2. Minor.

## 3. Style

Narrative is continuous prose. The only bullet list is the ledger, which the guide allows. No forbidden word occurs (no clearly, obviously, trivially, simply, just, "easy to see"; "recalled" appears only in the ledger). No exclamation marks. Problems are woven in at their beats, with predictions asked before the instruments. Weaknesses: only P1 is phrased as an invitation ("Before reading on"), and the rest are bold-labeled and answered at once (P8's answer follows the problem immediately); proofs rarely narrate how they could have been found (rule 6); the ritual "The kernel again:" occurs 8 times; phi(n) is used in the P4 kernel before it is defined (rule 4).

Best sentences:
- "You threw away almost everything about the number, kept only what was left after removing twelves, and the answer was still right."
- "You replaced 49 by its last digit before multiplying, and trusted that the last digit of the product would not notice."
- "Multiplication by 3 shuffles the nonzero classes."
- "Do not search for the others; split."
- "The table has told us what to prove. It has not told us why."

Worst sentences:
- "The kernel again:" (eight identical openers for the restatement).
- "This is the first meeting with SPLIT."
- "Working one prime at a time explained a fact that no one would have guessed from the number itself."
- "Our toy lock is of course broken by trial division."
- "one third of the road to the conjecture" (vague and unsupported).

Rating: 4/5. It reads as one narrative with questions in play throughout and no banned words, but problems are only partly invitations and the proofs seldom narrate discovery.
