---
id: S17
title: 'Symplectic topology: foundations'
kind: shared
hours: 22
requires: [T08.09, S06]
destinations: [D-SG, D-MP, D-GT, D-DG]
moves_used: [LINEARIZE, DEFORM, SYMMETRIZE, BOUND, COMPACTIFY, OBSTRUCT]
cast: [torus, sphere, projective-plane, oscillator]
sources: ['McDuff and Salamon, Introduction to Symplectic Topology, 3rd ed., Oxford University Press, 2017', 'Cannas da Silva, Lectures on Symplectic Geometry, Lecture Notes in Mathematics 1764, Springer, 2001', 'Gromov, Pseudo holomorphic curves in symplectic manifolds, Inventiones Mathematicae 82 (1985) 307-347', 'McDuff and Salamon, J-holomorphic Curves and Symplectic Topology, 2nd ed., AMS Colloquium Publications 52, 2012', 'Audin and Damian, Morse Theory and Floer Homology, Universitext, Springer, 2014', 'Hofer and Zehnder, Symplectic Invariants and Hamiltonian Dynamics, Birkhauser, 1994']
---
# S17 Symplectic topology: foundations

## Purpose
The reader learns the basic structure theory of symplectic manifolds (Moser's method, Darboux and Weinstein neighborhood theorems, Lagrangian submanifolds), Hamiltonian group actions with moment maps and reduction, toric manifolds, and then the beginning of rigidity: compatible almost complex structures, pseudoholomorphic curves, Gromov's non-squeezing theorem, and the Arnold conjecture with the idea of Floer homology. This opens symplectic topology, mirror symmetry, contact geometry and Hamiltonian dynamics.

## Reader arrives knowing
- Hamiltonian mechanics, symplectic forms, Poisson brackets, Liouville's theorem, Darboux at level L2 (T08.09).
- Lie groups, Lie algebras, the adjoint action (T08.04).
- Chern classes, splitting principle, classifying spaces (S06).
- Forms, Cartan's formula, de Rham cohomology (T08.03); Morse functions (T08.02).

## Narrative arc
- Hook: Liouville says Hamiltonian flows preserve volume. Is that all they preserve? Can a Hamiltonian flow squeeze a ball through a hole smaller than its equator?
- Turn: Locally there is nothing to see (Darboux), so every invariant must be global. Gromov's idea: choose an almost complex structure and count holomorphic curves, which are area minimizers and cannot disappear under deformation.
- Payoff: Non-squeezing: a ball of radius $r$ embeds symplectically in a cylinder of radius $R$ only if $r\le R$. Symplectic maps are rigid in a way volume-preserving maps are not.

## Beats
1. [MOVE:LINEARIZE] Linear symplectic algebra: symplectic bases, isotropic and Lagrangian subspaces, $Sp(2n)\cap O(2n)=U(n)$, the contractible space of compatible complex structures; the Maslov index of loops of Lagrangian subspaces (L2).
2. [MOVE:DEFORM] Moser's method: a path of cohomologous symplectic forms on a closed manifold is realized by an isotopy. Darboux (L3). The Weinstein Lagrangian neighborhood theorem; nearby Lagrangian graphs are closed 1-forms. Kernel: solve $i_{X_t}\omega_t=-\sigma_t$ for the vector field and integrate.
3. [MOVE:SYMMETRIZE] Hamiltonian group actions and moment maps; examples: rotation of $S^2$ with the height function, the torus acting on $\mathbb{C}^n$; Marsden-Weinstein reduction (L2 proof); $\mathbb{CP}^n$ as $S^{2n+1}/S^1$ inside $\mathbb{C}^{n+1}$.
4. [NEW] Toric manifolds; the Atiyah and Guillemin-Sternberg convexity theorem (L2); Delzant polytopes and Delzant's classification (L1 to L2).
5. [MOVE:BOUND] Tame and compatible almost complex structures; their existence and the Chern classes $c_i(M,\omega)$ via S06. $J$-holomorphic curves; the energy identity $E(u)=\int u^*\omega$ for compatible $J$ (L3). Kernel: pointwise, $|du|^2/2=u^*\omega$ plus a nonnegative term that vanishes for $J$-holomorphic $u$.
6. [MOVE:COMPACTIFY] Gromov compactness and bubbling (L1 to L2); non-squeezing (L2: a $J$-curve through the center of the ball, of area at most $\pi R^2$, and the monotonicity bound $\pi r^2$); symplectic capacities; $C^0$ rigidity (Eliashberg-Gromov, L1).
7. [MOVE:OBSTRUCT] The Arnold conjecture: a nondegenerate Hamiltonian diffeomorphism of a closed symplectic manifold has at least $\sum b_i$ fixed points (statement; known in rational homology in general, L1). Morse homology as the model; Floer homology as Morse theory of the action functional on loops (L1 to L2); Conley-Zehnder for tori (L1).

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Prove that every symplectic vector space has a symplectic basis, and that Lagrangian subspaces have dimension half the total. *Why:* the linear normal form behind Darboux.
**P2** [forge · prove · tags: DEFORM] @beat-2 — Prove Moser's theorem for surfaces: two area forms of equal total area on a closed oriented surface differ by a diffeomorphism isotopic to the identity. *Why:* Moser's method in its first case; symplectic equals area in dimension two.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-3 — Show that the moment map of $S^1$ acting on $\mathbb{C}^{n+1}$ by scalars is $\tfrac12|z|^2$ up to sign and constant, and identify the reduced space at a regular level with $\mathbb{CP}^n$ carrying a multiple of the Fubini-Study form. *Why:* reduction produces the cast's projective spaces.
**P4** [wield · compute · tags: SYMMETRIZE] @beat-4 — Compute the moment polytopes of the standard torus actions on $\mathbb{CP}^2$ (a triangle) and on $S^2\times S^2$ (a square), and check Delzant's conditions at the vertices. *Why:* toric geometry turns manifolds into polytopes.
**P5** [forge · prove · tags: BOUND] @beat-5 — For compatible $J$ and a $J$-holomorphic map $u$ from a closed surface, show $\tfrac12\int|du|^2=\int u^*\omega$; deduce that $u$ minimizes area in its homology class and is constant if its class is zero. *Why:* the energy identity is the source of all compactness.
**P6** [probe · counterexample · tags: DEFORM] @beat-6 — Show that for every $\varepsilon>0$ a volume-preserving linear map sends the unit ball of $\mathbb{R}^4$ into $B^2(\varepsilon)\times\mathbb{R}^2$, but no symplectic linear map does. *Why:* linear non-squeezing; rigidity distinguishes symplectic from volume-preserving.
**P7** [connect · prove · tags: OBSTRUCT] @beat-7 — On $T^2$, show the time-one map of a $C^2$-small Morse Hamiltonian has its fixed points at the critical points of $H$, hence at least four; contrast with a translation, which is symplectic, isotopic to the identity, and has none. *Why:* the Arnold conjecture in its easy case, and why "Hamiltonian" matters.

## Leaves the reader with
- Terms: symplectic basis, Lagrangian subspace and submanifold, Maslov index, Moser's method, Weinstein neighborhood, Hamiltonian action, moment map, symplectic reduction, toric manifold, Delzant polytope, compatible almost complex structure, $J$-holomorphic curve, energy, bubbling, symplectic capacity, non-squeezing, Hamiltonian diffeomorphism, flux, Floer homology.
- Notation: $(M,\omega)$, $Sp(2n)$, $\mu\colon M\to\mathfrak g^*$, $M/\!\!/G$, $J$, $\bar\partial_J$, $E(u)$, $c(M,\omega)$, $HF_*$.
- Results: Moser (solve linearly for the vector field). Darboux and Weinstein (Moser near a point or a Lagrangian). Marsden-Weinstein reduction (L2). Convexity and Delzant (L2, L1). Energy identity (pointwise algebra). Non-squeezing (L2). Arnold conjecture and Floer homology (L1).

## Removal test
D-SG loses its foundation; D-MP loses moment maps, reduction and the geometry of phase spaces; D-GT loses the symplectic tools used in 4-manifold and contact topology; D-DG loses toric and Hamiltonian geometry.

## Builder notes
Cannas da Silva for beats 1 to 4 (short, readable); McDuff-Salamon's Introduction for beats 1 to 6 and the statement in beat 7; the J-holomorphic curves book for what is proved in beat 6; Gromov's paper for the original non-squeezing argument; Audin-Damian for Morse and Floer homology in beat 7; Hofer-Zehnder for capacities. Morse homology is not in the trunk: give it one page. At build time check the current status of the Arnold conjecture over the integers and finite fields, which has moved since 2020.
