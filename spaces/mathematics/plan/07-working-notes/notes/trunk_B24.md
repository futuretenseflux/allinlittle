# Trunk batch B24: T12.01 to T12.05 (LOG all, TCS computability)

## (a) Map items in my areas, in the topics of my units, not claimed

LOG
- LOG-C-003 (resolution, SAT): belongs with SAT in T11.07 / logic ladder; no room in T12.01.
- LOG-C-011 claimed in T12.04; LOG-C-015, C-148, C-149, C-150 (sequent calculus, cut elimination, Herbrand): skeleton has cut elimination at L1 only; ladder LO.
- LOG-C-023 Lindstrom, C-026 Robinson joint consistency, C-024 Craig, C-025 Beth: not in skeleton; ladder LO.
- LOG-C-028, C-029, LOG-P-009 (preservation theorems, chains), C-030/T-009 (diagrams): no room; ladder LO. Diagrams are used implicitly in the QE test but not taught as a method.
- LOG-C-032 Los, LOG-T-007 ultraproduct computation (L3 in map): skeleton fixes Los at L2 in T12.01. C-033 (ultrapower compactness, L2) is touched in T12.01 beat 10 but not claimed. C-035 Keisler-Shelah (L1): could be mentioned; not.
- LOG-C-036/T-011 Fraisse, C-037 prime models, C-039/T-010 omitting types (L3), C-040 Ryll-Nardzewski, C-044 Morley (L2; skeleton L1), C-045, C-046, C-047 EF games, C-048, C-049, C-050, C-051: stability and classification side; ladder LO. Omitting types and Ryll-Nardzewski are qualifying-exam staples at L3 and are the largest gap; see (b).
- LOG-C-057 Presburger/DAG QE (L2): no room in 12 hours; easy ladder item.
- LOG-C-061 types (L3; skeleton L2), C-062 to C-069, C-071, LOG-T-016: stability theory; ladder.
- LOG-C-080 recursion theorem (L3 in map; skeleton L2), C-081 m-reducibility with creative/productive sets, C-083 Turing degrees and jump (L3; skeleton L2), C-084 Post's theorem (L3; taught L2 as upper bounds only), C-082, C-085, C-086, LOG-T-021, LOG-P-012 (priority, finite extension), C-087 low basis, C-088, C-089: degree theory; ladder LO.
- LOG-P-011 (classify in arithmetical hierarchy, L3): exercised in T12.02-P6 at upper-bound level only, not completeness proofs; not claimed.
- LOG-C-093 Kolmogorov complexity: T11.08 per skeleton.
- LOG-C-098 second incompleteness (L3 in map): skeleton fixes L2.
- LOG-C-102 interpretability: no room.
- LOG-C-119 Mostowski collapse, C-125/T-027 absoluteness, C-126 reflection, C-127/T-026 elementary submodels in set theory, C-121/P-021 club and stationary sets (Fodor), C-122 delta-system (cited only), C-139 ccc preservation (idea only), C-123, C-124, C-130 (T11.03 has Ramsey), C-134, C-140, C-141, C-145 (Baire: T07.07), C-146, C-147: beyond the skeleton's set theory; ladder LO. Club/stationary sets and Fodor appear on some set-theory quals; ladder.
- LOG-C-151 intuitionistic logic and Kripke semantics, C-152 modal logic, C-157 System F, LOG-T-029, LOG-P-022 (used as a tag in T12.04-P10, not claimed at L2 for sequent calculus): ladder.
TCS
- TCS-C-044 Turing machines and variants, TCS-C-045, TCS-T-012, TCS-T-014 and all CPX items: assumed claimed by T11.07 (no spec existed when I wrote); T12.02 claims only the computability items C-046 to C-049, T-017, P-008.

## (b) Skeleton issues
1. T12.01 contains Ax-Grothendieck, which needs completeness of ACF_0 and ACF_p, but the skeleton puts Los-Vaught in T12.04. I proved Vaught's test in T12.01 (a two-line corollary of Lowenheim-Skolem) and made T12.04 reuse it. Proposed fix: move "Vaught's test" to T12.01 in the skeleton.
2. Model-theory coverage at exam level is thin: omitting types, prime and saturated models, Ryll-Nardzewski and Morley rank are standard qualifying topics but the skeleton gives T12.04 only 12 hours, shared with Curry-Howard, Lean and HoTT. Proposed fix: move "proofs as objects / type theory / Lean" (beats 8-9 of T12.04) into a short separate unit or the LO ladder, and use the freed ~4 hours for types, omitting types and Ryll-Nardzewski at L3.
3. Computability: skeleton levels (recursion theorem L2, degrees L2, arithmetical hierarchy absent) are below the map's L3 for C-080, C-083, C-084. If logic qualifying-exam level is the goal, raise the recursion theorem to L3 (its proof is half a page) and add Post's theorem at L2; 14 hours is tight but feasible if beat 6 (undecidable problems in mathematics) stays at L1.
4. T12.03 at 14 hours carries ZFC, ordinals, cardinals, AC equivalences, Banach-Tarski, L, forcing and descriptive set theory. Realistic only with forcing and L at idea level, as specified. Club sets and Fodor are missing; suggest the LO ladder's first rung.
5. T12.04 requires T10.03 but uses the word "constructible set", which no earlier unit defines (only straightedge-constructible numbers appear in Book 5). The spec defines it locally; T10.08 could define it instead.
6. T12.05: skeleton gives no map items; the validator warning "covers is empty" is expected.

## (c) Mathematical points where I was unsure
- T12.04-P1: R is not definable in (C,+,.) — conjugation does not show this (it fixes R setwise); flagged in builder notes, with strong minimality as the clean argument.
- T12.02-P8: the one-point model of Q (Sa=a, x+a=a+x=a, x.a=a.x=a for x nonzero, 0.a=a.0=0) I checked against all seven axioms of Q by hand; the builder should recheck.
- T12.01-P12: |prod F_p-bar / U| = continuum and hence isomorphic to C uses Steinitz plus uncountable categoricity; given at L2.
- T12.05-P10: description of Green-Tao's introduction (Szemeredi as black box, transference principle, pseudorandom majorant) is [from memory]; the builder is told to check against the paper.
- T12.04-P6: the four categoricity spectra (DLO only aleph0; ACF_0 uncountable only; F_2-spaces totally categorical; RCF none) — standard, from memory.
