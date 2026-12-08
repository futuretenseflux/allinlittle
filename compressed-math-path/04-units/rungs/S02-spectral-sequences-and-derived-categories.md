---
id: S02
title: 'Spectral sequences and derived categories'
kind: shared
hours: 22
requires: [T07.11, T07.12]
destinations: [D-AT, D-AG, D-KT, D-RT, D-CT, D-NTA, D-SG, D-RA]
moves_used: [APPROXIMATE, EXTEND, CHARACTERIZE, COMPUTE, OBSTRUCT]
cast: [sphere, three-sphere, integers, small-groups]
sources: ['Weibel, An Introduction to Homological Algebra, Cambridge Studies in Advanced Mathematics 38, 1994, ch. 5 and 10', 'McCleary, A User''s Guide to Spectral Sequences, 2nd ed., Cambridge Studies in Advanced Mathematics 58, 2001', 'Gelfand and Manin, Methods of Homological Algebra, 2nd ed., Springer, 2003, ch. III-IV', 'Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry, Oxford Mathematical Monographs, 2006, ch. 1-2', 'The Stacks Project, chapters Homological Algebra and Derived Categories, stacks.math.columbia.edu']
---
# S02 Spectral sequences and derived categories

## Purpose
Spectral sequences were met in T07.11 only by name (L1). This rung makes them a working
instrument and then replaces "a complex up to the choice of resolution" by an object of the
derived category, the language in which current papers in algebraic geometry, representation
theory, K-theory and topology state their results. Afterwards the reader can run the Serre,
Leray and Grothendieck spectral sequences on standard examples, compute Hom and Ext in a derived
category, and read a paper that says "distinguished triangle" or "$Rf_*$" without stopping.

## Reader arrives knowing
- Chain complexes, homotopies, resolutions, derived functors, Tor and Ext, $\operatorname{Ext}^1$ as extensions (T07.11).
- Group cohomology and the statement that spectral sequences exist (T07.11, L2 and L1).
- Categories, functors, adjoints and exactness (T05.13).
- Fibrations and the cohomology of spheres and projective spaces (T07.12), for the Serre examples.

## Narrative arc
- Hook: the cohomology of a complex whose rows and columns we understand should be computable from them; it nearly is, and "nearly" has a precise shape.
- Turn: instead of computing with resolutions, invert quasi-isomorphisms once and for all; derived functors become ordinary functors, spectral sequences become composition.
- Payoff: $\operatorname{Ext}^i(M,N)=\operatorname{Hom}(M,N[i])$; the Grothendieck spectral sequence is $R(G\circ F)=RG\circ RF$; t-structures preview perverse sheaves.

## Beats
1. [MOVE:APPROXIMATE] The spectral sequence of a filtered complex: pages $E_r$, differentials $d_r$ of bidegree $(r,1-r)$, convergence for bounded filtrations; $E_\infty$ is the associated graded of $H$, and the extension problem remains. Kernel: $E_r$ records chains that are cycles modulo filtration $r$ steps deeper.
2. [NEW] Double complexes: the two filtrations of the total complex and their two spectral sequences (L3 for first-quadrant). Applications: balance of Tor; the five and snake lemmas as degenerate cases.
3. [MOVE:COMPUTE] Serre, Leray and Grothendieck spectral sequences stated and worked: $H^*(\mathbb{CP}^n)$ from $S^1\to S^{2n+1}\to\mathbb{CP}^n$; $H^*(\Omega S^n)$; the Lyndon-Hochschild-Serre sequence for $N\trianglelefteq G$ as a Grothendieck spectral sequence. Kernel of Grothendieck's: if $F$ sends injectives to $G$-acyclics, resolve by a Cartan-Eilenberg resolution and filter the double complex.
4. [MOVE:EXTEND] The homotopy category $K(\mathcal A)$ and the derived category $D(\mathcal A)$ obtained by inverting quasi-isomorphisms; roofs and the calculus of fractions, compared with localization $S^{-1}R$ (T05.04). Bounded versions; $D^b(\mathcal A)$ has $\mathcal A$ as a full subcategory.
5. [NEW] Triangulated categories: shift, mapping cones, distinguished triangles, the axioms with the octahedral axiom stated (L1); every triangle gives long exact sequences of Hom and of cohomology.
6. [MOVE:CHARACTERIZE] Derived functors revisited: $RF\colon D^+(\mathcal A)\to D^+(\mathcal B)$ as the universal approximation to $F$ from the right, computed by injective (or $F$-acyclic) replacement. $\operatorname{Ext}^i_{\mathcal A}(M,N)=\operatorname{Hom}_{D(\mathcal A)}(M,N[i])$ with Yoneda product as composition (L3). Grothendieck's spectral sequence regained from $R(G\circ F)\cong RG\circ RF$.
7. [NEW] t-structures (L1): truncations, the heart, the standard t-structure; another heart in the same category (a first glimpse of perverse sheaves, S14). Dg-enhancements (L1): cones are not functorial in $D(\mathcal A)$, and why dg or $\infty$-categories (S12) repair this.

