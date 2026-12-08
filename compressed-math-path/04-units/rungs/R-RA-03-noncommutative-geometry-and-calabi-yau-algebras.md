---
id: R-RA-03
title: 'Noncommutative projective geometry and Calabi-Yau algebras'
kind: field
hours: 24
requires: [R-RA-01, R-RA-02, S02, T10.03]
destinations: [D-RA]
moves_used: [TRANSFER, DUALIZE, LOCALIZE, DEFORM, OBSTRUCT, CHARACTERIZE]
cast: [cubics, torus, projective-plane, polynomials]
sources: ['Artin and Zhang, Noncommutative projective schemes, Adv. Math. 109 (1994)', 'Artin, Tate and Van den Bergh, Some algebras associated to automorphisms of elliptic curves, in The Grothendieck Festschrift I, Birkhauser (1990)', 'Stafford and Van den Bergh, Noncommutative curves and noncommutative surfaces, Bull. Amer. Math. Soc. 38 (2001)', 'Ginzburg, Calabi-Yau algebras, arXiv:math/0612139', 'Van den Bergh, Three-dimensional flops and noncommutative rings, Duke Math. J. 122 (2004), arXiv:math/0207170']
---
# R-RA-03 Noncommutative projective geometry and Calabi-Yau algebras

## Purpose
By Rosetta stone R6, commutative rings are spaces. This rung carries the dictionary to noncommutative graded rings: the reader sees what a noncommutative projective plane or surface is, how Calabi-Yau and Artin-Schelter regular algebras generalize polynomial rings, and how noncommutative resolutions and the Zariski cancellation and Dixmier problems fit in. It opens the part of D-RA that touches algebraic geometry and mathematical physics.

## Reader arrives knowing
- Rings and spaces: the Nullstellensatz and Proj (T10.03, T10.12 via R6), graded modules over $k[x_0,\dots,x_n]$.
- Noetherian rings, Gelfand-Kirillov dimension, Ore localization, central simple algebras (R-RA-01).
- Derived categories, Ext and Hochschild cohomology; tilting and derived equivalence (S02, R-RA-02).
- Cast: plane cubics, the torus and the projective plane.

## Narrative arc
- Hook: replace $xy=yx$ by $xy=q\,yx$. The polynomial ring becomes a quantum plane, and it still has all the cohomological good behavior of a polynomial ring in two variables.
- Turn: Artin and Zhang define $\mathrm{Proj}$ of a noncommutative graded ring as a quotient category, and then the commutative theorem (Serre) becomes the definition.
- Payoff: the three-dimensional Artin-Schelter regular algebras are classified by geometry, a plane cubic curve with an automorphism, and the Sklyanin algebra is the elliptic example.
- Cliffhanger: the same homological property (Calabi-Yau) governs preprojective algebras, Ginzburg's algebras of potentials and noncommutative crepant resolutions.

## Beats
1. [NEW] Graded algebras, Hilbert series, Artin-Schelter regularity as the noncommutative version of polynomial behavior; quantum planes and the first Weyl algebra again; Ore extensions as the construction machine (L3 for quantum planes, L2 for general AS-regular).
2. [MOVE:TRANSFER] The dictionary R6 for graded rings: $\mathrm{Gr}\,A$, torsion modules, $\mathrm{qgr}\,A=\mathrm{Gr}A/\mathrm{Tors}$, and Serre's theorem $\mathrm{coh}(\mathbb P^n)\simeq\mathrm{qgr}\,k[x_0,\dots,x_n]$ (L2). Artin-Zhang's definition of $\mathrm{Proj}\,A$ as $\mathrm{qgr}A$ with a distinguished object, and the condition $\chi$ giving finite cohomology (L1).
3. [MOVE:DEFORM] Three-dimensional AS-regular algebras as noncommutative projective planes: the point scheme in $\mathbb P^2$ and the automorphism $\sigma$ (Artin-Tate-Van den Bergh); the Sklyanin algebra built from an elliptic curve $E$ and a translation (L2 statement; L3 for the commutative case and for the quantum plane).
4. [NEW] Noncommutative curves and surfaces: noncommutative blowups, orders, and the classification program for noncommutative projective surfaces; the Rogalski-Sierra-Stafford results on orders in the Sklyanin algebra and what it means to classify (L1 from abstracts and the Stafford-Van den Bergh survey).
5. [MOVE:DUALIZE] Calabi-Yau algebras in Ginzburg's definition via bimodule resolutions and Van den Bergh duality; preprojective algebras of non-Dynkin quivers as 2-Calabi-Yau, Jacobian algebras of potentials as 3-Calabi-Yau (L2). The cyclic derivative and the superpotential.
6. [MOVE:LOCALIZE] Noncommutative crepant resolutions: $\mathrm{End}_R(M)$ for a Gorenstein ring $R$, Van den Bergh's description of three-dimensional flops, link to cluster tilting and to cluster categories of R-RA-02 (L2 for the definition, L1 for the flop theorem).
7. [MOVE:OBSTRUCT] Cancellation and Dixmier-type questions: the Zariski cancellation problem for noncommutative algebras (Bell-Zhang), the equivalence of the Jacobian and Dixmier conjectures (Belov-Kanel-Kontsevich), symplectic reflection algebras as deformations of $\mathbb C[V]\rtimes G$ (Etingof-Ginzburg) (L1; read as abstracts).

