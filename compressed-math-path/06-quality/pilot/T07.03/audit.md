Counts: mathematical errors 0 serious / 5 minor; spec misses 3 (plus 2 notes); style rating 4/5

# Audit of T07.03 Loops, lifts and coverings

## 1. Mathematics

Method: read every definition, statement and proof. Computed in python3: S3 products (ab = ba^2, a^2 b = ba), deck groups of P7 covers (i) trivial, (ii) Z/3, coset quotient for K = {e,(2 3)} gives a=(1 2 3), b=(2 3) (cover (i)), sigma(n) equals the number of Hermite-form sublattices for n <= 12 (sigma(3)=4), the three index-2 lattices have determinant 2, the Brouwer tau formula (10,000 random trials, lands on the circle, tau=0 on the rim), the triangle-to-disc homeomorphism and its inverse, the P6 bound R > 1+sum|a_k|, winding numbers of z(z-1) (2 on a big circle, 1 around one point), and the preimage counts for t -> e^{2 pi i t} on (0,3/2). All numerical claims check. No serious errors found; the proofs (lifting, pi_1(S^1), no retraction, Brouwer, Borsuk-Ulam, lifting criterion, Deck = N(H)/H, existence half of the classification) are correct.

Minor errors and imprecisions:
1. "the part already lifted is the union of its left and bottom edges" (grid lifting). In the bottom row only the left edge is lifted, in the first column only the bottom edge. Correction: "the left edge, the bottom edge, or both, whichever exist".
2. "the winding number n(gamma,a) is the degree of the loop (gamma-a)/|gamma-a|". Degree was defined only for loops at 1. Correction: say "after rotating to start at 1", or use the degree of the circle map defined two paragraphs later.
3. "the absolute Galois group, an infinite group having the Galois group of every finite Galois extension". False for k = R or k algebraically closed. Correction: "usually infinite (profinite)", or restrict to k = Q.
4. "the annulus does retract onto its outer circle ... because its fundamental group is Z". pi_1 of the annulus is never computed, and the reason is the radial push, not pi_1. Correction: drop "because", or add that pi_1(annulus) = Z by the retraction itself.
5. Ham sandwich: "g(u) != g(-u) at the poles". This needs A and B to have positive area, which is not stated. Correction: add "regions of positive area".

## 2. Spec fidelity

Beats 1 to 9 appear in order, one section each (with the Hook, Stakes, Turn, Payoff and Cliffhanger all present). Problems P1, P2, P3, P5, P6, P7, P9, P10, P11 each sit at their marked beat as an invitation; none is gathered at the end. Both instrument presets, the R5 table with hidden right column (F6, with a "Stop here and predict" break), the cast, all five moves, and the L2/L1 marks are present.

Misses:
1. Classification of coverings (L3 result) has no one-line idea: no "Kernel" line in the body and the ledger item 10 gives only a status note.
2. Three one-line ideas exceed 25 words (counted by whitespace tokens): path and homotopy lifting (27), FTA (26), Deck = N(H)/H (28). The ledger versions are short enough; the in-text ones are not.
3. The spec's Scales section (reading covers of the figure-eight, gate of four covers in twenty minutes) is absent. It may belong to the end matter that is not built yet.

Notes (not counted):
- The chapter has P4 (degrees of z^m zbar^n, and "extends to the disc implies degree 0") and P8 (covers of S^1 and T^2, index-n lattices), neither in the spec. P4(c) is load-bearing for no-retraction and Borsuk-Ulam; the spec needs it or the proof must be inlined.
- P11(b) tells the reader to change the instrument base to C minus {0,1}, but the instrument description offers only C minus {0}.
- Length is about 11,000 words including figure and instrument stubs, above the 6,000 to 9,000 target.

## 3. Style

Five best:
- "the square root was never multivalued, it was defined on the wrong space."
- "Locally the staircase is a pile of copies of the circle. Globally it is not: the copies join up."
- "Same number of sheets, opposite symmetry: one cover is perfectly symmetric, the other has a distinguished sheet."
- "Zero is not odd."
- "Take a paper map of a country and lay it flat on a table inside that country."

Five worst:
- "*Kernel: lift to R; the endpoint is an integer, fixed under homotopy lifting...*" Rule 6 forbids printing "Kernel:"; this label appears 11 times where "In one line:" is required.
- "Lift to R; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation." The same sentence is pasted verbatim at the end of the proof (and similarly after five other proofs), a refrain that rule 6 says to vary.
- "**Before reading on, try this.**" The identical formula opens all nine problems, so the invitation reads as a template.
- "You have seen this contrast before, between two cubic fields." Vague, with no reminder of what the reader knows.
- "just as none of the cubic fields is Galois" uses a forbidden word ("just"; twice in that paragraph).

Other checks: no bullet lists in the narrative (only the Gate block and the ledger), no exclamation marks, no British spelling, present tense, "you"/"we" used well, and "simply connected" is a term, not filler.

Rating 4/5: the voice is continuous, concrete-first and the problems are woven in with the story, but the printed "Kernel:" labels, the verbatim kernel refrains and the overlength break rules 6 and the length brief.
