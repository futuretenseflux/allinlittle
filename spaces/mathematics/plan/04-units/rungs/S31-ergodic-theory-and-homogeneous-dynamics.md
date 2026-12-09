---
id: S31
title: 'Ergodic theory and homogeneous dynamics'
kind: shared
hours: 22
requires: [T09.10, T08.04]
destinations: [D-DS, D-NTB, D-GR, D-PR, D-CO]
moves_used: [SPLIT, SYMMETRIZE, TRANSLATE, INDUCT, APPROXIMATE]
cast: [maps-of-circle, torus, hyperbolic-plane, matrices-2x2, cantor-set]
sources: ['M. Einsiedler and T. Ward, Ergodic Theory with a view toward Number Theory, Graduate Texts in Mathematics 259, Springer, 2011', 'P. Walters, An Introduction to Ergodic Theory, Graduate Texts in Mathematics 79, Springer, 1982', 'E. Glasner, Ergodic Theory via Joinings, Mathematical Surveys and Monographs 101, AMS, 2003', 'H. Furstenberg, Recurrence in Ergodic Theory and Combinatorial Number Theory, Princeton University Press, 1981', 'D. W. Morris, Ratner''s Theorems on Unipotent Flows, Chicago Lectures in Mathematics, University of Chicago Press, 2005', 'B. Bekka and M. Mayer, Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces, LMS Lecture Note Series 269, Cambridge University Press, 2000']
---
# S31 Ergodic theory and homogeneous dynamics

## Purpose
The reader can classify measure-preserving systems by entropy and spectrum, prove multiple recurrence and use it in combinatorics, and analyze flows on spaces such as $SL_2(\mathbb{Z})\backslash SL_2(\mathbb{R})$, where dynamics answers questions in number theory. Afterwards they can read papers in ergodic theory, homogeneous dynamics and their arithmetic and combinatorial applications.

## Reader arrives knowing
- Invariant measures, ergodicity, mixing, Koopman operator, Birkhoff and mean ergodic theorems, topological and measure entropy defined (T09.10).
- Lie groups, homogeneous spaces $G/H$, Haar measure, $\mathfrak{sl}_2$ (T08.04).
- Unitary operators and the spectral theorem (T09.04); conditional expectation (T06.10).
- The modular group and the upper half-plane (T07.05, T10.11 where taken).