## Problems
**P1** [forge · prove · tags: APPROXIMATE] @beat-2 — Prove that a first-quadrant double complex with exact rows has acyclic total complex. Deduce that $\operatorname{Tor}$ may be computed by resolving either variable. *Why:* the reader proves the simplest double-complex argument and recovers a T07.11 result as a corollary.
**P2** [wield · compute · tags: COMPUTE] @beat-3 — Run the Serre spectral sequence of $S^1\to S^{2n+1}\to\mathbb{CP}^n$ to show $H^*(\mathbb{CP}^n)=\mathbb Z[x]/(x^{n+1})$ with $|x|=2$. *Why:* the standard first computation, using multiplicativity.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Use the path-loop fibration $\Omega S^3\to PS^3\to S^3$ to show $H^k(\Omega S^3)$ is $\mathbb Z$ for $k$ even and $0$ for $k$ odd. *Why:* a spectral sequence run backwards, from a known abutment to an unknown fiber.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-1 — Build two filtered complexes with isomorphic $E_\infty$ pages (two copies of $\mathbb Z/2$ in one total degree) whose cohomology is $\mathbb Z/4$ and $(\mathbb Z/2)^2$ respectively. *Why:* the extension problem is real; $E_\infty$ does not determine $H$.
**P5** [wield · compute · tags: CHARACTERIZE] @beat-6 — In $D(\mathbb Z)$ compute $\operatorname{Hom}(\mathbb Z/2,\mathbb Z/2[1])$ and identify the nonzero element with the triangle $\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to\mathbb Z/2[1]$. Show this morphism is nonzero although it induces zero on every $H^i$. *Why:* morphisms in $D$ carry more than their effect on cohomology.
**P6** [forge · prove · tags: EXTEND] @beat-4 — Prove that over a principal ideal domain every bounded complex of modules is isomorphic in the derived category to $\bigoplus_i H^i[-i]$. Why does the proof fail over $k[x,y]$? *Why:* hereditary categories are the exception; the reader sees what global dimension one buys.
**P7** [wield · compute · tags: COMPUTE] @beat-3 — Use the Lyndon-Hochschild-Serre spectral sequence (or Künneth) to find $\dim_{\mathbb F_2}H^n(\mathbb Z/2\times\mathbb Z/2;\mathbb F_2)$, and compare with $H^n(\mathbb Z/4;\mathbb F_2)$. *Why:* the same $E_2$-shape can collapse or not; groups from the cast as test objects.

## Leaves the reader with
- Terms: filtered complex; page; $E_\infty$; convergence; extension problem; double and total complex; Cartan-Eilenberg resolution; homotopy category; quasi-isomorphism; derived category; roof; shift; mapping cone; distinguished triangle; triangulated category; $RF$, $LF$; t-structure and heart (L1); dg-enhancement (L1).
- Notation: $E_r^{p,q}$, $d_r$, $\Rightarrow$, $K(\mathcal A)$, $D^b(\mathcal A)$, $D^+(\mathcal A)$, $M[i]$, $\operatorname{Cone}(f)$, $RF$, $\tau_{\le n}$.
- Results: spectral sequence of a filtered complex (successive approximation by filtration depth); double-complex comparison theorems; Serre, Leray, Grothendieck and Lyndon-Hochschild-Serre spectral sequences (L2); Ext as Hom in $D$ (resolve, then Hom of complexes up to homotopy); $R(G\circ F)\cong RG\circ RF$ (injectives go to acyclics).

## Removal test
D-AG and D-RT lose the derived-category language of nearly all current papers (Fourier-Mukai, perverse sheaves); D-AT and D-KT lose the Serre and Adams-type computations S11 relies on; D-NTA loses the Hochschild-Serre and Leray tools used in S13 and S14.

## Builder notes
McCleary for the spectral-sequence beats and the Serre examples; Weibel ch. 5 and 10 for
double complexes and derived categories; Huybrechts ch. 1-2 for a quick, modern treatment of
triangulated categories. Sign conventions in cones and total complexes differ between sources;
fix one (Stacks Project) and say so. Do not prove the octahedral axiom.
