# Trunk batch B22: T11.01 to T11.05 (combinatorics)

Files: `04-units/trunk/T11.01-generating-functions-and-enumeration.md`, `T11.02-graphs.md`,
`T11.03-extremal-combinatorics-and-ramsey-theory.md`,
`T11.04-the-probabilistic-method-and-additive-combinatorics.md`,
`T11.05-algebraic-combinatorics-and-discrete-geometry.md`. All five pass `tools/validate.py` with
no errors or warnings. Body lengths are 1,640 to 1,900 words. That is above the 1,700-word target,
because the skeleton entries are very broad, but within the validator's limit.

The numerical answers in the problems were checked by computation. They are: domino tilings,
involutions, Bell numbers, connected graphs (38), unlabelled graph counts, Pólya counts (130, 11),
Gaussian binomials, spanning-tree counts (8, 12, 384), the max-flow example (8), the Wagner graph for
R(3,4), the Schur number 4, and the Erdős bound for k=10 (n=100).

## (a) CMB items on these topics left unclaimed

Of the 272 CMB items, 41 remain unclaimed after this batch. They fall into four groups.

Level mismatch (the map says L3, the skeleton says L2 or statement only):
- CMB-C-075 Tutte's 1-factor theorem, CMB-C-088 Brooks, CMB-C-089 Vizing, CMB-C-100 Kuratowski.
  T11.02 teaches each one at L2 (statement, proof idea, use) or as a statement, following the skeleton.
- CMB-C-167 matroid axioms (cryptomorphisms). T11.05 teaches matroids at L2 as the skeleton says.
  It does claim CMB-C-171 (the greedy theorem), because P7 together with the beat 6 kernel brings
  that theorem to L3.

Left for other trunk units:
- CMB-C-085 Edmonds-Karp (T11.06 analyses running times).
- CMB-C-164, 165, 166 (codes, T11.08).
- CMB-C-136 and CMB-T-026 (entropy and Shearer). These could go to T11.08, which teaches entropy.

Not in the skeleton and no room:
- CMB-C-013 Eulerian numbers.
- CMB-C-048 Kruskal-Katona. It is mentioned at L1 only.
- CMB-C-049 Bollobás set-pairs.
- CMB-C-054 Sauer-Shelah.
- CMB-C-056 Havel-Hakimi.
- CMB-C-069, 071 and CMB-T-016 (block and ear structure of 2- and 3-connected graphs).
- CMB-C-091 Tutte polynomial.
- CMB-C-092 list coloring.
- CMB-C-093 perfect graph theorem. The skeleton has it at L1 and the map at L2.
- CMB-C-115 and CMB-T-033 (dependent random choice).
- CMB-C-116 supersaturation.
- CMB-C-134 Janson.
- CMB-C-135 FKG and Harris.
- CMB-C-184 Sylvester-Gallai.

Better suited to the CO ladder:
- L1 items: CMB-C-066, 082, 098, 104, 144, 145, 158, 172, 173, 175, 186; CMB-T-025.

## (b) Where the skeleton seems wrong or the hours look tight

1. T11.02 (14 hours) holds about 25 qualifying-exam theorems. Combinatorics qualifying exams
   routinely ask for proofs of Tutte, Brooks and Vizing.
   Proposal: raise these three to L3 and give T11.02 16 hours, or move coloring (Brooks, Vizing,
   the chromatic polynomial, Mycielski) into T11.03, which has 12 hours and lighter content.
   Also consider adding the structure of 2-connected graphs (ears, blocks), which is a standard item.
2. T11.05 (14 hours) is really four topics: spectral graph theory, symmetric functions, matroids
   and designs, and discrete geometry. Proposal: 16 hours, or move matroids and designs to the
   CO ladder.
3. Moves and cast I added beyond the skeleton, each used in a beat:
   - T11.01: TRANSFER, because its R3 beat needs it. `finite-fields` for $q$-counting.
   - T11.03: COMPACTIFY, for finite Ramsey from infinite Ramsey. `projective-plane` and
     `finite-fields` for the polarity graph.
   - T11.04: `finite-fields`, for Kakeya and Cauchy-Davenport.
   - T11.05: RANDOMIZE, for the crossing lemma. `projective-plane`, for designs.
4. Several units rely on earlier units beyond their skeleton `requires`. These units all come
   earlier in the path, so this is legal. I kept the skeleton lists unchanged.
   - T11.01 uses T10.07 (Möbius), T07.04 (residues), T09.14 (Laplace transform) and T06.09 (Stirling).
   - T11.02 uses T03.04 (Cauchy-Binet).
   - T11.04 uses T05.10 (characters).
   - T11.05 uses T09.13 (Carathéodory) and T06.06.
   Proposal: add T10.07 to T11.01's requires.
5. Farkas' lemma and LP duality (CMB-C-181) are taught in T09.13 but were not claimed there. I
   claimed the item in T11.02, which uses and reinterprets them.

## (c) Mathematical points where I was unsure

- T11.03 beat 2: I quoted the Kővári-Sós-Turán bound in the form
  $\frac12(t-1)^{1/s}n^{2-1/s}+\frac12(s-1)n$ from memory. The constant varies between sources.
  Only the order $n^{2-1/s}$ matters for the problems.
- T11.04 beat 5: the constant $\frac{\sqrt2}{e}$ in the local-lemma Ramsey bound is from memory
  (Spencer). It is marked L2.
- T11.04 P11: wrap-around progressions in $\mathbb{Z}/N$ count as progressions. The builder should
  say so, or embed $[N]$ in $\mathbb{Z}/M$ with $M>2N$.
- T11.05 P3: the Hoffman-Singleton conclusion $k\in\{2,3,7,57\}$ assumes a Moore graph of
  diameter 2. The spec phrases the hypothesis as $k$-regular, girth 5, on $k^2+1$ vertices, which
  is equivalent.
