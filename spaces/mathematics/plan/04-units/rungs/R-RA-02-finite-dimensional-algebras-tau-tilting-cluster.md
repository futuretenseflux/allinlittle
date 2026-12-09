---
id: R-RA-02
title: 'Finite-dimensional algebras: tilting, tau-tilting and cluster categories'
kind: field
hours: 24
requires: [R-RA-01, S36, S02]
destinations: [D-RA]
moves_used: [TRANSLATE, OBSTRUCT, DEFORM, ENCODE, CHARACTERIZE, SYMMETRIZE]
cast: [graphs, small-groups, polynomials]
sources: ['Assem, Simson and Skowronski, Elements of the Representation Theory of Associative Algebras, vol. 1, Cambridge University Press (2006)', 'Auslander, Reiten and Smalo, Representation Theory of Artin Algebras, Cambridge University Press (1995)', 'Adachi, Iyama and Reiten, tau-tilting theory, Compos. Math. 150 (2014), arXiv:1210.1036', 'Derksen, Weyman and Zelevinsky, Quivers with potentials and their representations I: Mutations, Selecta Math. 14 (2008), arXiv:0704.0649', 'Amiot, Cluster categories for algebras of global dimension 2 and quivers with potential, arXiv:0805.1035']
---
# R-RA-02 Finite-dimensional algebras: tilting, tau-tilting and cluster categories

## Purpose
S36 showed quiver representations and Gabriel's theorem. This rung treats arbitrary finite-dimensional algebras: their quivers with relations, their derived categories and equivalences between them, and the mutation theories (tilting, $\tau$-tilting, cluster tilting) that organize the field since 2000. The reader can read the papers of the Auslander-Reiten school and the links to cluster algebras and to Lie theory.

## Reader arrives knowing
- Quiver representations, path algebras, Gabriel's theorem and Auslander-Reiten theory to level L2, and cluster algebras at L2 (S36).
- Derived categories, triangulated categories and derived functors (S02).
- Artinian rings, projective covers, the radical, central simple algebras (R-RA-01).
- Cast: `graphs` for quivers and `polynomials` for the algebra $k[x]/(x^n)$.

## Narrative arc
- Hook: two algebras can look different, with different quivers, and have the same derived category. How can one tell, and what remains the same?
- Turn: tilting modules give the equivalences. Dropping the condition on projective dimension gives $\tau$-tilting modules, which mutate perfectly, like clusters.
- Payoff: the combinatorics of cluster algebras (clusters, mutations, $g$-vectors) appears inside module categories, and the lattice of torsion classes is read off from a poset of modules.
- Cliffhanger: for which algebras is the set of $\tau$-tilting modules finite, and what controls the infinite case?

## Beats
1. [NEW] Basic algebras as $kQ/I$ for an admissible ideal $I$; Cartan matrix, global dimension, Ext quiver, Nakayama algebras $kA_n/\mathrm{rad}^m$ with their Auslander-Reiten quiver (L3). Kernel: every basic finite-dimensional algebra over an algebraically closed field is a quotient of a path algebra.
2. [MOVE:TRANSLATE] Tilting: classical tilting modules and the Brenner-Butler theorem; APR tilts as reflection functors; derived equivalence and Rickard's theorem (derived equivalence if and only if a tilting complex exists) (statement, L2); Happel's equivalence for hereditary algebras (L2); what derived equivalence preserves: Cartan determinant, center, Hochschild cohomology.
3. [MOVE:DEFORM] $\tau$-tilting theory: support $\tau$-tilting modules, mutation and the Hasse quiver, the bijection with functorially finite torsion classes and with two-term silting complexes (Adachi-Iyama-Reiten, 2014; statements, L2). The example $k[x]/(x^2)$ and $kA_2$ by hand (L3).
4. [NEW] $g$-vectors, the fan of a $\tau$-tilting finite algebra, and wall-and-chamber structures: Demonet-Iyama-Jasso on $\tau$-tilting finite algebras and bricks, and Bruestle-Smith-Treffinger on stability and walls (L2 statements); Asai's semibricks (L1).
5. [MOVE:ENCODE] Quivers with potential and Jacobian algebras (Derksen-Weyman-Zelevinsky), the generalized cluster category (Amiot), cluster-tilting objects and mutation, categorification of cluster algebras (Fomin-Zelevinsky; Iyama-Reiten, Calabi-Yau tilting). Delta from beat 3: the category is $2$-Calabi-Yau and mutation is exchange.
6. [MOVE:OBSTRUCT] Counting and positivity: Kac's theorem on dimension vectors of indecomposables, Kac polynomials counting absolutely indecomposable representations over $\mathbb F_q$, and the positivity theorem of Hausel-Letellier-Rodriguez-Villegas (statement; L1); Bridgeland's scattering diagrams, Hall algebras and stability (L1). Tie to Ringel-Hall algebras and the quantum groups of R-QA-01 (L1).

