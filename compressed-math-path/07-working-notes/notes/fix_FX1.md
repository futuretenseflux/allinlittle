# Fix FX1: split of T09.08 into T09.08 and T09.15

Files: `04-units/trunk/T09.08-regularity-and-maximum-principles.md` (new),
`04-units/trunk/T09.15-evolution-equations-and-nonlinear-problems.md` (new).
Deleted: `04-units/trunk/T09.08-regularity-and-evolution.md`.
Validator: 0 errors, 0 warnings for both. Lengths 1,768 and 1,849 words: over the 1,700 target
but inside the validator's limit.

## What moved where

Old beats -> new home:
- Old 1 (Caccioppoli, difference quotients, interior $H^2$) -> T09.08 beats 1 and 2 (split into lemma and theorem).
- Old 2 (bootstrapping, boundary regularity) -> T09.08 beats 3 and 4 (boundary regularity its own L2 beat).
- Old 3 (elliptic maximum principles, Hopf, strong) -> T09.08 beats 5 and 6.
- Old 4 (Schauder, CZ, De Giorgi-Nash-Moser, L1) -> T09.08 beat 9, with Littlewood-Paley added (skeleton).
- Old 5 (Gronwall, energy, Galerkin) -> T09.15 beats 1 to 4 (Gronwall and energy; Bochner spaces; parabolic Galerkin; hyperbolic Galerkin).
- Old 6 (semigroups) -> T09.15 beats 5 and 6 (C_0 semigroups and generators; Hille-Yosida, Lumer-Phillips, heat, wave, Schrodinger).
- Old 7, 8, 9, 10 (fixed points, continuity, variational, blow-up) -> T09.15 beats 7 to 10.
- New in T09.08: beat 7 (general parabolic weak and strong maximum principles), beat 8 (a priori estimates as a method: barrier $L^\infty$ bound, semilinear comparison, Bernstein).

Old problems -> new home: P1, P2, P3, P4, P5 -> T09.08 P1, P2, P3, P5, P6 (P6(b) now uses bootstrapping).
Old P6(a) -> T09.15 P2; old P6(b) -> T09.15 P5; old P7 -> T09.15 P7(a); old P8 -> T09.15 P8;
old P9 -> T09.15 P9(a); old P10 -> T09.15 P11(a); old P11 -> T09.15 P12; old P12 -> T09.15 P10.
New problems: T09.08 P4 (bootstrapping), P7 (parabolic comparison with a coefficient of no sign),
P8 (probe: $c<0$ and corner counterexamples), P9 (connect to T04.05; Bernstein), P10 (half-ball
boundary regularity), P11 (explicit barrier bound). T09.15 P1 (discover: Galerkin numerics),
P3 and P4 (Galerkin existence, both halves), P6 (Yosida approximation), P7(b) (Schrodinger
dispersion for Gaussian data), P9(b) (Schauder), P11(b) (constrained minimization).

Old covers: all 53 retained. To T09.08: C-103, C-125 to C-130, C-132, C-135, T-012 to T-015, T-031,
P-009, P-016, P-024, P-025. To T09.15: C-025, C-109, C-116, C-140, C-141, C-144, C-148 to C-152,
C-154, C-155, C-157, C-162 to C-166, C-169 to C-171, T-002, T-003, T-017 to T-022, P-008, P-019,
P-021, P-022, P-023. No item dropped.

## Items newly claimed

- T09.08: PDE-C-142 (general parabolic maximum principles, weak and strong at L3), PDE-T-032
  (maximum principle on a derived quantity, L2, P9).
- T09.15: PDE-C-138 (parabolic weak solutions), PDE-C-139 (parabolic Galerkin), PDE-T-016
  (Galerkin scheme), PDE-P-018 (Galerkin existence problem), PDE-C-147 ($C_0$ semigroups and
  generators, with Hille-Yosida for contractions proved both ways), PDE-C-110 (Aubin-Lions, L1).
  C-148 and C-149 (already claimed) are now taught above their L2 map level.

## Departures from the skeleton

- T09.08: the skeleton marks the parabolic maximum principle L2; per the fix instruction it is
  taught at L3 (weak and strong; the strong one by Nirenberg's barriers).
- T09.15: the skeleton does not mark Hille-Yosida with a level; it is taught at L3 for contractions.

## Still below map level

- PDE-C-142: parabolic Harnack is L1 inside an item that is L3. Claimed because weak and strong
  principles are L3; remove if the standard is strict.
- PDE-C-143 (hyperbolic weak solutions, L3 in map): L2 by the skeleton. Not claimed.
- PDE-C-145 hyperbolic regularity (L2), C-146 Friedrichs systems (L2): L1 or absent. Not claimed.
- PDE-C-131 Moser Harnack (L2), C-133 Calderon-Zygmund (L2), C-134 Schauder (L2), C-174 singular
  integrals (L2): L1 by the skeleton. Not claimed.
- PDE-C-160 mountain pass, C-161 semilinear variational existence (L2): not in the skeleton. Not claimed.
- PDE-C-102 Gagliardo-Nirenberg (L2): not taught.
- Weak uniqueness for hyperbolic equations (inside C-144) is L1; the energy estimate and classical
  uniqueness are L3, so C-144 stays claimed.

## Not done here

Later units that require T09.08 for evolution or nonlinear content (if any) may need T09.15 added
to their `requires`; I did not check or edit other units.
