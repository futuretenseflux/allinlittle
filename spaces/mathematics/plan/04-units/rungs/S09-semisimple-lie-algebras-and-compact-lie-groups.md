---
id: S09
title: 'Semisimple Lie algebras and compact Lie groups'
kind: shared
hours: 24
requires: [T08.05, T09.04]
destinations: [D-RT, D-MP, D-QA, D-DG, D-NTA]
moves_used: [SPLIT, SYMMETRIZE, CHARACTERIZE, LINEARIZE, INDUCT]
cast: [matrices-2x2, three-sphere, circle, solids, small-groups]
sources: ['Humphreys, Introduction to Lie Algebras and Representation Theory, GTM 9, Springer, 1972', 'Serre, Complex Semisimple Lie Algebras, Springer, 1987 (reprinted in Springer Monographs in Mathematics, 2001)', 'Bröcker and tom Dieck, Representations of Compact Lie Groups, GTM 98, Springer, 1985', 'Fulton and Harris, Representation Theory: A First Course, GTM 129, Springer, 1991', 'Knapp, Lie Groups Beyond an Introduction, 2nd ed., Progress in Mathematics 140, Birkhäuser, 2002']
---
# S09 Semisimple Lie algebras and compact Lie groups

## Purpose
T08.05 proved the classification of root systems and Dynkin diagrams, but stated (L2) the
theorems that connect them to Lie algebras and their representations. This rung proves them and
does the same for compact Lie groups. Afterwards the reader can decompose a semisimple Lie
algebra into root spaces, construct every finite-dimensional irreducible representation as a
quotient of a Verma module, compute characters and dimensions by Weyl's formulas, and
integrate class functions on a compact group by the Weyl integration formula.

## Reader arrives knowing
- Solvable, nilpotent and semisimple Lie algebras; Killing form; Cartan subalgebras, roots, Weyl groups, Dynkin diagrams; Cartan's criteria, Weyl's theorem and highest-weight theory stated (T08.05).
- Lie groups, Lie algebras, the exponential map, Haar measure, $SU(2)$ and $SO(3)$ (T08.04).
- Representations of finite groups, characters, Schur's lemma (T05.10).
- Compact self-adjoint operators and the spectral theorem (T09.04), for Peter-Weyl.

## Narrative arc
- Hook: $\mathfrak{sl}_3$ has irreducible representations of dimensions $1,3,3,6,6,8,10,\dots$. Where do these numbers come from, and why does each Dynkin diagram give exactly one algebra?
- Turn: a Cartan subalgebra SPLITs everything into weight spaces; a universal object, the Verma module, contains every highest-weight representation as a quotient.
- Payoff: Weyl's character formula, proved twice: algebraically by the Casimir, analytically by integrating over a maximal torus.

## Beats
1. [NEW] Engel and Lie theorems, Cartan's criteria and Weyl's complete reducibility, now proved (L3; kernel of Weyl: the Casimir acts by a nonzero scalar on nontrivial irreducibles and splits off invariant complements).
2. [MOVE:SPLIT] Cartan subalgebras via regular semisimple elements; conjugacy (L2); root space decomposition proved; $\mathfrak{sl}_2$-strings; the root system axioms verified.
3. [MOVE:CHARACTERIZE] Serre's relations; existence (Serre's theorem) and uniqueness (the isomorphism theorem): a semisimple algebra is determined by its root system (L2 on proofs, L3 on use).
4. [MOVE:LINEARIZE] The universal enveloping algebra; the Poincaré-Birkhoff-Witt theorem (L3; kernel: build the action of $U(\mathfrak g)$ on the symmetric algebra degree by degree). Verma modules $M(\lambda)$, unique irreducible quotients $L(\lambda)$; $L(\lambda)$ is finite-dimensional if and only if $\lambda$ is dominant integral.
5. [MOVE:INDUCT] Weyl's character and dimension formulas, by the Casimir and Harish-Chandra's linked weights (L2 to L3); Freudenthal's multiplicity formula (L2); worked examples $\mathfrak{sl}_3$ and $\mathfrak{sp}_4$.
6. [MOVE:SYMMETRIZE] Compact Lie groups: maximal tori, every element is conjugate into a fixed torus (L2), the Weyl group $N(T)/T$ equals the Weyl group of the roots; the Weyl integration formula (L3 on use).
7. [MOVE:SPLIT] The Peter-Weyl theorem proved (compact convolution operators on $L^2(G)$); characters form an orthonormal basis of class functions; analytic proof of Weyl's character formula from the integration formula (L3; kernel: $\Delta\chi$ is an alternating $W$-anti-invariant with one dominant term).
8. [NEW] Borel-Weil (L2): irreducible representations as holomorphic sections of line bundles on $G/T=G_{\mathbb C}/B$; the flag variety as the bridge to S10 and geometric representation theory.