## Problems
**P1** [wield · compute · tags: TRANSLATE] @beat-1 — Compute the Auslander-Reiten quiver of the Nakayama algebra $kA_3/\mathrm{rad}^2$ and list indecomposables with their dimension vectors. *Why:* the smallest algebra with relations where the quiver differs from a hereditary one.
**P2** [forge · prove · tags: TRANSLATE] @beat-2 — Show the path algebras of the two orientations $1\to2\leftarrow3$ and $1\to2\to3$ of $A_3$ are derived equivalent by an APR tilt, and that $kA_2$ and $k[x]/(x^2)$ are not derived equivalent. *Why:* a first equivalence and a first derived invariant, the number of simples.
**P3** [wield · classify · tags: DEFORM] @beat-3 — List all support $\tau$-tilting modules for $kA_2$ and for $k[x]/(x^2)$ and draw the mutation graphs: a pentagon for $kA_2$, matching the cluster complex of $A_2$, and a single edge for $k[x]/(x^2)$. *Why:* mutation made visible in the smallest nontrivial cases.
**P4** [wield · compute · tags: DEFORM] @beat-3 — For $kA_2$ check that every almost complete support $\tau$-tilting module has exactly two completions and write the exchange sequence for each mutation. *Why:* the mutation property is the theorem that makes the theory a theory.
**P5** [wield · compute · tags: ENCODE] @beat-5 — For the Kronecker quiver compute the indecomposable representations by dimension vector and match them with real roots and imaginary roots of the affine root system. *Why:* Kac's theorem in its first infinite-type example.
**P6** [connect · compute · tags: OBSTRUCT] @beat-6 — Count the absolutely indecomposable representations of the Kronecker quiver of dimension vector $(1,1)$ and $(2,2)$ over $\mathbb F_q$ and check the polynomial. *Why:* the Kac polynomial at the lowest level, where the positivity statement can be checked by hand.

## Leaves the reader with
- Terms: quiver with relations, Cartan matrix, tilting module, tilting complex, derived equivalence, support $\tau$-tilting module, torsion class, $g$-vector, quiver with potential, Jacobian algebra, cluster category, Kac polynomial.
- Results: Brenner-Butler and Rickard theorems (statements); the bijections of Adachi-Iyama-Reiten; the existence of mutation; categorification of cluster algebras by cluster categories; Kac's theorem.

## Removal test
Without it D-RA is rings only, and the reader cannot read the representation-theory papers of the last twenty years, nor the module-theoretic side of cluster algebras.

## Builder notes
Assem-Simson-Skowronski for beat 1 and tilting in beat 2, the Adachi-Iyama-Reiten paper for beat 3, the cited papers for beats 4 to 6 by statements only. Check at build time that Hausel-Letellier-Rodriguez-Villegas positivity is correctly stated (arXiv:1204.2375) and that no refinement to non-positive cases is missed.
