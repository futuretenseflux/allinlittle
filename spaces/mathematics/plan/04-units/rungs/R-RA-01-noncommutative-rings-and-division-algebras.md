---
id: R-RA-01
title: 'Noncommutative rings, central simple algebras and Brauer groups'
kind: field
hours: 24
requires: [T05.11, T05.12, T07.11, T05.07]
destinations: [D-RA]
moves_used: [OBSTRUCT, LOCALIZE, EXTEND, GLUE, CHARACTERIZE, TRANSFER]
cast: [three-sphere, matrices-2x2, polynomials, padics, finite-fields]
sources: ['Lam, A First Course in Noncommutative Rings, 2nd ed., Springer GTM 131 (2001)', 'McConnell and Robson, Noncommutative Noetherian Rings, AMS Graduate Studies in Mathematics 30 (2001)', 'Krause and Lenagan, Growth of Algebras and Gelfand-Kirillov Dimension, rev. ed., AMS Graduate Studies in Mathematics 22 (2000)', 'Gille and Szamuely, Central Simple Algebras and Galois Cohomology, 2nd ed., Cambridge University Press (2017)', 'de Jong and Perry, The period-index problem and Hodge theory, arXiv:2212.12971 (2022)']
---
# R-RA-01 Noncommutative rings, central simple algebras and Brauer groups

## Purpose
The trunk's rings were commutative, with noncommutativity met only in matrix algebras and group algebras. This rung gives the structure theory of general rings: radicals, Noetherian rings and localization without commutativity, growth, and the classification of division algebras by the Brauer group. Afterwards the reader can read papers on rings and algebras and see which questions are classical, solved, or open.

## Reader arrives knowing
- Semisimple rings, Artin-Wedderburn, the Jacobson radical and the group algebra (T05.11).
- Modules over a ring, the structure theorem over a principal ideal domain (T05.07); tensor products of algebras (T05.12).
- Derived functors, Ext and Tor (T07.11).
- Cast: quaternions and the 3-sphere (`three-sphere`), $\mathbb{Q}_p$ (`padics`), $\mathbb F_q$.

## Narrative arc
- Hook: Frobenius showed in 1878 that the only finite-dimensional real division algebras are $\mathbb R$, $\mathbb C$ and the quaternions. Which fields have more, and how many?
- Turn: tensoring two central simple algebras gives a third. The classes form a group, the Brauer group, and the group measures the obstruction to a field being "algebraically complete" for algebras.
- Payoff: division algebras over $\mathbb Q_p$, $\mathbb R$, finite fields and number fields are classified, and the open period-index problem is a precise statement about how far the classification extends.
- Cliffhanger: a ring need not be commutative, semisimple or even Noetherian, and some of the simplest questions about nil rings are still open.

## Beats
1. [NEW] General rings: left versus right modules, prime, primitive and semiprimary rings, the Jacobson density theorem, lifting idempotents, projective covers and Nakayama (L3). Kernel: the radical of an Artinian ring is nilpotent and the quotient is semisimple.
2. [MOVE:LOCALIZE] Noetherian rings: Weyl algebras and enveloping algebras as examples (cast `polynomials`: $[x,\partial]=1$), Ore localization, Goldie's theorem (L2), Gelfand-Kirillov dimension and Bernstein's inequality (L3 for the first Weyl algebra). Delta from the commutative case: one must ask for the Ore condition.
3. [MOVE:CHARACTERIZE] Central simple algebras: Skolem-Noether, the double centralizer theorem, splitting fields, cyclic algebras $(a,b)_\omega$, quaternion algebras (L3). The Brauer group $\mathrm{Br}(k)$ as GLUE of classes under $\otimes$: $\mathrm{Br}(\mathbb R)=\mathbb Z/2$, $\mathrm{Br}(\mathbb F_q)=0$, $\mathrm{Br}(\mathbb Q_p)=\mathbb Q/\mathbb Z$, and the exact sequence of class field theory for $\mathbb Q$ (statements; L2).
4. [MOVE:OBSTRUCT] $\mathrm{Br}(k)=H^2(\mathrm{Gal}(\bar k/k),\bar k^\times)$ stated; crossed products; period divides index and index divides a power of period. The Merkurjev-Suslin theorem that every element of the $n$-torsion is a sum of symbols (L1). The period-index problem for function fields of surfaces: de Jong, Lieblich, de Jong-Perry (L1, from the abstracts).
5. [MOVE:TRANSFER] Nil rings: Jacobson radical against nil radical, Kurosh and Burnside-type problems, Golod-Shafarevich algebras (statement; L2), Koethe's conjecture and its equivalent forms (L1), and the affine nil algebra of finite Gelfand-Kirillov dimension (Lenagan-Smoktunowicz, L1).
6. [MOVE:EXTEND] Nonassociative algebras: composition algebras, the Cayley-Dickson doubling, Hurwitz's theorem that they have dimension 1, 2, 4 or 8 (L2), octonions inside the quaternions' world, and the shape of Jordan and modular Lie algebras (Premet-Strade for characteristic above 3; L1).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that for an Artinian ring $R$ the radical is nilpotent and $R/\mathrm{rad}(R)$ is semisimple. *Why:* the structure theorem every later algebra uses.
**P2** [wield · compute · tags: LOCALIZE] @beat-2 — Prove the first Weyl algebra $A_1(k)$ is a simple Noetherian domain of Gelfand-Kirillov dimension 2 in characteristic zero, and find a nonzero proper ideal in characteristic $p$. *Why:* the Ore condition and the dependence on characteristic in one example.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-3 — Prove that the quaternion algebra $(a,b)_k$ is a division algebra or $M_2(k)$, and compute for which $(a,b)$ over $\mathbb R$ and over $\mathbb Q_p$ it splits. *Why:* the algebra behind the Brauer group's simplest cases.
**P4** [wield · compute · tags: GLUE] @beat-3 — Compute $\mathrm{Br}(\mathbb F_q)=0$ using Wedderburn's little theorem, and show $\mathrm{Br}(\mathbb R)=\mathbb Z/2$ using Frobenius. *Why:* the base cases of the classification.
**P5** [connect · prove · tags: OBSTRUCT] @beat-4 — For a cyclic algebra $(a,b)_\omega$ of degree $n$ over $k$ show that its class in $\mathrm{Br}(k)$ has order dividing $n$, so the period divides the index and the index divides $n$. *Why:* the first concrete use of the period-index vocabulary.
**P6** [probe · prove · tags: TRANSFER] @beat-5 — Show that $R[x]$ is nil when $R$ is a commutative nil ring, say exactly where commutativity is used, and why the argument fails for a noncommutative nil ring. *Why:* locates the content of Koethe's conjecture, which asks about the noncommutative case.

## Leaves the reader with
- Terms: primitive ring, Ore condition, Goldie ring, Gelfand-Kirillov dimension, central simple algebra, cyclic algebra, Brauer group, period, index, composition algebra.
- Results: Skolem-Noether and the double centralizer theorem; the Brauer groups of $\mathbb R$, finite fields and local fields; Hurwitz's theorem; the statements of Merkurjev-Suslin and of the period-index problem.

## Removal test
Without it D-RA has no general ring theory and no division algebras; the rest of the ladder would assume finite-dimensionality or commutativity throughout.

## Builder notes
Lam for beats 1 and 3, McConnell-Robson for beat 2, Gille-Szamuely for beats 3 and 4; the period-index and nil-ring beats are read from abstracts and must be re-checked at build time. State the current status of Koethe's conjecture only after checking it.