## Problems
**P1** [wield · compute · tags: CHARACTERIZE] @beat-1 — For the quantum plane $k\langle x,y\rangle/(xy-qyx)$ compute the Hilbert series and a minimal free resolution of the trivial module and compare with $k[x,y]$. *Why:* the polynomial-ring behavior survives; this is what AS-regular means.
**P2** [forge · prove · tags: TRANSFER] @beat-2 — Prove that the functor $M\mapsto\widetilde M$ from graded $k[x_0,\dots,x_n]$-modules to $\mathrm{coh}\,\mathbb P^n$ factors through $\mathrm{qgr}$ and that torsion modules go to zero. *Why:* the commutative half of Serre's theorem, used as the definition of the noncommutative case.
**P3** [wield · compute · tags: DEFORM] @beat-3 — Find the point scheme of the quantum plane in $\mathbb P^1\times\mathbb P^1$ and identify the automorphism $\sigma$ for $q\ne1$. *Why:* the geometry attached to a noncommutative algebra, in its simplest form.
**P4** [connect · explain · tags: DUALIZE] @beat-5 — Show that the preprojective algebra of the Kronecker quiver is 2-Calabi-Yau by writing its bimodule resolution, and say what fails for a Dynkin quiver. *Why:* the Calabi-Yau property as a tool to separate finite from infinite type.
**P5** [forge · compute · tags: LOCALIZE] @beat-6 — For $R=k[x,y]^{\mathbb Z/2}$, with $\mathbb Z/2$ acting by $(x,y)\mapsto(-x,-y)$ and $\operatorname{char}k\ne2$, compute $\mathrm{End}_R(k[x,y])$ and show it is isomorphic to the skew group algebra $k[x,y]\rtimes\mathbb Z/2$. *Why:* the first noncommutative resolution of the simplest singularity, $\mathbb A^2/\pm1$.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — State the cancellation problem ($A[t]\cong B[t]$ implies $A\cong B$?) for noncommutative algebras, and read the introduction of the 2023 survey (arXiv:2304.05914) to list two invariants used to prove cancellation and say what each needs. *Why:* trains the reading of a problem's statement and of the tools used on it.

## Leaves the reader with
- Terms: graded algebra, AS-regular, $\mathrm{qgr}$, noncommutative projective scheme, point scheme, Sklyanin algebra, Calabi-Yau algebra, Van den Bergh duality, noncommutative crepant resolution, Zariski cancellation.
- Results: Serre's theorem as a definition; Artin-Tate-Van den Bergh's geometric classification (statement); Ginzburg's and Van den Bergh's duality; the Belov-Kanel-Kontsevich equivalence.

## Removal test
Without it D-RA never meets noncommutative geometry, and the links to algebraic geometry and to physics through Calabi-Yau algebras and resolutions are lost.

## Builder notes
Artin-Zhang for beats 1 and 2, Stafford-Van den Bergh for beats 3 and 4, Ginzburg for beat 5. In P2 take the image of $M$ in $\mathrm{coh}\,\mathbb P^n$ as in Hartshorne. The Zariski-cancellation survey of 2023 (arXiv:2304.05914) gives the current state.
