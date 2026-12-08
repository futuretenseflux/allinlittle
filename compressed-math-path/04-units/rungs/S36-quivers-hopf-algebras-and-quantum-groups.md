---
id: S36
title: 'Quivers, Hopf algebras and quantum groups'
kind: shared
hours: 22
requires: [T08.05, T05.11, T07.11]
destinations: [D-RA, D-QA, D-RT, D-CO]
moves_used: [SYMMETRIZE, DEFORM, DUALIZE, ENCODE, COMPUTE, LINEARIZE]
cast: [solids, small-groups, matrices-2x2, figure-eight, fibonacci-catalan]
sources: ['Schiffler, Quiver Representations, CMS Books in Mathematics, Springer, 2014', 'Assem, Simson and Skowroński, Elements of the Representation Theory of Associative Algebras, vol. 1, LMS Student Texts 65, Cambridge, 2006', 'Etingof, Golberg, Hensel, Liu, Schwendner, Vaintrob and Yudovina, Introduction to Representation Theory, Student Mathematical Library 59, AMS, 2011', 'Kassel, Quantum Groups, GTM 155, Springer, 1995', 'Jantzen, Lectures on Quantum Groups, Graduate Studies in Mathematics 6, AMS, 1996', 'Hong and Kang, Introduction to Quantum Groups and Crystal Bases, Graduate Studies in Mathematics 42, AMS, 2002', 'Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories, Mathematical Surveys and Monographs 205, AMS, 2015', 'Fomin, Williams and Zelevinsky, Introduction to Cluster Algebras. Chapters 1-3, arXiv:1608.05735']
---
# S36 Quivers, Hopf algebras and quantum groups

## Purpose
Two chapters of algebra beyond the trunk: representations of finite-dimensional algebras, via
quivers, and quantum groups, via Hopf algebras. Afterwards the reader can classify representations of Dynkin quivers,
compute with path algebras and Auslander-Reiten quivers, work with $U_q(\mathfrak{sl}_2)$ and
its $R$-matrix, and read the definitions in current papers on cluster algebras, crystals and
tensor categories.

## Reader arrives knowing
- Root systems, Weyl groups, Dynkin diagrams and the ADE classification by positive definiteness (T08.05).
- Semisimple algebras, Artin-Wedderburn, Jacobson radical, induced representations (T05.11).
- Representations of $\mathfrak{sl}_2$ and highest weights (T08.04, T08.05).
- Tensor products and categories, functors, exactness (T05.12, T05.13); Ext and projective resolutions (T07.11).

## Narrative arc
- Hook: three lines in a plane have finitely many configurations up to change of basis; four lines have a continuous family. Why does the dividing line fall exactly on the Dynkin diagrams?
- Turn: dimension vectors live in a root lattice and the quadratic form counting parameters is the Tits form; reflection functors are Weyl group reflections. Deforming $U(\mathfrak{sl}_2)$ keeps its representations but turns the swap of tensor factors into a braiding.
- Payoff: Gabriel's theorem; quantum groups produce braid group representations and knot invariants; crystals and cluster algebras are combinatorial shadows of both.

## Beats
1. [NEW] Quivers and their representations; the path algebra $kQ$ and the equivalence $\operatorname{Rep}(Q)\simeq kQ$-mod; simple, projective and injective representations; Krull-Schmidt; path algebras are hereditary, the standard resolution and the Euler form $\langle d,e\rangle$ (L3).
2. [RETURN:solids] Gabriel's theorem: a connected quiver has finitely many indecomposables if and only if its underlying graph is of type $A$, $D$ or $E$, and then the dimension vector is a bijection onto positive roots (L3 on the finite-type direction; kernel: reflection functors act on dimension vectors as simple reflections until a simple module appears). The Kronecker quiver and the extended diagrams as the boundary; McKay's correspondence with finite subgroups of $SU(2)$ (L1).
3. [NEW] Auslander-Reiten theory (L2): almost split sequences, the translate $\tau$, the AR quiver computed by knitting for $A_n$ and $D_4$.
4. [MOVE:DUALIZE] Hopf algebras: coproduct, counit, antipode; $kG$, $k[G]$ and $U(\mathfrak g)$; duality between $kG$ and functions on $G$; tensor products and duals of modules; Sweedler notation.
5. [MOVE:DEFORM] The quantum group $U_q(\mathfrak{sl}_2)$: generators $E,F,K^{\pm1}$, relations, coproduct; $q$-integers; for $q$ not a root of unity the finite-dimensional simple modules of type 1 are $q$-analogues $V_n$ of the classical ones (L3); the classical limit; roots of unity (L1).
6. [MOVE:SYMMETRIZE] Quasitriangular Hopf algebras and the universal $R$-matrix; the Yang-Baxter equation; braid group representations on $V^{\otimes n}$; the Jones polynomial from $V_1$ (L2).
7. [MOVE:ENCODE] Crystal bases (L2): the $q\to0$ limit as a colored graph; the tensor product rule; crystals of $\mathfrak{sl}_2$ and $\mathfrak{sl}_n$ via tableaux; Littlewood-Richardson coefficients read off crystals.
8. [MOVE:COMPUTE] Cluster algebras (L2): seeds, mutation, the Laurent phenomenon, finite type classified by Dynkin diagrams again; tensor and fusion categories (L2): rigidity, Frobenius-Perron dimension, representation categories of Hopf algebras as the basic examples.