## Problems
**P1** [forge · prove · tags: INDUCT] @beat-1 — Prove Engel's theorem: a Lie algebra of nilpotent endomorphisms has a common null vector. *Why:* the reader proves the base of the structure theory.
**P2** [wield · compute · tags: SPLIT] @beat-2 — For $\mathfrak{sp}_4(\mathbb C)$ choose a Cartan subalgebra, find all roots and root vectors, and identify the root system as $C_2=B_2$. *Why:* the decomposition done by hand on a non-type-$A$ algebra.
**P3** [wield · compute · tags: INDUCT] @beat-5 — From Weyl's dimension formula show $\dim L(a\omega_1+b\omega_2)=\tfrac12(a+1)(b+1)(a+b+2)$ for $\mathfrak{sl}_3$; list the dimensions up to 15. *Why:* explains the hook's numbers.
**P4** [probe · counterexample · tags: LINEARIZE] @beat-4 — For $\mathfrak{sl}_2$, show $M(\lambda)$ is irreducible exactly when $\lambda\notin\mathbb Z_{\ge0}$, and for $\lambda\in\mathbb Z_{\ge0}$ find the submodule $M(-\lambda-2)$. *Why:* locates where Verma modules fail to be simple, the seed of category $\mathcal O$.
**P5** [wield · compute · tags: SYMMETRIZE] @beat-6 — Using $\int_{SU(2)}f=\tfrac2\pi\int_0^\pi f(\operatorname{diag}(e^{i\theta},e^{-i\theta}))\sin^2\theta\,d\theta$ for class functions, show the characters $\chi_n(\theta)=\sin((n+1)\theta)/\sin\theta$ are orthonormal and decompose $\chi_1^3$. *Why:* the integration formula at work on the smallest nonabelian case.
**P6** [connect · explain · tags: SPLIT] @beat-7 — State Peter-Weyl for $U(1)$ and for $SU(2)$ on class functions, and identify them with Fourier series and with Chebyshev polynomials of the second kind. *Why:* SPLIT returns from T06.06; the cast circle and three-sphere side by side.
**P7** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that the Casimir element of $\mathfrak{sl}_2$ is central in $U(\mathfrak{sl}_2)$ and acts on $L(n)$ by $\tfrac12n(n+2)$ for the trace form normalization; use it to split a finite-dimensional module into isotypic parts. *Why:* the reader runs the key step of Weyl's theorem in the smallest case.

## Leaves the reader with
- Terms: regular element; root string; Serre relations; universal enveloping algebra; PBW basis; Verma module; highest-weight module; dominant integral weight; Casimir element; linked weights; character; Weyl denominator; Freudenthal formula; maximal torus of a compact group; Weyl integration formula; Peter-Weyl theorem; Borel-Weil (L2).
- Notation: $U(\mathfrak g)$, $M(\lambda)$, $L(\lambda)$, $\rho$, $\omega_i$, $\operatorname{ch}V$, $\Omega$, $N(T)/T$, $L^2(G)$.
- Results: Engel, Lie, Cartan, Weyl (L3; Casimir kernel); root space decomposition (L3); existence and uniqueness theorems (L2); PBW (act on the symmetric algebra); highest-weight classification (L3); Weyl character and dimension formulas (anti-invariants with one dominant term); Peter-Weyl (compact convolution operators); conjugacy of maximal tori and Borel-Weil (L2).

## Removal test
D-RT loses its foundation; D-MP and D-QA lose the representation theory of symmetry groups and the input to quantum groups (S36); D-DG loses compact groups as holonomy and structure groups; D-NTA loses the input to S15 (representations of real groups, $L$-groups).

## Builder notes
Humphreys for the algebra (beats 1 to 5); Bröcker-tom Dieck for compact groups and Peter-Weyl;
Fulton-Harris for examples; Serre for a terse alternative. Keep the conjugacy theorems to
statements with proof idea. Pitfall: normalizations of the Casimir and of Haar measure vary;
state them.
