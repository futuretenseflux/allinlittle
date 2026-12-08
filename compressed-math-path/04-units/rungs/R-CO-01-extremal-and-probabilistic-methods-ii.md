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
