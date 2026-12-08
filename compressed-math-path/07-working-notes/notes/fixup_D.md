# Fix-up batch D

All four specs validate with 0 errors, 0 warnings (each under 1,900 words; wording tightened elsewhere to fit).

## T12.01 Formal logic and completeness
- Beat 10: ultraproducts, ultrapowers and Łoś's theorem raised to L3, with kernel (induct on formulas; U closed under intersection for ∧, decides complements for ¬, coordinatewise witnesses for ∃). Second proof of compactness no longer marked L2.
- P12 rewritten (wield · prove): prove Łoś; compactness via an ultraproduct over finite subsets; the ultrapower N^N/U as a nonstandard model of Th(N); the F_p / F_p-bar ultraproducts kept. Tags LOG-T-007, LOG-P-004.
- Gate Q5 and Results and Builder notes updated (Łoś proved in full).
- Newly claimed: LOG-C-032 (L3), LOG-T-007 (L3). LOG-C-033 (L2), LOG-T-008, LOG-P-004 were already claimed.

## T12.02 Computability and incompleteness
- Beats 9 and 10 (second incompleteness; consistency strength, both L1-L2) merged into beat 9 to make room.
- New beat 10: DFA and NFA, subset construction; regular expressions and Kleene's theorem; pumping lemma; Myhill-Nerode with minimal DFA, each with a kernel (taught at L3, above the skeleton's L2); context-free grammars and pushdown automata (L1).
- P12 replaced (old P12 was an L2 "explain" on the second theorem): non-regularity of a^n b^n by pumping and by Myhill-Nerode; 4-state NFA for "third symbol from the end is 1", subset construction, minimal DFA has exactly 8 states (checked: classes are the last three symbols padded with 0s). Tag TCS-P-024.
- Terms and Results updated.
- Newly claimed: TCS-C-042 (L3), TCS-P-024 (L3).
- NOT claimed: TCS-C-043 (L2: grammars, CYK, CF pumping lemma); taught only at L1. TCS-P-025 (L2, CF closure/pumping) not claimed either.
- Skeleton says L2 for the automata part; the spec teaches it at L3 (kernels given), as the brief allowed.

## T12.03 Set theory
- Beat 8: Delta_0 absoluteness between transitive classes (L2), with proof idea; absolute examples (ordinal, function, x = omega) and non-absolute ones (countable, power set); Skolem's paradox resolved.
- P10 extended: write "ordinal" and "x = omega" as Delta_0; show "countable" is not absolute (omega_1^M in a countable transitive model). Tags LOG-P-019, LOG-T-027 added.
- Terms and Results updated.
- Newly claimed: LOG-C-125 (L2), LOG-T-027 (L2), LOG-P-019 (L2).

## T12.04 Model theory and the logic of proof
- Beat 7 (types) raised from L2 to L3: Stone space, realization in elementary extensions (kernel), isolated types.
- New beat 8: omitting types theorem (L3, kernel: Henkin plus requirements "c_i fails some formula of p"); atomic and prime models, countable atomic = prime and unique (L3, back-and-forth kernel); countable saturated and homogeneous models (L2); Ryll-Nardzewski (L3, kernel), with the oligomorphic form at L2. Old beats 8, 9 renumbered 9, 10.
- P8 extended: reprove DLO aleph_0-categorical by Ryll-Nardzewski; Th(Z,s) has infinitely many 2-types so is not aleph_0-categorical. Moved to @beat-8.
- New P12 (forge · prove): the omitting-types step (else Exists y theta(x,y) isolates p); theory of infinitely many distinct constants: p = {x != c_i} nonisolated, named model prime and omits p, saturated model has infinitely many unnamed elements, exactly aleph_0 countable models. Tags LOG-T-010, LOG-P-008. Problems now 12.
- Reader arrives updated (Henkin construction from T12.01); Terms, Results, Removal test, Builder notes updated; Purpose and other prose tightened.
- Newly claimed: LOG-C-037, LOG-C-039, LOG-C-040, LOG-T-010, LOG-P-008 (all L3), and LOG-C-061 (types and type spaces, L3; previously unclaimed anywhere in the trunk specs, now taught at L3).
- LOG-C-037 mentions homogeneous models; homogeneous models are taught at L2, but the item's detail (isolated types, uniqueness of prime models) is taught at L3, so it is claimed. Flag if a stricter reading is wanted.
- NOT claimed: LOG-C-062 (isolated types and Cantor-Bendixson rank, L2): CB rank is not taught.
