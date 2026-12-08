---
id: R-SG-02
title: 'Floer theory, symplectic cohomology and spectral invariants'
kind: field
hours: 24
requires: [R-SG-01, S02, S06]
destinations: [D-SG]
moves_used: [FIX, DEFORM, EXTREMIZE, OBSTRUCT, COMPACTIFY]
cast: [circle, oscillator, sphere, torus]
sources: ['Audin and Damian, Morse Theory and Floer Homology (Springer Universitext, 2014)', 'Salamon, Lectures on Floer homology, in Symplectic Geometry and Topology (IAS/Park City Math. Ser. 7, AMS, 1999)', 'Oancea, A survey of Floer homology for manifolds with contact type boundary or symplectic homology (2004)', 'Polterovich and Rosen, Function Theory on Symplectic Manifolds (CRM Monograph Series 34, AMS, 2014)']
---
# R-SG-02 Floer theory, symplectic cohomology and spectral invariants

## Purpose
After this rung the reader can set up Hamiltonian and Lagrangian Floer homology, explain why $\partial^2=0$, and use them to prove existence of periodic orbits and intersection points. The reader also knows symplectic cohomology of Liouville domains, symplectic capacities and the persistence-module picture of Hamiltonian dynamics, and has seen the recent foundational results on the Arnold conjecture over the integers.

## Reader arrives knowing
- $J$-holomorphic cylinders, Gromov compactness, transversality, and quantum cohomology (R-SG-01).
- Morse homology as the homology of gradient flow lines; spectral sequences and derived functors (S02, T08.02).
- Chern classes and Maslov index prerequisites (S06).
- Hamiltonian flows, symplectic action and the oscillator (T08.09).

## Narrative arc
- Hook: a symplectomorphism of the sphere that is a time-one Hamiltonian map has at least two fixed points. Brouwer-Lefschetz explains only some of this. Arnold conjectured the sum of Betti numbers as the bound.
- Turn: Floer replaces Morse theory on a finite-dimensional space with Morse theory for the action functional on loops, whose gradient lines are holomorphic cylinders. FIX becomes: fixed points are critical points, and their number is bounded below by homology.
- Payoff: the Arnold conjecture; nondisplaceability of Lagrangians; spectral invariants and the metric geometry of Hamiltonian diffeomorphisms.
- Cliffhanger: the proof needs transversality that fails in general. Over the integers it was settled only recently.

## Beats
1. [MOVE:FIX] The action functional on contractible loops, whose critical points are 1-periodic orbits; the Conley-Zehnder index (computed for a rotation); Floer's equation as a perturbed Cauchy-Riemann equation. The Floer complex counts cylinders of index one (L2). Kernel: ends of the compactified one-dimensional moduli space cancel in pairs, so $\partial^2=0$.
2. [MOVE:DEFORM] Invariance under change of $H$ and $J$ by continuation maps; the Piunikhin-Salamon-Schwarz isomorphism between Floer homology and quantum cohomology; the Arnold conjecture for nondegenerate Hamiltonians as a corollary, with the semipositive case at L2 (RETURN:sphere).
3. [NEW] Lagrangian Floer homology $HF(L_0,L_1)$, Maslov index, monotone Lagrangians, obstruction by disc bubbling (L2); Floer's theorem for $\pi_2(M,L)=0$; area-bisection and nondisplaceability for the equator of the sphere.
4. [NEW] Liouville domains and symplectic cohomology: Hamiltonians quadratic at infinity, Reeb orbits as generators, Viterbo's transfer maps (L2); symplectic cohomology of a cotangent bundle as the homology of the free loop space (L1) (RETURN:torus).
5. [MOVE:EXTREMIZE] Spectral invariants: the min-max over action of a fundamental class, giving a norm and a capacity; Hofer's metric; persistence modules and barcodes for Floer homology (L2); symplectic capacities of ellipsoids (L2); Viterbo's volume-capacity conjecture and its recent counterexample for convex domains (L1).
6. [MOVE:OBSTRUCT] Foundations: why $\partial^2=0$ and the PSS map need virtual methods for general $M$; coefficient fields of positive characteristic and the integers: Abouzaid-Blumberg (Morava $K$-theory), Bai-Xu and Rezchikov (Kuranishi charts and smoothing theory) (L1).
7. [NEW] Contact dynamics and area-preserving maps in dimension two (all L1): embedded contact homology and Irie's density of Reeb orbits; the smooth closing lemma and Weyl laws for periodic Floer homology; the simplicity conjecture for area-preserving homeomorphisms of the disc.

