---
id: R-GT-03
title: 'Four-manifolds and gauge theory'
kind: field
hours: 26
requires: [S06, S07, S18, T08.08, T07.12]
destinations: [D-GT]
moves_used: [OBSTRUCT, DEFORM, LINEARIZE, COMPACTIFY, SYMMETRIZE, CHARACTERIZE]
cast: [sphere, projective-plane, three-sphere, torus]
sources: ['Gompf and Stipsicz, 4-Manifolds and Kirby Calculus, AMS Graduate Studies in Mathematics 20, 1999', 'Donaldson and Kronheimer, The Geometry of Four-Manifolds, Oxford University Press, 1990', 'Morgan, The Seiberg-Witten Equations and Applications to the Topology of Smooth Four-Manifolds, Princeton University Press, 1996', 'Freedman and Quinn, Topology of 4-Manifolds, Princeton University Press, 1990', 'Manolescu, From knots to four-manifolds, arXiv:2601.05425']
---
# R-GT-03 Four-manifolds and gauge theory

## Purpose
Dimension four is the dimension where smooth and topological differ, where there are uncountably many smooth structures on $\mathbb{R}^4$, and where the open problem of a second smooth structure on $S^4$ remains. The reader learns to draw 4-manifolds, to state what topology alone decides, and to use the Seiberg-Witten equations as a working tool. This is the ground on which the exotic-manifold papers of 2020 to 2026 stand.

## Reader arrives knowing
- Characteristic classes, spin and spin$^c$ structures, the index theorem as a statement (S06).
- Fredholm operators, elliptic regularity, Dirac operators (S07).
- Poincare duality, intersection forms, signature (T07.12); connections and curvature (T08.08).
- Heegaard splittings and surgery on 3-manifolds (S18).

## Narrative arc
- Hook: the intersection form on $H_2$ of a closed simply connected 4-manifold is a unimodular lattice; Freedman proved that, almost, every such lattice occurs and determines the manifold up to homeomorphism.
- Turn: Donaldson showed smoothness constrains the lattice sharply (definite forms are diagonal), using a moduli space of instantons.
- Payoff: Seiberg and Witten replaced instantons by monopoles, which are compact and linearizable, and the complex surface K3 and many relatives were shown homeomorphic and not diffeomorphic.
- Cliffhanger: no smooth 4-manifold is known homeomorphic but not diffeomorphic to $S^4$, and the 11/8 conjecture on spin manifolds is open.

## Beats
1. [NEW] (L3) Handles and Kirby diagrams: a 4-manifold as 0-, 1-, 2-handles plus a boundary-gluing; framed links in $S^3$; blow-up and slides; diagrams for $\mathbb{CP}^2$, $S^2\times S^2$, knot traces; closed 4-manifolds without 3- and 4-handle details.
2. [MOVE:CHARACTERIZE] Intersection forms (L3): unimodular, even or odd, signature; Whitehead, Milnor: the form classifies simply connected 4-manifolds up to homotopy. Rokhlin's theorem (L2: proof by spin cobordism using S06). Freedman's classification statement (L2): form plus Kirby-Siebenmann invariant; consequences, including exotic $\mathbb{R}^4$ when combined with Donaldson.
3. [MOVE:DEFORM] Donaldson's theorem (L2, proof idea): anti-self-dual connections on an $SU(2)$-bundle over a definite manifold; the moduli space is a manifold of dimension $5$ with a cone on $\mathbb{CP}^2$-type singularities; cobordism between boundaries forces the form to be diagonal. State what compactness (Uhlenbeck) and transversality require.
4. [MOVE:LINEARIZE] The Seiberg-Witten equations (L3 for setup, L2 for analysis): a spin$^c$ structure, a connection $A$ and a spinor $\phi$ satisfying $D_A\phi=0$ and $F_A^+=q(\phi)$. Kernel: the Weitzenbock formula bounds $\phi$ by the scalar curvature, hence compactness (COMPACTIFY). Index of the linearization from S07; the invariant when $b_2^+>1$.
5. [MOVE:OBSTRUCT] Consequences (L2): vanishing for positive scalar curvature; Taubes's nonvanishing for symplectic manifolds; the adjunction inequality and the Thom conjecture; minimal genus; K3 as the basic example; knot surgery (Fintushel-Stern) producing infinite families of smooth structures (L1).
6. [NEW] Beyond numerical invariants (L1 to L2): the Bauer-Furuta stable homotopy refinement, the Pin(2)-equivariant structure, Furuta's 10/8 theorem for spin manifolds and the 11/8 conjecture; Manolescu's Pin(2)-equivariant Floer homology and the disproof of the high-dimensional triangulation conjecture (arXiv:1303.2354), obtained from non-splitting of the Rokhlin homomorphism.
7. [NEW] Diffeomorphisms and surfaces (L1): Ruberman and Kronheimer-Mrowka (arXiv:2001.08771) on diffeomorphisms of 4-manifolds topologically but not smoothly isotopic to the identity; exotic surfaces in the 4-ball; the 2024 to 2026 results of Ren-Willis (arXiv:2402.10452) and Nahm (arXiv:2510.10809) distinguishing exotic pairs with Khovanov homology, without analysis.

