# Trunk batch B08: T05.07 to T05.13 (area ALG)

Seven specs written in `04-units/trunk/`. All pass `tools/validate.py` with 0 errors and 0 warnings.
Lengths (words after front matter): T05.07 about 1,790; T05.08 about 1,805; T05.09 1,663; T05.10 1,703;
T05.11 1,542; T05.12 1,578; T05.13 about 1,630. T05.07 and T05.08 run about 100 words over the
1,700 target (inside the validator's 1,900 bound): both are the most examined units of qualifying
algebra and carry 11 to 12 problems with explicit answers; I cut prose rather than problems.

Example data (Smith forms, Jordan ranks, discriminants, resolvent cubics, Galois groups of
x^3-3x+1, x^3+x+1, x^4-7x^2-3x+1 (A4), x^4-x-1 (S4), x^4+3x+3 (D4), x^4-4x^2+2 (C4),
x^4-10x^2+1 (V4), x^5-6x+3 (S5, three real roots), x^5-2 (order 20)) were checked by computer
(sympy 1.14) in this session. Classic textbook example polynomials (x^4+8x+12, x^5-4x+2) were avoided.

## (a) ALG items in my units' topics that I did not claim
- ALG-C-111 (f.g. modules: Cayley-Hamilton and Nakayama applications), ALG-P-026 (Nakayama, surjective
  endomorphism is iso): Nakayama belongs to T10.03 per the orchestrator.
- ALG-C-116 (snake and five lemmas), ALG-T-027 (diagram chasing, snake proofs): skeleton puts the snake
  lemma in T07.10. T05.13 teaches the five lemma (one chase) but I left the item to T07.10.
- ALG-C-125, C-126, C-127, T-016, P-037 (localization, support, Nakayama): T10.03 per orchestrator.
- ALG-C-206 to C-214, T-031, P-039 (homological): T07.11 per orchestrator.
- ALG-C-220 (abelian categories, L2): skeleton has abelian categories at L1 in T07.11; T05.13 only
  defines exact functors on modules.
- ALG-C-067 (Artinian rings, Hopkins, radical nilpotent, L2): T05.11 states only "semisimple iff Artinian
  with zero radical" (L1); T10.04 has Artinian rings.
- ALG-C-074 (resultant and discriminant, L2): discriminants taught in T05.08, resultants nowhere. Could
  be added to T05.08 or T05.09 as a paragraph if a home is wanted.
- ALG-C-098 (ruler and compass): left to T05.06; T05.09 adds Gauss-Wantzel.
- ALG-C-083 (purely inseparable), C-081 (algebraic closure), T-020/T-021 mostly: T05.06's.
- ALG-C-105 (infinite Galois theory): T10.06.
- ALG-C-135 (modules over Dedekind domains, L1): T10.05 is the natural home.
- ALG-C-146, C-151 to C-153, T-034, P-029 (operators, spectral theorem): Book 3.
- ALG-C-179 to C-181 (compact groups, SU(2), sl_2): T08.04.
- ALG-C-203 (tensor of algebras and fiber products of varieties): T05.12 covers the algebra side
  under C-123; the geometric meaning belongs to T10.12.
- ALG-C-005, C-019, C-026 etc. (group items): T05.01 to T05.03, other batches.

## (b) Skeleton concerns
- T05.10 does not list T05.08 as a prerequisite but its A5 table and Q(zeta_n) examples are natural
  with it; skeleton order puts T05.08 first, so nothing breaks. Fine as is.
- T05.11 needs algebraic integers (finitely generated Z-module criterion) before T10.04 teaches
  integrality. I teach only that criterion, as a tool. Fine.
- T05.11 at 10 hours is tight for induction, semisimple rings, integrality, Burnside, indicators,
  S_n and shuffling. Proposal: 12 hours, or move card shuffling to T11.05 (which already has
  mixing of random walks).
- T05.13 must define induced representations' tensor description and Ind-Res adjunction after T05.11;
  T05.11 therefore defines induction by cosets, with the tensor form deferred. Fine.
- T05.07 at 12 hours carries a very heavy exam load (about 25 items). Realistic; I would not cut.
- T05.09 lists EXTREMIZE among moves; its only honest instance is the intermediate value theorem in
  the FTA proof. I placed it there; the skeleton could drop EXTREMIZE from T05.09.
- T05.12 skeleton marks quadratic forms over finite fields L2, while map item ALG-C-148 is L3. I
  followed the skeleton (L2 with proof idea and a problem) and still claimed C-148, since Sylvester
  (L3) comes from T03.07; a strict reader could drop the claim.
- R5 lists T05.08; a TRANSFER beat there only records the left column (L1) since the right side is
  taught in T07.03.

## (c) Mathematical points where I was unsure
- T05.08 beat 5: the quartic test separating D4 from C4 is marked L2; I did not choose which of the
  standard criteria (Kappe-Warren) the builder should use.
- T05.09 beat 9: "every finite abelian group over Q" depends on Dirichlet's theorem (T10.07); marked
  as granted.
- T05.11 P11: the exact decay statement for the lazy walk on S_3 (distance proportional to 3^{-k})
  follows from the nontrivial Fourier coefficients being -1/3 and 1/3; checked by hand, not by machine.
- T05.13 beat 9: "flat over a PID iff torsion-free" uses tensor commuting with direct limits, stated L2.
