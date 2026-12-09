---
id: R-AC-02
title: 'Homological conjectures and perfectoid methods'
kind: field
hours: 24
requires: [S16, R-AC-01]
destinations: [D-AC]
moves_used: [TRANSFER, COMPLETE, OBSTRUCT, LOCALIZE, TRANSLATE, CHARACTERIZE]
cast: [padics, polynomials, integers]
sources: ['Hochster, Homological conjectures, old and new, Illinois J. Math. 51 (2007) [from memory, check]', 'Bruns and Herzog, Cohen-Macaulay Rings, rev. ed., Cambridge University Press, 1998', 'Scholze, Perfectoid spaces, Publ. Math. IHES 116 (2012)', 'Andre, La conjecture du facteur direct, arXiv:1609.00345 (Publ. Math. IHES 127, 2018)', 'Bhatt, Cohen-Macaulayness of absolute integral closures, arXiv:2008.08070', 'Heitmann and Ma, Extended plus closure in complete local rings, arXiv:1708.05761', 'Roberts, Multiplicities and Chern Classes in Local Algebra, Cambridge University Press, 1998']
---
# R-AC-02 Homological conjectures and perfectoid methods

## Purpose
The reader learns the homological conjectures of local algebra, how they were reduced to the existence of big Cohen-Macaulay algebras, and how perfectoid methods established that existence in mixed characteristic. Afterwards the reader can read the current papers on big Cohen-Macaulay algebras, extended plus closure and perfectoid singularities, and knows what remains open.

## Reader arrives knowing
- Depth, Cohen-Macaulay and Gorenstein rings, Auslander-Buchsbaum, local cohomology, Hilbert-Samuel multiplicity (S16).
- Frobenius, tight closure, $R^+$ and the Hochster-Huneke theorem in characteristic $p$ (R-AC-01).
- $p$-adic fields, completion, $\mathbb{Z}_p$ and Witt vectors as inverse limits (T10.02).
- Extensions of valuations, Krull-Akizuki and integral closure (T10.04, T10.05).

## Narrative arc
- Hook: a regular local ring $R$ and a finite extension $S$. Does $R$ split off from $S$ as an $R$-module? In equal characteristic $0$ yes by the trace, in characteristic $p$ yes by Frobenius (Hochster), in mixed characteristic only in low dimension until Andre in 2016. This is the direct summand conjecture.
- Turn: an $R$-algebra $B$, not Noetherian, on which every system of parameters of $R$ is a regular sequence is a big Cohen-Macaulay algebra; one such algebra over $R$ implies the whole cluster of conjectures. In characteristic $p$, $R^+$ provides it. In mixed characteristic, Hochster-Huneke's method fails and perfectoid theory (tilting) must substitute.
- Payoff: André's proof of the direct summand conjecture, big Cohen-Macaulay algebras in all dimensions (André, Heitmann-Ma), Bhatt's theorem that $R^+$ itself is Cohen-Macaulay modulo $p$, and the definitions of singularities by perfectoid big Cohen-Macaulay algebras.
- Cliffhanger: Serre's positivity conjecture on intersection multiplicities, and the construction of canonical (functorial) big Cohen-Macaulay algebras.

