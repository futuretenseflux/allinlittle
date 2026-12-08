---
id: S10
title: 'Algebraic groups'
kind: shared
hours: 22
requires: [T10.08, T08.05, T05.09]
destinations: [D-RT, D-NTA, D-AG, D-GR]
moves_used: [SPLIT, FIX, CHARACTERIZE, GLUE, DOUBLE-COUNT, DUALIZE]
cast: [matrices-2x2, finite-fields, projective-plane, small-groups]
sources: ['Humphreys, Linear Algebraic Groups, GTM 21, Springer, 1975', 'Springer, Linear Algebraic Groups, 2nd ed., Progress in Mathematics 9, Birkhäuser, 1998', 'Borel, Linear Algebraic Groups, 2nd ed., GTM 126, Springer, 1991', 'Milne, Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field, Cambridge Studies in Advanced Mathematics 170, 2017', 'Malle and Testerman, Linear Algebraic Groups and Finite Groups of Lie Type, Cambridge Studies in Advanced Mathematics 133, 2011', 'Carter, Finite Groups of Lie Type: Conjugacy Classes and Complex Characters, Wiley, 1985']
---
# S10 Algebraic groups

## Purpose
The reader learns the algebraic counterpart of compact and complex Lie groups: groups that are
varieties, defined over any field. This is the setting of the Langlands program, of geometric
representation theory and of the finite simple groups of Lie type. Afterwards the reader can
find Borel subgroups, tori and root data of the classical groups, use the Borel fixed point
theorem, decompose flag varieties into Bruhat cells and count their points over finite
fields, and recognize $GL_n(\mathbb F_q)$, $SL_2(\mathbb F_q)$ and their relatives as fixed points
of Frobenius.

## Reader arrives knowing
- Affine and projective varieties, morphisms, dimension, smoothness, completeness of projective varieties (T10.08).
- Root systems, Weyl groups, Dynkin diagrams, the classification statement for semisimple Lie algebras (T08.05).
- Lie groups and their Lie algebras, the exponential map (T08.04).
- Jordan form and the structure theorem for modules over $k[x]$ (T05.07); finite fields (T05.09).

## Narrative arc
- Hook: $SL_2$ and $PGL_2$ have the same Lie algebra and the same roots over $\mathbb C$, yet $SL_2(\mathbb F_q)$ and $PGL_2(\mathbb F_q)$ are different groups. What extra datum distinguishes them?
- Turn: solvable connected groups acting on complete varieties have fixed points; this one theorem produces Borel subgroups, their conjugacy, and the flag variety.
- Payoff: root data classify reductive groups over algebraically closed fields; the Bruhat decomposition counts points of flag varieties; Frobenius fixed points give finite groups of Lie type.

