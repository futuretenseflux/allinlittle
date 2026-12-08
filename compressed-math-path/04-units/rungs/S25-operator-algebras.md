---
id: S25
title: 'Operator algebras'
kind: shared
hours: 22
requires: [T09.04]
destinations: [D-OA, D-FA, D-MP, D-KT, D-QA, D-GR, D-PR]
moves_used: [DUALIZE, COMPLETE, CHARACTERIZE, TRANSLATE, SYMMETRIZE, APPROXIMATE]
cast: [function-spaces, circle, figure-eight, matrices-2x2, fibonacci-catalan]
sources: ['G. J. Murphy, C*-Algebras and Operator Theory, Academic Press, 1990', 'K. R. Davidson, C*-Algebras by Example, Fields Institute Monographs 6, AMS, 1996', 'M. Takesaki, Theory of Operator Algebras I, Encyclopaedia of Mathematical Sciences 124, Springer, 2002', 'N. P. Brown and N. Ozawa, C*-Algebras and Finite-Dimensional Approximations, Graduate Studies in Mathematics 88, AMS, 2008', 'M. Rordam, F. Larsen and N. Laustsen, An Introduction to K-Theory for C*-Algebras, LMS Student Texts 49, Cambridge University Press, 2000', 'A. Nica and R. Speicher, Lectures on the Combinatorics of Free Probability, LMS Lecture Note Series 335, Cambridge University Press, 2006']
---
# S25 Operator algebras

## Purpose
The reader can work with $C^*$-algebras and von Neumann algebras as noncommutative spaces: build representations from states, recognize factors and their types, compute simple K-groups, and use free independence. Afterwards they can read papers in operator algebras, noncommutative geometry and quantum probability.

## Reader arrives knowing
- Bounded operators, spectrum, spectral radius, continuous functional calculus, polar decomposition (T09.04).
- Gelfand theory of commutative Banach algebras and Stone's theorem (T09.04, L2).
- Hahn-Banach, weak-* topology, Banach-Alaoglu (T09.01, T09.02).
- Group representations and amenability as averaging (T05.10, T08.04); free groups (T05.03).

## Narrative arc
- Hook: a compact Hausdorff space $X$ is the same thing as the algebra $C(X)$. What space does a noncommutative algebra of operators describe?
- Turn: the GNS construction turns any state into a Hilbert space representation, so every abstract $C^*$-algebra is concrete. Closing in a weaker topology gives von Neumann algebras, whose projections behave like measurable sets of a "noncommutative measure space".
- Payoff: factors of type II$_1$ from groups, K-theory as a noncommutative topology, and free probability as the noncommutative central limit theorem.

## Beats
1. [MOVE:DUALIZE] Commutative Gelfand-Naimark proved: every commutative unital $C^*$-algebra is $C(X)$, $X$ its characters. Kernel: the $C^*$ identity gives $\|a\|=r(a)$ for self-adjoint $a$, so the Gelfand transform is isometric; Stone-Weierstrass gives onto.
2. [NEW] Positivity, states and GNS; noncommutative Gelfand-Naimark: every $C^*$-algebra embeds in some $B(H)$. Kernel: $\langle a,b\rangle=\varphi(b^*a)$ is a semi-inner product; quotient, COMPLETE, let $A$ act on the left; enough states separate points.
3. [RETURN:circle] Examples: $M_n$, compact operators $K(H)$, the Calkin algebra; group $C^*$-algebras ($C^*(\mathbb{Z})=C(S^1)$, $C^*_r(F_2)$); crossed products $C(X)\rtimes\mathbb{Z}$; the rotation algebra $A_\theta$, simple for irrational $\theta$ (L2); Cuntz algebras (L1).
4. [MOVE:APPROXIMATE] Von Neumann algebras: strong and weak operator topologies; the double commutant theorem proved; Kaplansky density (L2); Borel functional calculus, abundance of projections. Kernel: for $x\in M''$ the projection onto $\overline{M\xi}$ lies in $M'$, so $x\xi$ is approximable; amplify to finitely many vectors.
5. [NEW] Factors: Murray-von Neumann comparison of projections; types I, II$_1$, II$_\infty$, III; the trace on a II$_1$ factor; $L(G)$ is a II$_1$ factor for infinite-conjugacy-class $G$; the hyperfinite II$_1$ factor; Connes' uniqueness of the injective II$_1$ factor and Tomita-Takesaki theory (L1).
6. [MOVE:SYMMETRIZE] Amenability and nuclearity (L1): Følner sets, $C^*(G)=C^*_r(G)$ for amenable $G$; nuclearity as completely positive approximation through matrix algebras; $F_2$ is not amenable.
7. [MOVE:TRANSLATE] K-theory of $C^*$-algebras (L2): $K_0$ from projections, $K_1$ from unitaries, the six-term exact sequence, Bott periodicity stated; $K_0(A_\theta)\cong\mathbb{Z}^2$ with trace range $\mathbb{Z}+\theta\mathbb{Z}$ (Pimsner-Voiculescu, L1).
8. [NEW] Free probability (L2): free independence; the free central limit theorem gives the semicircle law; the $R$-transform linearizes free convolution; Voiculescu's asymptotic freeness of independent random matrices; free group factors $L(F_n)$ and their open isomorphism problem (L1).

