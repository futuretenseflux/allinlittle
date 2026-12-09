# Gap-fill notes: CMB (40 items) and TCS (64 items)

Method: read the trunk-skeleton entries, the Beats and Problems of T11.01-T11.08, T06.11, T09.13, T12.02, and the Beats of S33, R-CS-01..05, R-IT-01..05, R-CO-01..04, R-OC-02, R-MG-02, S28, S29, S30, S32. Spec files were grepped for each item. T11.02 was treated as revised: Tutte, Brooks and Vizing at L3 (CMB-C-075, 088, 089 are `trunk`). Convention: `partial` when a trunk unit mentions or teaches the item below level, with the completing rung named in `where` and `reason`; `ladder` only when no trunk unit touches it.

## Counts
| status | CMB | TCS |
|---|---|---|
| trunk | 8 | 13 |
| partial | 8 | 24 |
| ladder | 9 | 11 |
| excluded | 14 | 12 |
| hole | 1 | 4 |
| total | 40 | 64 |

## Holes
- CMB-C-069 (T11.02): ear decompositions, blocks, 2- and 3-connected structure, Tutte wheel theorem; L2, freq 3. Nothing teaches it. CMB-C-071 (block-cutvertex tree) and CMB-T-016 (ear decomposition) would be fixed by the same beat.
- TCS-C-042 (T12.02, or a short beat in T11.07): finite automata and regular languages (DFA, NFA, regular expressions, pumping lemma, Myhill-Nerode), L3, freq 2. Taught in no unit or rung (confirmed by search of all of 04-units). Below the freq-3 line item by item, but it is a whole standard topic of every theory-of-computation qualifying exam.
- TCS-C-043 (T12.02): context-free languages, pushdown automata, CYK, pumping lemma; L2, freq 2. Same missing topic.
- TCS-P-024 (T12.02): construct an automaton and prove non-regularity; L3. Same missing topic. TCS-P-025 is `partial` and is also completed by this fix.
- TCS-C-095 (T11.06): Steiner tree and facility location approximations; L2, freq 3. T11.06 beat 9 teaches vertex cover, set cover and TSP only. The Steiner 2-approximation by MST fits beside the existing TSP argument.

## Worst partials (taught, but well below item level; not holes by definition)
- CMB-C-100 Kuratowski, L3, freq 6: statement only in T11.02 ("do not prove"); Wagner version only L2 in R-CO-03. Highest-frequency item left below level.
- TCS-C-029 ellipsoid and interior point (freq 4) and TCS-C-031 SDP and Goemans-Williamson (freq 3, also C-099): trunk has L1; the level is reached only on R-OC-02 and R-CS-01.
- CMB-C-167 matroid axioms and cryptomorphism, L3, freq 3: L2 only (T11.05, R-CO-02).
- CMB-C-093 perfect graphs, L2, freq 3: L1 only.
- TCS-C-060 PSPACE-completeness and QBF (L3) and TCS-C-142/143 QFT and Shor (L3): trunk gives L2. T11.07 is too short, as B23 already noted.
- Crypto items C-106, C-108, C-114, C-116 and C-071 are L1 in T11.08; R-CS-03 reaches L2-L3 for all except signatures (C-114), which no rung teaches.

## Watch items on ladders (taught, but only after the trunk)
- CMB-C-091 Tutte polynomial (L2, freq 3) only in R-CO-02.
- TCS-C-033 multiplicative weights (L2, freq 2) only in R-CS-01 and S30.

## Other observations
- Two T09.11 spec files exist in 04-units/trunk (T09.11-numerical-linear-algebra.md and T09.11-numerical-linear-algebra-and-approximation.md); I cited the id only.
- TCS-C-044 is marked `trunk`: T11.07 beat 1 and P2 prove multitape simulation; nondeterminism enters via verifiers and RAM equivalence is stated. It was assumed claimed by B24 but is not in T11.07's covers.
- Excluded with freq 2 and L2 that could be revisited if the orchestrator wants wider coverage: CMB-C-056 (Havel-Hakimi, Erdos-Gallai), CMB-C-092 (list coloring), CMB-C-134 (Janson), TCS-C-098 (primal-dual approximation).
