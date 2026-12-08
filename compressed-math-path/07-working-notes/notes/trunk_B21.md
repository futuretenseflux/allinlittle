# Trunk batch B21: T10.03, T10.04, T10.08, T10.09, T10.12

Files: `04-units/trunk/T10.03-rings-as-spaces.md`, `T10.04-integrality-dimension-and-local-rings.md`,
`T10.08-algebraic-varieties.md`, `T10.09-curves-and-riemann-surfaces.md`, `T10.12-sheaves-and-schemes.md`.
All five pass `tools/validate.py` with 0 errors and 0 warnings. Body lengths are 1,825 to 1,897 words. That is
above the 1,700 target but under the validator's 1,900 limit, and in line with T10.05 (1,872) and T10.02 (1,754).
Items claimed: 30 (T10.03), 29 (T10.04), 45 (T10.08), 58 (T10.09), 30 (T10.12).

## (a) Map items in my areas on my units' topics that I did not claim

Schemes and cohomology at L3. As instructed, T10.12 is L2 throughout, so these L3 items are taught there only at L2 and are not claimed:
- AGE-C-068, 070, 071, 072, 073, 074, 076, 085, 086, 092, 095, 096, 103, 104, 105, 106, 113, 114, 115, 117
- AGE-T-018, 019, 020, 026, 028, 029
- AGE-P-009, 012, 014

The T10.12 problems still practice most of them (Čech cohomology of O(d), Pic P^1, the class group of the cone, gluing P^1 and the doubled line). The proposal is in (b)1.

Other L2/L1 scheme items that are not in the skeleton entry for T10.12 and did not fit the hours:
- AGE-C-080, 083, T-022: Kähler differentials, Euler sequence
- AGE-C-089: affine and projective morphisms
- AGE-C-091: finite morphisms, finite type
- AGE-C-097, 098: smooth and flat morphisms
- AGE-C-100: normalization of schemes
- AGE-C-101: rational maps of schemes
- AGE-C-108: quasi-compact and finite-type conditions
- AGE-C-120: Serre's affineness criterion
- AGE-C-123 to 126: higher direct images, formal functions, Ext sheaves, flat base change
- AGE-C-128: Hodge theory overview (belongs to T08.08)
- AGE-C-088: reflexive sheaves

All of these belong to the AG ladder.

