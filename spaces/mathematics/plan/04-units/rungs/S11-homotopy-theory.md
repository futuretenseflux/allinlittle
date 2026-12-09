---
id: S11
title: 'Homotopy theory'
kind: shared
hours: 24
requires: [T07.12, S02]
destinations: [D-AT, D-KT, D-GT, D-CT]
moves_used: [INDUCT, OBSTRUCT, CHARACTERIZE, TRANSLATE, LOCALIZE, DUALIZE]
cast: [sphere, three-sphere, projective-plane, circle]
sources: ['Hatcher, Algebraic Topology, Cambridge University Press, 2002, ch. 4 (including section 4.L)', 'May, A Concise Course in Algebraic Topology, University of Chicago Press, 1999', 'Mosher and Tangora, Cohomology Operations and Applications in Homotopy Theory, Harper and Row, 1968', 'McCleary, A User''s Guide to Spectral Sequences, 2nd ed., Cambridge University Press, 2001, ch. 5 and 6', 'Hovey, Model Categories, Mathematical Surveys and Monographs 63, AMS, 1999', 'Dwyer and Spalinski, Homotopy theories and model categories, in Handbook of Algebraic Topology, North-Holland, 1995']
---
# S11 Homotopy theory

## Purpose
The reader learns the working core of homotopy theory: fibrations and their long exact sequences, cellular methods, the theorems of Hurewicz and Whitehead, Eilenberg-MacLane spaces and Postnikov towers, obstruction theory, the Serre spectral sequence in use, and Steenrod squares. It ends with the vocabulary of spectra and model categories, which is how current papers in algebraic topology, K-theory and higher category theory are written.

## Reader arrives knowing
- Fundamental group, coverings, van Kampen; higher homotopy groups and the fibration sequence at level L2 (T07.03, T07.08).
- Cellular homology, Mayer-Vietoris, Eilenberg-Steenrod axioms (T07.10).
- Cohomology rings, Poincare duality, $K(G,n)$ by name (T07.12).
- Spectral sequences of filtered complexes; the Serre spectral sequence stated with worked examples (S02).
- Categories, functors, adjoints (T05.13).

## Narrative arc
- Hook: Maps $S^3\to S^2$ cannot be told apart by homology, yet the Hopf map is not null-homotopic. Homotopy groups of spheres are the simplest objects that homology cannot see.
- Turn: Spaces are built from cells, and maps are extended cell by cell; every failure to extend lands in a cohomology group with coefficients in a homotopy group. Homology and homotopy agree in the first nonzero degree.
- Payoff: Cohomology is representable, $H^n(X;G)=[X,K(G,n)]$, so natural operations on cohomology are cohomology classes of Eilenberg-MacLane spaces: Steenrod squares, which detect the Hopf map stably.

## Beats
1. [NEW] Cofibrations (homotopy extension) and fibrations (homotopy lifting); replacing a map by either; fiber and cofibre sequences; long exact sequence of homotopy groups (L3). Hopf fibration $S^1\to S^3\to S^2$.
2. [MOVE:INDUCT] Cellular approximation (L3); CW approximation; compression lemma; Whitehead's theorem: a weak equivalence of CW complexes is a homotopy equivalence (L3). Kernel: extend the homotopy inverse cell by cell, compressing into the image. Freudenthal suspension theorem (L2); stable stems.
3. [MOVE:TRANSLATE] Hurewicz theorem: for an $(n-1)$-connected space, $n\ge2$, $\pi_n\cong H_n$ (L3, by the Serre spectral sequence or by homotopy excision); relative version (L2).
4. [MOVE:CHARACTERIZE] Eilenberg-MacLane spaces built by attaching cells, unique up to homotopy; representability $H^n(X;G)\cong[X,K(G,n)]$ for CW complexes (L3); Brown representability (L1). Postnikov towers and $k$-invariants (L2).
5. [MOVE:OBSTRUCT] Obstruction theory: the obstruction to extending over the $(n+1)$-skeleton is a class in $H^{n+1}(X,A;\pi_n Y)$; difference classes. Hopf's degree theorem as the model case.
6. [NEW] The Serre spectral sequence at work: $H_*(\Omega S^n)$, $H^*(K(\mathbb{Z},2))$, cohomology of $U(n)$ and $SU(n)$; Serre's theorem that $\pi_i(S^n)$ is finite except for $i=n$ and, when $n$ is even, $i=2n-1$ (L2, statement with the rational idea).
7. [MOVE:DUALIZE] Steenrod squares by axioms (L2: construction cited); Cartan formula, Adem relations stated; $Sq^1$ is the Bockstein; action on $H^*(\mathbb{RP}^\infty;\mathbb{Z}/2)$. Detecting $\eta$ and its suspensions; Adams' Hopf invariant one theorem stated (L1).
8. [NEW] Spectra and generalized cohomology theories (L2): Eilenberg-Steenrod without the dimension axiom; examples $H\mathbb{Z}$, $KU$, $MO$; stable homotopy groups. Model categories (L2): Quillen's axioms, topological spaces and chain complexes as examples, the homotopy category as a localization.