## Problems
**P1** [forge · prove · tags: DUALIZE] @beat-1 — In a $C^*$-algebra prove $\|a\|=r(a)$ for self-adjoint $a$ and deduce that every $*$-homomorphism between $C^*$-algebras is contractive. *Why:* the norm is algebraic, the fact behind beat 1.
**P2** [wield · construct · tags: COMPLETE] @beat-2 — Carry out GNS for $\varphi(a)=\operatorname{tr}(\rho a)$ on $M_n(\mathbb{C})$, $\rho$ a density matrix. Show the representation is irreducible exactly when $\rho$ has rank one. *Why:* pure states and irreducible representations, seen in finite dimensions.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-3 — Show $C^*(\mathbb{Z})\cong C(S^1)$ by Fourier series. In $A_\theta$ with $UV=e^{2\pi i\theta}VU$, show $U^q$ and $V^q$ are central when $\theta=p/q$. *Why:* rational rotation algebras have a center; irrational ones need not.
**P4** [forge · prove · tags: APPROXIMATE] @beat-4 — Prove the double commutant theorem for a unital $*$-subalgebra of $M_n(\mathbb{C})$. *Why:* the finite-dimensional core of beat 4.
**P5** [wield · prove · tags: SYMMETRIZE] @beat-5 — Show $\tau(x)=\langle x\delta_e,\delta_e\rangle$ is a faithful tracial state on $L(G)$, and that $L(G)$ is a factor if every nontrivial conjugacy class of $G$ is infinite; check this for $F_2$. *Why:* the first II$_1$ factors.
**P6** [probe · counterexample · tags: SYMMETRIZE] @beat-6 — Give a paradoxical decomposition of $F_2$ and deduce it has no invariant mean. *Why:* the obstruction to amenability, from the cast's figure-eight.
**P7** [wield · compute · tags: TRANSLATE] @beat-7 — Show $K_0(M_n(\mathbb{C}))\cong\mathbb{Z}$ via rank, and $K_1(C(S^1))\cong\mathbb{Z}$ via winding number of unitaries. *Why:* K-theory computes familiar invariants.
**P8** [connect · compute · tags: DOUBLE-COUNT] @beat-8 — Show the moments of the semicircle law on $[-2,2]$ are Catalan numbers and count non-crossing pair partitions; compare with the Gaussian, whose moments count all pair partitions. *Why:* the free central limit theorem as combinatorics.

## Leaves the reader with
- Terms: $C^*$-algebra, state, pure state, GNS representation; group and reduced group $C^*$-algebra; crossed product; rotation algebra; von Neumann algebra, commutant, factor, type, trace; hyperfinite factor; amenable group, nuclear algebra; $K_0$, $K_1$; free independence, semicircle law, $R$-transform.
- Notation: $B(H)$, $K(H)$, $M'$, $M''$, $C^*(G)$, $C^*_r(G)$, $L(G)$, $A_\theta$, $\tau$, $K_0(A)$, $K_1(A)$.
- Results: Gelfand-Naimark, both forms (isometric Gelfand transform; GNS). Double commutant (projection onto a cyclic subspace lies in the commutant). ICC groups give II$_1$ factors (trace plus orthogonality of group elements). Free CLT (non-crossing partitions). K-theory exact sequences, asymptotic freeness (L2); classification and Connes' theorem (L1).

## Removal test
D-OA loses its whole foundation. D-KT loses operator K-theory and the route to index theory. D-MP and D-QA lose the algebraic formulation of quantum systems; D-GR loses group von Neumann algebras and amenability; D-PR loses free probability; D-FA loses its main noncommutative examples.

## Builder notes
Murphy for beats 1, 2 and 4; Davidson for beat 3 examples; Takesaki or Jones' online notes for factors; Brown-Ozawa chapter 2 for amenability and nuclearity; Rørdam-Larsen-Laustsen for K-theory; Nica-Speicher lectures 1 to 9 for free probability. Pitfall: keep inner products linear in the first slot, as the conventions require; many sources differ.
