# canopy-5-discrete-logic-physics-applied: destinations and their field rungs

Reading copy; originals are in `04-units/destinations/` and `04-units/rungs/`.


---

---
id: D-CO
title: 'Combinatorics'
arxiv: math.CO
msc: ['05']
ladder: [S32, S28, R-CO-01, R-CO-02, R-CO-03, R-CO-04, F1, F2]
optional: [S33, S36, S16, R-MG-02]
hours: 190
as_of: '2026-12'
---
# D-CO Combinatorics

## Scope
Combinatorics studies finite structures and the discrete side of infinite ones: graphs, set systems, designs, partitions, permutations, matroids, posets, polytopes and words. It asks how many there are, how large one can be while avoiding a pattern, whether one exists, and what a typical one looks like. In the last fifteen years the field has been reshaped by three things: probabilistic and spectral methods that give existence without construction, algebraic and Hodge-theoretic methods that explain positivity and log-concavity, and a run of old conjectures that fell (Ramsey, Kahn-Kalai, Ringel, Erdos-Faber-Lovasz, the sensitivity conjecture).

Subfields: extremal and probabilistic combinatorics; Ramsey theory; additive combinatorics; graph theory (structural, spectral, topological); design theory; algebraic combinatorics (symmetric functions, Coxeter groups, matroids, polytopes); enumerative and analytic combinatorics. Neighbors: D-NTB (additive combinatorics and sieves), D-CS (algorithms and complexity), D-PR (random graphs and statistical mechanics), D-RT and D-AG (positivity, Schubert calculus, Hodge theory), D-MG (discrete geometry).

## The ladder
Trunk units a reader must have, if the trunk was skipped: T11.01 to T11.05 (the Discrete Book), T06.11 (Markov chains), T05.11 (representations of $S_n$), T06.10 (martingales), T10.11 only if taking R-MG-02.

- S32 Additive combinatorics and higher-order Fourier analysis (20 h): sumsets, Roth to Kelley-Meka, polynomial method; the language of the Marton and 3-progression results.
- S28 Statistical mechanics and random structures (24 h): Gibbs measures, random graphs, percolation; the physics behind sampling and thresholds.
- R-CO-01 Extremal and probabilistic methods II (20 h): regularity, containers, nibble and absorption, spread; Ramsey numbers now.
- R-CO-02 Algebraic combinatorics II (22 h): symmetric functions, Coxeter groups and arrangements, matroids, Lorentzian polynomials and the Hodge theory of matroids.
- R-CO-03 Spectral and structural graph theory; the interlacing method (20 h): Huang's theorem, Ramanujan graphs, Kadison-Singer, graph minors.
- R-CO-04 Enumeration, analytic combinatorics and sampling (20 h): singularity analysis, cluster expansion, mixing, spectral independence.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S33 (expanders, pseudorandomness, PCPs), S36 (quivers, cluster algebras, quantum groups) and S16 (Cohen-Macaulay rings, Stanley-Reisner theory) for the algebraic side; R-MG-02 for discrete geometry, which this destination does not teach as a field rung of its own.

## Frontier seed
All identifiers below were opened on arXiv in December 2026 unless marked.

### Landmark results
- Exponential improvement for diagonal Ramsey: $R(k)\le(4-\varepsilon)^k$, the first exponential gain over Erdos-Szekeres (1935). Campos, Griffiths, Morris, Sahasrabudhe, 2023, arXiv:2303.09521. Simplified and optimized to $3.8^{k+o(1)}$ by Gupta, Ndiaye, Norin, Wei, 2024, arXiv:2407.19026.
- $r(4,t)=\Omega(t^3/\log^4 t)$, matching the upper bound up to $\log^2 t$, settling a conjecture of Erdos. Mattheus and Verstraete, 2023, arXiv:2306.04007. Also $R(3,k)\ge(1/3+o(1))k^2/\log k$, Campos, Jenssen, Michelen, Sahasrabudhe, 2025, arXiv:2505.13371; and a first exponential improvement over Erdos's 1947 lower bound for $r(\ell,C\ell)$, Ma, Shen, Xie, 2025, arXiv:2507.12926.
- Kahn-Kalai conjecture: thresholds are within a logarithmic factor of expectation thresholds. Park and Pham, 2022, arXiv:2203.17207. Sunflower bound of the form $(Cp\log k)^k$: Alweiss, Lovett, Wu, Zhang, 2019, arXiv:1908.08483.
- Three-term progressions with quasi-polynomial-type density bounds, Kelley and Meka, 2023, arXiv:2302.05537. Bounds for Szemeredi's theorem for all $k$, Leng, Sah, Sawhney, 2024, arXiv:2402.17995. Polynomial Freiman-Ruzsa over $\mathbb F_2^n$ (Marton's conjecture), Gowers, Green, Manners, Tao, 2023, arXiv:2311.05762. Cap sets via the polynomial method, Ellenberg and Gijswijt, 2016, arXiv:1605.09223.
- Hodge theory for combinatorial geometries, proving Rota's log-concavity conjecture, Adiprasito, Huh, Katz, 2015, arXiv:1511.02888; Lorentzian polynomials, Branden and Huh, 2019, arXiv:1902.03719.
- Sensitivity conjecture, Huang, 2019, arXiv:1907.00847. Kadison-Singer and bipartite Ramanujan graphs by interlacing, Marcus, Spielman, Srivastava, arXiv:1306.3969 (Kadison-Singer).
- Designs and decompositions: existence of designs, Keevash, 2014, arXiv:1401.3665; high-girth Steiner triple systems, Kwan, Sah, Sawhney, Simkin, 2022, arXiv:2201.04554; Ringel's conjecture, Montgomery, Pokrovskiy, Sudakov, 2020, arXiv:2001.02665; Erdos-Faber-Lovasz for large $n$, Kang, Kelly, Kuhn, Methuku, Osthus, 2021, arXiv:2101.04698.
- Union-closed sets: a constant fraction, Gilmer, 2022, arXiv:2211.09055.
- Spectral independence and rapid mixing for the hard-core model up to the uniqueness threshold, Anari, Liu, Oveis Gharan, 2020, arXiv:2001.00303. Shayan Oveis Gharan received the 2026 Abacus Medal of the IMU (Simons Foundation report on ICM 2026). June Huh received the 2022 Fields Medal for the Hodge-theoretic work [from memory].

### Active programs and open problems
- Diagonal Ramsey: the base lies between $\sqrt2$ and about $3.8$. [status as of the papers above]
- The sunflower conjecture (bounds of the form $C_p^k$) and the union-closed sets conjecture at one half. [not re-checked]
- Polynomial Freiman-Ruzsa over the integers and the Erdos-Hajnal conjecture. [not re-checked]
- Hadwiger's conjecture beyond six colors. [not re-checked]
- Kazhdan-Lusztig and Chow-ring methods for matroids; Rota's basis conjecture. [not re-checked]
- Mixing thresholds for colorings and the Potts model; sampling from log-concave and Lorentzian distributions.
- Existence of designs with prescribed structure (high-girth, resolvable, large girth Latin squares).
- The Erdos problems collection and the Open Problem Garden list many more: both [links not opened].

### On-ramps
- Alon and Spencer, The Probabilistic Method, 4th ed. (Wiley 2016); Zhao, Graph Theory and Additive Combinatorics (Cambridge 2023).
- Conlon, Fox, Sudakov, Recent developments in graph Ramsey theory, Surveys in Combinatorics 2015.
- Balogh, Morris, Samotij, The method of hypergraph containers, Proc. ICM 2018.
- Stanley, Enumerative Combinatorics, vols. 1 and 2 (Cambridge); Bjorner and Brenti, Combinatorics of Coxeter Groups (Springer GTM 231).
- Huh, Combinatorics and Hodge theory, Proc. ICM 2022 [from memory]. Flajolet and Sedgewick, Analytic Combinatorics (Cambridge 2009).
- Tao and Vu, Additive Combinatorics (Cambridge 2006).

### Where the field talks
arXiv math.CO (with math.PR, math.NT, cs.DM cross-lists). Journals: Combinatorica, Journal of Combinatorial Theory A and B, Combinatorics Probability and Computing, Random Structures and Algorithms, Advances in Combinatorics, Forum of Mathematics Pi and Sigma, Annals of Mathematics for the largest results. Meetings: British Combinatorial Conference, Eurocomb, SIAM Discrete Mathematics, Random Structures and Algorithms conference, FPSAC (algebraic), Oberwolfach combinatorics workshops.

## F1 Frontier map: instructions for this field
Search the arXiv math.CO listing for the last 24 months and the ICM 2026 combinatorics proceedings and section programme, together with Bourbaki seminars on combinatorial topics. Select six to ten threads from: Ramsey theory (diagonal, off-diagonal, hypergraph); thresholds and spread; additive combinatorics and Freiman-type theorems; designs and absorption; matroids and Lorentzian polynomials; spectral and polynomial methods; sampling and spectral independence; structural graph theory (minors, chi-boundedness, Erdos-Hajnal); the union-closed and sunflower problems. For each: the question, current best bounds, the two or three defining papers, the technique and what is open. Re-verify every number in the seed: bounds in Ramsey and Szemeredi-type results change often. Tie each technique to a rung.

## F2 Apprenticeship: candidate papers and starter questions
Papers, chosen for being short and rewarding line by line:
- Huang, arXiv:1907.00847: reproduce the signed cube matrix and the interlacing step; compute for $n=2,3,4$.
- Ellenberg and Gijswijt, arXiv:1605.09223: reproduce the slice bound; count the monomials for small $n$ by computer.
- Park and Pham, arXiv:2203.17207: reproduce the main lemma; test on perfect matchings of $K_{2n}$.
- Alweiss, Lovett, Wu, Zhang, arXiv:1908.08483: reproduce the spread-set argument in the simplest case.
- Gilmer, arXiv:2211.09055: reproduce the entropy argument and the constant.

Starter exercises (status unchecked unless stated; search before claiming novelty):
1. Compute $p_c$ and the expectation threshold for an explicit family such as spanning trees of the cube $Q_n$ (probably known).
2. Run Huang's method on other Cayley graphs of $\mathbb F_2^n$: which admit signings with controlled spectra? (probably known in part)
3. Explore Gilmer's method with other distributions on the family and see what constant a numerical optimization gives (known; several improvements exist).
4. For small matroids, enumerate real-rootedness versus Lorentzian-ness of basis generating polynomials; find examples separating them.
5. Variation of the hard-core mixing: test spectral independence numerically on bounded-degree random regular graphs near the uniqueness threshold.

## Honest notes
- Not reached in 190 hours: the machinery of the proof of the exponential Ramsey bound beyond its architecture, the full Kelley-Meka and Leng-Sah-Sawhney arguments, the proof of the existence of designs, the Kazhdan-Lusztig theory of matroids, Robertson-Seymour theory, probabilistic combinatorics on hypergraphs in depth, and extremal combinatorics of posets.
- The skeleton listed a field rung on discrete and high-dimensional convex geometry. Research shows the discrete geometry on-ramp is nearly disjoint from the combinatorial one and belongs to D-MG, so it is offered as optional R-MG-02. The skeleton's "statistical-physics methods" topic is folded into S28 and R-CO-04, because S28 already teaches Gibbs measures and percolation.
- Not verified: the Erdos Problems site and Open Problem Garden links; the Huh Fields Medal 2022 and ICM 2022 article citation (from memory); precise constants in the Kelley-Meka, Leng-Sah-Sawhney, sunflower and Marton results; later improvements to the union-closed constant.
- Combinatorics moves fast: expect the seed to be partly stale within a year.

---

---
id: R-CO-01
title: 'Extremal and probabilistic methods II'
kind: field
hours: 20
requires: [T11.03, T11.04, S32]
destinations: [D-CO]
moves_used: [RANDOMIZE, BOUND, EXTREMIZE, INDUCT, DOUBLE-COUNT]
cast: [graphs, random-walk]
sources: ['Alon and Spencer, The Probabilistic Method, 4th ed., Wiley 2016', 'Zhao, Graph Theory and Additive Combinatorics, Cambridge University Press 2023', 'Conlon, Fox and Sudakov, Recent developments in graph Ramsey theory, Surveys in Combinatorics 2015, LMS Lecture Note Series 424', 'Balogh, Morris and Samotij, The method of hypergraph containers, Proc. ICM 2018', 'Campos, Griffiths, Morris and Sahasrabudhe, An exponential improvement for diagonal Ramsey, arXiv:2303.09521', 'Park and Pham, A proof of the Kahn-Kalai conjecture, arXiv:2203.17207']
---
# R-CO-01 Extremal and probabilistic methods II

## Purpose
The reader leaves able to read current papers on Ramsey numbers, Turan problems, random graphs and designs. The unit supplies the four workhorses behind most of the last decade's headlines: regularity, containers, nibble and absorption, and spread (threshold) arguments. It opens the Ramsey, thresholds, sunflower and design literature.

## Reader arrives knowing
- Mantel, Turan, Ramsey's theorem, sunflowers and the regularity lemma as a statement with triangle removal (T11.03).
- First and second moment methods, alterations, the local lemma, random graph thresholds (T11.04).
- Sumsets, Roth's theorem and the Fourier method on groups (T11.04, S32).

## Narrative arc
- Hook: Erdos proved in 1947 that diagonal Ramsey numbers are at least $\sqrt2^{\,k}$ and Erdos and Szekeres proved in 1935 that they are at most $4^k$. For almost eighty years nobody could change the base 4. Now it has been changed.
- Turn: every method in the unit manufactures structure out of randomness, and each pays for it with a different kind of control: energy increments, a small family of "containers", a sequence of tiny random bites, or a spread-out family.
- Payoff: the reader sees the idea of the exponential improvement for diagonal Ramsey and of the proof of the Kahn-Kalai conjecture, and can say what is still open.

## Beats
1. [NEW] The regularity lemma proved in full by the energy-increment argument (L3), then the counting lemma, removal lemma and Szemeredi-type consequences; sparse regularity (L1). Kernel: if a partition is not regular, refining along the witnesses raises the mean square density, which is bounded by 1.
2. [MOVE:RANDOMIZE] Dependent random choice and the bipartite Turan problem: Kovari-Sos-Turan by double counting, random algebraic constructions and the norm graphs that show where the exponents are sharp (L2). Kernel: choose a random small set, keep its common neighbors; typical sets have many.
3. [MOVE:BOUND] Hypergraph containers (L2): the statement for graphs and its use to count $H$-free graphs and to prove Turan's theorem inside a sparse random graph. Kernel: every independent set is captured by a small fingerprint, and each fingerprint's container is almost independent.
4. [NEW] Nibble and absorption (L2). Rodl's nibble: pick tiny random bites, delete the damage, repeat, to get almost-perfect matchings and packings. Absorption: reserve a small structure that can swallow any leftover small set. Keevash's existence of designs and the iterative absorption of Glock, Kuhn, Lo and Osthus (L1, architecture only).
5. [NEW] Spread and thresholds: the expectation threshold $q(\mathcal F)$ and the threshold $p_c(\mathcal F)$; the Kahn-Kalai conjecture $p_c\le K\,q\log\ell$, proved by Park and Pham; spread families and the sunflower improvements of Alweiss, Lovett, Wu and Zhang. Kernel: a random set of density about $q\log\ell$ either contains a member or can be summed down, step by step, to the empty set using spreadness.
6. [MOVE:EXTREMIZE] Ramsey numbers now: the book algorithm and the exponential improvement $R(k)\le(4-\varepsilon)^k$ (L2: statement, the idea of "books" and the density increment, no full proof); the simplification and the bound $3.8^{k+o(1)}$ of Gupta, Ndiaye, Norin and Wei; the pseudorandom construction behind $r(4,t)=\Omega(t^3/\log^4 t)$; the new lower bounds for $R(3,k)$ and for off-diagonal Ramsey numbers (L1).
7. [RETURN:graphs] Return to the cast: the Petersen graph and $Q_n$ as test cases for each method, and a table of which method gives which bound for which problem.