## Beats
1. [NEW] The homological conjectures: direct summand, monomial, canonical element, improved new intersection, syzygy, Bass question, Auslander zero-divisor, Serre's vanishing and positivity conjectures (statements with the known implications among them; L2). Kernel: a big CM algebra over $R$ implies the direct summand, monomial, canonical element and syzygy conjectures and several more, by counting depth.
2. [MOVE:TRANSFER] The equicharacteristic case: Hochster-Huneke show that $R^+$ in characteristic $p$ is big CM; reduction mod $p$ gives characteristic $0$ (Artin approximation, L2); Hochster's dimension $\le 3$ in mixed characteristic via Heitmann's theorem (statement, L1). The delta: nothing like Frobenius exists on a mixed characteristic ring.
3. [MOVE:COMPLETE] Perfectoid rings and tilting: perfectoid $\mathbb{Z}_p$-algebras, tilt $R^\flat=\varprojlim_{x\mapsto x^p}R/p$, the tilting equivalence of Scholze (statement, L2), almost mathematics (L2), the cyclotomic tower $\mathbb{Z}_p[p^{1/p^\infty}]$ as the model perfectoid ring. Kernel: in a perfectoid ring Frobenius on $R/p$ is surjective, so the tilt is a characteristic-$p$ perfect ring that records $R$.
4. [MOVE:LOCALIZE] André's perfectoid Abhyankar lemma: a finite cover of a perfectoid ring that is etale after inverting $f$ becomes almost etale after adjoining $f^{1/p^\infty}$ (statement, L2) and the proof of the direct summand conjecture from it: reduce to unramified complete regular local rings $V[[x_2,\dots,x_d]]$ and Kummer covers (L2). Kernel: after adjoining all $p$-power roots of $f$ the ramification along $f$ is almost gone, and almost etale covers of a perfectoid ring correspond to finite etale covers of its tilt.
5. [NEW] Big Cohen-Macaulay algebras in mixed characteristic: André's flatness lemma and the construction of a perfectoid big CM algebra (L2 statement; Bhatt's simplification, L1); the extended plus closure of Heitmann and Ma and colon-capturing in complete local rings (statement, L2); Bhatt's theorem that $R^+/p^n$ is Cohen-Macaulay for an excellent Noetherian domain $R$ (statement, L1: log prismatic cohomology is beyond the ladder).
6. [MOVE:TRANSLATE] Consequences and the dictionary: singularities defined by perfectoid big CM algebras (Ma-Schwede); perfectoid purity (Bhatt-Ma-Patakfalvi-Schwede-Tucker-Waldron-Witaszek); why these definitions reproduce klt singularities and multiplier ideals in characteristic $0$ (statements, L1; check at build time); the link to the minimal model program in mixed characteristic (R-AG-04 beat 7).
7. [MOVE:OBSTRUCT] What remains open: Serre positivity, the full strength of tight-closure-like properties in mixed characteristic, whether big CM algebras can be made canonical (functorial). Roberts's work on vanishing, Gabber's observations. Check at build time (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Show that the direct summand conjecture holds for $R\to S$ with $S$ a finite extension when $R$ contains $\mathbb{Q}$ (trace argument) and when $S$ is a domain module-finite over a regular ring of characteristic $p$ via Frobenius. *Why:* the two classical cases that fail to extend.
**P2** [wield · prove · tags: OBSTRUCT] @beat-1 — Show that a big Cohen-Macaulay algebra $B$ over a regular local ring $R$ is faithfully flat over $R$. Deduce that $R\to S$ splits for every module-finite extension $S$ for which a big Cohen-Macaulay $S$-algebra exists. *Why:* the reduction the whole rung relies on.
**P3** [wield · compute · tags: COMPLETE] @beat-3 — Show that $\mathbb{Z}_p[p^{1/p^\infty}]^\wedge$ is perfectoid and compute its tilt as $\mathbb{F}_p[[t^{1/p^\infty}]]$. *Why:* the standard example behind tilting.
**P4** [wield · prove · tags: LOCALIZE] @beat-4 — State and prove the classical Abhyankar lemma for a discrete valuation ring and a Kummer extension, then explain the corresponding statement in the perfectoid setting. *Why:* the reader sees why adjoining $p$-power roots tames ramification.
**P5** [connect · explain · tags: TRANSFER] @beat-2 — List which steps of the Hochster-Huneke proof of big CM algebras use Frobenius and say which perfectoid substitute is used for each. *Why:* locates exactly the break in the dictionary.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — For which of the nine conjectures in beat 1 does the existence of a big CM algebra give the result immediately and for which does it not? *Why:* separates what is settled from what is only reduced.

## Leaves the reader with
- Terms: homological conjectures; big Cohen-Macaulay algebra; perfectoid ring; tilt; almost mathematics; Abhyankar lemma; plus closure, extended plus closure; perfectoid purity.
- Results: existence of big Cohen-Macaulay algebras in all characteristics (statement, André and the constructions that followed); direct summand conjecture (statement); Bhatt's theorem (statement).
- Moves: TRANSFER with its dictionary break; COMPLETE through tilting.

## Removal test
Without it D-AC loses its flagship result of the past decade and R-AC-04's mixed-characteristic statements. D-NTA readers lose the entry to perfectoid methods from the algebra side, though their own rung R-NTA covers perfectoid spaces.

## Builder notes
Hochster's survey carries beat 1; Scholze's paper and Bhatt's expository account (check title at build time) carry beat 3; André's paper and Heitmann-Ma carry beats 4 and 5. Pitfalls: the existence theorem has several proofs, and the statement about $R^+$ being Cohen-Macaulay depends on the version (mod $p$ versus integral). Do not state Serre positivity as solved. Keep the perfectoid material at L2 and treat prismatic methods as L1.
