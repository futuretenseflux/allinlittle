---
id: R-GR-01
title: 'Finite groups: characters, local analysis and fusion'
kind: field
hours: 24
requires: [T05.10, T05.02, T05.03]
destinations: [D-GR, D-RT]
moves_used: [SPLIT, LOCALIZE, SYMMETRIZE, DOUBLE-COUNT, OBSTRUCT, INDUCT]
cast: [small-groups, roots-of-unity, solids]
sources: ['Isaacs, Character Theory of Finite Groups, Academic Press, 1976 (Dover reprint)', 'Isaacs, Finite Group Theory, AMS Graduate Studies in Mathematics 92, 2008', 'Aschbacher, Kessar and Oliver, Fusion Systems in Algebra and Topology, LMS Lecture Note Series 391, Cambridge University Press, 2011', 'Navarro, Character Theory and the McKay Conjecture, Cambridge University Press, 2018', 'Gorenstein, Lyons and Solomon, The Classification of the Finite Simple Groups, AMS Mathematical Surveys and Monographs 40, 1994 onward']
---
# R-GR-01 Finite groups: characters, local analysis and fusion

## Purpose
The reader learns the working toolkit of finite group theory beyond Sylow: characters to count and to prove structure, transfer and fusion to find normal subgroups, the shape of the classification of finite simple groups as a source of theorems, and the modern frame of blocks and fusion systems in which current conjectures (McKay, Alperin, Brauer) are stated. Afterwards the reader can read papers that reduce a statement to simple groups.

## Reader arrives knowing
- Sylow theorems, class equation, solvable and nilpotent groups, composition series (T05.02, T05.03).
- Complex characters, orthogonality, character tables of $S_3,S_4,A_5$, Maschke (T05.10, `small-groups`).
- Roots of unity and cyclotomic fields (T05.08, `roots-of-unity`).
- Tensor products and induced modules (T05.12).

## Narrative arc
- Hook: Burnside's $p^aq^b$ theorem says a group of order $p^aq^b$ is solvable; no proof avoiding characters is known that is short, because the problem is about orders and the proof is about algebraic integers.
- Turn: counting characters of $p'$-degree in a group and in the normalizer of a Sylow subgroup gives the same number, McKay's conjecture, now a theorem; this changes what "local" information is enough.
- Payoff: fusion systems abstract how Sylow subgroups sit inside the group; some exist for no group.
- Cliffhanger: every statement about all finite groups can be tried on simple groups first, but the list is long and the proof of the list is enormous.

## Beats
1. [MOVE:SPLIT] (L3) Characters in depth: induction and restriction, Frobenius reciprocity, Mackey, Clifford theory of normal subgroups. Burnside's $p^aq^b$ theorem; Frobenius's kernel theorem; $\operatorname{Irr}(G)$ and class sums. Kernel: a character value at an element of prime-power order is a sum of roots of unity, and orders force the value to vanish or be small.
2. [MOVE:LOCALIZE] (L3) Transfer and its consequences: Burnside's normal $p$-complement theorem, Frobenius's normal $p$-complement criterion, focal subgroup theorem, Gaschutz's theorem. Fitting subgroup, Schur-Zassenhaus, Hall subgroups of solvable groups (L2).
3. [NEW] (L2) $p$-local structure: $p$-constrained groups, the Thompson subgroup and $J$-lemma, Glauberman's $Z^*$ and ZJ theorems (statements). The idea that centralizers of involutions govern a simple group; the Feit-Thompson theorem as a map of an immense proof (L1).
4. [NEW] (L1 to L2) The classification: the list (cyclic, alternating, groups of Lie type, 26 sporadic), the structure of the proof, the second-generation proof of Gorenstein-Lyons-Solomon and the Aschbacher-Smith volume on quasithin groups. Applications that use only the list: primitive permutation groups, 2-transitive groups, Schreier's conjecture on outer automorphism groups of simple groups.
5. [NEW] (L2) Modular representation theory: $p$-blocks, defect groups, the Brauer correspondence, Brauer's first main theorem, Green correspondence. Brauer's height zero conjecture and the Alperin weight conjecture as statements.
6. [MOVE:SYMMETRIZE] (L2) Fusion systems: Puig's definition, saturation, the fusion system of a block and of a group; the Broto-Levi-Oliver connection to $p$-completed classifying spaces (L1); examples exotic fusion systems, including Solomon's and Ruiz-Viruel's. Kernel: a fusion system records which subgroups of a Sylow $p$-subgroup are conjugate in $G$ and by what maps.
7. [MOVE:OBSTRUCT] (L2) Reduction theorems and the 2022 to 2025 breakthroughs: Isaacs-Malle-Navarro's reduction of McKay's conjecture to an inductive condition on simple groups; proof by Cabanes and Spath (arXiv:2410.20392); completion of one direction of Brauer's height zero conjecture for odd primes by Malle, Navarro, Schaeffer Fry and Tiep (arXiv:2209.04736). What a reduction to simple groups does and what it requires of the classification.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove that a nonabelian finite simple group has no conjugacy class whose size is a power of a prime greater than one, using column orthogonality and algebraic integers. *Why:* the lemma that feeds Burnside's theorem.
**P2** [wield · prove · tags: LOCALIZE] @beat-2 — Use transfer to show that a group of order $4m$ with $m$ odd and cyclic Sylow 2-subgroup has a normal 2-complement. *Why:* a standard exam use of transfer.
**P3** [wield · compute · tags: COMPUTE] @beat-1 — Compute the character table of $A_5$ from that of $S_5$ using Clifford theory. *Why:* restriction to index 2 done by method.
**P4** [discover · compute · tags: DOUBLE-COUNT] @beat-5 — For $S_4$ and $p=2$, count irreducible characters of odd degree and compare with the odd-degree characters of the normalizer of a Sylow 2-subgroup. *Why:* experience McKay's conjecture before meeting it.
**P5** [wield · classify · tags: SYMMETRIZE] @beat-6 — Determine the saturated fusion systems on $\mathbb{Z}/p\times\mathbb{Z}/p$ and say which come from groups. *Why:* the simplest classification in the theory.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A paper proves a statement for all simple groups and concludes it for all finite groups. List what must be checked about the inductive condition. *Why:* teaches the shape of reduction arguments.
**P7** [connect · compute · tags: LOCALIZE] @beat-3 — For $p=3$ compute the normalizer of a Sylow 3-subgroup in $A_5$ and in $S_5$, and say what each remembers about fusion in the whole group. *Why:* makes "local" concrete by comparing a group with its $p$-local subgroup.

## Leaves the reader with
- Terms: induced character, Clifford theory, transfer, $p$-block, defect group, fusion system, saturated, inductive condition.
- Results: Burnside $p^aq^b$; Frobenius kernel; normal $p$-complement criteria; statement of classification; Brauer's first main theorem; McKay's conjecture is a theorem (statement).

## Removal test
D-GR loses finite group theory proper, the largest part of math.GR by volume, and D-RT loses the modular representation theory that D-GR hands it.

## Builder notes
Isaacs for beats 1 and 2, Aschbacher-Kessar-Oliver for beat 6, Navarro for beats 5 and 7. For 4, state facts without proof and cite Gorenstein-Lyons-Solomon. Check at build time: the proof status of the Alperin weight conjecture and the remaining case of Brauer's height zero conjecture at $p=2$ [unverified].