## Problems
**P1** [forge · prove · tags: INDUCT, BOUND] @beat-1 — Prove the regularity lemma from the mean-square increment, and derive triangle removal from it. *Why:* the reader owns the energy-increment kernel that returns in every regularity variant.
**P2** [wield · prove · tags: DOUBLE-COUNT, RANDOMIZE] @beat-2 — Prove the Kovari-Sos-Turan bound for $K_{s,t}$-free graphs and show by dependent random choice that a dense graph contains a large set with many common neighbors of every $s$-subset. *Why:* the two sides of the bipartite Turan problem.
**P3** [forge · prove · tags: RANDOMIZE, BOUND] @beat-3 — Prove the container statement for graphs in the special case of triangles, from the removal lemma. *Why:* the simplest container theorem shows where the fingerprint idea sits.
**P4** [wield · compute · tags: RANDOMIZE] @beat-4 — Run Rodl's nibble by hand for triple systems on a small ground set and count the leftover after three rounds against the predicted decay. *Why:* the nibble becomes a recurrence the reader can iterate.
**P5** [probe · counterexample · tags: BOUND] @beat-5 — Show that $p_c(\mathcal F)$ can exceed $q(\mathcal F)$ by a logarithmic factor (take perfect matchings or the family of Hamilton cycles' edge sets) and explain why the Kahn-Kalai statement is therefore sharp. *Why:* the log in the theorem is real.
**P6** [probe · explain · tags: EXTREMIZE, BOUND] @beat-6 — Starting from the Erdos-Szekeres recursion $R(k,l)\le R(k-1,l)+R(k,l-1)$, say exactly where a density increment would have to enter to gain an exponential factor, and why the recursion alone cannot. *Why:* readers must see what the old method could not do.
**P7** [connect · estimate · tags: RANDOMIZE] @beat-7 — Use the alteration method to prove $R(3,k)\ge c(k/\log k)^{3/2}$, then say which of the unit's methods improves the exponent and by how much. *Why:* the baseline against which the new theorems are measured.

## Leaves the reader with
- Terms: energy increment; counting and removal lemma; container; nibble; absorption; spread family; expectation threshold; book (in the Ramsey sense).
- Results: regularity lemma (increment kernel above); Kovari-Sos-Turan; container theorem for graphs (L2); Kahn-Kalai theorem (statement and kernel); exponential improvement for diagonal Ramsey (statement, L2).

## Removal test
Without this rung D-CO loses the language of containers, spread and absorption, and F1 cannot even state the Ramsey, thresholds and designs threads. R-CO-04 loses the proof ideas for random sampling in dense settings.

## Builder notes
Follow Zhao for regularity and Alon-Spencer for the probabilistic parts. For containers use Balogh-Morris-Samotij and state, do not prove, the general theorem. For Park-Pham read the paper itself: it is short, and the reader should see the real argument. Check the current best diagonal Ramsey bound and the status of lower bound improvements against arXiv at build time; both are moving.

---

---
id: R-CO-02
title: 'Algebraic combinatorics II: symmetric functions, Coxeter groups and matroids'
kind: field
hours: 22
requires: [T11.05, T05.11, T11.01]
destinations: [D-CO]
moves_used: [SYMMETRIZE, TRANSLATE, DUALIZE, ENCODE, BOUND]
cast: [small-groups, graphs, solids]
sources: ['Stanley, Enumerative Combinatorics, vols. 1 (2nd ed., 2012) and 2 (1999), Cambridge University Press', 'Macdonald, Symmetric Functions and Hall Polynomials, 2nd ed., Oxford 1995', 'Bjorner and Brenti, Combinatorics of Coxeter Groups, GTM 231, Springer 2005', 'Oxley, Matroid Theory, 2nd ed., Oxford 2011', 'Adiprasito, Huh and Katz, Hodge theory for combinatorial geometries, arXiv:1511.02888', 'Branden and Huh, Lorentzian polynomials, arXiv:1902.03719', 'Huh, Combinatorics and Hodge theory, Proc. ICM 2022']
---
# R-CO-02 Algebraic combinatorics II

## Purpose
The reader gains the three modern vocabularies of algebraic combinatorics: symmetric functions as the home of representation-theoretic counting, Coxeter groups and arrangements as the home of reflection symmetry, and matroids with their log-concavity theory. It opens the literature on positivity, Lorentzian polynomials and the Hodge theory of matroids.

## Reader arrives knowing
- Schur functions, Young tableaux, RSK, the hook length formula, matroids and lattices at L2 (T11.05).
- Characters of $S_n$ and semisimple algebras (T05.11).
- Generating functions and the exponential formula (T11.01).
- Root systems and Weyl groups, as a statement (T08.05, optional).

## Narrative arc
- Hook: the coefficients of the chromatic polynomial of a graph, with signs removed, form a sequence with no internal zeros that first rises and then falls. Read's 1968 conjecture, and Rota's more general conjecture for matroids, stood for fifty years.
- Turn: translate the sequence into the dimensions of graded pieces of a ring and ask for the Lefschetz and Hodge-Riemann properties that a Kahler manifold's cohomology has.
- Payoff: the reader can state the Hodge theory of matroids, see why it implies log-concavity, and see how Lorentzian polynomials extract the same inequalities from a purely algebraic condition.

## Beats
1. [MOVE:SYMMETRIZE] Symmetric functions in full: the five bases, Hall inner product, Jacobi-Trudi, Pieri and Littlewood-Richardson rules (L2), the characteristic map to representations of $S_n$ (TRANSLATE between functions and characters), Kostka numbers and plethysm (L1). Kernel: Schur functions are the images of irreducible characters, and the inner product is the character pairing.
2. [NEW] Coxeter groups as reflection groups and as groups of words: length, reduced words, Bruhat order, descent sets, Poincare series (L2), the symmetric group as the type A case, and the cast $S_4$ and the cube's rotation group read as Coxeter groups.
3. [NEW] Hyperplane arrangements and the characteristic polynomial: Zaslavsky's count of regions, deletion-restriction, the graphic arrangement whose characteristic polynomial is the chromatic polynomial (L3 for graphic case). Kernel: regions are counted by inclusion-exclusion over the intersection lattice.
4. [MOVE:ENCODE] Matroids as encoded independence: bases, circuits, rank, duality, minors, representability, the greedy algorithm, the matroid polytope (L2). Rota's conjecture and Welsh and Heron statements; chromatic and Tutte polynomials.
5. [MOVE:BOUND] Real-stable and Lorentzian polynomials: Newton's inequalities as the template, multiaffine real-stable polynomials, strong log-concavity, the Lorentzian condition (L2). Kernel: a polynomial all of whose derivatives have a quadratic form of signature $(+,-,\dots,-)$ has a log-concave coefficient sequence. Consequences: log-concavity of independent-set counts in matroids.
6. [NEW] The Chow ring of a matroid and its Kahler package: Poincare duality, hard Lefschetz and Hodge-Riemann relations, as proved by Adiprasito, Huh and Katz (L1-L2: statement, how the proof inducts on matroid size by deletion and contraction through the Bergman fan, why it gives Rota's conjecture). Mention of Kazhdan-Lusztig polynomials of matroids (L1).
7. [RETURN:graphs] Return to the Petersen graph: compute its chromatic polynomial, its Tutte polynomial, and check unimodality and log-concavity by hand.

## Problems
**P1** [forge · prove · tags: SYMMETRIZE, TRANSLATE] @beat-1 — Prove the Pieri rule for multiplying a Schur function by $h_k$ and use it to derive Jacobi-Trudi. *Why:* the reader forges the main tool for products.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the product $s_{(2,1)}\,s_{(2,1)}$ in the Schur basis and check with dimensions of $GL_3$ representations. *Why:* the Littlewood-Richardson rule in the smallest interesting case.
**P3** [forge · prove · tags: DOUBLE-COUNT, SYMMETRIZE] @beat-3 — Prove that the number of regions of a real arrangement is $|\chi(-1)|$ and deduce that acyclic orientations of a graph number $|\chi_G(-1)|$. *Why:* Zaslavsky's theorem and Stanley's theorem are one argument.
**P4** [wield · construct · tags: DUALIZE] @beat-4 — Show that the dual of a representable matroid is representable over the same field, and show the Fano matroid on seven elements is not representable over the reals, and say why it is over $\mathbb F_2$. *Why:* duality becomes a tool and not a definition.
**P5** [forge · prove · tags: BOUND] @beat-5 — Prove Newton's inequalities for a real-rooted polynomial from Rolle's theorem. *Why:* the template for every Lorentzian argument.
**P6** [probe · explain · tags: BOUND, DUALIZE] @beat-6 — Explain why Poincare duality and hard Lefschetz alone force unimodality, and why log-concavity needs the Hodge-Riemann relations. *Why:* shows what each layer of the Kahler package buys.
**P7** [connect · compute · tags: COMPUTE, SYMMETRIZE] @beat-7 — Compute the characteristic polynomial of the braid arrangement in $\mathbb R^4$ and recognize its roots. *Why:* a Coxeter arrangement whose polynomial factors: first look at supersolvable and free arrangements.

## Leaves the reader with
- Terms: Schur function, Hall inner product, Coxeter group, length, Bruhat order, arrangement, characteristic polynomial, matroid, real-stable, Lorentzian, Chow ring of a matroid.
- Results: Jacobi-Trudi and Pieri; Zaslavsky's theorem; Newton's inequalities; Hodge theory of matroids implies Rota-Heron-Welsh (statement and architecture).

## Removal test
Without this rung D-CO loses the algebraic frontier (positivity, Lorentzian polynomials, matroid Hodge theory) and the on-ramp to D-RT and D-AG neighbors.

## Builder notes
Beat 6 should follow Huh's ICM article and the AHK paper's introduction, not its details. Make clear that the Kahler package is imitated, not inherited: no complex geometry is used in the proof for general matroids. Optional S16 helps with Chow rings and Stanley-Reisner rings. Check the status of Kazhdan-Lusztig positivity for matroids against the literature at build time.

---

---
id: R-CO-03
title: 'Spectral and structural graph theory; the interlacing method'
kind: field
hours: 20
requires: [T11.05, T11.02, T06.11]
destinations: [D-CO]
moves_used: [LINEARIZE, BOUND, EXTREMIZE, SYMMETRIZE, INDUCT]
cast: [graphs, finite-fields]
sources: ['Brouwer and Haemers, Spectra of Graphs, Universitext, Springer 2012', 'Godsil and Royle, Algebraic Graph Theory, GTM 207, Springer 2001', 'Diestel, Graph Theory, 5th ed., GTM 173, Springer 2017', 'Spielman, Spectral and Algebraic Graph Theory, online book draft', 'Huang, Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture, arXiv:1907.00847', 'Marcus, Spielman and Srivastava, Interlacing families II: mixed characteristic polynomials and the Kadison-Singer problem, arXiv:1306.3969']
---
# R-CO-03 Spectral and structural graph theory; the interlacing method

## Purpose
The reader learns two ways of seeing a graph: through the eigenvalues of matrices attached to it, and through its forbidden substructures. The unit then teaches the method of interlacing polynomials, whose recent successes (the Sensitivity theorem, Ramanujan graphs of every degree, Kadison-Singer) are the cleanest examples of linear algebra deciding a combinatorial problem.

## Reader arrives knowing
- Adjacency and Laplacian spectra, Cheeger's inequality, expanders, strongly regular graphs (T11.05).
- Trees, matchings, coloring, planarity, minors as a name (T11.02).
- Mixing of Markov chains by the spectral gap (T06.11).
- Eigenvalues of Hermitian matrices and the Courant-Fischer minimax principle (Book 3).

## Narrative arc
- Hook: the sensitivity conjecture, open for thirty years, was settled in 2019 by a one-page eigenvalue argument.
- Turn: the proof does not compute a spectrum; it forces one, by choosing signs in the adjacency matrix of the cube so that its square is a multiple of the identity.
- Payoff: the reader can reproduce Huang's proof, explain the interlacing method that produced bipartite Ramanujan graphs of every degree, and read the statement of the Robertson-Seymour theory.

## Beats
1. [MOVE:LINEARIZE] Spectral bounds: Hoffman's ratio bound, Lovasz theta (L1), Alon-Boppana and Ramanujan graphs, the expander mixing lemma. Kernel: eigenvalue interlacing gives a clean upper bound on independent sets.
2. [NEW] Cauchy interlacing and Huang's theorem (L3): a signing of the $n$-cube with $A^2=nI$, so every induced subgraph on more than half the vertices has a vertex of degree at least $\sqrt n$; consequence for Boolean function sensitivity. Kernel: signed cube has eigenvalues $\pm\sqrt n$ in equal numbers, and interlacing pushes one up in any half-size subspace.
3. [NEW] Real-rooted polynomials: the matching polynomial and Heilmann-Lieb (L2), characteristic polynomials of trees, the path tree. Kernel: the matching polynomial of a graph divides the matching polynomial of its path tree, whose roots are eigenvalues.
4. [NEW] Interlacing families (L2): a family of polynomials whose expected polynomial's largest root bounds the largest root of one member; mixed characteristic polynomials; the Kadison-Singer problem and bipartite Ramanujan graphs of every degree. The statement of the Kadison-Singer solution and its use of the expected characteristic polynomial and barrier-function control of roots (L1 for the full barrier argument).
5. [NEW] Graph minors: Wagner's theorem, treewidth and the grid-minor theorem (L2), Robertson-Seymour's theorem (statement, L1) and its algorithmic consequence, Hadwiger's conjecture and its status: proved for at most six colors. Perfect graph theorem and the strong perfect graph theorem (L1).
6. [MOVE:EXTREMIZE] Extremal spectral problems: maximize the spectral radius under constraints (Brualdi-Hoffman), and the forbidden-subgraph question for spectra; Cvetkovic and Nikiforov (L1).
7. [RETURN:graphs] Return of the Petersen graph and $Q_n$: compute the spectrum, Cheeger constant, independence number and treewidth side by side.

## Problems
**P1** [forge · prove · tags: LINEARIZE, BOUND] @beat-1 — Prove Hoffman's bound for $d$-regular graphs and find a graph where it is tight. *Why:* the template for eigenvalue-to-combinatorics arguments.
**P2** [forge · prove · tags: INDUCT, SYMMETRIZE] @beat-2 — Build the signed matrices $A_n$ with $A_n^2=nI$ by induction from $A_1$ and find the spectrum of $A_n$. *Why:* the construction at the center of Huang's proof.
**P3** [wield · prove · tags: BOUND] @beat-2 — Complete Huang's argument: show every set of $2^{n-1}+1$ vertices of $Q_n$ induces a subgraph of maximum degree at least $\sqrt n$, and say which step would fail for a set of exactly $2^{n-1}$ vertices. *Why:* the proof itself and its limit.
**P4** [wield · prove · tags: INDUCT] @beat-3 — Prove that the matching polynomial of a tree is its characteristic polynomial and deduce real-rootedness for forests. *Why:* the base case of Heilmann-Lieb.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Give two real-rooted polynomials with the same leading coefficient whose sum is not real-rooted, then find a pair with a common interlacer for which the sum is. *Why:* real-rootedness is not preserved by sums; interlacing is what saves it.
**P6** [wield · construct · tags: EXTREMIZE] @beat-5 — Show that $K_5$ and $K_{3,3}$ are minor-minimal nonplanar graphs, meaning every proper minor is planar, and state Wagner's theorem as the converse. *Why:* minors as a language.
**P7** [connect · compute · tags: COMPUTE] @beat-7 — Compute the full spectrum of the Petersen graph and of $Q_4$ and compare with Ramanujan bound $2\sqrt{d-1}$. *Why:* the numbers to carry into R-CO-04.

## Leaves the reader with
- Terms: interlacing, signing, Ramanujan graph, matching polynomial, interlacing family, treewidth, graph minor.
- Results: Cauchy interlacing; Huang's theorem; Heilmann-Lieb (statement); existence of bipartite Ramanujan graphs of every degree (statement and idea); Robertson-Seymour (statement).

## Removal test
Without it D-CO has no route to the polynomial methods of the last decade and no structural graph theory; R-CO-04 loses expander mixing.

## Builder notes
Follow Huang's paper line by line for beat 2: the whole argument is short enough to be reproduced in the text. For beat 4 follow Marcus-Spielman-Srivastava's expository presentations and state clearly what is proved and what is only described. Check the current status of Hadwiger's conjecture and of any structure theorem for $K_t$-minor-free graphs against recent surveys.

---

---
id: R-CO-04
title: 'Enumeration, analytic combinatorics and sampling'
kind: field
hours: 20
requires: [T11.01, T06.11, S28, R-CO-03]
destinations: [D-CO]
moves_used: [ENCODE, COMPUTE, BOUND, RANDOMIZE, SPLIT]
cast: [fibonacci-catalan, random-walk, graphs]
sources: ['Flajolet and Sedgewick, Analytic Combinatorics, Cambridge University Press 2009', 'Levin and Peres, Markov Chains and Mixing Times, 2nd ed., AMS 2017', 'Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity, Birkhauser 2003', 'Scott and Sokal, The repulsive lattice gas, the independent-set polynomial, and the Lovasz local lemma, J. Stat. Phys. 118 (2005)', 'Anari, Liu and Oveis Gharan, Spectral independence in high-dimensional expanders and applications to the hardcore model, arXiv:2001.00303']
---
# R-CO-04 Enumeration, analytic combinatorics and sampling

## Purpose
The reader learns to turn a counting problem into asymptotics (analytic combinatorics) and into algorithms (sampling by Markov chains), and sees that the two are linked by statistical physics. It opens the literature on random structures, enumeration, approximate counting and spectral independence.

## Reader arrives knowing
- Generating functions, the exponential formula, Lagrange inversion (T11.01).
- Markov chain convergence by coupling and the spectral gap (T06.11).
- Gibbs measures, the Ising model, random graphs and percolation (S28).
- Expanders and spectral gaps (R-CO-03).

## Narrative arc
- Hook: there are about $4^n/(\sqrt\pi\,n^{3/2})$ Catalan structures of size $n$, and a hard-core gas on a graph of degree $\Delta$ can be sampled quickly exactly when the fugacity is below a threshold that physics also predicts.
- Turn: both statements are read off from where a function stops being analytic, in one case a power series and in the other a partition function.
- Payoff: the reader sees why zeros of a polynomial control the speed of a random walk, and has the vocabulary for spectral independence.

## Beats
1. [MOVE:ENCODE] Singularity analysis (L3 for rational and algebraic cases): coefficients are read from the nearest singularity; the transfer theorem for $(1-z/\rho)^{-\alpha}$; applications to trees, lattice paths, and the cast Catalan numbers. Saddle point for entire functions (L2). Kernel: contour-integrate round the dominant singularity and the rest is exponentially smaller.
2. [NEW] Random structures through generating functions: the giant component and random permutations; limit laws by quasi-powers (L2); Boltzmann samplers (L1). A RETURN to Cayley's formula as the root of a tree function.
3. [MOVE:COMPUTE] Exact counting: transfer matrices; the Kasteleyn and Pfaffian method for dimers on planar graphs (L2); the matrix-tree theorem recalled; #P-completeness of permanents and what it means (Valiant, L1). 
4. [NEW] Cluster expansion and the independence polynomial: Dobrushin and Kotecky-Preiss criteria (L2), Shearer's region and its identity with the lopsided local lemma (Scott-Sokal). Kernel: the logarithm of the partition function is a convergent series when the activity is small.
5. [MOVE:RANDOMIZE] Sampling: Glauber dynamics for colorings and independent sets; path coupling; canonical paths and conductance (L2); the relation between sampling and counting (Jerrum-Valiant-Vazirani self-reducibility, L2).
6. [NEW] Spectral independence and local-to-global arguments (L2): the influence matrix, correlation decay, high-dimensional expanders as simplicial complexes whose links are expanders, trickle-down, optimal mixing for the hard-core model up to uniqueness; log-concave polynomials and sampling bases of a matroid (L1, connection to R-CO-02).
7. [NEW] Mark what is open: the exact threshold phenomena for colorings, and the gap between combinatorial and statistical-physics thresholds (L1).

## Problems
**P1** [wield · compute · tags: ENCODE, COMPUTE] @beat-1 — Derive the asymptotics of Catalan numbers by singularity analysis, then of the number of unlabeled rooted trees up to a constant. *Why:* the method in one and two cases.
**P2** [forge · prove · tags: ENCODE, BOUND] @beat-1 — Prove the transfer theorem for $(1-z)^{-\alpha}$ using a Hankel contour. *Why:* the core lemma behind every later asymptotic.
**P3** [wield · compute · tags: COMPUTE, DOUBLE-COUNT] @beat-3 — Count domino tilings of a $4\times4$ board by transfer matrix and by Kasteleyn, and check the answer 36. *Why:* two methods meet on one number.
**P4** [forge · prove · tags: BOUND, RANDOMIZE] @beat-4 — Prove by induction on the number of vertices, strengthening the hypothesis to a bound on the ratio $Z_G/Z_{G-v}$, that the independence polynomial of a graph of maximum degree $\Delta$ has no zeros in $|\lambda|<1/(e\Delta)$. *Why:* the simplest convergence proof behind a cluster expansion.
**P5** [wield · prove · tags: RANDOMIZE, BOUND] @beat-5 — Show Glauber dynamics for $q$-colorings of a graph of maximum degree $\Delta$ mixes in $O(n\log n)$ steps when $q>2\Delta$, by path coupling. *Why:* a full coupling proof of rapid mixing.
**P6** [probe · counterexample · tags: BOUND] @beat-5 — Show that Glauber dynamics for proper 3-colorings of a graph can fail to be irreducible, and for hard-core on a complete bipartite graph at large fugacity mix slowly. *Why:* slow mixing mirrors a phase transition.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Explain how a bound on the largest eigenvalue of the influence matrix gives a spectral gap for Glauber dynamics, and what plays the role of the link in the local-to-global statement. *Why:* the structure of the Anari-Liu-Oveis Gharan argument.

## Leaves the reader with
- Terms: dominant singularity, transfer theorem, Boltzmann sampler, cluster expansion, Glauber dynamics, path coupling, conductance, influence matrix, spectral independence.
- Results: transfer theorem; the Catalan asymptotics; Kasteleyn's theorem (statement); rapid mixing of Glauber dynamics for $q>2\Delta$; spectral independence implies optimal mixing (statement and architecture).

## Removal test
Without it D-CO loses analytic and algorithmic counting, and cannot read the sampling literature or approximate counting results; D-CS and D-PR neighbors lose their discrete bridge.

## Builder notes
Use Flajolet-Sedgewick for beats 1-2 and Levin-Peres for beat 5. For beat 6 read the Anari-Liu-Oveis Gharan paper and present its architecture; the proof of the main theorem is at the edge of a rung. Check recent progress on mixing of colorings and on the hard-core threshold at build time.

---

---
id: D-LO
title: 'Logic'
arxiv: math.LO
msc: ['03']
ladder: [R-LO-01, R-LO-02, R-LO-03, R-LO-04, R-LO-05, F1, F2]
optional: [S12, S33]
hours: 180
as_of: '2026-12'
---
# D-LO Logic

## Scope
Mathematical logic studies mathematics from outside: what can be defined, what can be computed, what can be proved, and from which axioms. Its branches are model theory (the geometry of definable sets), set theory (infinity, forcing, large cardinals, definability of the reals), computability and descriptive set theory (what is algorithmically or definably classifiable), and proof theory with type theory (proofs as objects and programs). Close neighbors are category theory (D-CT, for categorical logic and homotopy type theory), theoretical computer science (D-CS, proof complexity), number theory and algebraic geometry (D-NTA and D-AG, where o-minimality and model theory prove theorems), combinatorics (D-CO, Ramsey theory and descriptive combinatorics) and general topology (D-GN, which borrows forcing).

The ladder uses no shared rungs: the trunk's Book 12 (T12.01 to T12.04) is already the foundation. A reader who skipped parts of the trunk needs T12.01 to T12.04 in full, plus T07.07 (topological spaces), T05.13 (categories) and T04.03 (compactness).

## The ladder
1. **R-LO-01 Model theory II: stability, NIP and o-minimality** (24 h). Why: the three dividing lines, Pila-Wilkie, and the route from definability to Andre-Oort. Needs T12.04.
2. **R-LO-02 Forcing and independence** (24 h). Why: forcing as a tool, Martin's Axiom and the strong forcing axioms. Needs T12.03. Shared with D-GN.
3. **R-LO-03 Large cardinals, determinacy and descriptive set theory** (24 h). Why: consistency strength, games, definable classification, descriptive combinatorics. Needs R-LO-02.
4. **R-LO-04 Computability, randomness and reverse mathematics** (22 h). Why: degrees, Martin-Lof randomness, calibration of Ramsey's theorem, undecidability in Diophantine problems. Needs T12.02, T12.03.
5. **R-LO-05 Proof theory, type theory and formalization** (22 h). Why: cut elimination, ordinal analysis, dependent types, Lean, and machine proof. Needs T12.02, T12.04.
6. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

The rungs after R-LO-02 are independent branches: R-LO-01, R-LO-04 and R-LO-05 can be read in any order, and a reader aiming at one subfield can read R-LO-02 and R-LO-03 only (set theory) or R-LO-01 only (model theory) and then go to F1. Optional: S12 (higher categories) for homotopy type theory, S33 (proof complexity and pseudorandomness) for the interface with complexity.

## Frontier seed
Everything below was opened on 2026-12; items marked [unverified] were not.

### Landmark results
- **MM++ implies (*).** Asperó and Schindler proved that Martin's Maximum++ implies Woodin's axiom (*), answering a question from the 1990s and linking two axioms each known to give $2^{\aleph_0}=\aleph_2$. arXiv:1906.10213; Annals of Mathematics 193 (2021). Exposition: Viale, arXiv:2305.07784.
- **Two programs for the continuum problem.** Müller and Sargsyan survey the Ultimate-L axiom and the Sealing scenario as candidate answers to Godel's question (arXiv:2412.07325, December 2024). Recent progress in the underlying inner model theory: Goldberg, Sargsyan and Siskind show ultrapowers of HOD are given by iteration trees on HOD, answering a question of Woodin (arXiv:2603.20951, March 2026).
- **Andre-Oort.** Pila, Shankar and Tsimerman, with Esnault and Groechenig, prove the Andre-Oort conjecture in full generality using o-minimality and canonical heights (arXiv:2109.08788, revised December 2024).
- **o-minimal GAGA.** Bakker, Brunebarbe and Tsimerman prove that images of period maps are quasi-projective (Griffiths's conjecture), via a theory of definable analytic spaces (arXiv:1811.12230).
- **Approximate groups.** Hrushovski links stable group theory to finite combinatorics, with the stabilizer theorem as a result about approximate subgroups (arXiv:0909.2190; J. Amer. Math. Soc. 25 (2012)).
- **Keisler's order.** Malliaris and Shelah prove in ZFC that Keisler's order has infinitely many classes (arXiv:1503.08341). Chernikov and Starchenko prove a regularity lemma for distal structures (arXiv:1507.01482).
- **Stable fields.** Conant, Freitag and Terry prove that every infinite stable field of positive characteristic is separably closed (arXiv:2611.31356, November 2026; only the abstract was read).
- **Ramsey for pairs.** Patey and Yokoyama: $\mathsf{RT}^2_2$ is $\Pi^0_3$-conservative over $I\Sigma^0_1$ (arXiv:1601.00050). Monin and Patey: $\mathsf{SRT}^2_2$ does not imply $\mathsf{RT}^2_2$ in $\omega$-models (arXiv:1905.08427).
- **Hilbert's tenth problem.** Koymans and Pagano: no algorithm decides solvability of polynomial equations over any infinite ring finitely generated over $\mathbb Z$ (arXiv:2412.01768; overview arXiv:2602.04468).
- **Descriptive combinatorics.** Marks (arXiv:1304.3830; J. Amer. Math. Soc. 2016) used Borel determinacy to settle Borel chromatic questions; Bernshteyn linked Borel colorings to distributed algorithms (arXiv:2004.04905, Inventiones); Todorcevic and Vidnyanszky showed Borel graphs of infinite Borel chromatic number have no simple basis (arXiv:1710.05079).
- **Formalization.** The Liquid Tensor Experiment was completed on 14 July 2022 (Lean community blog). The polynomial Freiman-Ruzsa conjecture was proved by Gowers, Green, Manners and Tao (arXiv:2311.05762) and then formalized in Lean [unverified: details of the formalization]. AlphaProof reached olympiad level in formal proofs (Hubert et al., Nature 2025). Anthropic reports a complete Lean proof of Fermat's Last Theorem produced by Claude agents in 11 days, checked by Buzzard (anthropic.com, 4 September 2026; a single company source, to be re-checked).

### Active programs and open problems
- Settling the continuum hypothesis: Ultimate-L versus Sealing and their consistency.
- The stable fields conjecture: whether every infinite stable field is separably closed; see Conant-Freitag-Terry for what is known.
- The structure of Keisler's order beyond its infinitude [from memory].
- Hilbert's tenth problem over $\mathbb Q$, still open [from memory].
- Zilber-Pink and uniform versions of o-minimal counting [from memory].
- Open problems in descriptive combinatorics are listed in Bernshteyn's survey (arXiv:2208.02903) and Pikhurko's introduction (arXiv:2009.09113).
- Whether stronger conservation results hold for Ramsey-type principles, and where the first-order strength of $\mathsf{RT}^2_2$ sits [from memory].

### On-ramps
Jech, *Set Theory* (Springer 2003); Kunen, *Set Theory* (College Publications 2011); Kanamori, *The Higher Infinite* (Springer 2003); Tent and Ziegler, *A Course in Model Theory* (Cambridge 2012); Simon, *A Guide to NIP Theories* (Cambridge 2015); Downey and Hirschfeldt, *Algorithmic Randomness and Complexity* (Springer 2010); Simpson, *Subsystems of Second Order Arithmetic* (Cambridge 2009); Troelstra and Schwichtenberg, *Basic Proof Theory* (Cambridge 2000); Avigad, *Mathematics and the formal turn* (arXiv:2311.00007); Kechris and Marks, *Descriptive graph combinatorics* (survey, preliminary version of October 2020, on Marks's webpage).

### Where the field talks
arXiv math.LO; the *Journal of Symbolic Logic*, *Annals of Pure and Applied Logic*, *Journal of Mathematical Logic*, *Fundamenta Mathematicae*; the Association for Symbolic Logic meetings (Logic Colloquium); the Lean Zulip chat and the Lean community blog for formalization.

## F1 Frontier map: instructions for this field
Search arXiv math.LO for the last 24 months and the cross-lists to math.NT, math.AG, math.CO and cs.LO. Check each seed item: Ultimate-L and Sealing (has Woodin's conjecture moved?), the stable fields conjecture, Andre-Oort follow-ups (Zilber-Pink), the status of the Ramsey-for-pairs program, descriptive combinatorics, and formalization (Fermat's Last Theorem, mathlib growth, AI provers). Look at the ASL meeting programs, the Bulletin of Symbolic Logic surveys and recent Bourbaki seminars on logic. Select six to ten threads, balanced across the four branches; open every paper cited. For the AI-and-formalization thread, state precisely who claims what and what has been independently checked.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, refresh at build time:
- Marks, *A determinacy approach to Borel combinatorics* (arXiv:1304.3830): short, uses Borel determinacy from R-LO-03; reproduce the key lemma for one case of the Borel chromatic number of a graph.
- Chernikov and Starchenko, *Regularity lemma for distal structures* (arXiv:1507.01482): reproduce the regularity statement in the o-minimal case from R-LO-01.
- Patey and Yokoyama (arXiv:1601.00050): reproduce the simplest conservation argument; a long paper, so select a section.
- Todorcevic and Vidnyanszky (arXiv:1710.05079): reproduce the reduction behind the complexity result; needs R-LO-03.

Starter questions (search before claiming novelty):
- Formalize in Lean a classical result from R-LO-01 (the Sauer-Shelah lemma) and compare it with what mathlib already has. Known.
- Compute the Borel chromatic number of the shift graph on $[\mathbb N]^{<\mathbb N}$ for small restricted subgraphs. Probably known in the literature.
- Which of the reversal arguments of R-LO-04 survive in $\mathsf{RCA}_0$ with bounded induction only? Possibly open in specific cases.
- For one o-minimal expansion, give an explicit count of rational points up to height $T$ for a transcendental curve and compare with the $T^\epsilon$ bound. Computation.

## Honest notes
- The ladder is 180 hours, shorter than the typical 200 to 300, because the trunk's Book 12 already teaches a large part of the foundation. It stops before inner model theory (mice, the core model, $K$ constructions), pcf theory, Shelah's classification theory in full, Hrushovski constructions and geometric model theory in depth, higher recursion theory, and constructive and categorical logic. A reader aiming at inner models or stability theory needs a further 80 to 120 hours of specialist reading.
- Field rungs changed from the skeleton: set theory II was split into forcing (R-LO-02, shared with D-GN) and large cardinals with descriptive set theory (R-LO-03), because forcing is a prerequisite for D-GN. Descriptive set theory was moved into R-LO-03 and computability separated into R-LO-04.
- Not opened or only partly read: the content of Conant-Freitag-Terry (abstract only); the journal references for several arXiv papers (the Annals and JAMS references were read from search listings, not from the journal pages); the details of the Lean formalization of the polynomial Freiman-Ruzsa conjecture; the Anthropic Fermat report, which is one company's account. Items marked [from memory] are leads, not facts.

---

---
id: R-LO-01
title: 'Model theory II: stability, NIP and o-minimality'
kind: field
hours: 24
requires: [T12.04]
destinations: [D-LO]
moves_used: [TRANSFER, TRANSLATE, CHARACTERIZE, BOUND, COMPACTIFY, EXTEND]
cast: [polynomials, finite-fields, integers]
sources: ['Tent and Ziegler, A Course in Model Theory, Cambridge University Press and ASL, 2012', 'Marker, Model Theory: An Introduction, Springer GTM 217, 2002', 'van den Dries, Tame Topology and O-minimal Structures, LMS Lecture Note Series 248, Cambridge University Press, 1998', 'Pillay, Geometric Stability Theory, Oxford University Press, 1996', 'Simon, A Guide to NIP Theories, Lecture Notes in Logic 44, Cambridge University Press, 2015', 'Pila and Wilkie, The rational points of a definable set, Duke Math. J. 133 (2006)', 'Chernikov and Starchenko, Regularity lemma for distal structures, arXiv:1507.01482']
---
# R-LO-01 Model theory II: stability, NIP and o-minimality

## Purpose
The reader leaves able to read current papers in model theory and in its applications to arithmetic geometry. T12.04 gave quantifier elimination, types and saturation (L2) and a glimpse of o-minimality (L1). This rung builds the three working dividing lines of modern model theory (stable, NIP, o-minimal), proves the basic theorems about each, and shows how definability yields counting theorems that prove results about rational points and Shimura varieties.

## Reader arrives knowing
- Types, saturation, quantifier elimination for dense linear orders, algebraically closed fields and real closed fields (T12.04).
- Compactness and ultraproducts (T12.01); semialgebraic sets and Tarski-Seidenberg (T12.04).
- Zariski topology, dimension of algebraic sets (Books 5 and 10), enough to read "definable set in an algebraically closed field".

## Narrative arc
- Hook: in an algebraically closed field the definable subsets of the line are finite or cofinite. In the real field they are finite unions of points and intervals. One sentence of tameness in each case, and from it a whole geometry follows. Which structures are tame, and what does tameness buy?
- Turn: tameness has several independent forms. Counting types (stability), forbidding a combinatorial pattern (NIP), and forcing order-geometry (o-minimality) are different dividing lines, each with its own structure theory and its own applications.
- Payoff: the Pila-Wilkie counting theorem for definable sets in an o-minimal structure, and how it proved the Manin-Mumford and Andre-Oort conjectures.

## Beats
1. [NEW] The monster model, types over sets, Stone spaces of types, definable closure, algebraic closure, indiscernible sequences and Ramsey's theorem as the tool that produces them (L3). Kernel: compactness plus Ramsey gives an indiscernible sequence realizing any pattern that is consistent along arbitrarily long finite sequences.
2. [NEW] Stability: the order property, counting types, definability of types; omega-stable theories, Morley rank and degree (L3 for rank in algebraically closed fields, via LOG-T-016); forking independence as a notion of independence for all stable theories (L2). Morley's categoricity theorem in outline: prime models over sets, then strongly minimal sets (L2).
3. [MOVE:CHARACTERIZE] Strongly minimal sets and pregeometries: algebraic closure gives a notion of dimension, and the structure of the model is determined by that dimension. Zilber's trichotomy conjecture, and Hrushovski's counterexample as a warning that tame does not mean classical (L1). Kernel: a strongly minimal set carries a dimension function for which models are classified by one cardinal.
4. [NEW] The independence property and VC dimension. Sauer-Shelah lemma proved (L3). Stable theories are NIP; the random graph has the independence property; ordered structures such as dense linear orders are NIP but unstable (L2).
5. [NEW] O-minimality: definition, monotonicity theorem, cell decomposition (L2, with the idea of the proof), definable dimension and Euler characteristic, uniform finiteness. Examples: real closed fields, $\mathbb{R}_{an}$, Wilkie's theorem that $\mathbb{R}_{\exp}$ is o-minimal (statement only, L1).
6. [MOVE:BOUND] The Pila-Wilkie theorem: a definable set in an o-minimal expansion of the real field has few rational points of height up to $T$ outside its algebraic part: $O_\epsilon(T^\epsilon)$ for every $\epsilon>0$ (L2, with the idea: parametrize by cells, then bound points by Bombieri-Pila style determinant arguments). Kernel: rational points near a smooth parametrized piece lie on few hypersurfaces of bounded degree.
7. [MOVE:TRANSFER] The Pila-Zannier strategy: Manin-Mumford for abelian varieties as definability (the uniformization map restricted to a fundamental domain), counting (Pila-Wilkie), and Galois lower bounds. The same plan, with canonical heights, proves Andre-Oort (Pila, Shankar, Tsimerman, with Esnault and Groechenig, arXiv:2109.08788). The o-minimal GAGA theorem of Bakker, Brunebarbe and Tsimerman (arXiv:1811.12230) as a definable analytic geometry (L1). Hrushovski's route to approximate subgroups through stable group theory (arXiv:0909.2190) is the other great application (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-012, LOG-T-016] @beat-2 — Compute $S_1(K)$ for a countable algebraically closed field $K$ and for $(\mathbb{Q},<)$; show the first is countable and the second is not; compute the Morley rank of $\mathbb{A}^n$ over $K$. *Why:* the first example of a stable and an unstable theory side by side.
**P2** [probe · explain · tags: OBSTRUCT] @beat-3 — The theory of $(\mathbb{N},S)$, with successor as the only symbol, is strongly minimal and $S$ is an injective definable self-map that is not onto. Yet every injective polynomial self-map of $\mathbb{C}^n$ is onto (T12.01). Find which ingredient of the compactness proof is missing for $(\mathbb{N},S)$. *Why:* strong minimality alone does not give Ax-Grothendieck; locates the role of finite fields.
**P3** [forge · prove · tags: BOUND, INDUCT] @beat-4 — If a family $\mathcal F$ of subsets of an $n$-element set shatters no $(d+1)$-element set, show $|\mathcal F|\le\sum_{i\le d}\binom ni$. *Why:* the Sauer-Shelah lemma, the combinatorial heart of NIP.
**P4** [probe · counterexample · tags: LOG-T-005] @beat-4 — Show the random graph has the independence property by shattering any finite set of vertices with the extension axioms. Then list from the unit one stable theory, one unstable NIP theory and one theory that is not NIP. *Why:* fixes the map of dividing lines with examples.
**P5** [wield · prove · tags: CHARACTERIZE] @beat-5 — Prove that in any o-minimal expansion of $(\mathbb{R},<,+,\cdot)$ the set $\mathbb{Z}$ is not definable, so $\sin$ on all of $\mathbb{R}$ is not definable there. *Why:* the quickest use of o-minimality as an obstruction.
**P6** [wield · explain · tags: BOUND] @beat-6 — The graph of $x\mapsto e^x$ on $[1,2]$ is definable in $\mathbb{R}_{\exp}$. Using the Lindemann-Weierstrass theorem, show it has no rational point with $x$ rational and nonzero, and say what Pila-Wilkie adds for real-algebraic points of height up to $T$. *Why:* a transcendental set where the theorem's bound is visible.
**P7** [connect · explain · tags: TRANSFER] @beat-7 — Describe in five sentences the three steps of the Pila-Zannier strategy for Manin-Mumford on an elliptic curve, naming where definability, counting and arithmetic each enter. *Why:* the reader must own the architecture before reading the Andre-Oort papers.

## Leaves the reader with
- Terms: monster model, indiscernible sequence, stable, omega-stable, Morley rank, strongly minimal, pregeometry, independence property, VC dimension, NIP, o-minimal, cell, definable family, distal, Pila-Wilkie, height.
- Results: Sauer-Shelah (shifting argument on a minimal counterexample); Morley's theorem (outline); the cell decomposition theorem (induction on the number of variables); Pila-Wilkie (statement and idea); the Pila-Zannier strategy as a pattern.

## Removal test
Without this rung D-LO loses the language of stability, NIP and o-minimality used in all model-theoretic papers, and the application chain from logic to rational points. D-AG and D-NTA readers lose the route to the o-minimal proofs of Andre-Oort and of definable period maps.

## Builder notes
Follow Tent-Ziegler for beats 1 to 2 and 4, Marker for ranks, van den Dries for beat 5, Simon for NIP. For beats 6 and 7 follow the introductions of the cited papers and a survey of the Pila-Zannier method. Check the Andre-Oort reference for a journal version. Pitfall: stability is a statement about all formulas; do not present the Zilber trichotomy as a theorem.

---

---
id: R-LO-02
title: 'Forcing and independence'
kind: field
hours: 24
requires: [T12.03]
destinations: [D-LO, D-GN]
moves_used: [EXTEND, DENSIFY, INDUCT, FIX, OBSTRUCT, CHARACTERIZE]
cast: [cantor-set, integers, machines]
sources: ['Kunen, Set Theory, College Publications, 2011, chapters IV to VIII', 'Jech, Set Theory, The Third Millennium Edition, Springer, 2003, part II', 'Blass, Combinatorial cardinal characteristics of the continuum, in Handbook of Set Theory, Springer, 2010, chapter 6', 'Viale, Strong forcing axioms and the continuum problem, arXiv:2305.07784', 'Asperó and Schindler, Martin''s Maximum++ implies Woodin''s axiom (*), Annals of Mathematics 193 (2021)']
---
# R-LO-02 Forcing and independence

## Purpose
The reader leaves able to carry out and read forcing arguments: build a generic extension, compute what holds in it, and use forcing axioms. This is the working technique of modern set theory and of set-theoretic topology (D-GN uses it from here). T12.03 gave forcing as an idea (L1-L2); this rung makes it a tool.

## Reader arrives knowing
- ZFC, ordinals, cardinals, cofinality, Konig's theorem, the cumulative hierarchy and the constructible universe (T12.03).
- Godel's completeness theorem and the compactness theorem, so that "a countable model of ZFC" is a coherent working assumption (T12.01).
- Absoluteness of $\Delta_0$ statements (T12.03, L2) and elementary submodels (T12.01).
- Baire category and the Cantor set as $2^{\mathbb{N}}$ (T04.03, T07.07).

## Narrative arc
- Hook: the continuum hypothesis is neither provable nor refutable. Cohen's trick is to enlarge a model by adding one new real that is "as undefined as possible".
- Turn: once the construction is general (posets, dense sets, names), one asks which properties of the poset keep cardinals and cofinalities alive. Chain conditions and properness are the answers.
- Payoff: forcing axioms. Martin's Axiom, the Proper Forcing Axiom and Martin's Maximum say that every consistent-looking object is already there; they settle Souslin's problem and are the tools of D-GN. The recent proof that MM++ implies Woodin's axiom (*) shows two competing axioms collide.

## Beats
1. [NEW] Forcing posets, dense sets, generic filters; names; the generic extension $M[G]$ of a countable transitive model; the forcing theorem (truth is forced and definability of forcing) and why $M[G]$ satisfies ZFC (L3 on definitions, L2 on proofs). Kernel: a generic filter meets every dense set in the ground model, so every statement is decided by some condition in the filter.
2. [MOVE:EXTEND] Cohen forcing $\mathrm{Fn}(\kappa\times\omega,2)$ adds $\kappa$ new reals. The Delta-system lemma gives the countable chain condition, and the countable chain condition preserves cofinalities and cardinals. The continuum can be made large; with $\sigma$-closed forcing, made small (L3). Kernel: an uncountable family of finite sets contains an uncountable Delta-system, so conditions with the same root are compatible.
3. [NEW] Easton's theorem on the continuum function at regular cardinals (L2); the Levy collapse; products and finite-support iterations; the iteration of ccc posets is ccc (L2). Absoluteness of $\Sigma^1_2$ statements (Shoenfield) as the limit of what forcing can change about the reals (L2).
4. [MOVE:DENSIFY] Cardinal characteristics of the continuum: $\mathfrak b$, $\mathfrak d$, $\mathfrak s$, $\mathfrak p$, $\mathfrak t$, $\mathrm{cov}(\mathcal M)$, $\mathrm{non}(\mathcal M)$ and Cichon's diagram, with the ZFC inequalities proved (L3) and the Cohen, random, Hechler and Mathias models described (L2). Kernel: a Cohen real over a model avoids every meager Borel set coded in it.
5. [NEW] Souslin's problem. A Souslin line gives a Souslin tree. A Souslin tree exists under the diamond principle (L2, construction by recursion of length $\omega_1$) and none exists under Martin's Axiom (L3 for the reduction). Both outcomes are consistent. This is the first appearance of an axiom of the form "every ccc poset has a generic for $\aleph_1$ dense sets".
6. [NEW] Martin's Axiom $\mathrm{MA}_{\aleph_1}$ and its consistency by finite-support iteration (L2); consequences ($2^{\aleph_0}$ regular, Souslin's hypothesis, productivity of ccc). Proper forcing, PFA and Martin's Maximum stated; the large cardinal needed (a supercompact) mentioned; the Open Coloring Axiom and the automorphisms of $\mathcal P(\omega)/\mathrm{fin}$ (L1).
7. [MOVE:FIX] The meeting of two axioms. Woodin's axiom (*) and MM++ each imply $2^{\aleph_0}=\aleph_2$; Asperó and Schindler proved that MM++ implies (*) (arXiv:1906.10213). The reader reads the statement, the role of large cardinals, and Viale's exposition of the proof (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-028] @beat-1 — Let $M$ be a countable transitive model and $\mathbb{P}=\mathrm{Fn}(\omega,2)$. Show no $\mathbb{P}$-generic filter over $M$ lies in $M$, by finding for each $H\in M$ a dense set $D_H\in M$ that $H$ misses. *Why:* the minimal use of density, the move behind all genericity.
**P2** [forge · prove · tags: INDUCT] @beat-2 — Prove the Delta-system lemma for an uncountable family of finite sets, and deduce that $\mathrm{Fn}(I,2)$ has the countable chain condition for every set $I$. *Why:* the engine of cardinal preservation.
**P3** [wield · prove · tags: DENSIFY] @beat-4 — In the extension of a model of CH by $\aleph_2$ Cohen reals, show $\mathrm{non}(\mathcal M)=\aleph_1$ and $\mathrm{cov}(\mathcal M)=2^{\aleph_0}=\aleph_2$. *Why:* the first computation of a characteristic in a forcing model.
**P4** [forge · prove · tags: BOUND] @beat-4 — Prove in ZFC that $\aleph_1\le\mathfrak b\le\mathfrak d\le 2^{\aleph_0}$ and that $\mathfrak b$ is regular. *Why:* the ZFC side of the diagram, by diagonalization.
**P5** [forge · prove · tags: DENSIFY] @beat-6 — Show $\mathrm{MA}_{\aleph_0}$ is a theorem of ZFC, and that "$\mathrm{MA}_{\mathfrak c}$" is false: the family $\{D_x:x\in2^\omega\}$, $D_x=\{p\in\mathrm{Fn}(\omega,2): p\not\subseteq x\}$, has no generic filter. *Why:* shows exactly where the restriction to fewer than $\mathfrak c$ dense sets comes from.
**P6** [probe · prove · tags: OBSTRUCT] @beat-5 — Let $T$ be a pruned Souslin tree and order it by $t\le s$ when $t$ extends $s$. Show this poset is ccc, and that the dense sets $D_\alpha=\{t:\mathrm{ht}(t)\ge\alpha\}$ for $\alpha<\omega_1$ have no filter meeting them all. Conclude $\mathrm{MA}_{\aleph_1}$ implies there is no Souslin tree. *Why:* the standard proof, with the role of each hypothesis exposed.
**P7** [connect · construct · tags: INDUCT, EXTEND] @beat-4 — Assuming CH, build by recursion of length $\omega_1$ an uncountable set $X\subseteq\mathbb{R}$ meeting every meager set in a countable set (a Luzin set). Show it fails under $\mathrm{MA}_{\aleph_1}$. *Why:* the same set exists or fails depending on the axiom; the cast's Cantor set returns as the arena.

## Leaves the reader with
- Terms: forcing poset, generic filter, name, forcing relation, ccc, $\sigma$-closed, proper, Delta-system, finite-support iteration, Cohen real, Souslin tree, $\mathrm{MA}_{\aleph_1}$, PFA, MM, cardinal characteristic.
- Results: the forcing theorem; $\mathrm{Fn}(I,2)$ is ccc; Cohen forcing violates CH; $\mathrm{MA}_{\aleph_1}$ implies no Souslin tree; diamond implies a Souslin tree; Cichon's ZFC inequalities.

## Removal test
D-LO loses its set-theoretic core and the frontier of strong forcing axioms. D-GN loses the tool that makes its independence results readable: consistency of S spaces, Efimov spaces and the Moore-Mrowka problem all run through this rung.

## Builder notes
Follow Kunen for the proof of the forcing theorem; use Jech for iteration; use Blass for characteristics. Build the unit with the "countable transitive model" convention and a remark on how to avoid it (Boolean-valued models or forcing over $V$). Check that Viale's note and the Annals reference are still current. Pitfall: readers conflate "$M[G]$ exists" with "$G$ exists in $V$"; spend a paragraph on the countable-model hypothesis.

---

---
id: R-LO-03
title: 'Large cardinals, determinacy and descriptive set theory'
kind: field
hours: 24
requires: [R-LO-02]
destinations: [D-LO]
moves_used: [ENCODE, CHARACTERIZE, EXTREMIZE, COMPACTIFY, FIX, DENSIFY]
cast: [cantor-set, graphs, machines]
sources: ['Kanamori, The Higher Infinite, 2nd ed., Springer, 2003', 'Kechris, Classical Descriptive Set Theory, Springer GTM 156, 1995', 'Moschovakis, Descriptive Set Theory, 2nd ed., AMS, 2009', 'Steel, An outline of inner model theory, in Handbook of Set Theory, Springer, 2010', 'Muller and Sargsyan, Godel''s Program in Set Theory, arXiv:2412.07325', 'Marks, A determinacy approach to Borel combinatorics, arXiv:1304.3830', 'Pikhurko, Borel combinatorics of locally finite graphs, arXiv:2009.09113']
---
# R-LO-03 Large cardinals, determinacy and descriptive set theory

## Purpose
Large cardinals are the yardstick of consistency strength; determinacy is what they buy for sets of reals; descriptive set theory is where the reals are classified by definability. The reader learns the three together because current research ties them: the program to settle the continuum hypothesis by inner models, and the recent use of determinacy and distributed algorithms in graph colorings.

## Reader arrives knowing
- Forcing, generic extensions, Cohen reals, $\mathrm{MA}$, absoluteness of $\Sigma^1_2$ statements (R-LO-02).
- The constructible universe, ordinals and cardinals, the perfect set property for closed and analytic sets (T12.03).
- Polish spaces as complete separable metric spaces, Baire category, Borel sets (T04.03, T06.01, T07.07).
- Arithmetization and the arithmetical hierarchy (T12.02).

## Narrative arc
- Hook: every closed uncountable set of reals has a perfect subset, and no Borel set can be a counterexample to the perfect set property. But with choice we can build a set without it. How much definability keeps the reals tame, and what axioms say how far?
- Turn: infinite games turn a question about definable sets into a question about strategies. Large cardinals give strategies; strategies give regularity.
- Payoff: classification problems become mathematics. The Glimm-Effros dichotomy places an equivalence relation relative to equality of reals; graph colorings by definable functions become games.

## Beats
1. [NEW] Large cardinals: inaccessible, measurable (ultrapower, critical point, $j\colon V\to M$), strong, Woodin, supercompact, with the consistency-strength ordering (L2). Scott's theorem that a measurable cardinal gives $V\neq L$; Kunen's inconsistency (statement). Kernel: a normal measure on $\kappa$ gives an elementary embedding with critical point $\kappa$, and $\kappa$ must be inaccessible.
2. [NEW] Inner models: $0^\#$, indiscernibles, Jensen's covering lemma (L1); mice and the core model idea (L1). Woodin's Ultimate-L program and the Sealing scenario as the two current candidates for a Godel-style solution of the continuum problem (L1; Muller-Sargsyan, arXiv:2412.07325).
3. [MOVE:CHARACTERIZE] The Borel and projective hierarchies; analytic and co-analytic sets; the Suslin theorem, Lusin separation, the perfect set theorem for analytic sets (L3); Kondo uniformization (L2). The Solovay model: starting from an inaccessible, a Levy-collapse extension in which all projective sets are Lebesgue measurable and have the Baire property (L2, with the idea).
4. [NEW] Infinite games and determinacy: open and closed games are determined (Gale-Stewart, L3); Borel determinacy (Martin; L2, with the idea of the unraveling); the axiom of determinacy and its consequences for regularity (L2); projective determinacy from Woodin cardinals (L1).
5. [MOVE:ENCODE] Classification: Borel reducibility, smooth equivalence relations, $E_0$, the Silver and Glimm-Effros dichotomies (statements, L2); $E_0$ is not smooth (L3); orbit equivalence relations of Polish group actions and the idea of turbulence (L1).
6. [MOVE:FIX] Descriptive graph combinatorics: Borel and measurable chromatic numbers; the greedy coloring; Marks's use of Borel determinacy to prove that the bound $\Delta+1$ cannot be improved in the Borel setting (L2); the link between distributed algorithms and Borel colorings (Bernshteyn, arXiv:2004.04905); the Todorcevic-Vidnyanszky theorem that no simple basis exists for Borel graphs of infinite Borel chromatic number (arXiv:1710.05079) (L1).
7. [RETURN:cantor-set] The Cantor set as the universal zero-dimensional Polish space: every Polish space is a continuous image of the Baire space, every analytic set is a projection of a closed set, and every question of this unit lives in $2^{\mathbb N}$ or $\mathbb N^{\mathbb N}$.

## Problems
**P1** [forge · prove · tags: LOG-P-020, INDUCT] @beat-3 — Prove that every uncountable closed subset of a Polish space contains a perfect set (Cantor-Bendixson), and give the Cantor-Bendixson rank of a countable compact set. *Why:* the model for the perfect set property and the use of transfinite recursion on ranks.
**P2** [forge · prove · tags: EXTREMIZE] @beat-4 — Prove the Gale-Stewart theorem: every game on $\mathbb{N}$ with open payoff set for player I is determined. *Why:* the simplest proof that an infinite game has a winning strategy, from which the Borel case is built by unraveling.
**P3** [wield · prove · tags: LOG-T-026, FIX] @beat-1 — Show a measurable cardinal $\kappa$ is regular, uncountable and a strong limit, hence inaccessible. *Why:* the first use of $\kappa$-completeness of the ultrafilter as a weapon.
**P4** [probe · construct · tags: LOG-T-025, INDUCT] @beat-3 — Using the axiom of choice construct a Bernstein set, and show it has neither the Baire property nor Lebesgue measurability. Say what the constructed set is not, in view of the perfect set theorem for analytic sets. *Why:* the dividing line between definable sets and arbitrary ones.
**P5** [forge · prove · tags: ENCODE, DENSIFY] @beat-5 — On $2^{\mathbb N}$ let $E_0$ relate sequences that differ in finitely many places. Show every $E_0$-invariant set with the Baire property is meager or comeagre, and deduce $E_0$ is not smooth. *Why:* the zero-one law behind every non-classification result.
**P6** [wield · prove · tags: ENCODE] @beat-6 — Let $G$ be a Borel graph on a Polish space in which every vertex has finite degree. Show it has a Borel proper coloring with countably many colors: color $x$ by the least $n$ for which $x\in U_n$ and $U_n$ contains no neighbor of $x$. Use the Lusin-Novikov theorem (a Borel set with countable sections has Borel projection) to see the color classes are Borel. *Why:* the countable coloring from which Borel greedy bounds are cut down.

## Leaves the reader with
- Terms: measurable cardinal, elementary embedding, inner model, projective set, analytic set, determinacy, Borel reducibility, smooth, Borel chromatic number.
- Results: Cantor-Bendixson (rank induction); Gale-Stewart (the winning region argument); measurable implies inaccessible; $E_0$ is not smooth (genericity); Borel determinacy and Solovay's model (statements with ideas).

## Removal test
D-LO loses large cardinals, determinacy and the definable-classification branch. D-GN's Polish group chapter still works, since R-GN-03 reintroduces what it uses. D-CO loses the route into descriptive combinatorics.

## Builder notes
Follow Kanamori for beats 1 and 4, Kechris for 3 and 5, and the cited papers for 6. Check that Muller-Sargsyan is still the best exposition of the two candidate programs, and that the Ultimate-L conjecture is still open. The Todorcevic-Vidnyanszky statement should be restated from the paper, not from memory. Pitfall: Borel determinacy is a theorem of ZFC, but Friedman showed its proof needs uncountably many iterations of the power set; do not present it as a routine induction.

---

---
id: R-LO-04
title: 'Computability, randomness and reverse mathematics'
kind: field
hours: 22
requires: [T12.02, T12.03]
destinations: [D-LO]
moves_used: [ENCODE, RANDOMIZE, TRANSLATE, COMPUTE, BOUND, EXTREMIZE]
cast: [machines, random-walk, integers]
sources: ['Soare, Turing Computability: Theory and Applications, Springer, 2016', 'Downey and Hirschfeldt, Algorithmic Randomness and Complexity, Springer, 2010', 'Simpson, Subsystems of Second Order Arithmetic, 2nd ed., Cambridge University Press and ASL, 2009', 'Hirschfeldt, Slicing the Truth, World Scientific, 2014', 'Patey and Yokoyama, The proof-theoretic strength of Ramsey''s theorem for pairs and two colors, arXiv:1601.00050', 'Monin and Patey, SRT22 does not imply RT22 in omega-models, arXiv:1905.08427', 'Koymans and Pagano, Hilbert''s tenth problem via additive combinatorics, arXiv:2412.01768']
---
# R-LO-04 Computability, randomness and reverse mathematics

## Purpose
T12.02 proved undecidability and incompleteness. This rung asks the refined questions: how much non-computability is there (degrees), what is a random sequence (Martin-Lof), and exactly which axioms does a theorem of ordinary mathematics need (reverse mathematics). It opens the literature on randomness and Ramsey-type theorems, and on undecidability results in number theory.

## Reader arrives knowing
- Turing machines, the halting problem, computably enumerable sets, many-one reductions, Rice's theorem (T12.02).
- The arithmetical hierarchy at the level of statements, and arithmetization (T12.02).
- Ordinals and recursion on them; Zorn's lemma (T12.03).
- Measure and the strong law of large numbers (T06.01, T06.03), used to define tests.
- Ramsey's theorem and the pigeonhole principle (T11.03).

## Narrative arc
- Hook: the digits of a coin-flip sequence look random, yet each digit of $\pi$ is computable. What would it mean for a single infinite sequence to be random, and can that be measured?
- Turn: the same hierarchy that sorts unsolvable problems also sorts random sequences, and the language of subsystems of arithmetic sorts theorems by the non-computability they carry.
- Payoff: two research programs: calibrating Ramsey's theorem for pairs, and undecidability in Diophantine problems.

## Beats
1. [NEW] Turing reducibility and the jump; Post's theorem on the arithmetical hierarchy (L3); Kleene-Post; the Friedberg-Muchnik theorem by the finite-injury priority method (L3). Kernel: satisfy requirements one at a time, and let a higher-priority requirement injure a lower one only finitely often.
2. [NEW] Trees and basis theorems: $\Pi^0_1$ classes, the low basis theorem, Peano-arithmetic degrees and the computable content of Konig's lemma (L2).
3. [NEW] Kolmogorov complexity: plain and prefix-free, invariance, incompressibility counting, non-computability of $C$ (L3). Martin-Lof tests, the universal test, and the Levin-Schnorr theorem characterizing randomness by incompressibility (L2). Chaitin's $\Omega$ (L2).
4. [MOVE:RANDOMIZE] Randomness and computability: the Kucera-Gacs theorem that every set is Turing reducible to some Martin-Lof random sequence (L2); the connection to differentiation and to analysis (statements, L1). Low-for-random and $K$-trivial sets (L1).
5. [NEW] Reverse mathematics: $\mathsf{RCA}_0$, $\mathsf{WKL}_0$, $\mathsf{ACA}_0$, $\mathsf{ATR}_0$, $\Pi^1_1\text{-}\mathsf{CA}_0$; the equivalences with Heine-Borel, Bolzano-Weierstrass and others (L2, with proof of two reversals); $\omega$-models and conservation (L1).
6. [MOVE:TRANSLATE] Ramsey's theorem for pairs: $\mathsf{RT}^2_2$ lies strictly between $\mathsf{RCA}_0$ and $\mathsf{ACA}_0$, and is not equivalent to $\mathsf{WKL}_0$. The Patey-Yokoyama theorem (arXiv:1601.00050): $\mathsf{RT}^2_2$ is $\Pi^0_3$-conservative over $I\Sigma^0_1$, hence finitistically reducible. Monin-Patey (arXiv:1905.08427): the stable version does not imply the full theorem in $\omega$-models (L1, statements and technique names).
7. [MOVE:ENCODE] Undecidability in Diophantine geometry: Hilbert's tenth problem over $\mathbb{Z}$ (recalled from T12.02), Poonen's criterion linking a ring's Hilbert's tenth problem to elliptic curves, and the Koymans-Pagano theorem that it has a negative answer for every infinite ring finitely generated over $\mathbb{Z}$ (arXiv:2412.01768, with the expository account arXiv:2602.04468) (L1).

## Problems
**P1** [forge · construct · tags: LOG-T-021, EXTREMIZE] @beat-1 — Construct computably enumerable sets $A$, $B$ with neither Turing reducible to the other, by finite injury. *Why:* the first priority argument, and the answer to Post's problem for degrees below the halting set.
**P2** [wield · classify · tags: LOG-T-020] @beat-1 — Show that $\mathrm{Fin}=\{e:W_e\text{ finite}\}$ is in $\Sigma^0_2$ and $\mathrm{Tot}=\{e:\varphi_e\text{ total}\}$ is in $\Pi^0_2$; prove the first is not in $\Pi^0_2$. *Why:* places index sets in the hierarchy by quantifier counting.
**P3** [forge · prove · tags: LOG-T-017, BOUND] @beat-3 — Prove that plain complexity $C$ is not computable, and that no unbounded computable $g$ satisfies $g\le C$. *Why:* the Berry paradox as a proof; the fixed-point style of T12.02 applied to randomness.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — Show that the set of non-Martin-Lof random sequences has measure zero, and no computable sequence is Martin-Lof random. *Why:* the minimal sanity check of a definition of randomness.
**P5** [wield · prove · tags: TRANSLATE] @beat-5 — Over $\mathsf{RCA}_0$ prove that the monotone convergence theorem implies arithmetical comprehension: given an injection $f$, form a bounded monotone sequence of reals whose limit encodes the range of $f$. *Why:* a typical reversal; the encoding is the point.
**P6** [probe · explain · tags: COMPUTE] @beat-6 — A theorem that is $\Pi^0_2$-conservative over $I\Sigma^0_1$ proves totality of no function beyond the primitive recursive. Say why this makes $\mathsf{RT}^2_2$ harmless for practical computation though not computable-theoretically trivial. *Why:* what "finitistic reduction" claims, and what it does not.
**P7** [connect · prove · tags: ENCODE] @beat-7 — Let $R$ be a ring containing $\mathbb{Z}$ in which $\mathbb{Z}$ has a Diophantine definition. Show Hilbert's tenth problem for $R$ is undecidable. *Why:* the reduction behind Poonen's criterion, reduced to a clean lemma.

## Leaves the reader with
- Terms: Turing degree, jump, priority argument, $\Pi^0_1$ class, Kolmogorov complexity, Martin-Lof random, $K$-trivial, subsystem of second-order arithmetic, $\omega$-model, conservation, Ramsey's theorem for pairs.
- Results: Friedberg-Muchnik (finite injury); non-computability of $C$ (Berry); Levin-Schnorr (statement); the Big Five (statements and two reversals); Patey-Yokoyama and Monin-Patey (statements).

## Removal test
D-LO loses computability beyond T12.02 and the whole reverse-mathematics and randomness literature. D-CS loses the formal side of undecidability. D-NTA and D-NTB lose the logical context for Diophantine undecidability.

## Builder notes
Follow Soare for beat 1, Downey-Hirschfeldt for 3 and 4, Simpson and Hirschfeldt for 5 and 6. Open the three recent papers and restate their theorems from the abstracts. Check whether the Koymans-Pagano paper has appeared in a journal. Pitfall: the Kucera-Gacs theorem is about being computable from a random, not being random; state it exactly.

---

---
id: R-LO-05
title: 'Proof theory, type theory and formalization'
kind: field
hours: 22
requires: [T12.02, T12.04]
destinations: [D-LO]
moves_used: [TRANSLATE, ENCODE, COMPUTE, INDUCT, FIX, TRANSFER]
cast: [machines, integers, circle]
sources: ['Troelstra and Schwichtenberg, Basic Proof Theory, 2nd ed., Cambridge University Press, 2000', 'Girard, Lafont and Taylor, Proofs and Types, Cambridge University Press, 1989', 'The Univalent Foundations Program, Homotopy Type Theory: Univalent Foundations of Mathematics, Institute for Advanced Study, 2013', 'Avigad, Mathematics and the formal turn, arXiv:2311.00007', 'Avigad, de Moura, Kong and Ullrich, Theorem Proving in Lean 4, online at lean-lang.org', 'Avigad and Massot, Mathematics in Lean, online at leanprover-community.github.io', 'Hubert et al., Olympiad-level formal mathematical reasoning with reinforcement learning, Nature, 2025']
---
# R-LO-05 Proof theory, type theory and formalization

## Purpose
A proof is a mathematical object. This rung studies proofs as trees (proof theory), as programs (type theory) and as files checked by a machine (formalization). The reader can then read ordinal analyses, use dependent types, write short Lean proofs, and judge what a verified theorem does and does not establish.

## Reader arrives knowing
- Formal proofs, soundness, completeness and the Godel theorems (T12.01, T12.02).
- Natural deduction, cut elimination at the level of an idea, the Curry-Howard slogan, and a first formalization in Lean (T12.04, L1-L2).
- Ordinals and transfinite induction (T12.03).
- Categories, functors and the language of adjoints (T05.13), used only in the last beats.

## Narrative arc
- Hook: Gentzen proved arithmetic consistent, which Godel said no formal system could do from within, by climbing to a bigger ordinal. How does one measure consistency by an ordinal?
- Turn: normalizing a proof is evaluating a program. Once proofs are programs, a machine can check them, and mathematics acquires a verified kernel.
- Payoff: a class of recent events: large formalizations (Liquid Tensor, the polynomial Freiman-Ruzsa conjecture), and machine-generated formal proofs, with the question of what trust means.

## Beats
1. [NEW] Sequent calculus; cut elimination for classical and intuitionistic logic (L3 for the propositional case, L2 for first order); subformula property; consequences: consistency, decidability of propositional logic, Herbrand's theorem (L2). Kernel: permute each cut upward until it hits an axiom or a principal formula, and induct on rank and degree.
2. [MOVE:INDUCT] Ordinal analysis: Gentzen's consistency proof of Peano arithmetic by transfinite induction to $\varepsilon_0$ (L2). Provably total functions and the fast-growing hierarchy; Goodstein's theorem true but not provable in PA (L2); Paris-Harrington (L1). Proof-theoretic ordinals of the systems of R-LO-04.
3. [NEW] Simply typed lambda calculus, normalization by reducibility candidates (L3), and System F (L2). The Curry-Howard-Lambek correspondence (L2): proofs as programs, propositions as types, implication as function type.
4. [MOVE:TRANSLATE] Dependent type theory: $\Pi$, $\Sigma$, identity types, universes, inductive types; the Calculus of Inductive Constructions as the logic of Lean and Rocq; how its consistency strength is compared with set theory (L2).
5. [NEW] Homotopy type theory: identity types as paths, univalence, the circle as a higher inductive type and $\pi_1(S^1)\simeq\mathbb Z$ proved inside type theory (L1-L2). Cubical type theory (L1). The link with $\infty$-categories belongs to S12.
6. [MOVE:COMPUTE] Practice: a project in Lean 4 with mathlib: structures, tactics, `simp`, `rw`, `omega`, `linarith`, `ring`, blueprint workflows. Case studies: the Liquid Tensor Experiment (completed 14 July 2022, led by Commelin, with Topaz and others), the formalization of the polynomial Freiman-Ruzsa conjecture in 2023, and the Fermat's Last Theorem formalization project (L2).
7. [NEW] Machines and proofs: automated provers, SMT and SAT with certificates; AlphaProof, a reinforcement-learning system producing formal Lean proofs, which with AlphaGeometry 2 reached silver-medal level at the 2024 International Mathematical Olympiad (Hubert et al., Nature 2025) (L1). What "verified" covers: the kernel, the axioms, and fidelity of the statement; the report of a complete Lean proof of Fermat's Last Theorem produced by AI agents in 2026 and its caveats (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-029] @beat-1 — From the subformula property of cut-free derivations, show that the empty sequent has no derivation, so propositional sequent calculus is consistent and decidable. *Why:* the first consequence of cut elimination and its use.
**P2** [wield · construct · tags: LOG-P-022] @beat-1 — Derive $\vdash(A\to B)\to(\neg B\to\neg A)$ in the intuitionistic sequent calculus. Show by the subformula property that $\neg\neg A\to A$, for an atom $A$, has no cut-free derivation. *Why:* proof search as an argument for non-derivability.
**P3** [wield · compute · tags: INDUCT, COMPUTE] @beat-2 — Compute the Goodstein sequence starting at 3 until it reaches 0, writing each term in hereditary base notation, and attach the decreasing sequence of ordinals below $\omega^\omega$. *Why:* seeing the ordinal argument in a case small enough to carry out.
**P4** [forge · prove · tags: FIX] @beat-3 — Show that $\lambda x.xx$ has no simple type, and so the looping term $(\lambda x.xx)(\lambda x.xx)$ is untypable. Prove that every simply typed term normalizes using reducibility predicates defined by induction on types. *Why:* the template of every normalization proof.
**P5** [wield · construct · tags: TRANSLATE] @beat-6 — Prove $\sum_{i=0}^n i=n(n+1)/2$ in Lean 4 by induction (or in type-theoretic notation), then identify which function (the recursor) the proof term denotes. *Why:* the Curry-Howard slogan run on a concrete proof.
**P6** [probe · critique · tags: ENCODE] @beat-7 — A student defines `IsPrime n := forall d, d ∣ n -> d = n` and proves a theorem about primes. Find what this definition actually defines and show the theorem is vacuous. Say what check would have caught it. *Why:* a formal proof is only as good as its statements.

## Leaves the reader with
- Terms: sequent, cut, subformula property, ordinal analysis, proof-theoretic ordinal, lambda term, simple type, normalization, dependent type, inductive type, univalence, kernel, tactic, mathlib.
- Results: cut elimination (induction on rank and degree); Gentzen's consistency proof (idea); Goodstein's theorem and its unprovability in PA (idea); strong normalization for simple types.

## Removal test
D-LO loses proof theory, type theory and the formal-verification frontier. D-CT, if its writer adopts this rung, loses the type-theoretic side of categorical logic.

## Builder notes
Follow Troelstra-Schwichtenberg for beats 1 and 2, Girard for 3, the HoTT book for 5, and the Lean documentation for 6. For beat 7, open the Nature paper and the Anthropic page on Fermat's Last Theorem at build time; the latter is a company report whose figures (13 million lines, 11 days) came from one source, so restate it as reported and state the caveats found there. Check the status of Buzzard's own Fermat project. Pitfall: do not promise the reader Lean fluency in 22 hours; promise a first project.

---

---
id: D-GN
title: 'General topology'
arxiv: math.GN
msc: ['54', '22A', '37B']
ladder: [R-LO-02, R-GN-01, R-GN-02, R-GN-03, F1, F2]
optional: [S31, S19]
hours: 150
as_of: '2026-12'
---
# D-GN General topology

## Scope
General topology studies the shapes that survive when only "nearness" is kept. Modern research divides into three living streams. Set-theoretic topology asks which spaces exist, and finds that the answer depends on the axioms: cardinal invariants, Souslin lines, S and L spaces, Efimov spaces, the Cech-Stone remainder of the integers. Continuum theory and dimension theory study compact connected metric spaces and their maps: the pseudo-arc, solenoids, inverse limits, dimension of wild spaces. Topological groups and topological dynamics study groups of symmetries with a topology, from Hilbert's fifth problem to automorphism groups of countable structures and their universal flows.

Neighbors: logic (D-LO, which supplies forcing and descriptive set theory), dynamical systems (D-DS, for dynamics on continua), group theory (D-GR) and geometric topology (D-GT, where wild embeddings and shape live), operator algebras (D-OA, for amenability) and functional analysis (D-FA).

The ladder uses no shared rungs; its set-theory rung is R-LO-02, shared with D-LO. A reader who skipped parts of the trunk needs T07.07 (topological spaces), T07.08 (the fundamental group), T04.03, T08.04 (Lie groups), T09.10 (dynamics) and T12.03 (set theory).

## The ladder
1. **R-LO-02 Forcing and independence** (24 h). Why: every independence result in set-theoretic topology uses it. Needs T12.03. The rest of D-LO is not needed.
2. **R-GN-01 Set-theoretic topology and cardinal invariants** (22 h). Why: cardinal functions, $\beta\mathbb{N}$, S and L spaces, forcing axioms in topology, Efimov's problem. Needs T07.07, R-LO-02.
3. **R-GN-02 Continua and dimension theory** (22 h). Why: inverse limits, the pseudo-arc, classification of homogeneous plane continua, dimension theory. Needs T07.07, T07.08. This rung is independent of R-LO-02 and R-GN-01, so a reader aiming at continua only can skip the first two.
4. **R-GN-03 Topological groups and topological dynamics** (24 h). Why: Polish groups, Ellis semigroups, universal minimal flows, the Ramsey-dynamics correspondence. Needs T08.04, T09.10, R-GN-01.
5. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S31 (ergodic theory and homogeneous dynamics) deepens the dynamics side; S19 (geometric group theory) places Polish groups next to discrete ones.

## Frontier seed
Everything below was opened on 2026-12 unless marked [unverified] or [from memory].

### Landmark results
- **Homogeneous plane continua.** Hoehn and Oversteegen: every non-degenerate homogeneous plane continuum is a circle, a pseudo-arc or a circle of pseudo-arcs; the key is that the pseudo-arc is exactly the hereditarily indecomposable continuum of span zero (arXiv:1409.6324; Acta Mathematica 2016 [journal details unverified]). Companion: the arc and the pseudo-arc are the only hereditarily equivalent plane continua (arXiv:1812.08846).
- **Homogeneity beyond the plane.** Boronski, Prier, Smith and Sturm show continuously homogeneous hereditarily indecomposable continua are tree-like, partially answering a question of Lewis (arXiv:2606.25563, June 2026).
- **Plane embeddings of arc-like continua.** Ammerlaan, Anusic and Hoehn answer the 1972 Nadler-Quinn question: in any arc-like continuum, every point is accessible in some plane embedding (arXiv:2407.09677).
- **The Barge entropy conjecture.** Boronski, Cinc and Oprocha prove that every value in $[0,\infty]$ occurs as the entropy of a pseudo-arc homeomorphism (arXiv:2105.11133).
- **Fixed points.** Minc constructed a hereditarily indecomposable tree-like continuum without the fixed point property, answering Knaster and Bellamy (arXiv:math/9806092).
- **An L space in ZFC.** Moore: a non-separable hereditarily Lindelof regular space exists (J. Amer. Math. Soc. 19 (2006); arXiv:math/0501524).
- **Moore-Mrowka and CH.** Dow and Eisworth: CH is consistent with every compact Hausdorff space of countable tightness being sequential (arXiv:1409.0579).
- **Efimov spaces.** Dow: consistently a compact space with character below the splitting number contains no nontrivial convergent sequence, so is an Efimov space (arXiv:2012.02758).
- **Dynamics and Ramsey theory.** Kechris, Pestov and Todorcevic connected extreme amenability of automorphism groups with the Ramsey property (arXiv:math/0305241; Geom. Funct. Anal. 2005). Ben Yaacov, Melleray and Tsankov: a metrizable universal minimal flow of a Polish group has a comeagre orbit (arXiv:1602.01068). Balko, Chodounsky, Dobrinen, Hubicka, Konecny, Vena and Zucker: exact big Ramsey degrees for finitely constrained binary free amalgamation classes (arXiv:2110.08409). Survey of Nesetril's program: Hubicka and Konecny (arXiv:2501.17293).
- **Hilbert-Smith.** Pardon: every locally compact group acting faithfully on a connected 3-manifold is a Lie group (arXiv:1112.2324; J. Amer. Math. Soc. 26 (2013)).

### Active programs and open problems
- Efimov's problem in ZFC: does every infinite compact Hausdorff space contain a nontrivial convergent sequence or a copy of $\beta\mathbb{N}$? [from memory].
- Whether every non-separating plane continuum has the fixed point property [from memory]; see the continuum theory problems collected by Pearl (arXiv:math/0312456).
- Lewis's question on whether continuously homogeneous continua of this type are homogeneous; partly answered by the 2026 paper above.
- The Hilbert-Smith conjecture in dimension at least 4 [from memory].
- Nesetril's classification of Ramsey classes, and which Polish groups have metrizable universal minimal flows (Hubicka-Konecny survey).
- Cohomological dimension: Dranishnikov's 1988 answer to Alexandroff's problem and its descendants [unverified here].
- The extensive problem lists in Pearl's *Problems from Topology Proceedings* (arXiv:math/0312456), updated with solution status.

### On-ramps
Engelking, *General Topology* (Heldermann 1989); Juhasz, *Cardinal Functions in Topology: Ten Years Later* (1980); Todorcevic, *Partition Problems in Topology* (AMS 1989); Nadler, *Continuum Theory* (Dekker 1992); Hurewicz and Wallman, *Dimension Theory* (Princeton 1941); Engelking, *Theory of Dimensions, Finite and Infinite* (Heldermann 1995); Kechris, *Classical Descriptive Set Theory* (Springer 1995); Pestov, *Dynamics of Infinite-dimensional Groups* (AMS 2006); Arhangelskii and Tkachenko, *Topological Groups and Related Structures* (2008); Tao, *Hilbert's Fifth Problem and Related Topics* (AMS 2014).

### Where the field talks
arXiv math.GN with cross-lists to math.LO, math.DS and math.GT; journals *Topology and its Applications*, *Topology Proceedings*, *Fundamenta Mathematicae*, *Houston Journal of Mathematics*; recurring meetings: Toposym in Prague, the Spring Topology and Dynamics Conference in the United States, the SETTOP conferences on set theory and general topology, and the Summer Conference on Topology and Its Applications [meeting series from memory]. Problems: Pearl's compilation; the continuum theory problem pages.

## F1 Frontier map: instructions for this field
Search arXiv math.GN for the last 24 months, with cross-lists to math.LO and math.DS. Check each seed item. Pay special attention to: Efimov's problem and the Cech-Stone remainder (search authors Dow and Hart), the continuum theory threads (Hoehn, Oversteegen, Boronski, Anusic), the Ramsey-dynamics literature (Zucker, Dobrinen, Hubicka and coauthors), and any recent progress on the Hilbert-Smith conjecture. Select six to ten threads covering all three streams. Open every paper. Tie each technique to a rung or say it lies beyond (for example, the proof of Moore's theorem uses oscillations of coherent sequences, which R-GN-01 only states). Date the unit.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, refresh at build time:
- Hoehn and Oversteegen, *A complete classification of hereditarily equivalent plane continua* (arXiv:1812.08846): short; reproduce the main step from R-GN-02's tools.
- Kechris, Pestov and Todorcevic (arXiv:math/0305241): reproduce the equivalence of extreme amenability and the Ramsey property for one concrete class, and recompute the universal minimal flow of $S_\infty$.
- Moore, *A solution to the L space problem* (arXiv:math/0501524): an ambitious choice; reproduce the coherent-sequence lemma and as much of the construction as possible.
- Ben Yaacov, Melleray and Tsankov (arXiv:1602.01068): reproduce the comeagre orbit theorem for an example, using R-GN-03.

Starter questions (search before claiming novelty):
- For the class of finite linear orders with a unary predicate, decide whether the automorphism group of the Fraisse limit is extremely amenable and compute its universal minimal flow. Known type of exercise.
- For inverse limits of $[0,1]$ under tent maps with slopes between 1 and 2, decide which are indecomposable. Partly known [from memory: work of Barge and Martin]; check the literature.
- Compute the cardinal functions of the double arrow space and the Alexandroff duplicate of $2^{\omega}$, and place each in the S-and-L space picture. Computation.
- Which of the examples of R-GN-01 are Efimov spaces in a model of your choosing? Possibly open; start with the cited papers.

## Honest notes
- The ladder is 150 hours, below the 200 to 300 estimate, because it relies on the trunk's topology and set theory; it stops before the heavy forcing of Efimov-space and Dowker-space constructions, hyperspaces, shape theory, generalized metric spaces, the full theory of cardinal invariants (pcf theory), and asymptotic dimension. For asymptotic dimension, use D-GR's geometric group theory rung S19.
- Field rungs follow the skeleton's topics (set-theoretic topology, continua and dimension, topological groups and dynamics). Descriptive set theory proper is not in this ladder; R-GN-03 reintroduces the Polish-space facts it needs. Fraisse limits and Ramsey classes are not taught in the trunk; R-GN-03 includes a short introduction (a trunk gap noted in the batch notes).
- Not opened: the journal page for Hoehn-Oversteegen (only arXiv was read), the proofs of Moore's and Dow-Eisworth's results, and the status of Efimov's problem in ZFC and of the fixed point problem for plane continua; these rest on memory.

---

---
id: R-GN-01
title: 'Set-theoretic topology and cardinal invariants'
kind: field
hours: 22
requires: [T07.07, R-LO-02]
destinations: [D-GN]
moves_used: [COMPACTIFY, BOUND, EXTEND, DENSIFY, OBSTRUCT, ENCODE]
cast: [cantor-set, monsters, integers]
sources: ['Engelking, General Topology, Heldermann, 1989', 'Juhasz, Cardinal Functions in Topology: Ten Years Later, Mathematical Center Tracts 123, 1980', 'Hodel, Cardinal functions I, in Handbook of Set-Theoretic Topology, North-Holland, 1984', 'Todorcevic, Partition Problems in Topology, American Mathematical Society, 1989', 'Moore, A solution to the L space problem, J. Amer. Math. Soc. 19 (2006), arXiv:math/0501524', 'Dow and Eisworth, CH and the Moore-Mrowka problem, arXiv:1409.0579', 'Dow, An Efimov space with character less than s, arXiv:2012.02758', 'Pearl, Problems from Topology Proceedings, arXiv:math/0312456']
---
# R-GN-01 Set-theoretic topology and cardinal invariants

## Purpose
General topology asks questions whose answers depend on the axioms: does a space of a given kind exist? This rung teaches the toolkit of cardinal functions, the Cech-Stone compactification and $\beta\mathbb{N}$, and the forcing-flavored constructions that settle such questions. The reader leaves able to read the problem lists and recent papers in set-theoretic topology.

## Reader arrives knowing
- Topological spaces, bases, product and quotient topologies, Hausdorff and compact spaces, Tychonoff's theorem, Urysohn and Tietze (T07.07).
- The Cantor set, the one-point compactification and Baire category (T04.03, T07.07).
- Forcing, Cohen reals, Martin's Axiom, Souslin trees and cardinal characteristics (R-LO-02).
- Ultrafilters, as a Zorn's lemma application (T12.03).

## Narrative arc
- Hook: is there an uncountable space in which every subspace is separable but not every open cover has a countable subcover? Under CH yes; under PFA no; and in the mirror-image question a counterexample exists in ZFC.
- Turn: cardinal functions measure topological size; forcing axioms turn consistent configurations into theorems.
- Payoff: Efimov's problem on compact spaces without convergent sequences, and the Moore-Mrowka problem on countable tightness, both live research.

## Beats
1. [NEW] Cardinal functions: weight, density, Lindelof degree, cellularity, character, tightness, pseudocharacter. The Hewitt-Marczewski-Pondiczery theorem: a product of at most $2^\kappa$ spaces of density at most $\kappa$ has density at most $\kappa$ (L3). Arhangel'skii's theorem $|X|\le 2^{\chi(X)L(X)}$ for Hausdorff $X$, proved by an elementary submodel closing-off (L3 for compact first-countable spaces, L2 in general). Kernel: a countable base at each point plus the Lindelof property let a closing-off argument of length $\omega_1$ build a set of size at most $2^{\chi(X)L(X)}$ that is closed and contains every point.
2. [MOVE:COMPACTIFY] The Cech-Stone compactification $\beta X$ by ultrafilters and by maximal ideals of $C_b(X)$; $\beta\mathbb{N}$ and the remainder $\mathbb{N}^*$; $|\beta\mathbb{N}|=2^{\mathfrak c}$; $\beta\mathbb{N}$ has no nontrivial convergent sequence (L3). Under CH, Parovicenko's theorem characterizes $\mathbb{N}^*$, which then has $2^{\mathfrak c}$ autohomeomorphisms; under the Open Coloring Axiom all of them are trivial (Shelah-Steprans, Velickovic) (L1) [from memory].
3. [NEW] S spaces, L spaces and the Souslin line. A Souslin line gives a ccc non-separable linearly ordered space (L2). S spaces exist under CH, and none exist under PFA (Todorcevic) (L1) [from memory]. Moore proved in ZFC that an L space exists (arXiv:math/0501524), by analyzing oscillations of coherent sequences (L1: the idea only).
4. [MOVE:DENSIFY] Forcing axioms in topology: under $\mathrm{MA}_{\aleph_1}$ the product of ccc spaces is ccc (L2); under PFA every compact Hausdorff space of countable tightness is sequential (the Moore-Mrowka problem; Balogh, Todorcevic; statement and idea) [from memory]. Dow and Eisworth show this assertion is also consistent with CH (arXiv:1409.0579) (L1). Kernel: a forcing axiom lets one pick a point in a countable intersection of dense sets arising from the space.
5. [NEW] Efimov's problem: must an infinite compact Hausdorff space contain a nontrivial convergent sequence or a copy of $\beta\mathbb{N}$? Consistent counterexamples (Efimov spaces) exist under CH and other hypotheses; Dow constructed one from a model where the character is below the splitting number $\mathfrak s$ (arXiv:2012.02758) (L1). A ZFC solution is open [from memory].
6. [MOVE:OBSTRUCT] Where ZFC stops: the Sorgenfrey line, Jones's lemma (a separable normal space has no closed discrete set of size $2^{\aleph_0}$), and the non-normality of the Sorgenfrey plane, using Baire category and cardinality (L3). A map of ZFC theorems versus independent statements in the unit; the problem lists of Pearl as the reading list for the rest.

## Problems
**P1** [forge · prove · tags: TOP-T-003, LOG-T-026] @beat-1 — Prove that a first-countable compact Hausdorff space has at most $2^{\aleph_0}$ points, by recursion of length $\omega_1$. *Why:* the simplest case of Arhangel'skii's theorem, and the first closing-off argument in topology.
**P2** [forge · prove · tags: TOP-T-007] @beat-1 — Prove the Hewitt-Marczewski-Pondiczery theorem for $2^{\mathfrak c}$: it has a countable dense set. Conclude $\mathbb{R}^{\mathfrak c}$ is separable, but $2^{\kappa}$ is not for $\kappa>\mathfrak c$: a countable set of functions would give two coordinates that agree on it. *Why:* a surprise about products, and the cardinal-arithmetic bridge from R-LO-02.
**P3** [forge · prove · tags: TOP-T-007, COMPACTIFY] @beat-2 — Show that points of $\beta\mathbb{N}$ correspond to ultrafilters on $\mathbb{N}$, and that no sequence of distinct points of $\mathbb{N}^*$ converges. *Why:* the basic structure of $\beta\mathbb{N}$ and the first obstruction used in Efimov's problem.
**P4** [probe · counterexample · tags: TOP-T-005, BOUND] @beat-6 — Show the Sorgenfrey line is Lindelof, separable and first countable, and that the Sorgenfrey plane is not normal. Use the antidiagonal and the fact that $|\mathbb{R}|=2^{\aleph_0}<2^{2^{\aleph_0}}$. *Why:* the standard example that the product of normal spaces need not be normal.
**P5** [probe · classify · tags: TOP-T-004] @beat-3 — Classify each statement as a ZFC theorem, ZFC-refutable, or independent of ZFC, naming a model where relevant: (a) $|\beta\mathbb N|=2^{\mathfrak c}$; (b) $\beta\mathbb{N}$ has no nontrivial convergent sequence; (c) every countably tight compact Hausdorff space is sequential; (d) there is an L space; (e) there is an S space. *Why:* the habit of asking what the axioms decide.
**P6** [wield · compute · tags: TOP-T-004] @beat-1 — For the Cantor cube $2^{\omega_1}$ and the ordinal $\omega_1+1$ compute weight, density, Lindelof degree, cellularity, character and tightness, and say which of these functions never increase under passing to closed subspaces. *Why:* reading a table of cardinal functions on test spaces.

## Leaves the reader with
- Terms: cardinal function, weight, density, cellularity, tightness, character, $\beta X$, remainder, S space, L space, Efimov space, sequential space, Souslin line.
- Results: Hewitt-Marczewski-Pondiczery (counting a dense set); Arhangel'skii's cardinality bound (closing off); $\beta\mathbb{N}$ has no nontrivial convergent sequences; Jones's lemma (cardinality); existence of an L space in ZFC (statement).

## Removal test
D-GN loses its independence results and the language of cardinal invariants; later rungs, including the Cech-Stone remainder in R-GN-03, cannot be read.

## Builder notes
Follow Engelking and Juhasz for beat 1, Walker or Engelking for beat 2, Todorcevic and Pearl for beats 3 to 6; read Moore, Dow-Eisworth and Dow directly for their statements. Check whether Efimov's problem is still open in ZFC and whether a PFA-versus-CH picture for Moore-Mrowka has changed. Pitfall: "compact" in the trunk does not include Hausdorff; say "compact Hausdorff" whenever it is meant.

---

---
id: R-GN-02
title: 'Continua and dimension theory'
kind: field
hours: 22
requires: [T07.07, T07.08]
destinations: [D-GN]
moves_used: [COMPACTIFY, CHARACTERIZE, OBSTRUCT, DEFORM, EXTREMIZE, APPROXIMATE]
cast: [circle, cantor-set, monsters, padics]
sources: ['Nadler, Continuum Theory: An Introduction, Marcel Dekker, 1992', 'Hurewicz and Wallman, Dimension Theory, Princeton University Press, 1941', 'Engelking, Theory of Dimensions, Finite and Infinite, Heldermann, 1995', 'Hoehn and Oversteegen, A complete classification of homogeneous plane continua, arXiv:1409.6324', 'Hoehn and Oversteegen, A complete classification of hereditarily equivalent plane continua, arXiv:1812.08846', 'Boronski, Cinc and Oprocha, Beyond 0 and infinity: a solution to the Barge entropy conjecture, arXiv:2105.11133', 'Ammerlaan, Anusic and Hoehn, The Nadler-Quinn problem on accessible points of arc-like continua, arXiv:2407.09677', 'Pearl, Problems from Topology Proceedings, arXiv:math/0312456']
---
# R-GN-02 Continua and dimension theory

## Purpose
A continuum is a compact connected metric space. Continuum theory studies their shapes: arcs, circles, the pseudo-arc, solenoids. Dimension theory asks what dimension means for a wild space. The reader leaves able to work with inverse limits and chain covers, to state the classification of homogeneous plane continua, and to read current papers on continua and their maps.

## Reader arrives knowing
- Compactness, connectedness, product and quotient topologies, Baire category (T07.07, T04.03).
- The fundamental group and covering maps; the Brouwer fixed point theorem proved by no-retraction (T07.03, T07.08).
- The Cantor set as $\{0,1\}^{\mathbb{N}}$ and as $\mathbb{Z}_2$ (cast, T04.03).
- Inverse limits as first seen in the $p$-adic integers and the Cantor set (T04.02, cast).

## Narrative arc
- Hook: draw a continuum that has no arcs in it, no subcontinuum that decomposes, and looks the same at every point. It exists and it is unique: the pseudo-arc.
- Turn: generic constructions by Baire category and crooked chain covers produce it; characterization theorems say what makes it special.
- Payoff: a complete classification of homogeneous plane continua, and the current problems on maps and embeddings of arc-like continua.

## Beats
1. [NEW] Continua: arc, circle, the closed topologist's sine curve, the Knaster continuum. Composants; decomposable and indecomposable continua; an indecomposable continuum has uncountably many pairwise disjoint dense composants (L3 with Baire category). Kernel: each composant is a countable union of nowhere dense proper subcontinua, so by Baire countably many composants cannot fill the continuum.
2. [MOVE:COMPACTIFY] Inverse limits $\varprojlim(X_n,f_n)$ of compacta; the dyadic solenoid as a limit of circles under doubling; arc-like continua as limits of arcs, and the Knaster continuum as the limit of the tent map (L3 on the construction). Chain covers and the notion of a chainable continuum.
3. [MOVE:CHARACTERIZE] The pseudo-arc: hereditarily indecomposable chainable continuum; its existence by a Baire category argument in the space of crooked maps (L2); Bing's theorems that it is homogeneous and unique among hereditarily indecomposable chainable continua (L1-L2) [from memory]. Hoehn-Oversteegen: a non-degenerate homogeneous plane continuum is the circle, the pseudo-arc or the circle of pseudo-arcs (arXiv:1409.6324); the proof goes through the characterization "hereditarily indecomposable with span zero" (L1). The companion result that the arc and the pseudo-arc are the only hereditarily equivalent plane continua (arXiv:1812.08846).
4. [NEW] Dimension: small inductive, large inductive and covering dimension; coincidence for separable metric spaces (L2); the Lebesgue covering theorem $\dim[0,1]^n=n$ via Sperner or Brouwer (L3); Brouwer's characterization of the Cantor set as the compact perfect zero-dimensional metric space (L3); embedding of separable metric $n$-spaces in $\mathbb{R}^{2n+1}$ by genericity (L2).
5. [RETURN:brouwer] Fixed points: the fixed point property for the arc and disc; failure for circle-like continua; a hereditarily indecomposable tree-like continuum without the fixed point property (Minc, arXiv:math/9806092) (L1); whether every non-separating plane continuum has it is a long-standing problem [from memory]. Kernel: Brouwer's theorem is the case of the disc, and the Lebesgue covering lemma is its combinatorial form.
6. [NEW] Cohomological dimension and Cech cohomology: Alexandroff's theorem characterizing $\dim X\le n$ by extension of maps to $S^n$ (L2); cohomological dimension and Alexandroff's problem about infinite-dimensional compacta of finite cohomological dimension, solved by Dranishnikov in 1988 [unverified here]. Shape theory as the homotopy theory of wild compacta (L1).
7. [MOVE:DEFORM] Maps of continua: Barge's entropy conjecture, proved by Boronski, Cinc and Oprocha: for every $r\in[0,\infty]$ some homeomorphism of the pseudo-arc has entropy $r$ (arXiv:2105.11133) (L1). The Nadler-Quinn problem: Ammerlaan, Anusic and Hoehn show every point of an arc-like continuum is accessible in some plane embedding (arXiv:2407.09677) (L1).

## Problems
**P1** [discover · counterexample · tags: TOP-T-005] @beat-1 — Show the closed topologist's sine curve is a continuum that is not path connected and not locally connected, and find all its subcontinua. *Why:* creates the need for composants and for notions beyond path connectivity.
**P2** [forge · prove · tags: TOP-T-003] @beat-1 — In an indecomposable continuum prove that each composant is dense and that distinct composants are disjoint; use Baire to show there are uncountably many. *Why:* the structure theorem every later example is checked against.
**P3** [wield · construct · tags: COMPACTIFY] @beat-2 — Construct the dyadic solenoid as $\varprojlim(S^1,z\mapsto z^2)$ and as $(\mathbb{R}\times\mathbb{Z}_2)/\{(n,-n)\}$. Show it is a compact connected abelian group that is not path connected. *Why:* the cast's circle and 2-adic integers meet in the first nontrivial inverse limit.
**P4** [forge · prove · tags: TOP-T-013, EXTREMIZE] @beat-4 — Prove $\dim[0,1]^2\ge2$ from Brouwer's fixed point theorem: show any fine open cover of the square has a point lying in three members. *Why:* the keystone returns as the proof that the plane is not one-dimensional.
**P5** [forge · prove · tags: CHARACTERIZE, TOP-T-006] @beat-4 — Prove that a nonempty compact metric space that is perfect and has a base of clopen sets is homeomorphic to the Cantor set. *Why:* a characterization that makes the Cantor set a universal zero-dimensional object.
**P6** [probe · explain · tags: OBSTRUCT] @beat-3 — Show the arc is not homogeneous and, using planarity, explain why the torus is not on the Hoehn-Oversteegen list although it is homogeneous. *Why:* seeing what each word of the classification theorem excludes.

## Leaves the reader with
- Terms: continuum, composant, indecomposable, hereditarily indecomposable, inverse limit, chainable, arc-like, tree-like, pseudo-arc, solenoid, span, covering dimension, cohomological dimension, accessible point.
- Results: composants of an indecomposable continuum (Baire); the Lebesgue covering theorem (Brouwer); Brouwer's characterization of the Cantor set (back-and-forth on clopen partitions); the Hoehn-Oversteegen classification (statement and strategy).

## Removal test
D-GN loses continuum theory, its classification theorems and its current problems; D-DS loses the pseudo-arc and solenoids as dynamical examples; D-AT loses shape-theoretic examples.

## Builder notes
Follow Nadler for beats 1 to 3, Hurewicz-Wallman and Engelking for beats 4 and 6, and the cited papers for 3, 5 and 7. Check Pearl's problem list for the status of the fixed point problem for non-separating plane continua and of Lewis's question. Pitfall: hereditarily indecomposable, indecomposable and "decomposable but not locally connected" are easily confused; draw the examples.

---

---
id: R-GN-03
title: 'Topological groups and topological dynamics'
kind: field
hours: 24
requires: [T07.07, T08.04, T09.10, R-GN-01]
destinations: [D-GN]
moves_used: [SYMMETRIZE, COMPACTIFY, FIX, DENSIFY, CHARACTERIZE, ENCODE]
cast: [cantor-set, padics, graphs, maps-of-circle]
sources: ['Arhangelskii and Tkachenko, Topological Groups and Related Structures, Atlantis Press and World Scientific, 2008', 'Kechris, Classical Descriptive Set Theory, Springer GTM 156, 1995, chapter 9', 'Pestov, Dynamics of Infinite-dimensional Groups: The Ramsey-Dvoretzky-Milman Phenomenon, AMS University Lecture Series 40, 2006', 'Kechris, Pestov and Todorcevic, Fraisse limits, Ramsey theory, and topological dynamics of automorphism groups, Geom. Funct. Anal. 15 (2005), arXiv:math/0305241', 'Ben Yaacov, Melleray and Tsankov, Metrizable universal minimal flows of Polish groups have a comeagre orbit, arXiv:1602.01068', 'Pardon, The Hilbert-Smith conjecture for three-manifolds, arXiv:1112.2324', 'Hubicka and Konecny, Twenty years of Nesetril''s classification programme of Ramsey classes, arXiv:2501.17293']
---
# R-GN-03 Topological groups and topological dynamics

## Purpose
A topological group is a space with a compatible group law; the large ones (automorphism groups of countable structures, homeomorphism groups) are Polish groups, and their actions on compact spaces form topological dynamics. The reader learns the Baire category technique for Polish groups, the Ellis semigroup of a flow, extreme amenability, and the Kechris-Pestov-Todorcevic bridge to Ramsey theory.

## Reader arrives knowing
- Topological groups as first met: $\mathbb{Z}_p$, the circle, $SL_2(\mathbb{R})$, Lie groups and the matrix exponential (T07.07, T08.04, cast).
- Metric spaces, completeness, Baire category, the Cech-Stone compactification and ultrafilters (R-GN-01).
- Dynamical systems, minimality and recurrence at the level of T09.10.
- Countable structures, elementary equivalence and back-and-forth (T12.01, T12.04); Ramsey's theorem (T11.03).

## Narrative arc
- Hook: the group of permutations of the natural numbers is complete separable metric, and still it is not locally compact. Which of the classical theorems about Lie groups survive, and what replaces them?
- Turn: ultrafilters give every group a universal compact flow; for the automorphism group of a Fraisse structure, that flow is computed by a finite Ramsey theorem.
- Payoff: Hilbert's fifth problem and the Hilbert-Smith conjecture on the classical side; metrizable universal flows and big Ramsey degrees on the modern side.

## Beats
1. [NEW] Topological groups: neighborhood filters, left and right uniformities, the Birkhoff-Kakutani metrization theorem, quotient groups, completions (L2). Polish groups and Baire category: Pettis's lemma that $AA^{-1}$ contains a neighborhood of $e$ for a nonmeager set $A$ with the Baire property (L3), hence Baire-measurable homomorphisms between Polish groups are continuous. Examples: $S_\infty$, $\mathrm{Homeo}[0,1]$, $\mathrm{Aut}(\mathbb{Q},<)$, $U(\ell^2)$.
2. [MOVE:SYMMETRIZE] Actions: orbit maps, Effros's theorem (an orbit is $G/G_x$ homeomorphically iff it is nonmeager in itself) (L3); closed subgroups of $S_\infty$ are exactly the automorphism groups of countable structures (L3). Kernel: a closed subgroup of $S_\infty$ is the automorphism group of the structure whose relations are its orbits on finite tuples.
3. [NEW] Hilbert's fifth problem: the Gleason-Montgomery-Zippin theorem (locally compact with no small subgroups implies Lie; statement, L1-L2). The Hilbert-Smith conjecture: a locally compact group acting faithfully on a connected manifold is a Lie group, reduced to excluding $\mathbb{Z}_p$-actions; Pardon proved it for three-manifolds (arXiv:1112.2324); open in higher dimensions [from memory] (L1).
4. [MOVE:COMPACTIFY] Flows: $G$-flows, minimal flows, the universal ambit $\beta G$, and the Ellis enveloping semigroup. The Ellis-Numakura lemma: a compact right-topological semigroup has an idempotent (L3, by Zorn). Hindman's theorem from an idempotent ultrafilter in $(\beta\mathbb N,+)$ (L3).
5. [NEW] The universal minimal flow $M(G)$ and extreme amenability (every compact flow has a fixed point). $M(G)$ for a locally compact group is non-metrizable unless $G$ is compact (L1) [from memory]; $\mathrm{Aut}(\mathbb{Q},<)$ and $\mathrm{Homeo}^+[0,1]$ are extremely amenable (Pestov; L1); $M(S_\infty)$ is the space of linear orders on $\mathbb{N}$ (Glasner-Weiss; L2).
6. [MOVE:FIX] The Kechris-Pestov-Todorcevic correspondence (arXiv:math/0305241): for the automorphism group of the Fraisse limit of a class, extreme amenability is equivalent to the Ramsey property of the class of finite ordered structures (L2, statement and the main computation). Cases: finite linear orders (finite Ramsey theorem) and finite ordered graphs (Nesetril-Rodl). When no ordered Ramsey expansion is extremely amenable, $M(\mathrm{Aut}(K))$ is computed from an expansion (statement, L1).
7. [NEW] The frontier: Ben Yaacov, Melleray and Tsankov prove that a metrizable universal minimal flow of a Polish group has a comeagre orbit (arXiv:1602.01068); exact big Ramsey degrees and the resulting metrizable flows (Balko et al., arXiv:2110.08409); Nesetril's classification program for Ramsey classes (Hubicka-Konecny survey, arXiv:2501.17293) (L1).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-1 — If $G$ is a topological group and $A\subseteq G$ is a non-meager Baire-property set, prove $AA^{-1}$ contains a neighborhood of $e$. Deduce that a Baire-measurable homomorphism between Polish groups is continuous. *Why:* the central Baire category tool of the whole rung.
**P2** [wield · prove · tags: TOP-T-004] @beat-1 — Show $S_\infty$ with the topology of pointwise convergence is a Polish group and is not locally compact. *Why:* a first calculation with a group that is Polish but not Lie.
**P3** [forge · prove · tags: SYMMETRIZE, DENSIFY] @beat-2 — Let a Polish group $G$ act continuously and transitively on a Polish space $X$. Prove that the map $G/G_x\to X$ is a homeomorphism. *Why:* Effros's theorem in the transitive case, the group-theoretic form of the open mapping theorem.
**P4** [forge · prove · tags: COMPACTIFY, TOP-T-007] @beat-4 — Prove the Ellis-Numakura lemma and deduce Hindman's theorem from an idempotent ultrafilter in $(\beta\mathbb{N},+)$. *Why:* the first interplay of ultrafilters, compactness and combinatorics.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Show $S_\infty$ is not extremely amenable: it acts on the compact space of linear orders on $\mathbb{N}$, and a swap of two points cannot fix a linear order. *Why:* the quickest non-example, and the source of the fact that $\mathrm{Aut}(\mathbb Q,<)$ needs order.
**P6** [wield · prove · tags: LOG-T-011, CHARACTERIZE] @beat-6 — State the Ramsey property for finite linear orders and show it is the finite Ramsey theorem. Apply the Kechris-Pestov-Todorcevic theorem to conclude that $\mathrm{Aut}(\mathbb{Q},<)$ is extremely amenable. Explain what role the order played compared with $S_\infty$ in P5. *Why:* the correspondence run on the simplest case.

## Leaves the reader with
- Terms: topological group, Polish group, flow, minimal flow, Ellis semigroup, universal minimal flow, extreme amenability, Fraisse limit, Ramsey class, big Ramsey degree.
- Results: Pettis's lemma ($AA^{-1}$ contains a neighborhood of $e$); Effros's theorem (transitive case); Ellis-Numakura (Zorn); KPT (statement with the finite Ramsey proof as model case); Pardon's three-manifold theorem (statement).

## Removal test
D-GN loses topological groups and dynamics; D-LO and D-DS lose the Ramsey-dynamics link; D-GR loses a topological route to Polish groups.

## Builder notes
Follow Kechris chapter 9 and Pestov for beats 1 to 2 and 5 to 6, Arhangelskii-Tkachenko for beat 1, Tao's *Hilbert's Fifth Problem and Related Topics* (AMS GSM 153, 2014) for beat 3. Fraisse limits and Ramsey classes are not in the trunk: define them from structures (T12.04) in a short preliminary section. Check the open-problem status of the Hilbert-Smith conjecture in dimension at least 4 and update the Hubicka-Konecny citation if published.

---

---
id: D-MP
title: 'Mathematical physics'
arxiv: math.MP
msc: ['81', '82', '83', '35', '37']
ladder: [S07, S26, S09, S35, S28, R-MP-01, R-MP-02, R-MP-03, R-MP-04, F1, F2]
optional: [S01, S06, S08, S17, S25, S24, R-MP-05]
hours: 270
as_of: '2026-12'
---
# D-MP Mathematical physics

## Scope
Mathematical physics (arXiv `math.MP`, cross-listed with `math-ph`) is the part of mathematics that proves theorems about the models of physics. It is not one subject. Five threads carry most of the current work.
- *Quantum many-body systems.* Ground states of interacting bosons and fermions, stability of matter, spin systems and the classification of gapped phases.
- *Constructive and statistical field theory.* Making sense of interacting quantum fields as probability measures: $\Phi^4$ models, Yang-Mills, Liouville theory, and the renormalization group that decides which exist.
- *Mathematical general relativity.* The Cauchy problem for Einstein's equations: stability of black holes, singularities, cosmic censorship.
- *Integrable systems and exactly solved models.* Solitons, Bethe ansatz, integrable probability.
- *Geometry and strings.* Mirror symmetry, Gromov-Witten theory, gauge theory and Coulomb branches.

Neighbors: D-AP (analysis of PDE, where the Einstein and kinetic problems live), D-PR (random fields, Liouville, random matrices), D-QA (quantum groups, vertex algebras), D-SG and D-AG (mirror symmetry), D-OA (operator algebras in quantum statistical mechanics), D-SP (Schrodinger operators).

## The ladder
Prerequisites from the trunk: T09.04 and T09.08 (spectral theorem, regularity and evolution), T08.05 and T08.08, T08.09 (Lie algebras, differential forms, symplectic basics), T06.12 (Gaussian processes) and T09.14 (asymptotics).
1. S07 Elliptic operators and Hodge theory (22 h): the analytic base for the constraint equations and for index-theoretic arguments.
2. S26 Spectral theory and microlocal analysis (24 h): Schrodinger operators, bound states, scattering; every thread uses it.
3. S09 Semisimple Lie algebras and compact Lie groups (24 h): symmetry in physics, and the algebra under integrable models.
4. S35 Quantum field theory for mathematicians (24 h): the language of fields, path integrals and gauge theory.
5. S28 Statistical mechanics and random structures (24 h): Gibbs measures, Ising model, random matrices; the probabilistic language of field theory.
6. R-MP-01 Many-body quantum mechanics and stability of matter (22 h): Fock space, Bogoliubov theory, dilute Bose gas, spin systems.
7. R-MP-02 Constructive and statistical field theory (22 h): Wick ordering, $\Phi^4_2$, renormalization group, stochastic quantization, chaos.
8. R-MP-03 Mathematical general relativity (24 h): constraints, well-posedness, black holes, stability statements.
9. R-MP-04 Integrable systems and exactly solved models (22 h): Lax pairs, solitons, Yang-Baxter, Bethe ansatz.
10. F1 Frontier map (about 20 h) and F2 Apprenticeship (40 h or more).

Optional: R-MP-05 (22 h, geometry and string theory) with its prerequisites S01, S06, S08, S17 for readers aiming at mirror symmetry or gauge theory; S25 for quantum statistical mechanics in the operator-algebra form; S24 for dispersive and fluid equations (background to R-MP-03). A reader picks two or three threads: the ladder is a trunk with branches, and a reader who finishes all four field rungs has read about 90 hours of field-specific material beyond the shared rungs.

## Frontier seed
All identifiers were opened on arXiv on 2026-12-08 (title, authors and abstract read; the arXiv listing shows at most the first four authors, so longer author lists are abbreviated) unless marked.

### Landmark results
1. **Lee-Huang-Yang formula for the Bose gas.** Fournais and Solovej (2019) proved the lower bound $e(\rho)\ge4\pi a\rho^2\bigl(1+\tfrac{128}{15\sqrt\pi}\sqrt{\rho a^3}+o(\sqrt{\rho a^3})\bigr)$ for dilute bosons with a positive $L^1$ potential, "thereby proving" the formula, arXiv:1904.06164. Basti, Cenatiempo, Giuliani, Olgiati and coauthors (2022) gave the matching upper bound for hard spheres in the thermodynamic limit, arXiv:2212.04431.
2. **The DOZZ formula.** Kupiainen, Rhodes and Vargas (2017) proved the Dorn-Otto-Zamolodchikov-Zamolodchikov formula for the three-point function of Liouville conformal field theory, built from Gaussian multiplicative chaos, arXiv:1707.08785. Guillarmou, Kupiainen, Rhodes and Vargas (2021) extended to Segal's axioms and a bootstrap, arXiv:2112.14859.
3. **Triviality in four dimensions.** Aizenman and Duminil-Copin (2019) proved that scaling limits of critical and near-critical four-dimensional Ising-type models and of lattice-cutoff $\lambda\phi^4$ are Gaussian, arXiv:1912.07973.
4. **$\Phi^4_3$ by new methods.** Hairer's regularity structures (arXiv:1303.5113) give the dynamics. Gubinelli and Hofmanova (arXiv:1810.01700) built the Euclidean $\Phi^4_3$ measure on $\mathbb R^3$ by PDE arguments, with non-Gaussian limit points that are reflection positive and translation invariant. Barashkov and Gubinelli (arXiv:1805.10814) gave a variational description of the measure.
5. **Stability of black holes.** Dafermos, Holzegel, Rodnianski and Taylor (2021) proved the nonlinear stability of the Schwarzschild exterior, arXiv:2104.08222. Klainerman and Szeftel (2021) is the main paper of a series proving the stability of Kerr for small angular momentum, arXiv:2104.11857. Hintz and Vasy (2016) proved the global nonlinear stability of Kerr-de Sitter, arXiv:1606.04014.
6. **Interior of black holes.** Dafermos and Luk (2017) proved the $C^0$ stability of the Kerr Cauchy horizon for interior data, which, combined with exterior stability, would disprove the $C^0$ formulation of strong cosmic censorship, arXiv:1710.01722. Kehle and Unger (2022) built examples of collapse to extremal Reissner-Nordstrom in finite advanced time, a disproof of the third law of black hole thermodynamics in that model, arXiv:2211.15742.
7. **Two-dimensional Yang-Mills.** Chandra, Chevyrev, Hairer and Shen (2020) constructed the stochastic Yang-Mills heat flow in two dimensions as a Markov process, arXiv:2006.04987; Chevyrev and Shen (2023) proved the Yang-Mills measure invariant, with a universality theorem for lattice approximations, arXiv:2302.12160. Chatterjee (2015) computed Wilson loops in strongly coupled lattice $SO(N)$ gauge theory at large $N$, arXiv:1502.07719.
8. **Hilbert's sixth problem.** Deng, Hani and Ma (2024) derived Boltzmann's equation from hard spheres for arbitrarily long times as long as the Boltzmann solution exists, extending Lanford's theorem, arXiv:2408.07818; the companion paper (2025) derives compressible Euler and incompressible Navier-Stokes-Fourier, arXiv:2503.01800.
9. **Classification of quantum phases.** Ogata defined invariants of symmetry-protected phases: a second cohomology class for split pure states on spin chains (arXiv:1908.08621) and an $H^3(G,\mathbb T)$-valued index in two dimensions (arXiv:2101.00426).
10. **Higher-genus mirror symmetry.** Chang, Guo and Li proved BCOV's Feynman rule for the quintic, giving the genus one and two potentials and the Yamaguchi-Yau equations, arXiv:1810.00394; Guo, Janda and Ruan proved three of the four predicted structural properties of the higher-genus Gromov-Witten theory of the quintic (finite generation, holomorphic anomaly equation, orbifold regularity), arXiv:1812.11908.
11. **Moonshine.** Duncan, Griffin and Ono proved existence of the umbral moonshine modules in the 22 remaining cases, arXiv:1503.01472.
12. **Coulomb branches.** Nakajima proposed a mathematical definition of Coulomb branches of 3d $\mathcal N=4$ gauge theories, arXiv:1503.03676.

### Active programs and open problems
- Existence of four-dimensional quantum Yang-Mills with a mass gap (Clay problem) [statement from memory, not opened]; and any nontrivial interacting scalar field theory in four dimensions: triviality results (item 3) make the latter doubtful.
- Bose-Einstein condensation of the interacting gas in the thermodynamic limit [open to my knowledge; from memory].
- Full subextremal Kerr stability and the formulation of strong cosmic censorship (the $C^2$ form, Christodoulou) [status from memory].
- Hilbert's sixth beyond the rarefied hard-sphere gas: dense gases, quantum and plasma settings.
- Classification of gapped phases beyond symmetry-protected invariants; equivalence of the mathematical indices with those of physics.
- The conifold gap for the quintic, and structure of higher-genus theory for general Calabi-Yau threefolds (the abstract of arXiv:1812.11908 proves three of four).
- Complete conformal bootstrap and integrability for Liouville theory and its relation to random surfaces (links to D-PR).
- Rigorous constructions of three-dimensional Yang-Mills and of gauge theories in dimension four.

### On-ramps
- Chatterjee, Yang-Mills for probabilists, arXiv:1803.01950.
- Hairer, Introduction to regularity structures, arXiv:1401.3014.
- Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221; Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642.
- Dafermos and Rodnianski, Lectures on black holes and linear waves, arXiv:0811.0354.
- Nachtergaele, Sims and Young, Quasi-locality bounds for quantum lattice systems I, arXiv:1810.02428.
- Lieb and Seiringer, The Stability of Matter in Quantum Mechanics, Cambridge, 2010; Cox and Katz, Mirror Symmetry and Algebraic Geometry, AMS, 1999.

### Where the field talks
arXiv `math.MP` and `math-ph`; journals Communications in Mathematical Physics, Annales Henri Poincare, Journal of Mathematical Physics, Reviews in Mathematical Physics, Letters in Mathematical Physics, Annals of PDE [from memory]; the International Congress on Mathematical Physics, held every three years [from memory]; Oberwolfach and Current Developments in Mathematics programs; the Clay Millennium Problem list.

## F1 Frontier map: instructions for this field
Search the `math.MP` and `math-ph` listings for the last 24 months, plus `math.AP` for Einstein and kinetic papers, `math.PR` for field theory, and `quant-ph` papers cross-listed to `math-ph` on many-body physics. Check the ICM 2026 proceedings and prize citations, and the most recent Current Developments and Bourbaki talks. Cover at least these threads: the Bose gas and other many-body asymptotics; Yang-Mills and $\Phi^4$ construction; Liouville theory and random surfaces; stability and singularities in general relativity; derivation of macroscopic equations from particle systems; classification of quantum phases; mirror symmetry, Coulomb branches and gauge theory; integrable probability. Re-verify items 1 to 12 above (several series were incomplete when the seed was written: the Kerr stability series and the proofs for the quintic). Tie each technique to a rung: Bogoliubov to R-MP-01, Wick ordering and chaos to R-MP-02, energy estimates to R-MP-03, Lax pairs to R-MP-04.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check the current versions):
- Aizenman and Duminil-Copin, arXiv:1912.07973. Reproduce the random current switching lemma and the intersection estimate in a toy dimension; locate where $d=4$ is used.
- Barashkov and Gubinelli, arXiv:1805.10814. Reproduce the variational formula for $\Phi^4_2$ on a torus and see what changes in $d=3$.
- Basti et al., arXiv:2212.04431. Reproduce the Bogoliubov energy computation behind the constant $\tfrac{128}{15\sqrt\pi}$ and the structure of the trial state.
- Ogata, arXiv:1908.08621. Reproduce the cohomology class of a split state on a chain, with the AKLT chain as the example.

Starter exercises (none were searched for novelty; treat all as likely known unless a search shows otherwise):
1. Evaluate the Bogoliubov integral that produces $\tfrac{128}{15\sqrt\pi}$ and check it numerically. Known.
2. Simulate lattice $\Phi^4$ in two dimensions and measure the logarithmic mass counterterm. Known.
3. Compute the $\mathbb Z/2\times\mathbb Z/2$ class of the AKLT chain from its matrix product form. Known.
4. Find the moment threshold of Gaussian multiplicative chaos in a numerical experiment and compare it with $\gamma^2<d$. Known.
5. Solve the radial wave equation on Schwarzschild numerically and compare the late-time decay with the expected power law at fixed radius. Probably known; asks for the exponent in your own simulation.

## Honest notes
- The ladder is a trunk with branches. A reader cannot read every thread to the frontier in 270 hours; the frontier of mathematical general relativity alone needs another 100 hours of hyperbolic PDE beyond R-MP-03.
- Mirror symmetry and gauge theory sit in an optional rung because they need four extra rungs (S01, S06, S08, S17) not otherwise used. The skeleton's field-rung list had five topics and all five are written; only four are in the main ladder.
- The skeleton lists S24, S08 and S17 as used by D-MP, but not in D-MP's shared-rung row; they are optional here, and S08 and S17 are required for R-MP-05.
- Not covered: random matrices as such (S28 and D-PR), operator algebra methods in quantum statistical mechanics (S25), the full constructive program in three dimensions, conformal field theory beyond the Liouville picture, topological phases and anyons, and quantum information.
- Not opened: the Clay problem statement, ICM 2026 materials, the published journal versions of the cited preprints. Items marked from memory were not verified.

---

---
id: R-MP-01
title: 'Many-body quantum mechanics and stability of matter'
kind: field
hours: 22
requires: [S26, S35, T09.04]
destinations: [D-MP]
moves_used: [BOUND, APPROXIMATE, SYMMETRIZE, EXTREMIZE, DUALIZE]
cast: [oscillator, gaussian-bell, function-spaces]
sources: ['Lieb and Seiringer, The Stability of Matter in Quantum Mechanics, Cambridge University Press, 2010', 'Bratteli and Robinson, Operator Algebras and Quantum Statistical Mechanics 1 and 2, Springer', 'Nachtergaele, Sims and Young, Quasi-locality bounds for quantum lattice systems I, J. Math. Phys. 60 (2019), arXiv:1810.02428', 'Lieb, Seiringer, Solovej and Yngvason, The Mathematics of the Bose Gas and its Condensation, Birkhauser, 2005']
---
# R-MP-01 Many-body quantum mechanics and stability of matter

## Purpose
The reader can set up a system of many identical quantum particles, in Fock space or on a lattice of spins, and prove the first honest theorems about it: matter does not collapse, ground-state energy is extensive, interactions between distant spins propagate with a light cone. This opens the literature on dilute Bose gases (the Lee-Huang-Yang formula), Bogoliubov theory, lattice quantum spin systems and the classification of gapped phases.

## Reader arrives knowing
- Unbounded self-adjoint operators, quadratic forms, essential spectrum and bound states of Schrodinger operators (S26).
- Canonical quantization, Fock space for a free field, creation and annihilation operators (S35).
- The spectral theorem and the harmonic oscillator as a self-adjoint operator (T09.04).
- Sobolev inequalities and the Rayleigh quotient (T09.07; used in S26).

## Narrative arc
- Hook: Why does a table not collapse? Each atom is stable, but is a kilogram of atoms? Dyson showed in 1967 that if electrons were bosons, the energy of $N$ particles would fall like $-N^{7/5}$ and matter would shrink to a point.
- Stakes: Stability of matter is the first theorem of many-body physics, and its proof is the Pauli principle turned into an inequality.
- Turn: Two quadratic Hamiltonians, one for a single oscillator and one for a Bose gas, are diagonalized by the same trick, a Bogoliubov transformation.
- Payoff: The Lee-Huang-Yang formula for the energy of a dilute Bose gas, now a theorem, and the statement of what is still open.
- Cliffhanger: On a lattice the particles cannot move far. Why should correlations then be exponentially local, and what does this say about phases of matter?

## Beats
1. [NEW] Identical particles: symmetric and antisymmetric subspaces, Fock space, creation and annihilation operators, canonical commutation and anticommutation relations, second quantization of one-body and two-body operators (L3). Kernel: a symmetric tensor is a function of the number of particles in each orbital.
2. [MOVE:BOUND] Stability of the first kind: Hardy's inequality shows the hydrogen energy is bounded below (L3). Stability of the second kind: the Lieb-Thirring inequality, a lower bound on the kinetic energy of orthonormal orbitals by $\int\rho^{5/3}$, with the proof idea through the Birman-Schwinger principle (L2). Kernel: the Pauli principle forces orbitals to fill in momentum space, and filling costs $\rho^{5/3}$.
3. [MOVE:SYMMETRIZE] Why bosons fail: scaling argument and Dyson's $-N^{7/5}$; the Dyson-Lenard theorem that fermionic matter has energy at least $-CN$ (L2: statement and idea).
4. [RETURN:oscillator] Quadratic Hamiltonians: Bogoliubov transformations as symplectic matrices acting on $(a,a^*)$; diagonalization of $\alpha a^*a+\tfrac\beta2(a^2+a^{*2})$; implementability of a Bogoliubov map on Fock space (Shale; L2).
5. [MOVE:APPROXIMATE] The dilute Bose gas: gas parameter $\rho a^3$, scattering length, Bose-Einstein condensation, the Gross-Pitaevskii functional and the Bogoliubov approximation. Statement: energy density $4\pi a\rho^2\bigl(1+\tfrac{128}{15\sqrt\pi}\sqrt{\rho a^3}+o(\sqrt{\rho a^3})\bigr)$ (units $\hbar=2m=1$); where each term comes from (L2, no proof).
6. [NEW] Quantum spin systems: local algebras, quasi-local algebra as a $C^*$-algebra (S25, light), finite-range Hamiltonians, Heisenberg dynamics; the Lieb-Robinson bound with a proof for finite-range interactions (L2) and exponential clustering of gapped ground states (statement).
7. [MOVE:EXTREMIZE] Thermodynamic limit: subadditivity gives existence of the ground-state energy per site (Fekete); variational principles for free energy; gapped phases, the area law in one dimension and symmetry-protected phases classified by an index in one and two dimensions (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Show that no bounded operators $a,a^*$ on a Hilbert space satisfy $aa^*-a^*a=1$. Then construct them on $\ell^2$. *Why:* the reader sees at once why quantum mechanics needs unbounded operators and domains.
**P2** [forge · compute · tags: LINEARIZE] @beat-4 — For $\alpha>|\beta|$ diagonalize $H=\alpha a^*a+\tfrac\beta2(a^2+a^{*2})$ by $b=\cosh\theta\,a+\sinh\theta\,a^*$; find the frequency $\sqrt{\alpha^2-\beta^2}$ and the ground-state energy shift $\tfrac12(\sqrt{\alpha^2-\beta^2}-\alpha)$. *Why:* the one-mode model of Bogoliubov theory, with its energy correction.
**P3** [wield · prove · tags: BOUND, PDE-T-026] @beat-2 — Using Hardy's inequality $\int|\nabla\psi|^2\ge\tfrac14\int|\psi|^2/|x|^2$ in $\mathbb R^3$, show $-\Delta-Z/|x|\ge-Z^2$. *Why:* the base case of stability, with a constant that is not sharp.
**P4** [probe · estimate · tags: EXTREMIZE, APM-T-025] @beat-3 — For $N$ non-interacting fermions in a box of volume $V$, estimate the minimal kinetic energy and compare it with $N$ bosons. Deduce the scaling $N^{5/3}V^{-2/3}$. *Why:* the quantitative form of the Pauli principle used in stability.
**P5** [forge · prove · tags: BOUND] @beat-7 — Let $E(L)$ be the ground-state energy of a classical nearest-neighbor Ising model on a cube of side $L$ with free boundary. Prove $E(L)/L^d$ converges. *Why:* Fekete's lemma on a real example; the template for every thermodynamic limit.
**P6** [wield · explain · tags: APM-T-025] @beat-5 — Check by dimensional analysis that the ground-state energy density of a Bose gas depends on $\rho$ and $a$ through $\rho a^3$ times $\rho^2 a$, and explain why the next term is of relative order $\sqrt{\rho a^3}$. *Why:* the reader learns to read the Lee-Huang-Yang formula.
**P7** [connect · prove · tags: INDUCT] @beat-6 — For the transverse-field Ising chain with $N$ sites, find a finite-speed bound on $\|[\tau_t(\sigma^x_0),\sigma^z_j]\|$ by expanding in $t$ and counting nested commutators. *Why:* the proof idea of Lieb-Robinson with a combinatorial count.

## Leaves the reader with
- Terms: Fock space, CCR and CAR, second quantization, Bogoliubov transformation, scattering length, gas parameter, Lieb-Thirring inequality, quasi-local algebra, Lieb-Robinson bound, thermodynamic limit.
- Results: Hardy bound for hydrogen. Stability of the second kind (statement, idea). Bogoliubov diagonalization of quadratic Hamiltonians. The Lee-Huang-Yang formula (statement). The Lieb-Robinson bound (proved) and exponential clustering (statement).

## Removal test
Without this rung, D-MP loses its entry to many-body analysis: the Bose gas, spin systems and the classification of phases cannot be read, and F1 on quantum many-body threads has no start.

## Builder notes
Follow Lieb-Seiringer chs. 1 to 4 for beats 2 and 3, and the Lieb-Seiringer-Solovej-Yngvason Oberwolfach lectures for beat 5. For beat 6 follow Nachtergaele-Sims-Young; check the current form of the bound. Do not prove Lieb-Thirring in full; the Birman-Schwinger route is an L2 outline. Check against the literature at build time what is proved about the Bose gas: the upper and lower bounds for the LHY term are recent (see the destination file).

---

---
id: R-MP-02
title: 'Constructive and statistical field theory'
kind: field
hours: 22
requires: [S35, S28, S26, T06.12]
destinations: [D-MP]
moves_used: [BOUND, RANDOMIZE, LOCALIZE, APPROXIMATE, SYMMETRIZE, COMPLETE]
cast: [gaussian-bell, random-walk, function-spaces, harmonic-log]
sources: ['Glimm and Jaffe, Quantum Physics: A Functional Integral Point of View, 2nd ed., Springer, 1987', 'Simon, The P(phi)_2 Euclidean (Quantum) Field Theory, Princeton University Press, 1974', 'Friedli and Velenik, Statistical Mechanics of Lattice Systems, Cambridge University Press, 2017', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221', 'Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642']
---
# R-MP-02 Constructive and statistical field theory

## Purpose
The reader can say what it means to construct an interacting quantum field theory as a probability measure on distributions, can carry out the first construction (the $\Phi^4_2$ model) and can read the current papers on $\Phi^4_3$, triviality in four dimensions, Liouville theory and two-dimensional Yang-Mills. This is the on-ramp to constructive field theory, rigorous renormalization and the probabilistic side of conformal field theory.

## Reader arrives knowing
- Free fields, path integrals, perturbation theory and the idea of renormalization (S35).
- Gibbs measures, the Ising model, correlation inequalities, the random-cluster picture, Gaussian ensembles (S28).
- Self-adjoint operators and Schrodinger operators (S26).
- Gaussian processes, Brownian motion and conditional expectation (T06.12).

## Narrative arc
- Hook: The integral $\int e^{-\int(\frac12|\nabla\phi|^2+\frac12m^2\phi^2+\lambda\phi^4)}\,D\phi$ is used by physicists daily and has no meaning as written, because there is no Lebesgue measure on functions.
- Stakes: A mathematically sound theory in two, three and four dimensions with a nonlinear interaction would be a model satisfying the axioms of a quantum field theory.
- Turn: Replace the integral by a Gaussian measure times a density, once the divergent products of the field are renormalized by Wick ordering. In two dimensions this works at once; in three dimensions it needs infinitely many corrections; in four dimensions it fails.
- Payoff: The reader knows why $\Phi^4$ exists in dimensions 2 and 3, is trivial in dimension 4, and what the new tools (stochastic quantization, regularity structures, Gaussian multiplicative chaos) add.
- Cliffhanger: The Liouville field has an exponential interaction, $e^{\gamma\phi}$, and a probabilistic definition makes exact formulas of conformal field theory into theorems.

## Beats
1. [RETURN:gaussian-bell] The Gaussian free field: the measure on distributions with covariance $(-\Delta+m^2)^{-1}$; its regularity (in two dimensions it is only a distribution, and the variance of a smoothing diverges like $\log$); Wick ordering by Hermite polynomials (L3).
2. [NEW] Euclidean quantum field theory: the Osterwalder-Schrader axioms, in particular Euclidean invariance and reflection positivity, and the reconstruction of a Hilbert space with positive Hamiltonian (L2: statement and idea). Reflection positivity of the free field and of lattice models.
3. [MOVE:BOUND] $\Phi^4_2$ in finite volume: Nelson's hypercontractive estimate gives $e^{-\lambda\int{:}\Phi^4{:}}\in L^1$; existence of the interacting measure, removal of the cutoff, infinite volume by correlation inequalities (L3 for the finite-volume step, L2 for the rest).
4. [MOVE:LOCALIZE] Renormalization group: block spins, fixed points, relevant, marginal and irrelevant couplings by power counting; $\Phi^4$ is super-renormalizable below four dimensions, marginal at four. Cluster expansions as a convergent perturbation theory at weak coupling (L2). Statement: the scaling limits of critical Ising and $\Phi^4_4$ are Gaussian (triviality).
5. [MOVE:APPROXIMATE] Stochastic quantization: the field as the stationary state of $\partial_t\Phi=\Delta\Phi-m^2\Phi-\Phi^3+\xi$ with space-time white noise $\xi$. In two dimensions the Da Prato-Debussche decomposition works; in three dimensions products of distributions are undefined, and regularity structures or paracontrolled calculus supply them (L2 for the two-dimensional case, L1 for the three-dimensional one).
6. [NEW] Gaussian multiplicative chaos: how to define $e^{\gamma X}$ for a log-correlated field $X$ as a random measure by a limit of martingales, and when it is nontrivial. Liouville conformal field theory as a probabilistic object, the DOZZ formula and the conformal bootstrap (L1 for the last two).
7. [MOVE:SYMMETRIZE] Gauge fields: lattice Yang-Mills measure, Wilson loops, gauge invariance, large-$N$ limit; the two-dimensional continuum Yang-Mills measure and its Langevin dynamics as the open frontier (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-1 — For a centered Gaussian $X$ of variance $c$, put ${:}X^4{:}=X^4-6cX^2+3c^2$. Show $\mathbb E[{:}X^4{:}]=0$ and $\mathbb E[({:}X^4{:})^2]=24c^4$. *Why:* the reader meets Wick ordering as Hermite polynomials and sees why the ordered power has finite moments uniformly in a cutoff.
**P2** [wield · estimate · tags: BOUND, COMPUTE] @beat-1 — On the torus $(\mathbb R/\mathbb Z)^d$ let $\Phi_K$ keep the Fourier modes $|k|\le K$ of the free field. Show $\mathbb E[\Phi_K(x)^2]\sim\frac1{2\pi}\log K$ for $d=2$ and grows linearly in $K$ for $d=3$. *Why:* it fixes where renormalization is needed and how badly.
**P3** [wield · classify · tags: APM-T-025] @beat-4 — Count scaling dimensions: with $[\Phi]=(d-2)/2$, show $\Phi^4$ is relevant for $d<4$, marginal at $d=4$ and irrelevant above. Which of $\Phi^2$, $\Phi^3$, $\Phi^6$ are relevant in $d=3$? *Why:* power counting is the compass of all renormalization.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-2 — Show the Ornstein-Uhlenbeck process with covariance $e^{-m|t-s|}$ is reflection positive: the matrix $(e^{-m(t_i+t_j)})_{i,j}$ with $t_i>0$ is positive semidefinite. Relate it to the one-dimensional free field. *Why:* reflection positivity in its smallest example.
**P5** [forge · explain · tags: DEFORM] @beat-5 — Write $\Phi=Z+v$ with $Z$ the stochastic convolution in $d=2$, expand ${:}(Z+v)^3{:}$, and count the regularity of each term. Say why the equation for $v$ is a well-posed PDE with a smooth enough right side. *Why:* the Da Prato-Debussche trick, and the place where $d=3$ breaks it.
**P6** [forge · compute · tags: COMPUTE] @beat-6 — For a field $X_\epsilon$ on $[0,1]^d$ with $\mathbb E[X_\epsilon(x)X_\epsilon(y)]\approx\log\frac1{|x-y|\vee\epsilon}$, show $M_\epsilon(dx)=e^{\gamma X_\epsilon-\gamma^2\mathbb E[X_\epsilon^2]/2}dx$ has mean $dx$ and uniformly bounded second moment exactly when $\gamma^2<d$. *Why:* the threshold in the existence theory of chaos.
**P7** [probe · critique · tags: OBSTRUCT] @beat-4 — A student argues that $\Phi^4_4$ with a fixed positive coupling exists because it exists for $d=2,3$. Find the flaw, using the statement of triviality and the dimension count. *Why:* separates what is proved in each dimension.

## Leaves the reader with
- Terms: Gaussian free field, Wick ordering, Osterwalder-Schrader axioms, reflection positivity, hypercontractivity, relevant, marginal and irrelevant, cluster expansion, stochastic quantization, regularity structure, Gaussian multiplicative chaos, Liouville field.
- Results: Existence of $\Phi^4_2$ by Nelson's estimate. Power counting. Statement of triviality of $\Phi^4_4$, existence of $\Phi^4_3$, the DOZZ formula and the 2D Yang-Mills Langevin results.

## Removal test
Without this rung, the constructive and statistical-field-theory threads of D-MP (and the probability destination's Liouville and random-field work) lose their language, and the reader cannot parse the stochastic quantization papers.

## Builder notes
Follow Glimm-Jaffe and Simon for beats 2 and 3; Friedli-Velenik for beat 4; Hairer's survey for beat 5; Rhodes-Vargas for beat 6. Check at build time which of the claimed results (existence of $\Phi^4_3$, 2D Yang-Mills Langevin invariance, triviality of $\Phi^4_4$ for all couplings) have since been extended. Keep L1 beats short; the reader reads the abstracts of the papers named in the destination file, not their proofs.

---

---
id: R-MP-03
title: 'Mathematical general relativity'
kind: field
hours: 24
requires: [S07, S26, T08.07, T09.06, T09.08]
destinations: [D-MP]
moves_used: [BOUND, DEFORM, EXTREMIZE, OBSTRUCT, LINEARIZE]
cast: [string-drum-rod, sphere, hyperbolic-plane]
sources: ['Wald, General Relativity, University of Chicago Press, 1984', 'Choquet-Bruhat, General Relativity and the Einstein Equations, Oxford University Press, 2009', 'Ringstrom, The Cauchy Problem in General Relativity, European Mathematical Society, 2009', 'Dafermos and Rodnianski, Lectures on black holes and linear waves, Clay Mathematics Proceedings 17 (2013), arXiv:0811.0354', 'Klainerman and Szeftel, Kerr stability for small angular momentum, arXiv:2104.11857']
---
# R-MP-03 Mathematical general relativity

## Purpose
The reader can write the Einstein equations as a geometric wave equation, state and use the constraint equations and the local well-posedness theorem, know the main exact solutions, and read current papers on the stability of black holes, singularities and cosmic censorship. This is the on-ramp to the Cauchy problem for Einstein's equations.

## Reader arrives knowing
- Riemannian geometry: connection, curvature, geodesics, the Bianchi identities (T08.07).
- Elliptic operators on manifolds and Sobolev spaces (S07); spectral theory basics (S26).
- The wave equation, finite speed of propagation, energy estimates (T09.06, T09.08).

## Narrative arc
- Hook: A black hole is a solution of Einstein's equations that looks static from outside. Is it stable, or does a small ripple destroy it?
- Stakes: Einstein's equations are a system of nonlinear wave equations for the metric, but with a gauge freedom that hides this. Every statement of stability is a statement about wave equations on a curved background.
- Turn: Choose wave coordinates, and the Ricci tensor becomes a quasilinear wave operator, so the Cauchy problem is well posed (Choquet-Bruhat). The constraints are the compatibility conditions on initial data.
- Payoff: The reader understands the statements of the nonlinear stability of Minkowski, Schwarzschild and Kerr spacetimes and of the two cosmic censorship conjectures.
- Cliffhanger: Linear waves on Kerr decay, but the proof needs a hidden symmetry (Carter's) and control of trapped light. How much of that survives the nonlinearity?

## Beats
1. [NEW] Lorentzian manifolds, causal structure, globally hyperbolic spacetimes, the Einstein vacuum equations $\mathrm{Ric}=0$, the Cauchy problem and initial data sets (L3 for definitions).
2. [MOVE:DEFORM] Constraint equations as elliptic equations on a hypersurface; conformal method; propagation of constraints through the contracted Bianchi identity (L2).
3. [MOVE:LINEARIZE] Wave coordinates turn $\mathrm{Ric}=0$ into a quasilinear wave system; local well-posedness and the maximal globally hyperbolic development (Choquet-Bruhat and Geroch; L2: statement, idea of the proof by energy estimates).
4. [NEW] Exact solutions: Minkowski, Schwarzschild, Kerr; horizons, Killing fields, the ergoregion, trapped surfaces (L2). Carter's constant and separability of the wave equation on Kerr.
5. [MOVE:OBSTRUCT] Penrose's incompleteness theorem: a trapped surface and a noncompact Cauchy surface force geodesic incompleteness; what it does not say (L3 for the argument via Raychaudhuri's equation).
6. [MOVE:BOUND] Linear waves on black holes: redshift, the photon sphere, Morawetz estimates, decay on Schwarzschild; multiplier method as the Rayleigh-quotient argument for waves (L2).
7. [NEW] Nonlinear stability: the stability of Minkowski (Christodoulou-Klainerman), of Schwarzschild and of Kerr for small angular momentum; weak and strong cosmic censorship, and what the $C^0$ and $C^2$ formulations of the latter mean (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-4 — Check that the Schwarzschild metric $-(1-\frac{2M}r)dt^2+(1-\frac{2M}r)^{-1}dr^2+r^2g_{S^2}$ is a vacuum solution by computing the Ricci tensor, or the Ricci scalar and one component. *Why:* the reader gains fluency with curvature in a model case.
**P2** [forge · prove · tags: INDUCT, PDE-T-003] @beat-3 — For a linear wave equation $\Box_g u=0$ on a fixed globally hyperbolic spacetime, derive the energy identity from the divergence theorem with a timelike vector field, and conclude uniqueness for the Cauchy problem. *Why:* the template of every energy estimate in the unit.
**P3** [forge · prove · tags: DEFORM] @beat-2 — Show the contracted Bianchi identity implies that if the constraint equations hold on the initial slice, the Einstein tensor's normal components remain zero under a solution of the reduced wave system. *Why:* the logical heart of well-posedness.
**P4** [wield · compute · tags: EXTREMIZE] @beat-5 — Derive the Raychaudhuri equation for a null geodesic congruence and show that a closed trapped surface focuses within an affine parameter $\le 2/|\theta|$ under the null energy condition. *Why:* the quantitative step of Penrose's theorem.
**P5** [wield · estimate · tags: BOUND] @beat-6 — For the radial wave equation on Schwarzschild in tortoise coordinates, $-\partial_t^2\psi+\partial_{r_*}^2\psi-V\psi=0$, show the conserved energy and find a Morawetz-type multiplier $f(r_*)\partial_{r_*}$. *Why:* the simplest case of the multiplier method.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — Explain why geodesic incompleteness does not by itself imply a curvature singularity, using the Taub-NUT or Misner example. Why does the censorship conjecture ask for inextendibility in a regularity class? *Why:* clarifies what a "singularity" means.

## Leaves the reader with
- Terms: globally hyperbolic, initial data set, constraint equations, maximal development, wave coordinates, trapped surface, Killing field, redshift, photon sphere, Morawetz estimate, cosmic censorship.
- Results: Local well-posedness (statement). Penrose's theorem (proved). Energy identity for waves. Statements of nonlinear stability of Minkowski, Schwarzschild, Kerr (small angular momentum).

## Removal test
Without this rung the geometry-and-gravity thread of D-MP is unreachable, and the analysis of PDE destination loses its only Einstein-equation on-ramp.

## Builder notes
Follow Wald for beats 1, 4, 5; Choquet-Bruhat and Ringstrom for 2 and 3; Dafermos-Rodnianski for 6; the abstracts and introductions of the recent stability papers for 7. Do not prove any stability theorem; the proof of Kerr stability runs to hundreds of pages. Check that each theorem named in beat 7 is cited with its current status. S24 (dispersive equations) is useful background for beat 3 but is not required: the local theory here uses energy estimates only.

---

---
id: R-MP-04
title: 'Integrable systems and exactly solved models'
kind: field
hours: 22
requires: [S09, S26, T08.09, T09.09]
destinations: [D-MP]
moves_used: [TRANSLATE, LINEARIZE, SYMMETRIZE, ENCODE, FIX]
cast: [oscillator, matrices-2x2, torus]
sources: ['Babelon, Bernard and Talon, Introduction to Classical Integrable Systems, Cambridge University Press, 2003', 'Faddeev and Takhtajan, Hamiltonian Methods in the Theory of Solitons, Springer, 1987', 'Drazin and Johnson, Solitons: an Introduction, Cambridge University Press, 1989', 'Baxter, Exactly Solved Models in Statistical Mechanics, Academic Press, 1982', 'Deift, Orthogonal Polynomials and Random Matrices: a Riemann-Hilbert Approach, Courant Lecture Notes 3, 1999', 'Arnold, Mathematical Methods of Classical Mechanics, 2nd ed., Springer, 1989']
---
# R-MP-04 Integrable systems and exactly solved models

## Purpose
The reader understands what makes a classical or quantum system exactly solvable, can use a Lax pair, the inverse scattering transform and the Yang-Baxter equation, and can read current work on integrable probability, Bethe ansatz, Riemann-Hilbert problems and the integrable structures hidden in gauge theory. It is the on-ramp to integrable systems in mathematical physics.

## Reader arrives knowing
- Hamiltonian mechanics, Poisson brackets, symplectic manifolds and conserved quantities (T08.09, T09.09).
- Schrodinger operators on the line, spectrum and bound states (S26).
- Semisimple Lie algebras, roots, the standard representations of $\mathfrak{sl}_2$ and $\mathfrak{sl}_n$ (S09).
- The harmonic oscillator, as the first system with a complete set of conserved quantities.

## Narrative arc
- Hook: In 1834 Russell followed a solitary wave on a canal for miles without it changing shape. The equation behind it, KdV, is nonlinear and has no business behaving like a linear wave.
- Stakes: A system with as many independent conserved quantities as degrees of freedom is solved by quadrature (Liouville-Arnold). The surprise is that infinite-dimensional systems such as KdV also have enough.
- Turn: The hidden conserved quantities are spectral. A Lax pair $\dot L=[B,L]$ makes the spectrum of $L$ an invariant, and for KdV the scattering data of $L=-\partial_x^2+u$ evolves linearly.
- Payoff: Solitons, and the same architecture in quantum mechanics: the Yang-Baxter equation, commuting transfer matrices and the Bethe ansatz for spin chains and vertex models.
- Cliffhanger: The distributions of the largest eigenvalues of random matrices solve Painleve equations. Is that the same story?

## Beats
1. [RETURN:oscillator] Liouville-Arnold theorem: a Hamiltonian system with $n$ independent commuting integrals on a $2n$-dimensional symplectic manifold has compact level sets that are tori, and action-angle coordinates (L3 statement, L2 proof idea). Kepler and the oscillator as examples.
2. [MOVE:FIX] Lax pairs: if $\dot L=[B,L]$ then $L(t)$ is conjugate to $L(0)$ and the spectrum is conserved. The Toda chain in Flaschka variables; conserved quantities $\operatorname{tr}L^k$; the algebraic reason through a splitting of a Lie algebra (Adler-Kostant-Symes; L2).
3. [MOVE:TRANSLATE] The KdV equation $u_t-6uu_x+u_{xxx}=0$: the soliton solution, the Lax pair with $L=-\partial_x^2+u$, scattering data and their linear evolution, the inverse scattering method and reflectionless potentials (L2).
4. [MOVE:ENCODE] Riemann-Hilbert problems: the inverse problem as a matrix factorization on the real line; nonlinear steepest descent and the long-time asymptotics of KdV (L1). Link to orthogonal polynomials, random matrices and the Painleve equations (L1).
5. [MOVE:SYMMETRIZE] Quantum integrability: the Yang-Baxter equation for $R(u)=u+\eta P$ on $\mathbb C^2\otimes\mathbb C^2$; the monodromy matrix and commuting transfer matrices; the six-vertex model and the XXZ spin chain (L2). Where the quantum group $U_q(\mathfrak{sl}_2)$ of S36 enters (optional).
6. [NEW] Bethe ansatz: coordinate form for one and two magnons in the XXX chain, the Bethe equations and their solutions; algebraic Bethe ansatz in outline (L2); string solutions and the thermodynamic limit (L1).
7. [NEW] Integrability in geometry and gauge theory: Hitchin systems, Seiberg-Witten curves and Calogero-Moser systems as integrable systems on moduli spaces; why the same curve appears on both sides (L1). Classical limits, quantization conditions and spectral curves.

## Problems
**P1** [forge · prove · tags: DYN-T-016] @beat-2 — If $L$ and $B$ are matrices with $B$ skew-adjoint and $\dot L=[B,L]$, show $L(t)=U(t)L(0)U(t)^{-1}$ with $U$ unitary and conclude that $\operatorname{tr}L^k$ is conserved. *Why:* the engine of the whole approach in two lines.
**P2** [forge · compute · tags: COMPUTE] @beat-2 — For $H=\tfrac12\sum p_n^2+\sum e^{q_n-q_{n+1}}$ put $a_n=\tfrac12e^{(q_n-q_{n+1})/2}$, $b_n=-\tfrac12p_n$ and show $\dot a_n=a_n(b_{n+1}-b_n)$, $\dot b_n=2(a_n^2-a_{n-1}^2)$. *Why:* the change of variables that exposes the Lax pair.
**P3** [wield · compute · tags: PDE-T-038] @beat-3 — Check that $u=-\tfrac c2\operatorname{sech}^2\bigl(\tfrac{\sqrt c}{2}(x-ct)\bigr)$ solves $u_t-6uu_x+u_{xxx}=0$. Find how speed depends on height. *Why:* the first soliton and the nonlinear fact that taller means faster.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Show $\operatorname{sech}x$ is an eigenfunction of $-\partial_x^2-2\operatorname{sech}^2x$ with eigenvalue $-1$. Relate it to the soliton of P3 at $c=4$. *Why:* the soliton is a bound state of its own Lax operator.
**P5** [forge · compute · tags: COMPUTE] @beat-3 — With $L=-\partial_x^2+u$ and $B=-4\partial_x^3+6u\partial_x+3u_x$, compute $[B,L]$ and show $L_t=[B,L]$ is equivalent to $u_t=6uu_x-u_{xxx}$. *Why:* the Lax pair for KdV, verified by hand once.
**P6** [forge · prove · tags: SYMMETRIZE] @beat-5 — Let $P$ swap the two factors of $\mathbb C^2\otimes\mathbb C^2$ and $R(u)=u+\eta P$. Prove the Yang-Baxter equation $R_{12}(u-v)R_{13}(u)R_{23}(v)=R_{23}(v)R_{13}(u)R_{12}(u-v)$ on $(\mathbb C^2)^{\otimes3}$. *Why:* the algebraic identity behind every exactly solved vertex model.
**P7** [wield · compute · tags: LINEARIZE] @beat-6 — On a ring of $L$ sites let $H=\sum_j(1-P_{j,j+1})$ act on states with one flipped spin. Find all eigenvalues $2-2\cos k$ and the allowed $k$. Then write the two-magnon ansatz and see where the two-body interaction enters. *Why:* the base case of the Bethe ansatz.

## Leaves the reader with
- Terms: action-angle variables, Lax pair, isospectral flow, soliton, scattering data, inverse scattering, Riemann-Hilbert problem, Yang-Baxter equation, transfer matrix, Bethe equations, spectral curve.
- Results: Liouville-Arnold (statement, idea). Isospectrality of Lax flows (proved). KdV Lax pair and soliton (verified). Yang-Baxter for the rational $R$-matrix (proved). One-magnon spectrum.

## Removal test
Without this rung, D-MP loses the whole exactly solvable thread (and D-QA and D-PR lose their link to integrable models): Bethe ansatz, solitons and integrable probability cannot be read.

## Builder notes
Follow Babelon-Bernard-Talon for beats 1 and 2, Drazin-Johnson for beat 3, Deift for beat 4, Baxter and Faddeev's Les Houches lectures for beats 5 and 6. Fix one sign convention for KdV and keep it (the problems use $u_t-6uu_x+u_{xxx}=0$). For beat 7, defer to the destination file's surveys; check at build time the current state of the rigorous Bethe-ansatz results for the six-vertex and random-cluster models.

---

---
id: R-MP-05
title: 'Geometry from string theory: mirror symmetry and gauge theory'
kind: field
hours: 22
requires: [S35, S06, S08, S17]
destinations: [D-MP]
moves_used: [TRANSLATE, DUALIZE, COMPUTE, DEFORM, ENCODE]
cast: [torus, projective-plane, cubics]
sources: ['Cox and Katz, Mirror Symmetry and Algebraic Geometry, American Mathematical Society, 1999', 'Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry, Clay Mathematics Monographs 1, 2003', 'Candelas, de la Ossa, Green and Parkes, A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory, Nuclear Physics B 359 (1991), 21-74', 'Nakajima, Toward a mathematical definition of Coulomb branches of 3-dimensional N=4 gauge theories, I, arXiv:1503.03676', 'Guo, Janda and Ruan, Structure of higher genus Gromov-Witten invariants of quintic 3-folds, arXiv:1812.11908']
---
# R-MP-05 Geometry from string theory: mirror symmetry and gauge theory

## Purpose
The reader can say what a physical prediction about a Calabi-Yau manifold is, carry out the classical genus-zero mirror computation for the quintic, and read the statements of the main theorems and conjectures linking quantum field theory to enumerative geometry and gauge theory. It is the on-ramp to the geometry-and-strings thread of mathematical physics.

## Reader arrives knowing
- Characteristic classes, Chern classes and the splitting principle (S06).
- Kahler manifolds, Hodge theory, the statement of Yau's theorem on Calabi-Yau metrics (S08).
- Symplectic manifolds, Lagrangian submanifolds, pseudoholomorphic curves at the level of S17.
- Canonical quantization, path integrals and topological field theories by Atiyah's axioms (S35).

## Narrative arc
- Hook: A quintic threefold contains 2875 lines, which Schubert calculus gives. In 1991 physicists predicted the number of conics (609250) and of twisted cubics (317206375), by solving a differential equation on a different manifold.
- Stakes: If two unrelated-looking spaces yield one physical theory, geometry on one is computation on the other. The count of curves becomes the Taylor coefficient of a period.
- Turn: Mirror symmetry is a dictionary, the A-model of $X$ against the B-model of $Y$, and the dictionary is checked by explicit hypergeometric series.
- Payoff: The reader performs the genus-zero computation, understands the higher-genus holomorphic anomaly equation as a conjecture now proved for the quintic, and sees gauge theory (Seiberg-Witten, Coulomb branches) as the other half of the same story.
- Cliffhanger: Kontsevich's homological mirror symmetry says the dictionary is an equivalence of categories. That is the doorway to D-SG.

## Beats
1. [NEW] Two-dimensional sigma models with supersymmetry on a Kahler target; the topological A- and B-twists and what survives: correlation functions depend only on symplectic or complex structure (L2). Kernel: twisting turns a supercharge into a scalar, so its cohomology carries the observables.
2. [NEW] Gromov-Witten invariants: moduli of stable maps, virtual class, quantum cohomology, the WDVV equations (L2). Lines on a cubic surface (27) and on the quintic threefold (2875) by Schubert calculus on the Grassmannian.
3. [MOVE:TRANSLATE] The mirror quintic: Picard-Fuchs equation of the mirror family from $\sum_n\frac{(5n)!}{(n!)^5}z^n$, the mirror map, Yukawa coupling, instanton numbers; the multiple-cover formula $N_d=\sum_{k\mid d}n_{d/k}k^{-3}$ (L3 for the series computation, L2 for the rest).
4. [NEW] The mirror theorem in genus zero (Givental; Lian-Liu-Yau) as statement and idea (L1).
5. [MOVE:DUALIZE] The torus as the model case: complex modulus against complexified Kahler modulus, T-duality of fibers and the Strominger-Yau-Zaslow picture of mirror symmetry as dualizing Lagrangian torus fibers (L2).
6. [NEW] Higher genus: the holomorphic anomaly equation of Bershadsky-Cecotti-Ooguri-Vafa, finite generation (Yamaguchi-Yau), and the conifold gap; which parts are proved for the quintic (L1).
7. [NEW] Gauge theory: instantons, Donaldson and Seiberg-Witten invariants of four-manifolds (statement); Coulomb branches and Seiberg-Witten curves; the mathematical definition of Coulomb branches (L1). Homological mirror symmetry as the categorical form (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-3 — With $a_n=(5n)!/(n!)^5$ show $(n+1)^4a_{n+1}=5(5n+1)(5n+2)(5n+3)(5n+4)a_n$ and translate it into $\theta^4\varpi=5z(5\theta+1)(5\theta+2)(5\theta+3)(5\theta+4)\varpi$ with $\theta=z\,d/dz$. *Why:* the mirror quintic's Picard-Fuchs equation, derived from a recursion.
**P2** [wield · compute · tags: COMPUTE, DEFORM] @beat-2 — Compute $\int_{G(2,4)}c_4(\operatorname{Sym}^3S^*)$ with $S$ the tautological bundle and recover 27. Set up the analogous integral on $G(2,5)$ for 2875 and evaluate it by computer. *Why:* a count of lines as a characteristic-class integral.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Given $n_1=2875$ and $n_2=609250$, find $N_2=n_2+n_1/8$ and explain why $N_2$ is not an integer. *Why:* a Gromov-Witten invariant is not a naive count of curves.
**P4** [forge · explain · tags: TRANSLATE] @beat-5 — For $T^2=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ with area $A$ and $B$-field $b$, write the complex modulus $\tau$ and the complexified Kahler modulus $\rho=b+iA$. State the mirror exchange $\tau\leftrightarrow\rho$ and the symmetry groups acting on each. *Why:* mirror symmetry in the one example that can be written in full.
**P5** [connect · explain · tags: DUALIZE] @beat-5 — Dualize the circle fibers of $T^2\to S^1$: explain why points of the dual circle are flat line bundles on the fiber, and where a Lagrangian section goes. *Why:* the SYZ idea in the smallest case.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A reader says "the holomorphic anomaly equation determines every genus from genus 0 and 1, so the quintic is solved." Find what is missing, using the holomorphic ambiguity and the conifold gap. *Why:* fixes what the structure theorem proves.

## Leaves the reader with
- Terms: Calabi-Yau, A-model, B-model, Gromov-Witten invariant, quantum cohomology, mirror map, Picard-Fuchs equation, Yukawa coupling, holomorphic anomaly, SYZ fibration, Seiberg-Witten curve, Coulomb branch.
- Results: Genus-zero mirror computation for the quintic. Multiple-cover formula. Mirror symmetry for the torus. Statements of the genus-zero mirror theorem, BCOV conjectures and their proof for the quintic.

## Removal test
Without this rung, the "geometry and string theory" frontier of D-MP, and the mirror-symmetry thread of D-SG and D-AG, has no entry through physics.

## Builder notes
Follow Cox-Katz chs. 1 to 9 for beats 2 to 4 and the Clay monograph for beat 1. Verify every instanton number by computer from the Picard-Fuchs equation before printing it. For beats 6 and 7 treat the status of each conjecture as dated; check the arXiv listing. Only L1 for higher genus: the proofs use log GLSM moduli spaces beyond the ladder.

---

---
id: D-AM
title: 'Applied mathematics and modeling'
arxiv: 'none (spans physics.flu-dyn, q-bio, math.AP, math.NA)'
msc: ['76', '74', '92', '35', '65', '60', '91']
ladder: [S22, S23, S24, S27, S30, R-AM-01, R-AM-02, R-AM-03, R-AM-04, F1, F2]
optional: [R-AM-05, S29, S34]
hours: 265
as_of: '2026-12'
---
# D-AM Applied mathematics and modeling

## Scope
Applied mathematics is defined by its questions, not its techniques. The aim is to model a piece of the world, say what the model predicts, prove that it makes sense, and compute with it. It has no arXiv category of its own: its work appears in `physics.flu-dyn`, `q-bio`, `math.AP`, `math.NA`, `math.OC`, `stat.ML` and `math.PR`. Five branches are covered here.
- *Continuum mechanics and fluids.* Derivation of the equations of fluids and solids, scaling regimes, turbulence, singularities and weak solutions.
- *Mathematical biology.* Epidemics, populations, excitable cells, pattern formation, and the calibration of models to data.
- *Inverse problems, imaging and data assimilation.* Recovering causes from effects: tomography, compressed sensing, weather and climate assimilation, cryo-electron microscopy, learned priors.
- *Multiscale methods and homogenization.* Effective equations for media with microstructure, from periodic composites to random environments.
- *Networks, finance and mean-field models.* Dynamics on graphs, pricing, many-agent limits (optional rung).

Neighboring destinations: D-AP (the theory of the PDE used here), D-NA (the numerical methods), D-PR (probability), D-OC (optimization and control), D-ML (learning), D-MP (many of the same questions with a physics emphasis), D-DS (dynamics).

## The ladder
Prerequisites from the trunk: T09.04 to T09.14 (Book 9 in full), T06.11 and T06.12 (law of large numbers, Gaussian processes) and T06.07, T06.08 (Fourier and measure theory for S22).
1. S22 Harmonic analysis: the real-variable toolkit (24 h): a prerequisite for S24 and the language of Fourier estimates throughout. A reader who goes only to inverse problems and biology might read the first half of S22 and skip S24; this ladder keeps S22 because S24 requires it.
2. S23 Nonlinear elliptic and parabolic equations (22 h): reaction-diffusion, regularity theory for homogenization, variational methods.
3. S24 Dispersive equations and fluids (24 h): the analytic theory of Euler and Navier-Stokes, the base for R-AM-01.
4. S27 Stochastic analysis (24 h): SDEs, Feynman-Kac, filtering, mean-field limits; needed by R-AM-02, 03, 04, 05.
5. S30 Convex optimization and first-order methods (20 h): regularization, compressed sensing, risk measures.
6. R-AM-01 Continuum mechanics and fluid modeling (22 h).
7. R-AM-02 Mathematical biology (22 h).
8. R-AM-03 Inverse problems, imaging and data assimilation (22 h).
9. R-AM-04 Multiscale methods and homogenization (22 h).
10. F1 Frontier map (about 20 h) and F2 Apprenticeship (40 h or more).

Optional: R-AM-05 (22 h, networks, finance and mean-field models); S29 for high-dimensional probability behind compressed sensing and learning; S34 for optimal transport in gradient-flow modeling. The ladder is a trunk with branches: a reader focused on one branch reads the shared rungs it needs and the corresponding field rung, not all four.

## Frontier seed
Every identifier below was opened on 2026-12-08 (arXiv abstract page, or Crossref record for DOIs: title, authors and abstract or date). The arXiv listing shows at most the first four authors, so long author lists are abbreviated.

### Landmark results
1. **Onsager's conjecture.** Isett (2016) proved the existence of nonconservative weak solutions of 3D Euler with Holder exponent just below $1/3$, arXiv:1608.08301; Buckmaster, De Lellis, Szekelyhidi and Vicol (2017) did so for admissible weak solutions, arXiv:1701.08678. Buckmaster and Vicol (2017) proved nonuniqueness of weak solutions of Navier-Stokes, arXiv:1709.10033.
2. **Finite-time singularities of Euler.** Elgindi (2019) proved blow-up of $C^{1,\alpha}$ solutions on $\mathbb R^3$, arXiv:1904.04795. Chen and Hou (2022) proved finite-time, nearly self-similar blow-up for 2D Boussinesq and 3D axisymmetric Euler with smooth data of finite energy and a boundary, arXiv:2210.07191.
3. **Learning to find singularities.** Wang, Lai, Gomez-Serrano and Buckmaster (2022) used physics-informed neural networks to find self-similar blow-up profiles for axisymmetric Euler, arXiv:2201.06780. Wang and coauthors (2025) reported the systematic discovery of unstable singularities, arXiv:2509.14185. These are computations, not yet proofs; they tell where to look.
4. **Quantitative stochastic homogenization.** Armstrong, Kuusi and Mourrat gave the monograph on quantitative homogenization and large-scale regularity (Springer, 2019, doi:10.1007/978-3-030-15545-2). Gloria and Otto (2015) obtained optimal rates and fluctuations of the corrector, arXiv:1510.08290; Gloria, Neukamm and Otto developed a regularity theory for random elliptic operators, arXiv:1409.2678.
5. **Machine-learned weather prediction.** Bi and coauthors' Pangu-Weather (2022, Nature 2023, doi:10.1038/s41586-023-06185-3; arXiv:2211.02556); Lam and coauthors' GraphCast, arXiv:2212.12794; Kochkov and coauthors' NeuralGCM, a hybrid of a differentiable dynamical core with learned physics (Nature 2024, doi:10.1038/s41586-024-07744-y; arXiv:2311.07222); and GenCast, a probabilistic diffusion-based model reported to have greater skill than ECMWF's ensemble, Price and coauthors, arXiv:2312.15796.
6. **Mathematics of cryo-electron microscopy.** Singer's survey of the mathematical principles, arXiv:1803.06714. Bandeira, Blum-Smith, Kileel, Perry and coauthors proved matching upper and lower bounds on the sample complexity of orbit recovery under group actions, tied to invariant theory, arXiv:1712.10163 (published in Applied and Computational Harmonic Analysis 66, 2023).
7. **Epidemic modeling after 2020.** Flaxman and coauthors estimated the effects of non-pharmaceutical interventions on COVID-19 in Europe (Nature, 2020, doi:10.1038/s41586-020-2405-7). Britton, Ball and Trapman (Science, 2020, doi:10.1126/science.abc6810) showed a mathematical model in which population heterogeneity lowers the herd-immunity threshold.
8. **Learned priors for inverse problems.** Song, Sohl-Dickstein, Kingma, Kumar and coauthors, score-based generative modeling through SDEs, arXiv:2011.13456; Chung, Kim, McCann, Klasky and coauthors, diffusion posterior sampling for noisy inverse problems, arXiv:2209.14687. The review: Arridge, Maass, Oktem and Schonlieb, Acta Numerica 28 (2019), doi:10.1017/S0962492919000059.
9. **Learning solution operators.** Kovachki, Li, Liu, Azizzadenesheli and coauthors, Neural operator: learning maps between function spaces, arXiv:2108.08481; Raissi, Perdikaris and Karniadakis on physics-informed neural networks (J. Comput. Phys. 378, 2019, doi:10.1016/j.jcp.2018.10.045).
10. **Rough volatility.** Gatheral, Jaisson and Rosenbaum, Volatility is rough (Quantitative Finance, 2018, doi:10.1080/14697688.2017.1393551; arXiv:1410.3394).
11. **Beyond pairwise networks.** Battiston, Cencetti, Iacopini, Latora and coauthors, Networks beyond pairwise interactions: structure and dynamics (Physics Reports 874, 2020, arXiv:2006.01764).

### Active programs and open problems
- Global regularity of 3D Navier-Stokes (Clay problem) [statement from memory, not opened]. Boundary-free singularity formation for Euler and Navier-Stokes: the abstract of arXiv:2509.14185 states that unstable singularities are hypothesized to play a role there.
- The sharp regularity at which weak solutions of Euler conserve energy, and which flows turbulence picks (admissibility, selection).
- Rigorous status of computer-found blow-up profiles: from numerical profile to proof, and for the unstable ones.
- Optimal rates and fluctuations for homogenization with correlated, degenerate or high-contrast coefficients; nonlinear and non-uniformly elliptic cases.
- Reliability and uncertainty quantification of machine-learned forecasts, long-time stability and extremes.
- Sample complexity and algorithms for cryo-EM with continuous heterogeneity, and for orbit recovery in general.
- Identifiability, uncertainty and decision-making in epidemic models, including network and behavioral feedback.
- Calibration and microscopic foundations of rough volatility; higher-order network dynamics; mean-field games.

### On-ramps
- Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge, 2002; De Lellis and Szekelyhidi, The $h$-principle and the equations of fluid dynamics, arXiv:1111.2700.
- Murray, Mathematical Biology I and II, Springer; Diekmann, Heesterbeek and Britton, Mathematical Tools for Understanding Infectious Disease Dynamics, Princeton, 2013.
- Stuart, Inverse problems: a Bayesian perspective, Acta Numerica 19 (2010), doi:10.1017/S0962492910000061; Arridge et al. above; Singer, arXiv:1803.06714.
- Armstrong, Kuusi and Mourrat, the monograph above; Pavliotis and Stuart, Multiscale Methods, Springer, 2008.

### Where the field talks
arXiv `math.AP`, `math.NA`, `physics.flu-dyn`, `q-bio.PE` and `q-bio.QM`, `math.OC`, `stat.ML`; journals SIAM Review, SIAM Journal on Applied Mathematics, Journal of Fluid Mechanics, Archive for Rational Mechanics and Analysis, Inverse Problems, Journal of Mathematical Biology, Acta Numerica [from memory]; the ICIAM congress, held every four years, and SIAM annual meetings [from memory]; Oberwolfach workshops.

## F1 Frontier map: instructions for this field
Search the listings named above for the last 24 months, with the SIAM Review and Acta Numerica surveys, the ICM 2026 proceedings and prize citations, and the ICIAM 2023 and 2027 programs [from memory]. Cover at least these threads: singularities and weak solutions in fluids, with the role of computers; weather and climate modeling with machine learning; learned priors and neural operators in inverse problems; quantitative homogenization; epidemic modeling and inference; cryo-EM and orbit recovery; rough volatility and mean-field games. Re-verify items 1 to 11, and in particular whether the unstable-singularity computations (item 3) have been turned into proofs. Tie each technique to a rung: weak solutions and cascade to R-AM-01, final size and Turing to R-AM-02, regularization and filters to R-AM-03, correctors to R-AM-04. State clearly which results are theorems, which are computer-assisted proofs, and which are empirical.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check current versions):
- Chen and Hou, arXiv:2210.07191 (stable nearly self-similar blow-up). Reproduce the ansatz and the weighted energy estimate on a model, such as the Constantin-Lax-Majda model [unverified], and find where the boundary is used.
- Gloria and Otto, arXiv:1510.08290. Reproduce the corrector estimate in the simplest setting, i.i.d. coefficients on $\mathbb Z^d$ with a spectral gap; a one-dimensional version is the reader's first task.
- Bandeira et al., arXiv:1712.10163. Reproduce the cyclic-shift case: the bispectrum recovers a generic signal, the power spectrum does not.
- Britton, Ball and Trapman (Science 2020). Reproduce the heterogeneous-susceptibility calculation of the herd-immunity threshold and compare with the homogeneous one.

Starter exercises (none were searched for novelty; treat all as likely known):
1. Compute the herd-immunity threshold for gamma-distributed susceptibility with a given coefficient of variation; compare with $1-1/R_0$. Known type.
2. Solve a one-dimensional random-conductivity problem numerically and compare the observed corrector fluctuation with the central-limit prediction of R-AM-04, P6. Known type.
3. Run a 2D Euler or Boussinesq simulation from a Luo-Hou-type initial condition and measure the growth rate of vorticity at the boundary. Probably known; the exercise is to see what resolution is required.
4. Compare Tikhonov, truncated SVD and a learned denoiser on a one-dimensional deconvolution problem and plot error against noise. Known type.
5. Write a diffusion-based posterior sampler for a toy linear inverse problem with a Gaussian-mixture prior; check against the exact posterior. Probably known.

## Honest notes
- Applied mathematics has no single frontier. The ladder gives breadth and four field rungs; no reader reaches the frontier of all five branches in 265 hours. F1 asks the reader to choose.
- The skeleton lists S23, S24, S27 and S30 for D-AM, with S27 and S30 marked light. S24 requires S22, which was not in D-AM's shared-rung row; S22 is added, which makes the ladder 24 hours longer. Readers with no wish for dispersive theory can drop S22 and S24 and pass R-AM-01 only as modeling, reading its Navier-Stokes beats from S24's statements.
- The skeleton's fifth topic (networks, finance, other domains) is written (R-AM-05) but kept optional.
- Machine-learned methods (weather prediction, neural operators, learned priors) are covered by statements and by F1, not by a rung: the field is moving faster than a rung can be fixed. The literature on learned solvers lacks theorems on reliability.
- Not covered: numerical analysis proper (see D-NA), optimization and control (D-OC), dynamical systems and chaos, kinetic theory, solid mechanics beyond linear elasticity, geophysical fluid dynamics, combustion and reacting flow, mathematical neuroscience beyond excitable cells.
- Not opened: the Clay problem statement, the ICM and ICIAM programs, journal versions of cited preprints. Items marked from memory or unverified were not checked.

---

---
id: R-AM-01
title: 'Continuum mechanics and fluid modeling'
kind: field
hours: 22
requires: [S24, T09.14, T09.06]
destinations: [D-AM]
moves_used: [CHARACTERIZE, APPROXIMATE, SYMMETRIZE, BOUND, LOCALIZE]
cast: [string-drum-rod, delta-and-bump, harmonic-log]
sources: ['Gurtin, An Introduction to Continuum Mechanics, Academic Press, 1981', 'Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'Batchelor, An Introduction to Fluid Dynamics, Cambridge University Press, 1967', 'Ciarlet, Mathematical Elasticity, Volume I: Three-Dimensional Elasticity, North-Holland, 1988', 'Frisch, Turbulence: The Legacy of A. N. Kolmogorov, Cambridge University Press, 1995', 'De Lellis and Szekelyhidi, The h-principle and the equations of fluid dynamics, arXiv:1111.2700']
---
# R-AM-01 Continuum mechanics and fluid modeling

## Purpose
The reader can derive the equations of continuum mechanics from balance laws, decide which terms matter in a given regime, and read the current mathematical literature on turbulence, singularities and weak solutions. S24 proved theorems about Euler and Navier-Stokes; this rung supplies the modeling that explains why those equations, and which simplified ones, describe real flows. It opens the fluid-dynamics side of applied mathematics.

## Reader arrives knowing
- Leray weak solutions, strong solutions, the Euler and Navier-Stokes regularity problems, Beale-Kato-Majda (S24).
- The wave equation, characteristics and shocks (T09.06); asymptotics, scaling and perturbation methods (T09.14).
- Divergence theorem, differential forms and vector calculus on domains (trunk, Books 8 and 9).

## Narrative arc
- Hook: A glass of water, a steel beam and the atmosphere obey equations that look different but come from one pattern: conserve mass, momentum and energy, then say how the material pushes back.
- Stakes: The pushback (the constitutive law) is not derived from the balance laws. Symmetry and observer-independence restrict it, and the restricted forms decide whether a flow is well posed.
- Turn: Scaling. The same Navier-Stokes system has boundary layers at high Reynolds number, thin films at low, shallow water in oceans, each a different limit with a different PDE.
- Payoff: The reader understands Kolmogorov's picture of turbulence, the mathematical meaning of Onsager's conjecture, and why computer-assisted proofs of singularities are now possible.
- Cliffhanger: Weak solutions of Euler can dissipate energy with no viscosity. Is that physics or pathology?

## Beats
1. [NEW] Kinematics and balance laws: material and spatial descriptions, flow map, Reynolds transport theorem, conservation of mass; Cauchy's theorem for the stress tensor and its symmetry from angular momentum (L3).
2. [MOVE:CHARACTERIZE] Constitutive laws: frame-indifference and isotropy restrict stress laws. Newtonian fluids have stress $-pI+\lambda(\operatorname{div}u)I+2\mu D$; linear elasticity has two Lame constants. Derive Euler, Navier-Stokes, Navier-Cauchy (L3 for incompressible Navier-Stokes).
3. [MOVE:APPROXIMATE] Nondimensionalization and regimes: Reynolds and Mach numbers; incompressible limit; boundary layers and Prandtl's equations; lubrication and thin films; shallow water (L2).
4. [NEW] Vorticity: Helmholtz and Kelvin theorems, vortex stretching, why two-dimensional Euler is globally well posed (Yudovich) and the three-dimensional problem is open; enstrophy (L2).
5. [MOVE:SYMMETRIZE] Linear elasticity: Navier-Cauchy equations, Korn's inequality, existence by Lax-Milgram, $P$ and $S$ waves; thin plates and rods as asymptotic limits (L2).
6. [MOVE:BOUND] Turbulence: Kolmogorov's $-5/3$ law from dimensional analysis and the energy cascade; the Constantin-E-Titi theorem that solutions of Euler with Holder exponent above $1/3$ conserve energy (L3 for the mollification proof); Onsager's conjecture below $1/3$ and convex integration (L1).
7. [MOVE:LOCALIZE] Singularities by computer: self-similar blow-up ansatz, the Luo-Hou scenario with a boundary, computer-assisted proofs, and neural-network search for profiles (L1). Why one needs stable and unstable profiles.

## Problems
**P1** [forge · prove · tags: APM-T-034] @beat-1 — Show the flow map has $\det D\phi=1$ for an incompressible flow ($\operatorname{div}u=0$) and conversely. *Why:* incompressibility as volume preservation, used throughout the rung.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-1 — From balance of angular momentum, prove the Cauchy stress tensor is symmetric. *Why:* the first use of symmetry to restrict a continuum law.
**P3** [wield · compute · tags: APM-P-018, APM-T-025] @beat-3 — Nondimensionalize Navier-Stokes with length $L$ and speed $U$ to get $\mathrm{Re}^{-1}$ in front of the Laplacian. Estimate Re for air past a car ($\nu\approx1.5\times10^{-5}\,\mathrm m^2/\mathrm s$, $U=30\,$m/s, $L=4\,$m) and for a bacterium. *Why:* numbers show which terms matter.
**P4** [wield · compute · tags: APM-P-025] @beat-3 — Solve steady flow between plates $y=\pm h$ with pressure gradient $-G$ and no-slip walls: $u=\tfrac{G}{2\mu}(h^2-y^2)$. Find the flux and its dependence on $h$. *Why:* the simplest exact solution, and the base of lubrication theory.
**P5** [forge · prove · tags: PDE-T-002] @beat-4 — On the torus show $\tfrac{d}{dt}\tfrac12\|u\|^2=-\nu\|\nabla u\|^2$ for smooth Navier-Stokes, using $\operatorname{div}u=0$ to kill the nonlinear term. Show enstrophy is conserved for 2D Euler and say which term fails in 3D. *Why:* energy and enstrophy are the two budgets of the cascade picture.
**P6** [connect · prove · tags: PDE-T-011, BOUND] @beat-6 — Mollify a solution $u$ of Euler at scale $\varepsilon$, show the energy flux is bounded by $C\|\delta_hu\|_{L^3}^3/\varepsilon$ with $|h|\sim\varepsilon$, and conclude energy conservation if $u\in L^3(B^{\alpha}_{3,\infty})$ with $\alpha>1/3$. *Why:* the easy half of Onsager's conjecture.
**P7** [probe · critique · tags: OBSTRUCT] @beat-7 — A numerical simulation shows the maximum of vorticity growing like a double exponential and levelling off. Explain what this does and does not say about blow-up. *Why:* how to read numerical evidence for singularities.

## Leaves the reader with
- Terms: flow map, Reynolds transport theorem, Cauchy stress, frame-indifference, Newtonian fluid, Reynolds number, boundary layer, vorticity, enstrophy, energy cascade, Kolmogorov spectrum, Onsager exponent $1/3$.
- Results: Navier-Stokes from balance laws and symmetry. Energy and enstrophy identities. Constantin-E-Titi (proved). Statements of Onsager's conjecture (resolved by convex integration), nonuniqueness of weak Navier-Stokes solutions, and computer-assisted blow-up.

## Removal test
Without this rung the fluid and continuum threads of D-AM have no modeling language: the reader meets Reynolds numbers, constitutive laws and Kolmogorov scalings only in papers that assume them.

## Builder notes
Follow Gurtin for beats 1 and 2, Majda-Bertozzi for 4, Ciarlet for 5, Frisch for 6, and the De Lellis-Szekelyhidi survey for the h-principle side. Check at build time the status of the recent blow-up results (see the destination file); for all claims about computer-assisted proofs distinguish a numerical profile, a rigorous approximation and a proof. Do not claim the Clay problem is solved.

---

---
id: R-AM-02
title: 'Mathematical biology'
kind: field
hours: 22
requires: [S23, S27, T09.09, T06.12]
destinations: [D-AM]
moves_used: [LINEARIZE, RANDOMIZE, DEFORM, APPROXIMATE, OBSTRUCT]
cast: [oscillator, random-walk, exponential]
sources: ['Murray, Mathematical Biology I and II, 3rd ed., Springer, 2002 and 2003', 'Keener and Sneyd, Mathematical Physiology, 2nd ed., Springer, 2009', 'Diekmann, Heesterbeek and Britton, Mathematical Tools for Understanding Infectious Disease Dynamics, Princeton University Press, 2013', 'Brauer, Castillo-Chavez and Feng, Mathematical Models in Epidemiology, Springer, 2019', 'Britton, Ball and Trapman, A mathematical model reveals the influence of population heterogeneity on herd immunity to SARS-CoV-2, Science 369 (2020), doi:10.1126/science.abc6810']
---
# R-AM-02 Mathematical biology

## Purpose
The reader can build, analyze and calibrate mathematical models of populations, infections, cells and tissues: deterministic and stochastic, in time and in space. They can read papers on epidemic modeling, excitable systems, pattern formation and model identification. The rung is the biological branch of applied mathematics.

## Reader arrives knowing
- Reaction-diffusion equations, traveling waves and the maximum principle (S23).
- Stochastic differential equations, Markov processes and generators (S27).
- Phase portraits, linearization, bifurcations and Lyapunov functions (T09.09).
- Gaussian processes and conditional expectation (T06.12).

## Narrative arc
- Hook: A single infected person at the start of an epidemic either infects many others and starts a wave, or fizzles out. The same number, the basic reproduction number, decides both the deterministic growth and the chance of a major outbreak.
- Stakes: Biological models are never exact. The skill is to know which qualitative conclusions survive the unknown details.
- Turn: Move between three views of one process: ODE for large populations, branching process for small ones, PDE when space matters. They are tied together by the same threshold.
- Payoff: The reader derives the final-size relation of an epidemic, the Turing instability for pattern formation, the speed of a Fisher-KPP front, and finds what data can and cannot identify.
- Cliffhanger: Heterogeneity changes everything. Herd immunity thresholds fall when the susceptible are more connected, and the earlier models were not wrong, only too homogeneous.

## Beats
1. [MOVE:LINEARIZE] Population dynamics: logistic growth, Lotka-Volterra predation and competition; equilibria, stability by the Jacobian, first integrals, structural instability (L3).
2. [NEW] Compartmental epidemic models: SIR, $R_0$ as the spectral radius of the next-generation operator, the final-size relation $s_\infty=s_0e^{-R_0(1-s_\infty)}$ (with $s_0=1$ in the limit of a small seed), vaccination and herd immunity (L3); heterogeneity and the effect of contact structure (L2).
3. [MOVE:RANDOMIZE] Stochastic models: branching process for the start of an epidemic, extinction probability as a fixed point of the generating function; chemical master equation and Gillespie's algorithm; the diffusion limit of density-dependent Markov chains (L2).
4. [NEW] Excitable media: Hodgkin-Huxley, the FitzHugh-Nagumo reduction, fast-slow systems and slow manifolds, relaxation oscillations, traveling pulses (L2).
5. [MOVE:DEFORM] Pattern formation: Turing's diffusion-driven instability, the dispersion relation, selection of wavelength; chemotaxis and the Keller-Segel system, critical mass in two dimensions (statement; L2).
6. [MOVE:APPROXIMATE] Space and age: Fisher-KPP fronts with speed $2\sqrt{rD}$, age-structured McKendrick-von Foerster equations, epidemics on networks (L2).
7. [MOVE:OBSTRUCT] Fitting models to data: structural and practical identifiability, sloppy parameter spaces, what a time series of case counts cannot tell you; Bayesian calibration (L2).

## Problems
**P1** [forge · prove · tags: DYN-T-016] @beat-1 — For $\dot x=x(a-by)$, $\dot y=y(-c+dx)$ find a first integral, prove orbits are closed, and show that adding a logistic term to the prey destroys the closed orbits. *Why:* a conservative model that is structurally unstable, and the first lesson on robustness.
**P2** [forge · prove · tags: DYN-T-010] @beat-2 — For SIR with $s+i+r=1$ derive $s=s_0e^{-R_0 r}$ along orbits and the final-size equation $s_\infty=s_0e^{-R_0(1-s_\infty)}$. For $R_0=2$ find the fraction ever infected. *Why:* an exact result from a nonlinear system, by an integral of motion.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — A population of two groups has next-generation matrix $K=\begin{pmatrix}2&1\\ 0.5&1\end{pmatrix}$. Compute $R_0$ as the spectral radius and the associated eigenvector. Interpret the eigenvector. *Why:* $R_0$ for heterogeneous populations.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — For a Poisson($R_0$) offspring branching process show the survival probability $\pi$ solves $1-\pi=e^{-R_0\pi}$. Compare with the equation for $1-s_\infty$ in P2 and explain the coincidence. *Why:* the two views of an epidemic share an equation.
**P5** [wield · compute · tags: DYN-T-009] @beat-5 — For $u_t=Du_{xx}+f(u,v)$, $v_t=\delta Dv_{xx}+g(u,v)$ with Jacobian $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, show a Turing instability needs $a+d<0$, $ad-bc>0$, $\delta a+d>0$ and $(\delta a+d)^2>4\delta(ad-bc)$. *Why:* the algebra of diffusion-driven instability.
**P6** [wield · prove · tags: PDE-T-038] @beat-6 — For $u_t=Du_{xx}+ru(1-u)$ look for traveling waves $u(x-ct)$ and show linearization at $u=0$ forces $c\ge2\sqrt{rD}$. *Why:* the minimal speed of Fisher-KPP from a discriminant.
**P7** [wield · algorithm · tags: RANDOMIZE, COMPUTE] @beat-3 — Implement Gillespie's algorithm for production at rate $k$ and degradation at rate $\gamma$ per molecule. Check that the stationary law is Poisson with mean $k/\gamma$. *Why:* the stochastic and deterministic pictures meet.
**P8** [probe · counterexample · tags: OBSTRUCT] @beat-7 — Observing only $y$ in $\dot y=-(k_1+k_2)y$, show $k_1,k_2$ cannot be separately identified. Give a second observation that fixes both. *Why:* structural nonidentifiability in its smallest form.

## Leaves the reader with
- Terms: compartmental model, basic reproduction number, next-generation matrix, final size, branching process, master equation, excitable system, slow manifold, Turing instability, chemotaxis, Fisher-KPP front, identifiability.
- Results: Final-size relation (proved). Extinction probability and its relation to $R_0$. Turing conditions. Minimal front speed $2\sqrt{rD}$. Gillespie's algorithm.

## Removal test
Without this rung, D-AM loses its biological branch; the reader cannot read epidemic-model, neuroscience or tissue-patterning papers.

## Builder notes
Follow Murray for beats 1, 4 and 5, Diekmann-Heesterbeek-Britton for 2 and 3, Keener-Sneyd for 4. Take Britton-Ball-Trapman as the worked example of heterogeneity in beat 2. Check at build time current literature on epidemic model calibration after 2020; treat the Flaxman et al. and other COVID-19 policy models as examples of how to read, not as authorities. Gillespie's paper is J. Phys. Chem. 81 (1977), 2340-2361.

---

---
id: R-AM-03
title: 'Inverse problems, imaging and data assimilation'
kind: field
hours: 22
requires: [S27, S30, T09.03, T09.11]
destinations: [D-AM]
moves_used: [APPROXIMATE, RANDOMIZE, EXTREMIZE, DUALIZE, OBSTRUCT]
cast: [function-spaces, matrices-2x2, gaussian-bell]
sources: ['Engl, Hanke and Neubauer, Regularization of Inverse Problems, Kluwer, 1996', 'Stuart, Inverse problems: a Bayesian perspective, Acta Numerica 19 (2010), doi:10.1017/S0962492910000061', 'Law, Stuart and Zygalakis, Data Assimilation: A Mathematical Introduction, Springer, 2015', 'Foucart and Rauhut, A Mathematical Introduction to Compressive Sensing, Birkhauser, 2013', 'Arridge, Maass, Oktem and Schonlieb, Solving inverse problems using data-driven models, Acta Numerica 28 (2019), doi:10.1017/S0962492919000059', 'Singer, Mathematics for cryo-electron microscopy, arXiv:1803.06714']
---
# R-AM-03 Inverse problems, imaging and data assimilation

## Purpose
The reader understands why recovering a cause from its effect is unstable, can regularize an inverse problem and quantify the uncertainty of the answer, and can read current papers on tomography, compressed sensing, data assimilation and learned priors for imaging. The rung opens the inverse-problems side of applied mathematics and the mathematics of cryo-electron microscopy.

## Reader arrives knowing
- Compact operators, singular value decomposition and the Fredholm alternative (T09.03).
- Conditioning, least squares, iterative solvers (T09.11).
- Stochastic differential equations, Gaussian measures and Markov processes (S27).
- Convex duality and subdifferentials, proximal methods (S30).

## Narrative arc
- Hook: Running the heat equation backward from a measurement of today's temperature to the temperature an hour ago amplifies noise without limit. Most useful measurements, from medical imaging to weather, are of this kind.
- Stakes: Without stabilization, the answer is noise. With the wrong stabilization, it is the prior in disguise.
- Turn: Regularization is a prior. Tikhonov's penalty is the log of a Gaussian density, and the Bayesian posterior supplies the answer together with its uncertainty.
- Payoff: The Kalman filter and ensemble methods as sequential Bayesian inference, compressed sensing as a theorem about exact recovery by convex optimization, and learned priors (diffusion models) as the current frontier.
- Cliffhanger: In cryo-electron microscopy the unknown is a molecule seen from unknown angles through huge noise. Only invariants of the group action can be estimated, and their sample complexity depends on the algebra.

## Beats
1. [RETURN:heat] Ill-posedness: Hadamard's conditions; a compact forward operator $A$ has singular values $\sigma_n\to0$, so $A^{-1}$ is unbounded; Picard's criterion for solvability; backward heat equation and deconvolution (L3).
2. [MOVE:APPROXIMATE] Regularization: truncated SVD, Tikhonov $x_\alpha=(A^*A+\alpha)^{-1}A^*y$, filter functions, the discrepancy principle; convergence rates under source conditions: error $O(\delta^{2/3})$ for $x^\dagger\in\operatorname{im}A^*A$ (L3 for Tikhonov).
3. [MOVE:RANDOMIZE] Bayesian inversion: prior and likelihood on a function space; linear Gaussian case, where the posterior mean is the Tikhonov solution and the posterior covariance is $(A^*\Gamma^{-1}A+C^{-1})^{-1}$ (L3); well-posedness of the posterior in the Hellinger distance (L2); MAP versus posterior mean; sampling by MCMC (L1).
4. [NEW] Tomography: the Radon transform, Fourier slice theorem, filtered back-projection, ill-posedness of order $1/2$, limited-angle data; Calderon's problem and the uniqueness theorem of Sylvester and Uhlmann in dimension $\ge3$ (statement; L2).
5. [MOVE:EXTREMIZE] Sparsity: basis pursuit, null space property, restricted isometry property; random matrices obey it with high probability (statement from S29 for those who have it); stable recovery (L2; null space property L3).
6. [NEW] Data assimilation: Kalman filter as Bayes for linear Gaussian dynamics (L3), extended and ensemble Kalman filters, variational methods 3DVar and 4DVar, particle filters and degeneracy in high dimension, Lorenz models as test beds (L2).
7. [MOVE:DUALIZE] Learned priors: plug-and-play, score-based generative models as reverse-time SDEs and posterior sampling for inverse problems; orbit recovery in cryo-EM and recovery from invariants (L1).

## Problems
**P1** [forge · prove · tags: ANA-P-037] @beat-1 — For compact self-adjoint $K$ with eigenpairs $(\lambda_n,\phi_n)$, $\lambda_n\to0$, show $Kx=y$ is solvable iff $\sum|\langle y,\phi_n\rangle|^2/\lambda_n^2<\infty$ (restricted to the closure of the range) and $K^{-1}$ is unbounded. *Why:* the structure of ill-posedness in one line.
**P2** [wield · estimate · tags: APM-T-028] @beat-1 — On $[0,\pi]$ with Dirichlet conditions, solve the heat equation backward from time $T$ for data with noise of size $\delta$ in each Fourier mode. Find the truncation level $N$ that minimizes the error and the resulting rate in $\delta$. *Why:* a worked case of regularization by truncation, with exponential ill-posedness.
**P3** [forge · prove · tags: APM-T-006, BOUND] @beat-2 — Show $x_\alpha-x^\dagger=-\alpha(A^*A+\alpha)^{-1}x^\dagger+(A^*A+\alpha)^{-1}A^*(y^\delta-y)$ and bound the two terms by $\alpha\|w\|$ and $\delta/(2\sqrt\alpha)$ when $x^\dagger=A^*Aw$. Optimize $\alpha$. *Why:* bias-variance trade-off with the correct exponent.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — If $x\sim N(0,C)$ and $y=Ax+\eta$, $\eta\sim N(0,\Gamma)$, prove the posterior is Gaussian with mean the minimizer of $\tfrac12|\Gamma^{-1/2}(y-Ax)|^2+\tfrac12|C^{-1/2}x|^2$ and covariance $(A^*\Gamma^{-1}A+C^{-1})^{-1}$. *Why:* the bridge between the two ways of stabilizing.
**P5** [forge · prove · tags: ANA-P-038] @beat-4 — In the plane prove the Fourier slice theorem: the one-dimensional Fourier transform of $Rf(\theta,\cdot)$ equals $\hat f$ on the line $\{\sigma\theta\}$. Deduce why inversion multiplies frequency content by $|\sigma|$. *Why:* tomography reduces to Fourier analysis, and the factor $|\sigma|$ measures instability.
**P6** [forge · prove · tags: EXTREMIZE, DUALIZE] @beat-5 — Show that if every nonzero $v\in\ker A$ satisfies $\|v_S\|_1<\|v_{S^c}\|_1$ for every $|S|\le s$, then each $s$-sparse $x$ is the unique solution of $\min\|z\|_1$ subject to $Az=Ax$. *Why:* the null space property: exact recovery by a convex program.
**P7** [wield · compute · tags: COMPUTE] @beat-6 — For $x_{k+1}=ax_k+\xi_k$, $y_k=x_k+\eta_k$ with variances $q$ and $r$ write the Kalman prediction and update, and solve for the steady-state error variance. *Why:* Bayesian filtering in the one case solvable by hand.
**P8** [probe · counterexample · tags: OBSTRUCT] @beat-7 — For signals in $\mathbb R^p$ observed up to cyclic shift, show the power spectrum $|\hat x|^2$ does not determine the orbit: find $x,x'$ with equal power spectra that are not shifts of each other. *Why:* why second moments are not enough in orbit recovery.

## Leaves the reader with
- Terms: ill-posed, singular values, Tikhonov regularization, source condition, discrepancy principle, posterior, MAP, Radon transform, null space property, restricted isometry, Kalman filter, ensemble Kalman filter, 4DVar, orbit recovery.
- Results: Picard's criterion. Tikhonov rates. Gaussian posterior formulas. Fourier slice theorem. Null space property implies recovery. Kalman filter.

## Removal test
Without this rung, D-AM cannot read imaging, assimilation or learned-prior papers, and D-NA, D-ST and D-OC lose their inverse-problems on-ramp.

## Builder notes
Follow Engl-Hanke-Neubauer for beats 1 and 2, Stuart for 3, Foucart-Rauhut for 5, Law-Stuart-Zygalakis for 6. For beat 7 follow the recent surveys named in the destination file and verify each one. The sample-complexity theory of orbit recovery is L1 here: cite Bandeira et al. (arXiv:1712.10163) and Singer's survey. Do not state sample-complexity exponents without checking the paper.

---

---
id: R-AM-04
title: 'Multiscale methods and homogenization'
kind: field
hours: 22
requires: [S23, S27, T09.14, T09.10]
destinations: [D-AM]
moves_used: [SPLIT, COMPACTIFY, RANDOMIZE, BOUND, APPROXIMATE]
cast: [function-spaces, random-walk, delta-and-bump]
sources: ['Bensoussan, Lions and Papanicolaou, Asymptotic Analysis for Periodic Structures, North-Holland, 1978', 'Jikov, Kozlov and Oleinik, Homogenization of Differential Operators and Integral Functionals, Springer, 1994', 'Armstrong, Kuusi and Mourrat, Quantitative Stochastic Homogenization and Large-Scale Regularity, Springer, 2019, doi:10.1007/978-3-030-15545-2', 'Pavliotis and Stuart, Multiscale Methods: Averaging and Homogenization, Springer, 2008', 'Gloria and Otto, The corrector in stochastic homogenization: optimal rates, stochastic integrability, and fluctuations, arXiv:1510.08290']
---
# R-AM-04 Multiscale methods and homogenization

## Purpose
The reader can replace a PDE or a stochastic system with rapidly oscillating or random coefficients by an effective one, prove the replacement is correct, and read the modern quantitative theory. This is the mathematics behind effective conductivity, composite materials, porous media and coarse-graining, and it connects to the derivation of fluid equations from particles.

## Reader arrives knowing
- Weak convergence, compactness, Sobolev spaces and the Lax-Milgram theorem (T09.02, T09.07).
- Elliptic regularity, maximum principle, Harnack and Schauder estimates (S23).
- Markov processes, generators and diffusions (S27).
- Asymptotic expansions, scaling and perturbation theory (T09.14); the ergodic theorem (T09.10).

## Narrative arc
- Hook: Layers of two materials conduct heat across the layers like resistors in series and along them like resistors in parallel. The average of the conductivities is wrong in one direction and right in the other.
- Stakes: A model with microstructure at scale $\varepsilon$ cannot be simulated at that scale. One needs an effective equation, and the question is whether the limit is determined by averages or by something subtler.
- Turn: The oscillating coefficient converges only weakly, so products of weakly convergent sequences do not behave. The cell problem and the corrector repair this.
- Payoff: The reader derives the homogenized matrix, proves convergence by oscillating test functions, and sees that for random media the same limit holds by the ergodic theorem, with rates governed by the corrector.
- Cliffhanger: How fast does the corrector grow? The answer depends on dimension, and the rate of convergence is the subject of current research.

## Beats
1. [NEW] The one-dimensional problem $-(a(x/\varepsilon)u_\varepsilon')'=f$: $a_\varepsilon\rightharpoonup\langle a\rangle$ weakly, but $u_\varepsilon$ converges to the solution with the harmonic mean $\langle a^{-1}\rangle^{-1}$, because the flux $a_\varepsilon u'_\varepsilon$ converges strongly (L3).
2. [MOVE:SPLIT] Two-scale expansion $u_\varepsilon=u_0(x)+\varepsilon u_1(x,x/\varepsilon)+\cdots$, the cell problem, the effective matrix $A^{\mathrm{hom}}$, and the variational formula $A^{\mathrm{hom}}\xi\cdot\xi=\min_\phi\int(\xi+\nabla\phi)\cdot A(\xi+\nabla\phi)$; Voigt and Reuss bounds (L3).
3. [MOVE:COMPACTIFY] Rigorous convergence: Tartar's method of oscillating test functions, the div-curl lemma, H-convergence; two-scale convergence of Nguetseng and Allaire; the first-order corrector estimate in $H^1$ (L2).
4. [MOVE:RANDOMIZE] Stochastic homogenization: stationary ergodic coefficients, the sublinear corrector, the Papanicolaou-Varadhan and Kozlov theorems; effective diffusivity of random walks in random environments (L2).
5. [MOVE:BOUND] Quantitative theory: variance and Efron-Stein-type estimates for the corrector, sensitivity and spectral gap; large-scale regularity of $a$-harmonic functions (Armstrong-Kuusi-Mourrat; Gloria-Otto); fluctuations of the corrector depend on dimension (statements; L1).
6. [NEW] Averaging and homogenization for ODEs and SDEs: fast-slow systems, Khasminskii averaging, diffusions with periodic drift, Taylor dispersion (L2).
7. [MOVE:APPROXIMATE] Numerical and learned multiscale methods: heterogeneous multiscale method, multiscale finite elements, localized orthogonal decomposition, machine-learned closures; coarse-graining of particle systems as homogenization (L1).

## Problems
**P1** [discover · counterexample · tags: ANA-P-031] @beat-1 — Show $\sin(x/\varepsilon)\rightharpoonup0$ weakly in $L^2(0,1)$ but $\sin^2(x/\varepsilon)\rightharpoonup\tfrac12$. Give two weakly convergent sequences whose product has the wrong weak limit. *Why:* the obstruction the whole theory has to handle.
**P2** [forge · prove · tags: SPLIT] @beat-1 — For $-(a_\varepsilon u_\varepsilon')'=f$ on $(0,1)$ with $u_\varepsilon(0)=u_\varepsilon(1)=0$, show $a_\varepsilon u_\varepsilon'$ is bounded in $H^1$, hence precompact in $L^2$, and deduce $u_\varepsilon\to u_0$ with $a^*=\langle a^{-1}\rangle^{-1}$. *Why:* the fully rigorous one-dimensional proof.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — For laminates $a=a(y_1)$ in $\mathbb R^2$ compute $A^{\mathrm{hom}}=\operatorname{diag}(\langle a^{-1}\rangle^{-1},\langle a\rangle)$. Interpret in terms of resistors. *Why:* a fully explicit effective matrix.
**P4** [forge · prove · tags: EXTREMIZE, DUALIZE] @beat-2 — Using the variational formula and the test function $\phi=0$, show $A^{\mathrm{hom}}\le\langle A\rangle$. State the dual variational principle and use it to obtain $A^{\mathrm{hom}}\ge\langle A^{-1}\rangle^{-1}$. *Why:* Voigt and Reuss bounds from two variational principles.
**P5** [forge · compute · tags: RANDOMIZE] @beat-4 — Let $a(x,\omega)$ be i.i.d. positive random variables on cells of the line, with $\mathbb E[a],\mathbb E[a^{-1}]<\infty$. Show the effective coefficient is $\mathbb E[a^{-1}]^{-1}$, not $\mathbb E[a]$, by the ergodic theorem. *Why:* the stochastic analog of beat 1.
**P6** [wield · estimate · tags: BOUND] @beat-5 — With $a_L=(\tfrac1L\int_0^La^{-1}(x)dx)^{-1}$ in the setting of P5, use the delta method to show $\operatorname{Var}(a_L)\approx(a^*)^4\operatorname{Var}(a^{-1})/L$. *Why:* the central-limit scaling that quantitative theory must reproduce.
**P7** [connect · explain · tags: APPROXIMATE] @beat-7 — Explain how the passage from the Boltzmann equation to the Euler or Navier-Stokes equations (Hilbert's sixth problem; see D-MP) is a homogenization problem. Identify the small parameter, the fast and slow variables and the cell problem. *Why:* connects applied homogenization to a landmark theorem in the destination for mathematical physics.

## Leaves the reader with
- Terms: oscillating coefficient, cell problem, corrector, effective matrix, H-convergence, two-scale convergence, stationary ergodic medium, large-scale regularity, averaging principle.
- Results: One-dimensional harmonic-mean law (proved). Variational formula and Voigt-Reuss bounds. Statement of periodic and stochastic homogenization. Statements of quantitative rates and large-scale regularity.

## Removal test
Without this rung, D-AM loses multiscale modeling, and D-AP and D-NA lose the link between homogenization and numerical multiscale methods.

## Builder notes
Follow Bensoussan-Lions-Papanicolaou and Jikov-Kozlov-Oleinik for beats 1 to 3; Pavliotis-Stuart for 6; Armstrong-Kuusi-Mourrat for 4 and 5. Dimension-dependence of the corrector (bounded in high dimension, growing slowly in two) is [from memory]: verify against Gloria-Otto and the AKM book before writing it. Do not prove any quantitative result; state them with their hypotheses.

---

---
id: R-AM-05
title: 'Networks, finance and mean-field models'
kind: field
hours: 22
requires: [S27, S30, T06.11]
destinations: [D-AM]
moves_used: [RANDOMIZE, SYMMETRIZE, DUALIZE, LOCALIZE, COMPUTE]
cast: [graphs, random-walk, gaussian-bell]
sources: ['Newman, Networks, 2nd ed., Oxford University Press, 2018', 'Shreve, Stochastic Calculus for Finance II: Continuous-Time Models, Springer, 2004', 'Follmer and Schied, Stochastic Finance: An Introduction in Discrete Time, 4th ed., de Gruyter, 2016', 'Gatheral, Jaisson and Rosenbaum, Volatility is rough, Quantitative Finance 18 (2018), arXiv:1410.3394', 'Battiston, Cencetti, Iacopini, Latora and coauthors, Networks beyond pairwise interactions: structure and dynamics, Physics Reports 874 (2020), arXiv:2006.01764']
---
# R-AM-05 Networks, finance and mean-field models

## Purpose
The reader can model dynamics on graphs, price a derivative from no-arbitrage, and pass from many interacting agents to a mean-field limit. The rung covers the applied domains of D-AM not treated elsewhere and prepares the reader for papers on network epidemics, rough volatility and mean-field games.

## Reader arrives knowing
- Stochastic integration, Ito's formula, Girsanov's theorem, Feynman-Kac (S27).
- Convex duality and the Fenchel transform (S30).
- Random walks, large deviations and the law of large numbers (T06.11).

## Narrative arc
- Hook: An option is a promise whose price is not an expected value under the real world but under a changed measure, and the change of measure is forced by the absence of free lunches.
- Stakes: The same pair of ideas, a graph and a stochastic process, describes a market, an epidemic and a neural population.
- Turn: Linear algebra of graphs (Laplacians, spectral gaps) governs consensus and synchronization; probability on graphs governs thresholds; martingales govern prices.
- Payoff: The Black-Scholes formula from replication, the epidemic threshold on a network from branching processes, and the empirical finding that volatility is rough.
- Cliffhanger: When $N$ agents interact through their average, the system collapses in the large-$N$ limit to one nonlinear Markov process.

## Beats
1. [RETURN:random-walk] Graph Laplacian: multiplicity of the zero eigenvalue, Fiedler value, consensus dynamics $\dot x=-Lx$, random walks on graphs and mixing, Kuramoto synchronization (L2).
2. [MOVE:RANDOMIZE] Random graphs with given degrees: the configuration model, giant component criterion $\langle k(k-1)\rangle>\langle k\rangle$ by branching processes, epidemic thresholds, the effect of heavy tails (L2). Hypergraphs and simplicial contagion (L1).
3. [MOVE:SYMMETRIZE] No-arbitrage: the binomial model, replication, risk-neutral probability, the fundamental theorems of asset pricing (L3 in the binomial model, L2 in general).
4. [MOVE:COMPUTE] Black-Scholes: geometric Brownian motion, hedging argument, the PDE, Feynman-Kac, the explicit formula by a Gaussian integral; Girsanov as the change to the risk-neutral measure (L3).
5. [NEW] Beyond Black-Scholes: local and stochastic volatility, the Heston model, implied volatility surface; rough volatility with Hurst exponent near $0.1$ (statement and the evidence of Gatheral-Jaisson-Rosenbaum; L1).
6. [MOVE:DUALIZE] Risk measures: convex and coherent measures, dual representation as a supremum over probability measures, entropic risk and CVaR (L2).
7. [MOVE:LOCALIZE] Mean-field limits: McKean-Vlasov equation, propagation of chaos by coupling, the idea of mean-field games and the master equation (L1).

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-1 — For an undirected graph show the multiplicity of the eigenvalue $0$ of the Laplacian equals the number of connected components. *Why:* algebra reads off topology.
**P2** [forge · prove · tags: DYN-T-002] @beat-1 — Show $\dot x=-Lx$ on a connected graph converges to the average of $x(0)$, at rate the second smallest eigenvalue. *Why:* consensus as the first dynamics on a graph.
**P3** [wield · compute · tags: RANDOMIZE] @beat-2 — In a configuration model with degree law $p_k$ show the excess degree has mean $\langle k(k-1)\rangle/\langle k\rangle$ and that an epidemic with transmissibility $T$ has threshold $T_c=\langle k\rangle/\langle k(k-1)\rangle$. Compute it for Poisson and for a degree law with infinite second moment. *Why:* the role of heterogeneity in thresholds.
**P4** [forge · prove · tags: OBSTRUCT] @beat-3 — In a one-period binomial model with up factor $u$, down factor $d$ and rate $e^{r\Delta}$, show no arbitrage holds iff $d<e^{r\Delta}<u$, and price a call by replication. *Why:* the risk-neutral probability as a consequence of no free lunch.
**P5** [wield · compute · tags: COMPUTE, ANA-T-015] @beat-4 — Under $dS=\sigma S\,dW+rS\,dt$ in the risk-neutral measure, compute $e^{-rT}\mathbb E[(S_T-K)^+]$ by a Gaussian integral and recover the Black-Scholes formula. *Why:* the formula from first principles.
**P6** [wield · algorithm · tags: RANDOMIZE] @beat-5 — Simulate fractional Brownian motion with $H=0.1$ by Cholesky factorization, and estimate $H$ from the scaling of $\mathbb E|X_{t+\Delta}-X_t|^q$ in $\Delta$. *Why:* the estimator behind the empirical case for rough volatility.
**P7** [wield · compute · tags: DUALIZE] @beat-6 — For $\rho(X)=\tfrac1\gamma\log\mathbb E[e^{-\gamma X}]$ show convexity and monotonicity, and compute $\rho$ for $X\sim N(\mu,\sigma^2)$: $-\mu+\gamma\sigma^2/2$. *Why:* a convex risk measure with an explicit dual.

## Leaves the reader with
- Terms: graph Laplacian, Fiedler value, configuration model, giant component, no-arbitrage, risk-neutral measure, replication, implied volatility, rough volatility, convex risk measure, McKean-Vlasov equation, propagation of chaos.
- Results: Zero-eigenvalue multiplicity. Consensus convergence. Network epidemic threshold. Binomial and Black-Scholes pricing. Entropic risk of a Gaussian.

## Removal test
Without this rung, D-AM loses its networks and finance branches; D-PR and D-OC lose a worked path to mean-field models.

## Builder notes
Follow Newman for beats 1 and 2, Shreve for 3 and 4, Follmer-Schied for 6. Check at build time the status of rough-volatility claims against current literature; they are empirical modeling statements, not theorems. Treat this rung as optional in the ladder; a reader interested only in fluids, biology or inverse problems skips it.