## Problems
**P1** [wield · classify · tags: LINEARIZE] @beat-1 — Classify the indecomposable representations of the quiver $\bullet\to\bullet$, then of the linearly oriented $A_3$. Compare their number with the number of positive roots. *Why:* Gabriel's correspondence seen before it is stated.
**P2** [probe · counterexample · tags: DEFORM] @beat-2 — For the Kronecker quiver (two arrows $1\rightrightarrows2$), show the indecomposables of dimension vector $(1,1)$ form a family parametrized by $\mathbb P^1$; compute the Tits form and show it is only semi-definite. *Why:* finds the edge of finite type.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-2 — For a $D_4$ quiver with central vertex as sink, write the Euler form, list the 12 positive roots, and realize the root with dimension 1 at the three outer vertices and 2 at the center as three lines in $k^2$ in general position. Why do four lines in $k^2$ (the extended diagram $\tilde D_4$) give a one-parameter family? *Why:* the subspace problem of the hook solved by root combinatorics; the cross-ratio is the parameter.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Verify the Hopf axioms for $kG$ and for $U(\mathfrak g)$ with $\Delta(x)=x\otimes1+1\otimes x$ and $S(x)=-x$; show that the antipode is what makes duals of modules into modules. *Why:* the reader checks why the axioms are what they are.
**P5** [wield · compute · tags: DEFORM] @beat-5 — Write the two-dimensional module $V_1$ of $U_q(\mathfrak{sl}_2)$, check the relations, and decompose $V_1\otimes V_1$. Show the quantum dimension of $V_n$ is $[n+1]_q$. *Why:* the deformation keeps the classical decomposition.
**P6** [wield · compute · tags: SYMMETRIZE] @beat-6 — With the standard $R$-matrix on $V_1\otimes V_1$, check the braid relation for $\check R=P\circ R$ and find its two eigenvalues; deduce a skein relation and compute the resulting invariant of the Hopf link. *Why:* from an algebra to a knot invariant in one computation.
**P7** [wield · compute · tags: COMPUTE] @beat-8 — For the type $A_2$ cluster recurrence $x_{n+1}x_{n-1}=x_n+1$ starting from $x_1,x_2$, show the sequence has period 5 and every term is a Laurent polynomial with nonnegative coefficients. *Why:* the Laurent phenomenon and finite type in the smallest case.
**P8** [wield · compute · tags: ENCODE] @beat-7 — Draw the crystal graphs of $B(1)\otimes B(1)$ and $B(1)\otimes B(1)\otimes B(1)$ for $\mathfrak{sl}_2$ by the tensor product rule, and decompose them. *Why:* crystals compute tensor products by a combinatorial rule.

## Leaves the reader with
- Terms: quiver; path algebra; dimension vector; Euler and Tits form; hereditary algebra; finite representation type; reflection functor; almost split sequence and AR quiver (L2); Hopf algebra; antipode; $U_q(\mathfrak{sl}_2)$; $q$-integer; quantum dimension; quasitriangular Hopf algebra; $R$-matrix; Yang-Baxter equation; crystal (L2); cluster algebra and mutation (L2); tensor and fusion category (L2).
- Notation: $kQ$, $\operatorname{Rep}(Q)$, $\underline{\dim}V$, $\langle d,e\rangle$, $q(d)$, $\tau$, $\Delta$, $\varepsilon$, $S$, $U_q(\mathfrak g)$, $[n]_q$, $R$, $\check R$, $B(\lambda)$, $\mu_k$.
- Results: $kQ$ is hereditary (standard resolution); Gabriel's theorem (reflection functors as Weyl reflections); representations of $U_q(\mathfrak{sl}_2)$ for generic $q$ (L3); braid group representations from $R$-matrices (L2); Laurent phenomenon and finite-type classification of cluster algebras (L2).

## Removal test
D-RA loses its central topic; D-QA loses its foundation, quantum groups; D-RT loses quiver varieties, crystals and categorification inputs; D-CO loses cluster algebras and crystal combinatorics.

## Builder notes
Schiffler for quivers and AR theory; Etingof et al. ch. 6 for a short proof of
Gabriel's theorem; Kassel for Hopf algebras and $U_q(\mathfrak{sl}_2)$; Jantzen for
representations; Hong-Kang for crystals; Fomin-Williams-Zelevinsky for cluster algebras; EGNO
only for definitions. Pitfall: conventions for $U_q$ (generators $K$ versus $q^H$, coproduct
side) vary; choose Jantzen's and keep it.