## Narrative arc
- Hook: Szemerédi's theorem on progressions in dense sets is combinatorics, and the Oppenheim conjecture on values of quadratic forms is number theory; both were first proved, or best understood, by studying orbits of a transformation.
- Turn: a dense set becomes a set of positive measure in a dynamical system (Furstenberg's correspondence), and an integer point problem becomes an orbit closure in a space of lattices.
- Payoff: rigidity: unipotent orbits are as tame as possible (Ratner), and this tameness solves Diophantine problems.

## Beats
1. [NEW] Entropy in depth: conditional entropy, Kolmogorov-Sinai through generators, Shannon-McMillan-Breiman (L2), entropy of Bernoulli shifts; variational principle (L2); Parry measure; Ornstein's isomorphism theorem (L1).
2. [MOVE:SPLIT] Spectral theory: Koopman spectrum; discrete spectrum means a rotation on a compact abelian group (Halmos-von Neumann, L2); weak mixing equals continuous spectrum equals ergodicity of $T\times T$.
3. [NEW] Joinings and disjointness: definitions, disjointness of zero-entropy and K-systems (L2); Furstenberg's $\times2,\times3$ question; Rudolph's theorem (L1).
4. [MOVE:TRANSLATE] Furstenberg correspondence and multiple recurrence: Szemerédi's theorem from recurrence; proof for weakly mixing systems (van der Corput) and for compact systems; the structure theorem as a tower of compact extensions (L2).
5. [MOVE:SYMMETRIZE] Homogeneous spaces: lattices in $SL_2(\mathbb{R})$, the modular surface and its finite area; geodesic and horocycle flows as right multiplication by diagonal and unipotent subgroups; Howe-Moore for $SL_2(\mathbb{R})$ via the Mautner phenomenon, hence mixing of the geodesic flow.
6. [NEW] Ratner's theorems stated: measure classification, orbit closures, equidistribution; the proof idea of polynomial divergence of unipotent orbits (L1); unique ergodicity of the horocycle flow on compact quotients (Furstenberg, L2).
7. [NEW] The Oppenheim conjecture (Margulis): an indefinite irrational form in at least three variables takes integer-point values dense in $\mathbb{R}$; reduction to $SO(2,1)$-orbit closures in $SL_3(\mathbb{R})/SL_3(\mathbb{Z})$; Mahler's compactness criterion (L2).
8. [NEW] Measure rigidity (L1): Einsiedler-Katok-Lindenstrauss on diagonal actions with positive entropy and the Littlewood conjecture (exceptional set of dimension zero); Lindenstrauss' arithmetic quantum unique ergodicity.

## Problems
**P1** [wield · compute · tags: SPLIT] @beat-1 — Compute the entropy of the Bernoulli shift with weights $(p_1,\dots,p_k)$ and the topological entropy of the golden-mean shift ($\log\varphi$); find its Parry measure. *Why:* entropy computed from generators and from transfer matrices.
**P2** [forge · prove · tags: SPLIT] @beat-2 — Show an irrational rotation has discrete spectrum and is not weakly mixing; prove that if $T$ is weakly mixing then $T\times T$ is ergodic. *Why:* the spectral picture of mixing.
**P3** [probe · counterexample · tags: SYMMETRIZE] @beat-3 — Exhibit infinitely many distinct ergodic invariant measures for $x\mapsto2x$ on $\mathbb{R}/\mathbb{Z}$ (periodic orbits; Bernoulli measures on digit-restricted Cantor sets). *Why:* why invariance under $\times2$ alone forces nothing, and what $\times3$ might add.
**P4** [forge · prove · tags: TRANSLATE] @beat-4 — From $A\subseteq\mathbb{Z}$ of positive upper density build $(X,T,\mu)$ and $E$ with $\mu(E)>0$ so that $\overline d(A\cap(A-n))\ge\mu(E\cap T^{-n}E)$; deduce by Poincaré recurrence that $A\cap(A-n)\ne\emptyset$ for infinitely many $n\ge1$. *Why:* the correspondence principle in its simplest use.
**P5** [wield · prove · tags: APPROXIMATE] @beat-4 — Prove the Hilbert-space van der Corput lemma and use it to show $\frac1N\sum_{n\le N}T^nf\cdot T^{2n}g\to\int f\int g$ in $L^2$ for weakly mixing $T$. *Why:* the weakly mixing half of Furstenberg's proof for 3-term progressions.
**P6** [wield · compute · tags: SYMMETRIZE] @beat-5 — Show $SL_2(\mathbb{R})$ acts transitively on $\mathbb H$ with stabilizer $SO(2)$, identify the geodesic flow with right multiplication by $\operatorname{diag}(e^{t/2},e^{-t/2})$ on $PSL_2(\mathbb{R})$, and compute the hyperbolic area $\pi/3$ of the modular fundamental domain. *Why:* the dictionary between geometry and group theory.
**P7** [forge · prove · tags: SYMMETRIZE] @beat-5 — Mautner phenomenon: in a unitary representation of $SL_2(\mathbb{R})$, a vector fixed by the diagonal subgroup is fixed by the upper unipotent subgroup. *Why:* the core of Howe-Moore.
**P8** [probe · counterexample · tags: BOUND] @beat-7 — For $\alpha$ with bounded continued-fraction coefficients show $|x^2-\alpha y^2|\ge c>0$ for integers $(x,y)\ne(0,0)$, so the two-variable Oppenheim statement fails. *Why:* why three variables are needed.

## Leaves the reader with
- Terms: generator, conditional entropy, K-system; discrete and continuous spectrum, weak mixing; joining, disjointness; correspondence principle, compact extension; lattice, modular surface, geodesic and horocycle flows; Howe-Moore property; unipotent flow, Ratner's theorems; Mahler's criterion; measure rigidity.
- Notation: $h_\mu(T,\xi)$, $H(\xi\mid\eta)$, $\Gamma\backslash G$, $a_t$, $u_s$, $\mu_1\vee\mu_2$.
- Results: Kolmogorov-Sinai via generators. Weak mixing criteria. Furstenberg correspondence and multiple recurrence (van der Corput for the mixing part; compactness for the rest). Mautner and Howe-Moore for $SL_2(\mathbb{R})$ (conjugation contracts unipotents). Halmos-von Neumann, variational principle, Mahler (L2). Ratner, Oppenheim, Einsiedler-Katok-Lindenstrauss (L1).

## Removal test
D-DS loses its ergodic-theory core. D-NTB loses the dynamical route to Diophantine approximation and equidistribution. D-GR loses lattices and rigidity; D-CO loses ergodic Ramsey theory; D-PR loses entropy and mixing beyond Markov chains.

## Builder notes
Einsiedler-Ward chapters 2, 7, 9 and 11 for beats 1, 2, 4 and 5; Walters for entropy; Glasner for joinings; Morris for beats 6 and 7. Trunk gap: lattices in Lie groups and $SL_2(\mathbb{Z})$ as a lattice are not required prerequisites; the builder should introduce them in beat 5. P4 can be extended toward Sárközy's theorem (squares in $A-A$) as an optional aside.
