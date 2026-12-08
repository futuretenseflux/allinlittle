---
id: R-AG-03
title: 'Deformations, moduli spaces and stacks'
kind: field
hours: 22
requires: [S05, S03, R-AG-02]
destinations: [D-AG]
moves_used: [CHARACTERIZE, DEFORM, OBSTRUCT, LINEARIZE, GLUE, SYMMETRIZE]
cast: [cubics, torus, projective-plane, matrices-2x2]
sources: ['Hartshorne, Deformation Theory, GTM 257, Springer, 2010', 'Sernesi, Deformations of Algebraic Schemes, Grundlehren 334, Springer, 2006', 'Harris and Morrison, Moduli of Curves, GTM 187, Springer, 1998', 'Mumford, Fogarty and Kirwan, Geometric Invariant Theory, 3rd ed., Springer, 1994', 'Olsson, Algebraic Spaces and Stacks, AMS Colloquium Publications 62, 2016', 'Fantechi et al., Fundamental Algebraic Geometry: Grothendieck FGA Explained, Math. Surveys Monogr. 123, AMS, 2005', 'Deligne and Mumford, The irreducibility of the space of curves of given genus, Publ. IHES 36 (1969)']
---
# R-AG-03 Deformations, moduli spaces and stacks

## Purpose
The reader learns what it means for a family of varieties to be parametrized by a space, why many natural moduli problems are not representable by schemes, and how deformation theory computes tangent and obstruction spaces. Afterwards the reader can read papers on moduli of curves, sheaves, surfaces and stable pairs, and knows what "algebraic stack", "virtual class" and "wall-crossing" are doing.

## Reader arrives knowing
- Functor of points, fiber products, flat and proper morphisms, base change (S03).
- Coherent cohomology, semicontinuity, cohomology and base change (S05).
- Chern classes and intersection theory on smooth varieties (R-AG-02).
- Group actions, orbit spaces, and the quotient of affine varieties by finite groups (T05.02, T10.03).

## Narrative arc
- Hook: elliptic curves over $\mathbb{C}$ are classified by $j\in\mathbb{C}$, yet no universal family over the $j$-line exists (the automorphism $-1$ twists every candidate). Where do families live?
- Turn: stop asking for a space and ask for a functor. Study its infinitesimal behavior (deformation theory), its global behavior (Hilbert and Quot schemes, GIT) and, when automorphisms intervene, upgrade the target from sets to groupoids (stacks).
- Payoff: $\overline{\mathcal M}_g$ as a smooth proper Deligne-Mumford stack of dimension $3g-3$, the Hilbert scheme and its tangent space $H^0(N)$, and a tangent-obstruction pair controlling every moduli problem.
- Cliffhanger: obstruction spaces that are nonzero make moduli spaces singular or of the wrong dimension; a virtual class repairs the count (R-AG-02 beat 7), and the moduli of surfaces of general type can only be compactified using the minimal model program (R-AG-04).

