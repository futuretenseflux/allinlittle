# Trunk batch B23: T11.06, T11.07, T11.08 (area TCS, computability items excluded)

All three specs validate with 0 errors and 0 warnings. Claimed: T11.06 60 items, T11.07 41, T11.08 34 (135 of the 205 TCS items).

## (a) TCS items in these topics that were not claimed

Computability (MOC: C-042 to C-049, T-017, P-008, P-024, P-025) is left to T12.02, as instructed. T11.07 defines Turing machines but does not claim C-044. **Gap:** the skeleton puts finite automata, regular and context-free languages (C-042 at L3, C-043 at L2, P-024 at L3) in no unit. These are standard on qualifying examinations and should go into T12.02 (or a short beat in T11.07).

Below the stated level because the skeleton marks the topic lower:
- C-055 coNP and PH (L2): coNP is taught at L3, but the skeleton gives PH (L1).
- C-060 PSPACE-completeness and QBF (L3): the skeleton says L2.
- C-063 relativization (L2), C-070 IP=PSPACE (L2), C-071 zero knowledge (L2), C-072 PCP (L2), C-101 hardness of approximation and PCP (L2), T-025 gap-preserving reductions (L2): the skeleton says L1. Only the elementary TSP gap reduction is proved.
- C-142 QFT and phase estimation (L3), C-143 Shor (L3): the skeleton says L2. The number-theoretic reduction is proved; the quantum part is L2.
- C-114 signatures (L2), C-116 commitments and ZK (L2): the skeleton says L1.
- C-099 MAX-CUT and SDP rounding, C-031 SDP: Goemans-Williamson is L1 because there was no room for a problem.

No room in 38 hours:
- C-015 min-cost flow, C-019 online algorithms, C-033 multiplicative weights, C-090 Johnson-Lindenstrauss, C-095 Steiner tree and facility location, C-096 scheduling and bin packing, C-098 primal-dual, C-034 matroid intersection, T-024 randomized rounding: all L2.
- C-106 Goldreich-Levin, C-108 PRFs, C-110 MACs and CRHF, C-115 random oracle model: all L2. Goldreich-Levin, PRFs and MACs appear at L1 only.
- C-061 NL-completeness and Immerman-Szelepcsenyi (L2): L1 here.
- C-146 quantum error correction (L2); C-147, C-148 (L1).

Not worth trunk time (L1 data structures and niches): C-006, C-007, C-008, C-010, C-018, C-020, C-021, C-022, C-025, C-036, C-069, C-075, C-117, C-119, C-128.

Taught in other units, which claim the CMB, APM or PRB ids rather than the TCS ids:
- C-028, C-029, C-032 (T09.13)
- C-035, C-041 (T11.05)
- C-039, C-040 (T11.02, T11.03)
- C-085, C-086, T-022 (T06.11)
- T-020, P-013 (T11.04)

The orchestrator may want to add these TCS ids to those units' covers.

## (b) Skeleton and hours

- **The hours are not realistic for first-year graduate theory of computation.** A graduate course in each of algorithms, complexity, cryptography, information theory and coding is roughly 100 to 150 hours of work. Thirty-eight hours reaches L3 only on each subject's spine:
  - recurrences, DP, greed, flows and LP, the randomized classics, the four basic approximation ratios, sorting lower bounds;
  - NP-completeness, hierarchies, Savitch, randomized classes, circuit counting, quantum circuits with Simon and Grover;
  - Shannon's theorems for the BSC, linear, RS and cyclic codes, OTP, PRG hybrids, DDH and ElGamal.

  A reader would pass a breadth qualifying examination in TCS but not a depth examination in complexity or cryptography; that belongs to the TCS ladder.
- Proposed fixes:
  1. Split T11.07 into Complexity (12h) and Quantum computation (6 to 8h), raising PH, TQBF and Shor/QFT to the map levels.
  2. Raise T11.08 to 18h or split off cryptography (8h) with PRFs, MACs, signatures and ZK at L2.
  3. Raise T11.06 to 14h; as written it is the densest unit of the batch.
  4. Add automata (see (a)) to T12.02.
- Deviations made by expanding the skeleton, each reported here:
  1. The approximation-algorithms topic is marked (L2) in the skeleton, but its four short ratio proofs are taught at L3 so that C-092, C-093 and C-097 can be claimed.
  2. The skeleton says "L2 for full proofs" of Shannon's theorems; the BSC theorem and the weak converse are proved at L3 (C-123), and general channels stay at L2.
  3. Pseudorandom generators, indistinguishability and the hybrid argument are added to T11.08 (the skeleton lists only one-way functions); without them no modern security reduction is possible.
  4. Simon's algorithm is added at L3 as the step between Bernstein-Vazirani and Shor.
- Kolmogorov complexity is placed in T11.08 by the skeleton, but its map item (C-048) is a computability item paired with the recursion theorem. T11.08 teaches it (L2) without claiming C-048.

## (c) Mathematical points to check

- Time hierarchy: the spec states $\mathsf{DTIME}(f)\subsetneq\mathsf{DTIME}(g)$ for time-constructible $f$ whenever $f\log f=o(g)$, which is the standard multitape form. The builder should keep the log factor.
- Miller-Rabin kernel: "non-witnesses lie in a proper subgroup" is the textbook proof for odd composite $n$ that is not a prime power. The builder must treat prime powers separately, where the Fermat test already succeeds for most bases. Both the kernel and P9 claim only the bound 1/2, not 3/4.
- T11.07 P10: "at least half of the units modulo $pq$ give a factor" is the standard bound for two distinct odd primes. Phrase it as "probability at least 1/2", not as an exact fraction.
- T11.08 assumes the Legendre symbol (T10.01) and tensor products (T05.12) are available; both precede Book 11 in path order.
- The numerical data in the problems were checked by computation:
  - $2^{35\cdot2^i}\bmod 561$
  - Diffie-Hellman values ($A=8$, $B=19$, key 2, $\log_5 19=15$)
  - the Reed-Solomon instance, which decodes uniquely to $2+3x$
  - the GV sum 470
  - $H(0.1)\approx0.469$
  - the Hamming syndrome example
  - the matrix-rounding sums