## Problems
**P1** [wield · compute · tags: OBSTRUCT] @beat-1 — From the Hopf fibration compute $\pi_3(S^2)\cong\mathbb{Z}$ and $\pi_n(S^3)\cong\pi_n(S^2)$ for $n\ge3$. *Why:* the long exact sequence produces the first homotopy group invisible to homology.
**P2** [wield · prove · tags: INDUCT] @beat-2 — Show $\pi_i(S^n)=0$ for $i<n$ by cellular approximation; show $S^\infty$ is contractible and deduce that $\mathbb{RP}^\infty$ is a $K(\mathbb{Z}/2,1)$ and $\mathbb{CP}^\infty$ a $K(\mathbb{Z},2)$. *Why:* cellular methods produce the first Eilenberg-MacLane spaces.
**P3** [probe · counterexample · tags: TRANSLATE] @beat-2 — Show that $\mathbb{RP}^2\times S^3$ and $S^2\times\mathbb{RP}^3$ have isomorphic homotopy groups in every degree but different homology. *Why:* Whitehead's theorem needs a map inducing the isomorphisms, not just abstract isomorphisms.
**P4** [wield · prove · tags: CHARACTERIZE] @beat-4 — Show $[X,S^1]\cong H^1(X;\mathbb{Z})$ for a connected CW complex $X$, directly through lifting to $\mathbb{R}$ and then as a case of representability. *Why:* representability checked against something the reader can see.
**P5** [forge · prove · tags: OBSTRUCT] @beat-5 — Prove Hopf's theorem: for a closed connected orientable $n$-manifold $M$, homotopy classes $M\to S^n$ are classified by degree. *Why:* the model application of obstruction theory and difference classes.
**P6** [wield · compute · tags: LOCALIZE] @beat-6 — Using the path-loop fibration, compute $H_*(\Omega S^n;\mathbb{Z})$: one copy of $\mathbb{Z}$ in each degree divisible by $n-1$. *Why:* the standard first computation with the Serre spectral sequence.
**P7** [wield · compute · tags: DUALIZE] @beat-7 — Show $Sq^i(a^m)=\binom mi a^{m+i}$ in $H^*(\mathbb{RP}^\infty;\mathbb{Z}/2)$. Use $Sq^2x=x^2\ne0$ in $\mathbb{CP}^2$ and stability of $Sq^2$ to show that every suspension of the Hopf map is essential. *Why:* a cohomology operation detects a stable homotopy class.
**P8** [connect · explain · tags: TRANSLATE] @beat-8 — Using Freudenthal, show $\pi_{n+k}(S^n)$ is independent of $n$ for $n\ge k+2$, and explain why the stable groups form a generalized homology theory evaluated at a point. *Why:* the passage from spaces to spectra.

## Leaves the reader with
- Terms: cofibration, fibration, fiber and cofibre sequence, weak equivalence, CW approximation, $n$-connected, Eilenberg-MacLane space, Postnikov tower, $k$-invariant, obstruction class, Steenrod square, Bockstein, Adem relations, stable stem, spectrum, generalized cohomology theory, model category.
- Notation: $\pi_n(X,A)$, $\Omega X$, $\Sigma X$, $K(G,n)$, $Sq^i$, $\pi_k^s$, $H\mathbb{Z}$, $KU$.
- Results: long exact sequence of a fibration (lift homotopies of spheres). Cellular approximation (push off cells in dimensions too high). Whitehead (extend inverse cell by cell). Hurewicz (first nonzero groups agree). Representability of cohomology (obstruction theory into $K(G,n)$). Hopf degree theorem. Serre finiteness, Freudenthal, Adams (L2, L1).

## Removal test
D-AT loses its whole base; D-KT loses the homotopy-theoretic language of K-theory spectra; D-GT loses obstruction theory used in surgery and 4-manifolds; D-CT and S12 lose the homotopy theory that $\infty$-categories encode.

## Builder notes
Follow Hatcher chapter 4 for beats 1 to 5 and section 4.L for beat 7; use McCleary chapters 5 and 6 or Hatcher's online spectral sequence chapter for beat 6; Mosher-Tangora for Adem relations and computations. Beat 8 from May chapters 22 to 24 and from Dwyer-Spalinski, which is the best short entry to model categories. Pitfall: the reader of S02 knows the Serre spectral sequence only in examples; here it must be used, not reproved. Do not attempt the construction of Steenrod squares in full.