## Problems
**P1** [discover · explain · tags: FIX] @beat-1 — For a $C^2$-small time-independent $H$ on a closed symplectic manifold show that 1-periodic orbits are critical points of $H$ and that the Floer complex becomes the Morse complex. Which counts of orbits does this reproduce for $S^2$ and $T^2$? *Why:* the sanity check that Floer theory contains Morse theory.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — For $H=\lambda\pi|z|^2$ on $\mathbb C$ with $\lambda\notin\mathbb Z$, show the only 1-periodic orbit is the origin and that the Conley-Zehnder index of the path $e^{2\pi i\lambda t}$ is $2\lfloor\lambda\rfloor+1$. *Why:* the computation behind index shifts and the standard model near a degenerate orbit.
**P3** [forge · explain · tags: COMPACTIFY, FIX] @beat-1 — Explain why the number of ends of a compact one-dimensional manifold is even, and use this to prove $\partial^2=0$ over $\mathbb Z/2$ given compactness and gluing. *Why:* the proof of the key lemma from its kernel.
**P4** [wield · prove · tags: EXTREMIZE] @beat-3 — Prove that the equator of $S^2$ is not displaceable by Hamiltonian diffeomorphisms (an area argument using zero flux), while a small circle is displaceable. State what $HF(L,L)\cong H_*(L;\mathbb Z/2)$ would give for transverse images. *Why:* a clean case where an area argument and Floer theory agree.
**P5** [wield · compute · tags: EXTREMIZE] @beat-5 — The ECH capacities of an ellipsoid $E(a,b)$ are the $k$th smallest elements of $\{ma+nb : m,n\ge0\}$, counted with multiplicity, starting from $c_0=0$. Use $c_1$ and $c_2$ to show that the ball $B(r)$ embeds in $E(1,2)$ only if $r\le1$, and that $E(1,2)$ embeds in $B(r)$ only if $r\ge2$. *Why:* capacities as embedding obstructions in an example.
**P6** [connect · explain · tags: FIX, OBSTRUCT] @beat-2 — The Lefschetz fixed point theorem gives $\chi(M)$ as a signed count. Explain why the Arnold bound $\sum b_i$ is stronger for Hamiltonian maps, using the rotation of $S^2$ and an irrational translation of $T^2$ (which is symplectic and has no fixed point but is not Hamiltonian). *Why:* places the Arnold conjecture against the topological fixed point theory the reader knows.

## Leaves the reader with
- Terms: action functional, Conley-Zehnder index, Floer complex, continuation map, Lagrangian Floer homology, Liouville domain, symplectic cohomology, spectral invariant, barcode, capacity.
- Results: Hamiltonian Floer homology equals the homology of $M$ (idea; kernel: compactness of one-dimensional moduli spaces); the Arnold conjecture for nondegenerate Hamiltonians (semipositive case proved, general case cited); Hofer metric and capacities as obstructions.

## Removal test
Without it D-SG loses Floer theory entirely; D-GT loses the Floer-theoretic invariants it shares; D-DS loses the symplectic route to periodic orbits.

## Builder notes
Follow Audin-Damian for beats 1 to 3, Oancea for beat 4, Polterovich-Rosen for beat 5. Beat 6 must be refreshed at build time: it is the most active part of the field. Pitfall: Conley-Zehnder index conventions differ by sign and shift; fix one and state it. Check the ECH-capacity formula against Hutchings, "Quantitative embedded contact homology" (J. Differential Geom. 88, 2011).