## Problems
**P1** [discover · construct · tags: OBSTRUCT] @beat-1 — Draw a Kirby diagram of $\mathbb{CP}^2\#\overline{\mathbb{CP}^2}$ and compute its intersection form; find a slide that shows it is diffeomorphic to the other $S^2$-bundle over $S^2$ with odd form. *Why:* the first handle-calculus calculation, with a surprise.
**P2** [wield · prove · tags: SYMMETRIZE] @beat-2 — Using only algebra, show an even unimodular indefinite form is a sum of copies of $H$ and $E_8$, and deduce the Rokhlin-compatible signatures. *Why:* the algebraic input to Rokhlin and Freedman.
**P3** [forge · prove · tags: COMPACTIFY] @beat-4 — Prove the a priori bound on $|\phi|$ from the Weitzenbock formula. *Why:* the single estimate that makes the theory work.
**P4** [wield · compute · tags: LINEARIZE] @beat-4 — Compute the expected dimension of the Seiberg-Witten moduli space on a complex surface in terms of $c_1^2$ and the signature. *Why:* ties S06 and S07 to the new invariant.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Show that $S^2\times S^2$ has vanishing Seiberg-Witten invariants and say which hypothesis of the adjunction inequality fails. *Why:* shows the invariant needs $b_2^+>1$.
**P6** [connect · explain · tags: DEFORM] @beat-3 — Compare the Donaldson and Seiberg-Witten moduli spaces: compactness, dimension, singularities. *Why:* shows what the replacement bought.
**P7** [probe · critique · tags: OBSTRUCT] @beat-2 — A student claims Freedman plus Donaldson give an exotic $S^4$. Find the error. *Why:* separates open problems from proven ones.

## Leaves the reader with
- Terms: handle decomposition, Kirby diagram, intersection form, Kirby-Siebenmann invariant, instanton, spin$^c$ structure, Seiberg-Witten invariant, adjunction inequality, exotic structure.
- Results: Rokhlin; Freedman classification (statement); Donaldson's diagonalizability; compactness of the SW moduli space; Thom conjecture; 10/8 (statement).

## Removal test
D-GT loses four-manifolds and Floer theory; D-SG and D-DG lose the gauge-theoretic toolkit that the cited rungs lack.

## Builder notes
Follow Gompf-Stipsicz for beat 1, Donaldson-Kronheimer for beats 2 and 3, Morgan for beats 4 and 5. Beat 6 and 7 follow recent surveys and must be refreshed. Check that the Manolescu survey 2601.05425 is still the right entry.