## Beats
1. [MOVE:CHARACTERIZE] Moduli problems as functors: fine and coarse moduli spaces; representability; the Grassmannian and the Hilbert scheme as representing objects (existence statement, with the proof of existence for Hilbert schemes sketched, L2). Kernel: a representing object is the unique one with a universal family, so uniqueness is Yoneda.
2. [MOVE:LINEARIZE] Tangent space to the Hilbert scheme at $[Z\subseteq X]$ is $H^0(N_{Z/X})$; obstructions lie in $H^1(N_{Z/X})$ when $Z$ is a local complete intersection; lines on a cubic surface and plane cubics in $\mathbb{P}^2$ computed (L3).
3. [MOVE:OBSTRUCT] First-order deformations of a smooth variety $X$ are $H^1(T_X)$ (Kodaira-Spencer), obstructions in $H^2(T_X)$; deformation functors, Schlessinger's criterion (statement, L2); $T^1,T^2$ for singularities; the Bogomolov-Tian-Todorov theorem for Calabi-Yau manifolds (L1). Example: deformations of a curve, of $\mathbb{P}^n$, of the cone over a rational normal curve.
4. [NEW] Geometric invariant theory (L2): affine quotients, linearized line bundles, Hilbert-Mumford criterion, stable and semistable points; moduli of semistable bundles on a curve as a GIT quotient (statement); the idea that stability is a choice of linearization (the same idea returns for stability conditions in R-AG-05).
5. [MOVE:GLUE] Stacks (L2): groupoids over schemes, descent, algebraic stacks, the classifying stack $BG$, quotient stacks $[X/G]$, the stack $\mathcal M_{1,1}=[\mathbb{H}/SL_2(\mathbb{Z})]$ in analytic terms; inertia and stackiness; coarse moduli space map; Deligne-Mumford versus Artin stacks. The delta from schemes: points have automorphism groups.
6. [NEW] Curves: stable curves, the Deligne-Mumford compactification $\overline{\mathcal M}_{g,n}$, boundary strata and gluing maps; $\dim\mathcal M_g=3g-3$ from $H^1(T_C)$; the Picard group and canonical class of $\overline{\mathcal M}_g$ (statements); Hodge bundle and $\psi$-classes (L2).
7. [MOVE:DEFORM] Moduli beyond curves: moduli of sheaves on a curve and on a K3 surface (smoothness by $\operatorname{Ext}^2$ vanishing, Mukai's symplectic form, L1); compact moduli of surfaces of general type (the KSBA program, L1) and why one must allow slc singularities.

## Problems
**P1** [probe · explain · tags: CHARACTERIZE] @beat-1 — Show that the functor of elliptic curves with a chosen point has no fine moduli scheme, using the automorphism $-1$. *Why:* the motivating failure, made precise.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Compute $H^0(N)$ and $H^1(N)$ for a smooth plane cubic in $\mathbb{P}^2$ and for a line on a smooth cubic surface. *Why:* tangent spaces read directly from sheaf cohomology, and an unobstructed case.
**P3** [forge · prove · tags: OBSTRUCT] @beat-3 — Show that first-order deformations of a smooth projective $X$ over $k[\varepsilon]$ are classified by $H^1(X,T_X)$ using Cech cocycles. *Why:* the reader derives the Kodaira-Spencer description rather than taking it.
**P4** [wield · compute · tags: LINEARIZE] @beat-3 — Compute $T^1$ for the node $xy=0$ and the cusp $y^2=x^3$ and show the node has a smoothing but a cusp deformation space of dimension $2$. *Why:* the cast `cubics` returns as the first deformation spaces.
**P5** [wield · compute · tags: SYMMETRIZE] @beat-4 — Apply the Hilbert-Mumford criterion to binary forms of degree $d$ under $SL_2$: a point is semistable iff no root has multiplicity above $d/2$. *Why:* the standard example of stability by one-parameter subgroups.
**P6** [connect · explain · tags: GLUE] @beat-5 — Explain the relation between $[\mathbb{H}/SL_2(\mathbb{Z})]$ and the coarse $j$-line, and say which points have stabilizer larger than $\{\pm1\}$. *Why:* ties the stack to modular forms in T10.11.
**P7** [wield · compute · tags: DEFORM] @beat-6 — Count the dimension of boundary strata of $\overline{\mathcal M}_{2}$ and list the stable curves of genus $2$ with one node. *Why:* handles the compactification by explicit pictures.

## Leaves the reader with
- Terms: moduli functor, fine and coarse space; Hilbert and Quot scheme; Kodaira-Spencer map; obstruction space; GIT, stability; groupoid, algebraic stack, Deligne-Mumford stack; stable curve, $\overline{\mathcal M}_{g,n}$.
- Results: tangent space to the Hilbert scheme; deformations in $H^1(T_X)$ with obstructions in $H^2(T_X)$; Hilbert-Mumford criterion; $\dim\mathcal M_g=3g-3$; $\overline{\mathcal M}_{g}$ is a proper smooth DM stack.
- Moves: CHARACTERIZE via functors and representability; GLUE via descent; OBSTRUCT via $T^2$.

## Removal test
Without it, D-AG readers lose the language of moduli, so F1 cannot discuss Bridgeland stability, curve counting, KSBA or K-stability moduli. D-NTA loses the language needed for Shimura varieties and moduli of abelian varieties.

## Builder notes
Follow Hartshorne's Deformation Theory for beats 2 and 3, Harris-Morrison for beat 6 and Olsson (or the Stacks Project) for beat 5. Vistoli's notes in FGA Explained are the quickest route to stacks. Pitfall: define the stack $\mathcal M_{1,1}$ as a quotient before defining algebraic stacks in general, so that the reader sees the automorphism group before the machinery. Check Deligne-Mumford's smoothness claim at build time.