Classical items:
- AGE-C-013 (Krull's principal ideal and height theorems, L3). The skeleton says "statement" in T10.04. I claimed ALG-C-194 (L1) instead.
- AGE-C-055 (lines on surfaces, L2). The quadric's rulings are taught, but the 27 lines are L1 in the skeleton.
- AGE-C-056 and 057 (generic smoothness, Bertini), AGE-C-061 (complete intersections), AGE-C-063 (normal varieties and Hartogs), AGE-C-064 (Zariski's main theorem), AGE-C-067 (étale morphisms), AGE-C-054 (dual varieties). None is in the skeleton and there is no room; they belong to the AG ladder. A sentence on Bertini in T10.08 would be cheap if wanted.
- AGE-C-024, AGE-T-009, ALG-C-200 (Gröbner bases). Not in the skeleton. Proposed home: T11.06 (algorithms) or the AC ladder.
- AGE-C-065 (elliptic curve group law overview, L1). Left to T10.10.
- AGE-C-016 (Cohen-Macaulay rings, L1). Belongs to the AC ladder.
- AGE-C-001 and AGE-C-006 (rings and ideals; modules, Hom, tensor). Taught in T05.04, T05.12 and T05.13; the specs of those units should claim them.
- AGE-C-007 (flat modules), AGE-C-020 (Tor and Ext). Belong to T05.13 and T07.11. T10.04 treats flatness only at L1.
- ALG-C-197 (Dedekind domains, L2) is unclaimed although T10.05 teaches it. T10.05's author should add it.
- AGE-C-009, AGE-C-014 and AGE-T-007 are claimed by T10.05, so I did not repeat them.

## (b) Where the skeleton seems wrong or hours unrealistic

1. **T10.12 at "L2 throughout" leaves about 30 L3 exam items without a home.** These are among the most frequently examined items in AGE: sheaves, Spec, gluing, Čech cohomology of P^n, divisors and Pic. An exam-ready reader needs them at L3. Proposal: either
   - raise the computational core of T10.12 to L3 and add 4 hours, the core being: sheaf axioms and stalks; gluing and Proj; O(d) and its Čech cohomology; Weil and Cartier divisors and Pic; or
   - make the first AG ladder rung (R-AG-01) explicitly "schemes and cohomology at L3" and point the AGE map items to it.
2. **T10.09 (16 hours) is very dense.** It contains the three descriptions, Riemann-Hurwitz, Riemann-Roch, uses in genus 0, 1 and 2, the canonical map, Jacobians and the Weil conjectures, and it carries two Rosetta transfers (R5, R10). 18 hours would be realistic. Alternatively, move periods, Abel and uniformization (all L1/L2) to T10.11 or to the ladder.
3. **Moves.** I added EXTREMIZE to T10.03's `moves_used` for Noetherian induction (decomposition into irreducible components). `moves.md` lists primary decomposition as a SPLIT instance in T10.04, but the skeleton places primary decomposition in T10.03 at L2. I followed the skeleton and tagged that beat [NEW]. Proposal: change the SPLIT card's reference from T10.04 to T10.03.
4. **Nullstellensatz split.** T10.03 proves the Nullstellensatz over uncountable fields (the countable-dimension argument). T10.04 proves it in general by Noether normalization, as the skeleton asks. This matches the skeleton, but say so if a single full proof in T10.03 is preferred.
5. **Instruments.** T10.09 uses `surface-workshop` for hyperelliptic gluing; the skeleton names no instrument for it.
6. **T10.12's prerequisites.** T10.12 also leans on T07.12 and T08.08 (cochains, transition functions). Both come earlier in the path, so this is legal. The requires list is left as in the skeleton.

## (c) Mathematical points where I was unsure

- **T10.09, Riemann-Roch claimed at L3 (AGE-C-135).** Riemann's inequality is proved in full, but the duality step (repartitions and the residue pairing) is L2. This matches the map's own description ("proof ideas; applications") and the skeleton ("strategy of proof"). A strict reading of L3 would want the full proof.
- **T10.09, curves and function fields (AGE-C-130, 131) claimed at L3.** Extension of maps from smooth curves is proved. Existence of the smooth model (by normalization) is L2.
- **T10.04, AGE-C-008 claimed.** Going down is only stated (L2); lying over and going up are proved.
- **T10.08, fiber dimension theorem claimed at L3.** It rests on Krull's height theorem, which is cited, not proved. "Closed images" (and hence "regular functions on projective varieties are constant") is L2 via elimination, as the skeleton says. Bezout's global-equals-local step is marked L2 in the builder notes.
- **Problem answers I worked out by hand** (worth a second check by the builder):
  - T10.03-P3: $x^3,y^4\in(x^2-y^3,xy)$, but $x^2,y^3$ are not.
  - T10.04-P5: $V(xz-y^2,yz-x^3)$ is the z-axis together with the curve $(s^3,s^4,s^5)$, so the dimension is 1.
  - T10.08-P11: multiplicities 3, 2, 1, total 6.
  - T10.08-P12: the projective nodal cubic has $p$ points (odd $p$) and the cusp has $p+1$.
  - T10.09-P8: $x^4+y^4=xyz^2$ has a single node at $(0:0:1)$ (characteristic 0), genus 2, and projection from the node is branched at 6 points.
  - T10.09-P12: on $y^2=x^6-1$, $(x,y)\mapsto(-x,y)$ swaps the two points at infinity; both non-hyperelliptic involutions have 2 fixed points and genus-1 quotients.
  - T10.12-P4: $y^2=x^3-x$ over $\mathbb{F}_2$ is singular only at $(1,0)$.