## Beats
1. [NEW] Affine algebraic groups as varieties with group laws, and as functors (S03 not required; T10.08 language suffices); the Hopf algebra $k[G]$; identity component; every affine algebraic group is a closed subgroup of some $GL_n$ (L3; kernel: translation acts locally finitely on $k[G]$; a finite-dimensional stable subspace containing generators gives a faithful representation).
2. [MOVE:SPLIT] Jordan decomposition $g=g_sg_u$ in any affine algebraic group, preserved by homomorphisms (L3 for $GL_n$, L2 in general); semisimple and unipotent elements; unipotent groups are nilpotent.
3. [MOVE:DUALIZE] Diagonalizable groups and tori: the anti-equivalence with finitely generated abelian groups (without $p$-torsion in characteristic $p$) via characters; rigidity of tori; $\operatorname{Aut}(\mathbb G_m^n)=GL_n(\mathbb Z)$.
4. [MOVE:FIX] The Borel fixed point theorem (L3; kernel: an orbit of minimal dimension is closed, hence complete, and induction on the derived series fixes a point). Lie-Kolchin as a corollary; Borel subgroups are conjugate; parabolic subgroups are those $P$ with $G/P$ complete; flag varieties $G/B$.
5. [NEW] Reductive and semisimple groups; maximal tori and roots; root data $(X,\Phi,X^\vee,\Phi^\vee)$; $SL_2$ versus $PGL_2$ versus $GL_2$; the Weyl group $N(T)/T$; the isogeny and isomorphism theorems and the classification statement (L2).
6. [MOVE:GLUE] The Bruhat decomposition $G=\bigsqcup_{w\in W}BwB$; Schubert cells of $G/B$ are affine spaces of dimension $\ell(w)$ (L2 proof, L3 use).
7. [MOVE:CHARACTERIZE] Groups over non-closed fields (L1): forms, $SO(p,q)$, units of quaternion algebras, split versus anisotropic tori, $H^1(k,\operatorname{Aut}G)$ as the classifying set.
8. [MOVE:DOUBLE-COUNT] Finite groups of Lie type (L2): $G(\mathbb F_q)=G^F$ for a Frobenius $F$; Lang's theorem ($g\mapsto g^{-1}F(g)$ is onto for connected $G$) and its consequences; orders of $GL_n(\mathbb F_q)$ and $SL_2(\mathbb F_q)$ from Bruhat cells; Deligne-Lusztig theory named (L1).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that every affine algebraic group is isomorphic to a closed subgroup of some $GL_n$. *Why:* the reader proves the linearity theorem that makes "affine" and "linear" synonyms.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Find the Jordan decomposition of a given non-diagonalizable $3\times3$ matrix; show that in characteristic $p$ every element of order $p$ in $GL_n(k)$ is unipotent. *Why:* fluency, and the characteristic-$p$ phenomenon used in modular representation theory.
**P3** [wield · classify · tags: DUALIZE] @beat-3 — Compute the character groups of $\mathbb G_m^n$ and $\mu_n$; prove $\operatorname{Aut}(\mathbb G_m^n)\cong GL_n(\mathbb Z)$. *Why:* the dictionary between tori and lattices, and rigidity.
**P4** [probe · counterexample · tags: FIX] @beat-4 — Show $SL_2$ acting on $\mathbb P^1$ has no fixed point, and $\mathbb G_a$ acting on $\mathbb A^1$ by translation has none. Which hypothesis of Borel's theorem fails in each case? *Why:* both hypotheses (solvable, complete) are needed.
**P5** [wield · compute · tags: GLUE] @beat-6 — For $GL_3$, list the six Bruhat cells of the flag variety with their dimensions, and show $|GL_3/B(\mathbb F_q)|=(1+q)(1+q+q^2)$. *Why:* Bruhat cells as a counting device.
**P6** [wield · compute · tags: DUALIZE] @beat-5 — Write down the root data of $SL_2$, $PGL_2$ and $GL_2$. Show those of $SL_2$ and $PGL_2$ are dual, and that the isogeny $SL_2\to PGL_2$ has kernel $\mu_2$, which is not reduced in characteristic $2$. *Why:* answers the hook; root data see what the root system cannot.
**P7** [wield · compute · tags: DOUBLE-COUNT] @beat-8 — Compute $|GL_n(\mathbb F_q)|$ by counting bases and again from the Bruhat decomposition; deduce $|SL_2(\mathbb F_q)|=q(q^2-1)$. *Why:* two counts of one number, the second generalizing to every finite group of Lie type.

## Leaves the reader with
- Terms: affine algebraic group; coordinate Hopf algebra; identity component; semisimple and unipotent element; diagonalizable group; torus; character and cocharacter; Borel subgroup; parabolic subgroup; flag variety; reductive and semisimple group; root datum; isogeny; Bruhat cell; Schubert variety; form of a group (L1); Frobenius endomorphism; Lang's theorem; finite group of Lie type.
- Notation: $k[G]$, $G^\circ$, $g_s$, $g_u$, $X^*(T)$, $X_*(T)$, $B$, $P$, $G/B$, $(X,\Phi,X^\vee,\Phi^\vee)$, $BwB$, $\ell(w)$, $G^F$.
- Results: linearity of affine groups (locally finite translation); Jordan decomposition; tori and lattices (characters); Borel fixed point theorem (closed orbit is complete); conjugacy of Borels and maximal tori (L2); classification by root data (statement); Bruhat decomposition (L2); Lang's theorem (L2).

## Removal test
D-RT loses reductive groups, flag varieties and Bruhat cells, the setting of geometric representation theory; D-NTA loses the groups in the Langlands program and Shimura varieties; D-AG loses group actions and homogeneous spaces; D-GR loses arithmetic groups and finite simple groups of Lie type.

## Builder notes
Humphreys or Springer for the main line; Milne for the scheme-theoretic view and the
characteristic-$p$ pitfalls ($\mu_p$, non-reduced kernels); Malle-Testerman for finite groups of
Lie type. Avoid proving the classification. Pitfall: over non-perfect fields "smooth" and
"reduced" differ; state that the rung works over algebraically closed fields unless noted.
