# Shared rungs: all specs

Reading copy; originals are in `04-units/rungs/`.


---

---
id: S01
title: 'Sheaf theory and cohomology'
kind: shared
hours: 20
requires: [T10.12, T07.11, T08.03]
destinations: [D-AG, D-CV, D-AT, D-DG, D-NTA, D-RT, D-SG]
moves_used: [LOCALIZE, OBSTRUCT, GLUE, EXTEND, DUALIZE, TRANSLATE]
cast: [circle, torus, sphere, figure-eight]
sources: ['Iversen, Cohomology of Sheaves, Universitext, Springer, 1986', 'Kashiwara and Schapira, Sheaves on Manifolds, Grundlehren 292, Springer, 1990, ch. II-III', 'Bott and Tu, Differential Forms in Algebraic Topology, GTM 82, Springer, 1982, ch. II', 'Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, sections II.1 and III.1-III.4', 'Voisin, Hodge Theory and Complex Algebraic Geometry I, Cambridge Studies 76, 2002, ch. 4']
---
# S01 Sheaf theory and cohomology

## Purpose
T10.12 met sheaves and their cohomology at level L2, inside algebraic geometry, with the
derived-functor definition taken on trust. This rung first raises that material to working
level (L3) on arbitrary topological spaces, then proves the theorems that make sheaf cohomology
a single tool across geometry: acyclic resolutions, the comparison with Čech cohomology, and the
de Rham and Dolbeault theorems. Afterwards the reader can compute sheaf cohomology of manifolds
and local systems, read the opening sections of papers in algebraic, complex and symplectic
geometry, and is ready for S02 (spectral sequences, derived categories), S05 and S08.

## Reader arrives knowing
- Sheaves, stalks, sheafification, $f_*$ and $f^{-1}$, Čech cohomology and derived-functor cohomology, all at L2 (T10.12).
- Injective and projective resolutions, derived functors, Ext, long exact sequences (T07.11).
- Differential forms, de Rham cohomology, the Poincaré lemma, good covers, Mayer-Vietoris (T08.03).
- Covering spaces and monodromy, Rosetta stone R5 (T07.08); singular cohomology (T07.12 if read, not required).

## Narrative arc
- Hook: the circle carries three "cohomologies" (simplicial, de Rham, Čech), and T10.12 claimed a fourth. Why do they agree, and what does "agree" even mean?
- Turn: cohomology is the failure of $\Gamma$ to be exact; any resolution by sheaves on which $\Gamma$ is exact computes it. Fine, flabby and acyclic sheaves are the coins of exchange.
- Payoff: de Rham, Dolbeault and Čech theorems fall out of one lemma; local systems turn monodromy into cohomology with twisted coefficients.

## Beats
1. [MOVE:LOCALIZE] Sheaves at working level (L3), now on any topological space: the étalé space; morphisms checked on stalks; kernels, cokernels and images; the category of sheaves of abelian groups is abelian with enough injectives (Godement's construction by products of skyscrapers). Kernel: a sheaf embeds in the product of skyscrapers of injective hulls of its stalks.
2. [NEW] Operations: $f_*$, $f^{-1}$ and their adjunction proved; $f_!$ for locally closed inclusions and extension by zero; $\mathcal{H}om$ and $\otimes$; restriction to closed and open pieces and the sequence $0\to j_!j^{-1}\mathcal F\to\mathcal F\to i_*i^{-1}\mathcal F\to0$.
3. [MOVE:OBSTRUCT] Sheaf cohomology $H^i(X,\mathcal F)=R^i\Gamma(\mathcal F)$ in full. Flasque sheaves are acyclic (L3; kernel: sections of a flasque subsheaf can always be extended, so Zorn makes global sections surjective). Any acyclic resolution computes cohomology (L3; kernel: dimension shifting along the resolution).
4. [MOVE:GLUE] Čech cohomology versus derived-functor cohomology: the Čech-to-derived map; Leray's theorem that a cover with acyclic finite intersections computes $H^*$ (L3); the colimit over covers agrees in degree 1 always, and in all degrees on paracompact Hausdorff spaces (L2).
5. [MOVE:TRANSLATE] Fine and soft sheaves on paracompact spaces; partitions of unity make modules over $C^\infty$ fine. De Rham's theorem as sheaf theory: $0\to\underline{\mathbb R}\to\Omega^0\to\Omega^1\to\cdots$ is a fine resolution, so $H^k(M,\underline{\mathbb R})\cong H^k_{dR}(M)$ (L3). Dolbeault: the $\bar\partial$-Poincaré lemma (one variable proved, several stated) gives $H^q(X,\Omega^p)\cong H^{p,q}_{\bar\partial}(X)$.
6. [TRANSFER:R5] Local systems: locally constant sheaves on a connected, locally simply connected space are representations of $\pi_1$; cohomology with twisted coefficients; for the circle, $H^0=\ker(T-1)$, $H^1=\operatorname{coker}(T-1)$ for monodromy $T$.
7. [NEW] Leray spectral sequence $E_2^{pq}=H^p(Y,R^qf_*\mathcal F)\Rightarrow H^{p+q}(X,\mathcal F)$ stated and used (its proof comes in S02); proper base change $(R^qf_*\mathcal F)_y\cong H^q(f^{-1}(y),\mathcal F)$ for proper $f$, stated (L2); cohomology with compact supports.
8. [MOVE:DUALIZE] Verdier duality (L1): $f_!$ has a right adjoint $f^!$ in the derived category; for an oriented $n$-manifold the dualizing complex is $\underline{\mathbb Z}[n]$, and Poincaré duality is the special case.

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-3 — Prove that if $0\to\mathcal F'\to\mathcal F\to\mathcal F''\to0$ is exact and $\mathcal F'$ is flasque, then $\Gamma(\mathcal F)\to\Gamma(\mathcal F'')$ is onto; deduce that flasque sheaves are acyclic. *Why:* the reader builds the lemma every later computation rests on.
**P2** [probe · counterexample · tags: GLUE] @beat-4 — Compute Čech $H^1$ of the circle with constant coefficients $\mathbb Z$ for the cover by the whole circle, by two arcs, and by three arcs. Which covers compute the true answer, and which hypothesis of Leray's theorem fails for the others? *Why:* finds where Čech cohomology stops being reliable.
**P3** [forge · prove · tags: TRANSLATE] @beat-5 — Show that a sheaf of modules over the sheaf of smooth functions on a manifold is fine, hence acyclic, and deduce de Rham's theorem. *Why:* turns T08.03's statement into a two-line proof.
**P4** [wield · compute · tags: TRANSLATE] @beat-5 — Using the Dolbeault resolution, show $H^1(\mathbb C,\mathcal O)=0$ (solve $\partial f/\partial\bar z=g$ with compact support first, then exhaust). Then compute $H^1(\hat{\mathbb C},\mathcal O)$ by a two-set Čech cover with Laurent series. *Why:* both routes to the cohomology of $\mathcal O$, one analytic and one combinatorial.
**P5** [wield · compute · tags: LOCALIZE] @beat-6 — On the circle, compute $H^*$ of the local system $\mathbb Z$ with monodromy $-1$, and of $\mathbb Q^2$ with monodromy $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. *Why:* twisted coefficients change cohomology, and the answer is linear algebra.
**P6** [connect · compute · tags: LOCALIZE, OBSTRUCT] @beat-7 — For the projection $T^2\to S^1$ and for the connected double cover $S^1\to S^1$, compute $R^qf_*\underline{\mathbb Z}$ and run the Leray spectral sequence. *Why:* the double cover's pushforward is a rank-two local system; the reader sees R5 and Leray in one picture.
**P7** [connect · explain · tags: DUALIZE] @beat-8 — Explain how Poincaré duality for a compact oriented $n$-manifold reads as Verdier duality with dualizing complex $\underline{\mathbb Z}[n]$, and what changes for a non-orientable one. *Why:* recognizes a classical theorem as a case of a general one.

## Leaves the reader with
- Terms: étalé space; flasque, soft and fine sheaves; acyclic resolution; extension by zero $j_!$; local system; twisted coefficients; compact supports; Leray spectral sequence; proper base change; dualizing complex (L1).
- Results: enough injectives (product of skyscrapers); flasque sheaves are acyclic (extend sections by Zorn); acyclic resolutions compute cohomology (dimension shifting); Leray's theorem (acyclic cover's Čech complex is an acyclic resolution); de Rham and Dolbeault theorems (fine resolutions); Leray spectral sequence and proper base change (L2); Verdier duality (L1).

## Removal test
Without this rung D-AG, D-NTA and D-RT lose the general sheaf operations used in étale and perverse-sheaf language (S14, field rungs); D-CV and D-SG lose the Dolbeault theorem needed by S08; D-AT and D-DG lose local systems and the Leray spectral sequence.

## Builder notes
Follow Iversen for beats 1 to 4 and 7, Bott and Tu for the de Rham and Čech material, Voisin
ch. 4 for Dolbeault, Kashiwara-Schapira only for the statement of Verdier duality. Keep the
derived category informal here; S02 makes it precise. Pitfall: Čech cohomology of a cover equals
sheaf cohomology only under acyclicity; do not let the reader leave thinking otherwise.

---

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

---

---
id: S03
title: 'Schemes I: morphisms and coherent sheaves'
kind: shared
hours: 24
requires: [T10.12]
destinations: [D-AG, D-NTA, D-AC, D-RT]
moves_used: [GLUE, CHARACTERIZE, LOCALIZE, COMPACTIFY, TRANSLATE]
cast: [integers, gaussian, cubics, projective-plane, finite-fields]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, sections II.2-II.5', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog)', 'Görtz and Wedhorn, Algebraic Geometry I: Schemes, Vieweg+Teubner, 2010', 'Eisenbud and Harris, The Geometry of Schemes, GTM 197, Springer, 2000', 'The Stacks Project, chapters Schemes and Morphisms of Schemes, stacks.math.columbia.edu']
---
# S03 Schemes I: morphisms and coherent sheaves

## Purpose
T10.12 introduced schemes, fiber products, separatedness, properness, Proj and quasi-coherent
sheaves at level L2: the reader can recognize and use them. This rung first raises that material
to working level (L3) on the definitions and standard examples, then adds the vocabulary of
morphisms that every algebraic geometry paper assumes in its first paragraph. Afterwards the
reader can verify that a property is local, check finiteness, separatedness and properness of a
given morphism, compute fibers of families (geometric and arithmetic), and handle closed
subschemes and quasi-coherent sheaves through their modules. S04 and S05 build on this.

## Reader arrives knowing
- Schemes by gluing, $\operatorname{Spec}R$ with its structure sheaf, generic points, nilpotents and the dual numbers (T10.12, L2).
- Fiber products, base change, separated and proper, valuative criteria stated, functor of points (T10.12, L2).
- Quasi-coherent sheaves $\tilde M$, $\mathcal O(d)$, line bundles (T10.12, L2).
- Localization, Noetherian rings, integrality, Krull dimension, DVRs (T10.03, T10.04).
- Varieties, Proj of a polynomial ring, Hilbert polynomial (T10.08).

## Narrative arc
- Hook: $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ and $\operatorname{Spec}k[x,y,t]/(xy-t)\to\mathbb A^1_t$ are both "families"; what do their fibers look like, and which properties do the families have?
- Turn: almost every property is affine-local, checked on rings by the affine communication lemma; the rest (separated, proper) is characterized by maps from spectra of fields and DVRs.
- Payoff: closed subschemes are quasi-coherent ideal sheaves; quasi-coherent sheaves are modules glued; $\mathbb P^n$ is the algebraic compact space and is characterized by its functor of points.

## Beats
1. [MOVE:LOCALIZE] Schemes at working level (L3). The affine communication lemma (kernel: two affine opens meet in opens that are distinguished in both). Properties checked affine-locally: reduced, integral, Noetherian, locally of finite type; irreducible components; the reduced scheme $X_{\mathrm{red}}$.
2. [NEW] Morphisms: quasi-compact, (locally) of finite type, affine, finite, quasi-finite; open and closed immersions. Closed subschemes correspond to quasi-coherent ideal sheaves; reduced induced structure; scheme-theoretic image; embedded points (associated primes from T10.04 revisited).
3. [MOVE:CHARACTERIZE] Fiber products at L3 (universal property, then gluing $\operatorname{Spec}A\otimes_RB$); base change; which properties are stable under base change and composition. Fibers and families: $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ (split, inert, ramified fibers); the family $xy=t$; geometric fibers and why $\operatorname{Spec}\mathbb Q(i)$ is a point but $\operatorname{Spec}\mathbb Q(i)\otimes\mathbb C$ is two.
4. [MOVE:COMPACTIFY] Separated and proper morphisms with the valuative criteria (proved for separatedness, sketched for properness, L2 on the proof, L3 on use). The line with doubled origin; projective morphisms are proper. Kernel ($\mathbb P^n$ proper): scale homogeneous coordinates of a $K$-point so the minimum valuation is zero; then it extends over the DVR.
5. [MOVE:GLUE] Proj of a graded ring in general; $\widetilde{M}$ on Proj and the twisting sheaves $\mathcal O(n)$; closed subschemes of $\mathbb P^n_A$ correspond to saturated homogeneous ideals.
6. [TRANSFER:R6] Quasi-coherent and coherent sheaves in full: $\operatorname{QCoh}(\operatorname{Spec}A)\simeq A$-modules (L3); kernels, cokernels and tensor products; pullback $f^*$ and pushforward $f_*$, their adjunction, and $f_*$ preserving quasi-coherence for quasi-compact quasi-separated $f$; fiber dimension $\dim\mathcal F\otimes k(x)$ is upper semicontinuous (Nakayama); locally free equals coherent with locally constant fiber dimension on a reduced scheme.
7. [MOVE:TRANSLATE] The functor of points revisited: Yoneda; $\mathbb A^n$, $\mathbb G_m$, $\mu_n$, $\mathbb P^n$ (line-bundle quotients of $\mathcal O^{n+1}$) and the Grassmannian as functors; group schemes; $\mu_p$ over $\mathbb F_p$ is a non-reduced point; $T$-points versus points of the underlying space.

## Problems
**P1** [forge · prove · tags: LOCALIZE] @beat-1 — Prove the affine communication lemma and use it to show "Noetherian" and "reduced" can be checked on any one affine cover. *Why:* the reader builds the tool behind every "this property is local" claim.
**P2** [wield · compute · tags: CHARACTERIZE] @beat-3 — Describe the fibers of $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ over $(2)$, $(3)$, $(5)$ and the generic point: how many points, which residue fields, which fibers are reduced. Do the same for $\operatorname{Spec}\mathbb Z[x,y]/(y^2-x^3+x)\to\operatorname{Spec}\mathbb Z$ at $p=2$. *Why:* arithmetic fibers read through the cast.
**P3** [probe · counterexample · tags: COMPACTIFY] @beat-4 — Show the line with doubled origin is not separated using two maps from $\operatorname{Spec}k[t]_{(t)}$; then show that in the plane with doubled origin two affine opens meet in $\mathbb A^2\setminus\{0\}$, which is not affine. *Why:* finds what separatedness rules out.
**P4** [forge · prove · tags: COMPACTIFY] @beat-4 — Prove $\mathbb P^n_{\mathbb Z}\to\operatorname{Spec}\mathbb Z$ satisfies the existence part of the valuative criterion. *Why:* the kernel of properness for projective space, done by hand.
**P5** [wield · compute · tags: TRANSLATE] @beat-2 — For $X=\operatorname{Spec}k[x,y]/(x^2,xy)$ find $X_{\mathrm{red}}$, the irreducible components, the associated primes and the embedded point. *Why:* the simplest scheme that is not a variety in disguise.
**P6** [wield · compute · tags: TRANSLATE] @beat-7 — Show $\mathbb G_m$ represents $T\mapsto\mathcal O(T)^\times$ and $\mu_n$ represents $n$-th roots of 1. Show $\mu_p\otimes\mathbb F_p=\operatorname{Spec}\mathbb F_p[x]/(x-1)^p$, so it has one point but is not $\operatorname{Spec}\mathbb F_p$. *Why:* a group scheme that sets alone cannot see.
**P7** [probe · counterexample · tags: GLUE] @beat-6 — Let $X$ be a disjoint union of countably many copies of $\operatorname{Spec}\mathbb Z$ and $f\colon X\to\operatorname{Spec}\mathbb Z$ the obvious map. Show $f_*\mathcal O_X$ is not quasi-coherent. *Why:* locates the quasi-compactness hypothesis.

## Leaves the reader with
- Terms (L3): affine-local property; reduced, integral, Noetherian scheme; quasi-compact, finite type, affine, finite, quasi-finite morphism; closed immersion; ideal sheaf; scheme-theoretic image; embedded point; geometric fiber; separated; proper; projective morphism; Proj of a graded ring; coherent; pullback; group scheme.
- Notation: $X_{\mathrm{red}}$, $\mathcal I_Z$, $X_{\bar y}$, $\Delta_{X/S}$, $\operatorname{Proj}S_\bullet$, $f^*\mathcal F$, $\mathbb G_m$, $\mu_n$, $\mathbb G_a$, $G(k,n)$ as a functor.
- Results: affine communication lemma (distinguished in both); closed subschemes are quasi-coherent ideal sheaves; valuative criteria (L3 use, L2 proof); $\mathbb P^n$ proper (normalize the minimum valuation); $\operatorname{QCoh}(\operatorname{Spec}A)\simeq\operatorname{Mod}_A$; $f^*\dashv f_*$; upper semicontinuity of fiber dimension (Nakayama).

## Removal test
D-AG and D-NTA cannot read the setup of any paper (morphism properties, families, arithmetic fibers); D-AC loses the geometric reading of modules; D-RT loses the functor-of-points language for flag varieties and group schemes used in S10 and geometric representation theory.

## Builder notes
Vakil is the main source for exercises and pace; Hartshorne II.2-II.5 for compact proofs;
Görtz-Wedhorn for complete statements of stability under base change. Vakil's notes exist in many
dated versions (and may have a published edition by build time); cite the version opened, with
its date, and give section titles rather than numbers. Pitfall: keep
"locally of finite type" and "finite type" distinct (the latter adds quasi-compactness).

---

---
id: S04
title: 'Schemes II: divisors, line bundles, differentials'
kind: shared
hours: 22
requires: [S03]
destinations: [D-AG, D-NTA]
moves_used: [LINEARIZE, CHARACTERIZE, LOCALIZE, GLUE, OBSTRUCT]
cast: [cubics, projective-plane, gaussian, torus]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, sections II.6-II.8 and III.10', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog), chapters on line bundles, blowing up and differentials', 'Liu, Algebraic Geometry and Arithmetic Curves, Oxford Graduate Texts in Mathematics 6, 2002, ch. 6-7', 'Görtz and Wedhorn, Algebraic Geometry I: Schemes, Vieweg+Teubner, 2010, ch. 11-13']
---
# S04 Schemes II: divisors, line bundles, differentials

## Purpose
The reader learns the geometry of line bundles and differentials: divisors as codimension-one
data, line bundles as maps to projective space, blowing up, and differentials detecting
smoothness, étaleness and ramification. Afterwards they compute Picard groups, embed curves by linear systems, slice by general
hyperplanes, compute canonical sheaves by adjunction, and test morphisms for smoothness.

## Reader arrives knowing
- Morphism properties, closed subschemes, Proj, quasi-coherent sheaves at L3 (S03).
- Weil and Cartier divisors, $\operatorname{Cl}$ and $\operatorname{Pic}$, $\mathcal O(d)$ at L2 (T10.12).
- DVRs, normality, regular local rings, Zariski tangent space (T10.04).
- Curves and Riemann surfaces, genus, Riemann-Roch as $\chi$, Riemann-Hurwitz stated (T10.09, T10.12).
- Blow-ups of points in the plane (T10.08).

## Narrative arc
- Hook: why does $\mathbb P^2$ have one line bundle per degree, but the nodal cubic a whole multiplicative group of degree-zero ones?
- Turn: a map to $\mathbb P^n$ is a line bundle with $n+1$ generating sections; a derivation is a map out of $\Omega$: CHARACTERIZE twice.
- Payoff: adjunction computes canonical sheaves; differentials detect ramification; Riemann-Hurwitz drops out.

## Beats
1. [NEW] Weil divisors on Noetherian integral separated schemes regular in codimension one; principal divisors; $\operatorname{Cl}X$; excision $\mathbb Z\to\operatorname{Cl}X\to\operatorname{Cl}(X\setminus Z)\to0$; $\operatorname{Cl}(\mathbb P^n\times\mathbb P^m)=\mathbb Z^2$.
2. [NEW] Cartier divisors, $\operatorname{CaCl}X\cong\operatorname{Pic}X$ for integral $X$, and $\operatorname{CaCl}=\operatorname{Cl}$ when $X$ is locally factorial (L3; kernel: height-one primes of a UFD are principal, so a Weil divisor is locally one function's divisor). Singular curves: $\operatorname{Pic}^0$ of the node is $\mathbb G_m$, of the cusp $\mathbb G_a$.
3. [MOVE:CHARACTERIZE] Morphisms $X\to\mathbb P^n_A$ are line bundles with $n+1$ generating sections, up to scaling (L3). Linear systems, base points; Veronese and Segre maps as complete linear systems.
4. [NEW] Ample and very ample line bundles; Serre's theorem that $\mathcal F\otimes\mathcal L^{m}$ is globally generated for $m\gg0$ (L2); ampleness is open in families and numerical on curves (degree positive). On a curve, degree $\ge2g+1$ is very ample (stated here, proved in S05). Bertini (L2): for smooth projective $X\subseteq\mathbb P^n$ over algebraically closed $k$, a general hyperplane section is smooth, and irreducible if $\dim X\ge2$ (connectedness from S05). Idea: pairs $(x,H)$ with $H$ tangent at $x$ form a family of dimension at most $n-1$, missing a general $H$. Use: induct on dimension by slicing.
5. [MOVE:GLUE] Blowing up a closed subscheme: $\operatorname{Proj}\bigoplus\mathcal I^n$; universal property (universal for making the inverse image of $\mathcal I$ invertible); exceptional divisor, strict transform; examples revisiting the node and cusp.
6. [MOVE:LINEARIZE] Kähler differentials: the universal derivation; the first and conormal exact sequences; $\Omega_{\mathbb P^n}$ from the Euler sequence $0\to\Omega\to\mathcal O(-1)^{n+1}\to\mathcal O\to0$; the tangent sheaf; $\Omega_{X/k}$ locally free of rank $\dim X$ exactly at smooth points (T10.08's Jacobian criterion).
7. [MOVE:LOCALIZE] Smooth, étale and unramified morphisms (flat, with conditions on fibers and $\Omega_{X/Y}$); étale as algebraic local diffeomorphism; $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ is étale away from $(2)$; Frobenius in characteristic $p$ is ramified everywhere.
8. [RETURN:cubics] The canonical sheaf $\omega_X=\det\Omega_X$; $\omega_{\mathbb P^n}=\mathcal O(-n-1)$; adjunction $\omega_D=(\omega_X\otimes\mathcal O(D))|_D$ (L3; kernel: the conormal sequence of $D$ and taking determinants). Curves revisited: degree of a line bundle, Riemann-Hurwitz from $0\to f^*\Omega_Y\to\Omega_X\to\Omega_{X/Y}\to0$, hyperelliptic curves.

## Problems
**P1** [wield · compute · tags: GLUE] @beat-2 — For the nodal cubic $y^2=x^2(x+1)$ and cuspidal cubic $y^2=x^3$ show $\operatorname{Pic}^0$ is $k^\times$, respectively $(k,+)$. *Why:* the group law of T10.10 degenerating.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-3 — Prove that morphisms $X\to\mathbb P^n_A$ correspond to $(\mathcal L;s_0,\dots,s_n)$ with the $s_i$ generating $\mathcal L$, modulo units. Identify the degree-$d$ Veronese map as the complete linear system $|\mathcal O(d)|$. *Why:* the bridge from line bundles to projective geometry.
**P3** [wield · compute · tags: LINEARIZE] @beat-8 — From the Euler sequence derive $\omega_{\mathbb P^n}=\mathcal O(-n-1)$. By adjunction find $\omega$ of a smooth degree-$d$ surface in $\mathbb P^3$ and of a smooth complete intersection of two quadrics in $\mathbb P^3$. *Why:* the computations everyone uses; quartic surfaces have trivial $\omega$.
**P4** [wield · compute · tags: GLUE] @beat-5 — Blow up $\mathbb A^2$ at the origin. Find the strict transforms of the node and of the cusp, their intersections with the exceptional divisor, and which is smooth. *Why:* recovers T10.08; resolves both cast singularities.
**P5** [probe · counterexample · tags: LOCALIZE] @beat-7 — Show $x\mapsto x^2$ on $\mathbb A^1_k$ is étale away from $0$ when $\operatorname{char}k\ne2$ and is nowhere étale when $\operatorname{char}k=2$. Compute $\Omega_{\mathbb Z[i]/\mathbb Z}$ and find where $\operatorname{Spec}\mathbb Z[i]\to\operatorname{Spec}\mathbb Z$ ramifies. *Why:* ramification read off $\Omega$; inseparability breaks intuition.
**P6** [forge · prove · tags: LINEARIZE] @beat-8 — Prove Riemann-Hurwitz $2g_X-2=n(2g_Y-2)+\sum_P(e_P-1)$ for a separable, tamely ramified morphism of degree $n$ of smooth projective curves. Deduce that $y^2=f(x)$ with $f$ squarefree of degree $2g+2$ has genus $g$. *Why:* a T10.09 statement from differentials.
**P7** [connect · explain · tags: OBSTRUCT] @beat-4 — On an elliptic curve $E$ with origin $O$, show $\mathcal O(O)$ is not globally generated, $\mathcal O(2O)$ is but is not very ample, and $\mathcal O(3O)$ gives the plane cubic. *Why:* the ladder of ampleness on the cast's favorite curve.
**P8** [wield · prove · tags: LINEARIZE] @beat-4 — Show a general plane section $C$ of a smooth degree-$d$ surface $S\subset\mathbb P^3$ is a smooth irreducible plane curve of genus $(d-1)(d-2)/2$, checking the genus by adjunction ($\omega_C=\mathcal O_C(d-3)$). Show tangent planes cut the quadric $xy=zw$ in two lines. *Why:* Bertini's standard use, and why "general" matters.

## Leaves the reader with
- Terms: regular in codimension one; principal divisor; excision sequence; locally factorial; linear system; base locus; globally generated; ample; very ample; general hyperplane section; blow-up of a closed subscheme; exceptional divisor; Kähler differentials; Euler sequence; tangent sheaf; smooth, étale, unramified morphism; canonical sheaf; adjunction; hyperelliptic curve.
- Notation: $\operatorname{div}(f)$, $\operatorname{CaCl}X$, $|D|$, $\operatorname{Bl}_ZX$, $\Omega_{X/Y}$, $T_X$, $\omega_X$, $K_X$.
- Results: $\operatorname{Cl}=\operatorname{CaCl}=\operatorname{Pic}$ on locally factorial integral schemes (height-one primes principal); maps to $\mathbb P^n$ are generated line bundles (pull back coordinates); universal property of blowing up (L2); first and conormal sequences; $\omega_{\mathbb P^n}=\mathcal O(-n-1)$ (Euler sequence); adjunction (conormal determinants); Bertini (L2; tangent hyperplanes form a family too small to fill $\check{\mathbb P}^n$); Riemann-Hurwitz (compare pulled-back differentials).

## Removal test
D-AG loses birational geometry, moduli of curves, ampleness and Bertini; D-NTA loses differentials and ramification on arithmetic schemes, needed for S14 and arithmetic surfaces.

## Builder notes
Hartshorne II.6-II.8 for proofs, Vakil for examples, Liu ch. 6-7 for arithmetic surfaces
and Riemann-Hurwitz in all characteristics. Smooth and étale
need flatness: define it here, explain it in S05. Bertini: Hartshorne II.8.18 and III.7.9; over
a general base-point-free system smoothness needs characteristic 0 (map item AGE-C-057). Pitfall: Weil divisors need "regular in codimension one"; state it.

---

---
id: S05
title: 'Cohomology of schemes'
kind: shared
hours: 24
requires: [S04, S01]
destinations: [D-AG, D-NTA, D-AC]
moves_used: [OBSTRUCT, COMPUTE, DUALIZE, DEFORM, INDUCT]
cast: [cubics, projective-plane, torus]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, ch. III and V.1', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog), chapters on cohomology, flatness and cohomology and base change', 'Liu, Algebraic Geometry and Arithmetic Curves, Oxford Graduate Texts in Mathematics 6, 2002, ch. 5-7', 'Mumford, Abelian Varieties, Tata Institute / Oxford University Press, 1970, section 5', 'Beauville, Complex Algebraic Surfaces, 2nd ed., LMS Student Texts 34, Cambridge, 1996, ch. I']
---
# S05 Cohomology of schemes

## Purpose
The reader turns the cohomology theorems that T10.12 stated (L2) into proved tools (L3 on the
core), and learns how cohomology behaves in families. Afterwards they can compute cohomology of
line bundles on projective space and on products, prove and use Serre duality and Riemann-Roch
on curves, use Riemann-Roch on surfaces, and apply flatness, semicontinuity and cohomology and
base change, the tools behind every construction of a moduli space.

## Reader arrives knowing
- Sheaf cohomology as a derived functor; acyclic resolutions; Leray's theorem on covers; Leray spectral sequence stated (S01).
- Morphism properties, Proj, quasi-coherent and coherent sheaves (S03).
- Divisors, line bundles, ampleness, differentials, canonical sheaf, adjunction (S04).
- Statements of the cohomology of $\mathcal O(d)$, Serre vanishing and duality, Riemann-Roch on curves (T10.12, L2).
- Ext, Koszul and spectral-sequence basics (T07.11; S02 helps but is not required).

## Narrative arc
- Hook: in the family of plane cubics $y^2=x^3+t$, the dimension of $H^0$ of a fixed-looking line bundle can jump. When can it, and what stays constant?
- Turn: affine schemes have no higher cohomology, so Čech complexes of affine covers compute everything; projective space is a computation with Laurent monomials, and everything projective is a quotient of sums of $\mathcal O(-m)$.
- Payoff: Serre duality, Riemann-Roch on curves and surfaces, and the base change theorems that make $h^i$ behave in flat families.

## Beats
1. [MOVE:OBSTRUCT] Quasi-coherent cohomology: on a Noetherian affine scheme $H^i(X,\mathcal F)=0$ for $i>0$ and quasi-coherent $\mathcal F$ (L3; kernel: $\tilde I$ for injective $I$ is flasque). Serre's criterion for affineness (L2).
2. [MOVE:COMPUTE] Čech cohomology of an affine cover computes $H^*$ on a separated scheme (L3; kernel: intersections of affines are affine, so the Čech resolution is acyclic). Cohomology of $\mathcal O(d)$ on $\mathbb P^n_A$ in full (L3; kernel: Laurent monomials, each Čech piece is a graded slice of a localized polynomial ring).
3. [MOVE:INDUCT] Serre finiteness and vanishing for coherent sheaves on projective schemes (L3; kernel: surject a sum of $\mathcal O(-m)$ onto $\mathcal F$ and descend in degree). Euler characteristic; the Hilbert polynomial $P(n)=\chi(\mathcal F(n))$.
4. [MOVE:DUALIZE] Ext sheaves and local-to-global Ext; Serre duality on $\mathbb P^n$ (L3) and on projective Cohen-Macaulay schemes with dualizing sheaf $\omega^\circ$ (L2); $\omega^\circ=\omega_X$ for smooth $X$.
5. [NEW] Higher direct images $R^if_*$; vanishing for affine morphisms; projection formula; the Leray spectral sequence used. Flatness: definition, flat over a DVR means no component in the special fiber (torsion-free), constant Hilbert polynomial in flat projective families; flat base change (L3; kernel: Čech complexes commute with flat tensor).
6. [MOVE:DEFORM] Semicontinuity of $h^i$ in flat projective families; Grauert's theorem and cohomology and base change (L2, via Mumford's complex of finite free modules computing all fibers); $\chi$ constant, $h^i$ jumps on closed sets.
7. [RETURN:cubics] Riemann-Roch on curves proved with Serre duality; consequences: degree $\ge2g+1$ is very ample, genus-one curves with a point are plane cubics, the canonical embedding of non-hyperelliptic curves (L2). Surfaces: intersection pairing via $\chi$, Riemann-Roch $\chi(\mathcal L)=\chi(\mathcal O)+\tfrac12\mathcal L\cdot(\mathcal L-K)$, genus formula (L2), Noether's formula (L1). Theorem on formal functions and Zariski's connectedness (L1).

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-2 — Compute all $H^i(\mathbb P^1\times\mathbb P^1,\mathcal O(a,b))$ by Künneth. For which $(a,b)$ does all cohomology vanish? *Why:* fluency with the basic computation; the answer ($a=-1$ or $b=-1$) reappears in derived-category arguments.
**P2** [forge · prove · tags: INDUCT] @beat-3 — Prove Serre vanishing: for coherent $\mathcal F$ on $\mathbb P^n_A$, $H^i(\mathcal F(m))=0$ for $i>0$ and $m\gg0$. *Why:* the reader runs the descending-induction pattern used throughout the field.
**P3** [wield · compute · tags: DEFORM] @beat-3 — Find the Hilbert polynomial of the twisted cubic, and of three points in $\mathbb P^2$, collinear or not. Compare $h^0(\mathcal I(1))$ in the two point configurations. *Why:* the Hilbert polynomial is constant while the Hilbert function jumps, a first sight of semicontinuity.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Verify Serre duality on $\mathbb P^n$ for $\mathcal O(d)$ by pairing Laurent monomials into $H^n(\omega)\cong A$. *Why:* the explicit perfect pairing behind the abstract theorem.
**P5** [probe · counterexample · tags: DEFORM] @beat-5 — Show $\operatorname{Spec}k[x,t]/(tx)\to\mathbb A^1_t$ is not flat, and that the blow-up of $\mathbb A^2$ at a point is not flat over $\mathbb A^2$. Show a family over a DVR is flat if and only if the structure sheaf has no torsion. *Why:* flatness forbids fibers from jumping, and the reader sees how it fails.
**P6** [probe · counterexample · tags: DEFORM] @beat-6 — On an elliptic curve $E$ with origin $O$, let $\mathcal L_Q=\mathcal O(Q-O)$ for $Q\in E$. Show $h^0(\mathcal L_Q)$ is $1$ at $Q=O$ and $0$ elsewhere while $\chi=0$ throughout. *Why:* semicontinuity is sharp; $h^0$ jumps, $\chi$ does not.
**P7** [wield · compute · tags: COMPUTE] @beat-7 — Show a smooth projective genus-one curve with a rational point $P$ embeds by $|3P|$ as a plane cubic; and find the genus of a smooth curve of bidegree $(a,b)$ on $\mathbb P^1\times\mathbb P^1$ by adjunction and by Riemann-Roch on the surface. *Why:* Riemann-Roch on curves and surfaces as working tools.

## Leaves the reader with
- Terms: Serre's affineness criterion; Hilbert polynomial; Ext sheaf; dualizing sheaf; higher direct image; projection formula; flat, faithfully flat; flat base change; semicontinuity; cohomology and base change; intersection number on a surface; arithmetic genus; formal functions (L1).
- Notation: $R^if_*\mathcal F$, $\mathcal{E}xt^i$, $\omega^\circ_X$, $P_{\mathcal F}(n)$, $D\cdot E$, $p_a$, $\mathcal F|_{X_y}$.
- Results: affine vanishing (injectives give flasque sheaves); Čech computes on separated schemes (affine intersections); $H^*(\mathbb P^n,\mathcal O(d))$ (Laurent monomials); Serre finiteness and vanishing (resolve by $\mathcal O(-m)$, descend); Serre duality on $\mathbb P^n$ and for Cohen-Macaulay schemes (L2); flat base change (Čech commutes with flat tensor); semicontinuity and cohomology and base change (L2); Riemann-Roch on curves (L3) and surfaces (L2).

## Removal test
D-AG loses the tools to build and study moduli spaces, linear systems and surfaces; D-NTA loses the cohomological base for étale cohomology (S14) and for arithmetic surfaces; D-AC loses the link between local cohomology (S16) and sheaf cohomology of projective schemes.

## Builder notes
Hartshorne III.1-III.12 is the spine; use Vakil's notes for the more conceptual proof of
cohomology and base change; Mumford, Abelian Varieties section 5, for the finite free complex;
Beauville ch. I for surfaces. Keep the theorem on formal functions to a statement and one use.
Pitfall: semicontinuity needs flatness and properness; state both every time.

---

---
id: S06
title: 'Characteristic classes and K-theory'
kind: shared
hours: 22
requires: [T08.08, T07.12]
destinations: [D-AT, D-KT, D-DG, D-GT, D-MP, D-SG, D-AG]
moves_used: [CHARACTERIZE, OBSTRUCT, TRANSLATE, SPLIT, DUALIZE, LOCALIZE]
cast: [projective-plane, sphere, torus, three-sphere]
sources: ['Milnor and Stasheff, Characteristic Classes, Annals of Mathematics Studies 76, Princeton University Press, 1974', 'Hatcher, Vector Bundles and K-Theory, online book, version 2.2, 2017', 'Bott and Tu, Differential Forms in Algebraic Topology, GTM 82, Springer, 1982, ch. IV', 'Atiyah, K-Theory, W. A. Benjamin, 1967', 'Lawson and Michelsohn, Spin Geometry, Princeton University Press, 1989, ch. III']
---
# S06 Characteristic classes and K-theory

## Purpose
The reader learns to turn a vector bundle into cohomology classes and into an element of a ring, to compute these for the standard examples, and to use them as obstructions (to sections, immersions, bounding). The rung ends with the Atiyah-Singer index theorem stated. It opens cobordism, index theory, gauge theory and manifold topology, and is D-KT's entry to K-theory.

## Reader arrives knowing
- Principal and associated bundles, connections, curvature, the first Chern class and the Euler class as curvature integrals (T08.08).
- Cup products, the rings of $\mathbb{RP}^n$ and $\mathbb{CP}^n$, Poincare duality, $K(G,n)$ by name, $w_1$ and $c_1$ (T07.12).
- Grassmannians $G(k,n)$ and transversality (T08.01).
- Mayer-Vietoris and cellular homology (T07.10); Ext and the universal coefficient theorem (T07.11).

## Narrative arc
- Hook: The hairy ball theorem says $TS^2$ has no nowhere-zero section. Which bundles have one, and what number or class says so?
- Turn: Every bundle is pulled back from one universal bundle over a Grassmannian, so every natural invariant of bundles is a cohomology class of the Grassmannian. The splitting principle then reduces every computation to line bundles.
- Payoff: The Atiyah-Singer index theorem: an analytic count of solutions equals an integral of characteristic classes; Gauss-Bonnet, Hirzebruch-Riemann-Roch and the signature theorem become one statement.

## Beats
1. [NEW] Pullbacks; homotopic maps pull back isomorphic bundles over a compact Hausdorff base (L3). The tautological bundle over $G_k(\mathbb{R}^\infty)$; classification $\operatorname{Vect}_k(X)\cong[X,G_k(\mathbb{R}^\infty)]$ (L3). Kernel: embed the bundle in a trivial one; the fibers define the classifying map.
2. [MOVE:CHARACTERIZE] Stiefel-Whitney and Chern classes by axioms (naturality, Whitney sum, normalization, vanishing above the rank); construction via the Leray-Hirsch theorem on the projectivized bundle. Splitting principle (L3). Compute $w(\mathbb{RP}^n)=(1+a)^{n+1}$, $c(\mathbb{CP}^n)=(1+x)^{n+1}$. Kernel: pulled back to the flag bundle, every bundle splits and cohomology injects.
3. [MOVE:OBSTRUCT] Thom class and Thom isomorphism; Euler class as the Thom class restricted to the zero section; it vanishes if a nowhere-zero section exists; $\langle e(TM),[M]\rangle=\chi(M)$ (L2). Gysin sequence. Pontryagin classes $p_i(E)=(-1)^ic_{2i}(E\otimes\mathbb{C})$.
4. [MOVE:TRANSLATE] Chern-Weil: $c(E)=[\det(I+\tfrac{i}{2\pi}F)]$ in de Rham cohomology, recovering T08.08's $c_1$; Gauss-Bonnet-Chern (L2). Characteristic numbers; they vanish on boundaries (Pontrjagin, L2); Thom's computation of unoriented cobordism by Stiefel-Whitney numbers (L1).
5. [NEW] Topological K-theory: $K^0(X)$ as the Grothendieck group of complex bundles, $\tilde K$, $K^{-n}(X)=\tilde K(\Sigma^nX)$. Clutching: bundles on $S^{n}$ correspond to $[S^{n-1},GL_k(\mathbb{C})]$. $\tilde K(S^2)\cong\mathbb{Z}$ generated by $H-1$ with $(H-1)^2=0$. Bott periodicity $\tilde K(\Sigma^2X)\cong\tilde K(X)$ (statement, proof idea by clutching functions, L2); real K-theory has period 8 (L1).
6. [MOVE:SPLIT] Chern character $ch(L)=e^{c_1(L)}$, extended by the splitting principle; $ch\colon K^0(X)\otimes\mathbb{Q}\to H^{\mathrm{even}}(X;\mathbb{Q})$ is a ring isomorphism for finite CW complexes (L2). Todd, $L$ and $\hat A$ classes as multiplicative sequences.
7. [MOVE:DUALIZE] The Atiyah-Singer index theorem stated cohomologically (L1 to L2). Special cases: $d+d^*$ on even forms to odd forms gives $\chi$ (Gauss-Bonnet); the signature operator gives $\sigma(M)=\langle L(p),[M]\rangle$; $\bar\partial$ on a curve gives $\chi(L)=\deg L+1-g$; the Dirac operator gives $\hat A$. The analysis is in S07.

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that a rank-$k$ bundle over a compact Hausdorff space embeds in a trivial bundle $X\times\mathbb{R}^N$, and deduce a map to $G_k(\mathbb{R}^N)$ pulling back the tautological bundle. *Why:* the reader builds the classifying map that makes every later class a pullback.
**P2** [wield · compute · tags: SPLIT] @beat-2 — From $T\mathbb{RP}^n\oplus\varepsilon\cong(n+1)\gamma$ compute $w(\mathbb{RP}^n)$, and show $w(\mathbb{RP}^n)=1$ only if $n+1$ is a power of 2. Conclude which $\mathbb{RP}^n$ can be parallelizable. *Why:* the first real use of the splitting principle and of binomial coefficients mod 2.
**P3** [wield · compute · tags: OBSTRUCT] @beat-3 — Show the Euler class of a bundle with a nowhere-zero section vanishes; use $\langle e(TS^{2k}),[S^{2k}]\rangle=2$ to recover the hairy ball theorem, and show $2e=0$ for an oriented bundle of odd rank. *Why:* the Euler class as the obstruction to a section.
**P4** [wield · prove · tags: DUALIZE] @beat-4 — If $M^n$ immerses in $\mathbb{R}^{n+k}$ then the dual classes $\bar w_i(M)$, defined by $w(M)\bar w(M)=1$, vanish for $i>k$. For $n=2^r$ compute $\bar w(\mathbb{RP}^n)=1+a+\dots+a^{n-1}$ and conclude that $\mathbb{RP}^{2^r}$ does not immerse in $\mathbb{R}^{2^{r+1}-2}$. *Why:* a sharp geometric consequence; Whitney's immersion in $\mathbb{R}^{2n-1}$ cannot be improved in general.
**P5** [wield · compute · tags: TRANSLATE] @beat-4 — Compute $p_1(\mathbb{CP}^2)=3x^2$ from $c(\mathbb{CP}^2)$ and conclude, since Pontryagin numbers of a boundary vanish, that $\mathbb{CP}^2$ does not bound a compact oriented 5-manifold. *Why:* characteristic numbers as cobordism invariants.
**P6** [wield · compute · tags: LOCALIZE] @beat-5 — Classify complex line bundles on $S^2$ by the degree of the clutching function. Show that $\operatorname{diag}(z^2,1)$ and $\operatorname{diag}(z,z)$ are homotopic in $GL_2(\mathbb{C})$ and deduce $H^2+1=2H$ in $K(S^2)$. *Why:* the relation $(H-1)^2=0$ at the heart of Bott periodicity, seen from inside.
**P7** [connect · compute · tags: SPLIT] @beat-7 — With $L_1=p_1/3$, check the signature theorem on $\mathbb{CP}^2$ and on $S^2\times S^2$. Explain why the $L$-polynomial must have non-integral coefficients while the signature is an integer. *Why:* the index theorem's integrality, the source of strong constraints on manifolds.

## Leaves the reader with
- Terms: classifying space, tautological bundle, Stiefel-Whitney, Chern, Pontryagin and Euler classes, splitting principle, Thom class, Gysin sequence, characteristic number, cobordism, $K^0$, $\tilde K$, clutching function, Bott periodicity, Chern character, Todd, $L$ and $\hat A$ classes, index of an elliptic operator.
- Notation: $w_i$, $c_i$, $p_i$, $e$, $G_k(\mathbb{R}^\infty)$, $K(X)$, $\tilde K(X)$, $ch$, $\operatorname{Td}$, $L$, $\hat A$.
- Results: classification by Grassmannians (embed, take fibers). Splitting principle (Leray-Hirsch on the flag bundle). Euler class obstructs sections (restrict the Thom class along a section that misses zero). Chern-Weil (curvature polynomials are closed and change by exact forms). Bott periodicity, Chern character isomorphism, signature theorem and Atiyah-Singer (L2 and L1).

## Removal test
D-AT and D-KT lose K-theory and Bott periodicity; D-DG, D-MP and D-SG lose Chern classes and the index theorem (S17 requires this rung); D-GT loses immersion and surgery obstructions; D-AG loses Riemann-Roch's topological form.

## Builder notes
Beats 1 to 4: Milnor-Stasheff and Hatcher VBKT chapter 3; Bott-Tu chapter IV for the de Rham view. Beats 5 and 6: Hatcher VBKT chapter 2 and Atiyah; prove Bott periodicity only in Hatcher's clutching form; cite Adams operations and Hopf invariant one as an aside. Beat 7: Lawson-Michelsohn chapter III for the statements. Pitfall: sign and normalization conventions for Chern-Weil ($\tfrac{i}{2\pi}$) and for Pontryagin classes differ between sources; fix one and say so.

---

---
id: S07
title: 'Elliptic operators on manifolds and Hodge theory'
kind: shared
hours: 22
requires: [T09.08, T08.08]
destinations: [D-DG, D-AP, D-CV, D-MP, D-SG, D-SP, D-KT]
moves_used: [LINEARIZE, LOCALIZE, BOUND, OBSTRUCT, SPLIT, DENSIFY, APPROXIMATE]
cast: [torus, sphere, circle, function-spaces]
sources: ['Warner, Foundations of Differentiable Manifolds and Lie Groups, GTM 94, Springer, 1983, ch. 6', 'Wells, Differential Analysis on Complex Manifolds, 3rd ed., GTM 65, Springer, 2008, ch. IV', 'Lawson and Michelsohn, Spin Geometry, Princeton University Press, 1989, ch. II and III', 'Roe, Elliptic Operators, Topology and Asymptotic Methods, 2nd ed., Pitman Research Notes in Mathematics 395, Longman, 1998', 'Rosenberg, The Laplacian on a Riemannian Manifold, LMS Student Texts 31, Cambridge University Press, 1997', 'Berline, Getzler and Vergne, Heat Kernels and Dirac Operators, Grundlehren 298, Springer, 1992', 'Petersen, Riemannian Geometry, 3rd ed., GTM 171, Springer, 2016, ch. 9']
---
# S07 Elliptic operators on manifolds and Hodge theory

## Purpose
The reader learns the analysis of linear elliptic operators on compact manifolds: symbols, Sobolev spaces, elliptic estimates and regularity, the Fredholm property, and the proof of the Hodge theorem. Then two of its uses: the Bochner technique, which turns curvature into vanishing theorems, and the heat kernel, which connects spectrum to geometry and leads to the index theorem. This is the analytic base for Kahler geometry, geometric analysis, gauge theory, spectral geometry and index theory.

## Reader arrives knowing
- Sobolev spaces on domains, Rellich, Lax-Milgram, elliptic Fredholm alternative (T09.07).
- Interior regularity by difference quotients, bootstrapping, semigroups (T09.08).
- Forms, Hodge star, codifferential, Hodge Laplacian, Hodge theorem at level L2 (T08.08).
- Fredholm index and its homotopy invariance (T09.03); Fourier transform (T06.07).

## Narrative arc
- Hook: T08.08 stated that each de Rham class has exactly one harmonic representative, and proved it only on tori with Fourier series. On a general compact manifold there are no Fourier series.
- Turn: Locally every elliptic operator looks like its constant-coefficient frozen symbol, which Fourier analysis inverts; patching gives an inverse up to a compact error, and compact errors are harmless.
- Payoff: The Hodge theorem in full; then curvature positivity kills harmonic forms (Bochner), and the heat trace computes the index from local geometry.

## Beats
1. [MOVE:LINEARIZE] Differential operators between bundles; the principal symbol as the top-order part with $\partial_j$ replaced by $i\xi_j$; ellipticity; symbols of $\Delta$, $d+\delta$, Dirac-type operators; formal adjoints.
2. [MOVE:LOCALIZE] Sobolev spaces $H^s$ on a compact manifold by charts and a partition of unity; independence of choices; Rellich and Sobolev embedding on compact manifolds (L3 from T09.07).
3. [MOVE:BOUND] The elliptic estimate $\|u\|_{s+m}\le C(\|Pu\|_s+\|u\|_s)$ by freezing coefficients (L3 for second order); elliptic regularity; parametrices as inverses modulo smoothing operators (L2).
4. [MOVE:OBSTRUCT] Elliptic operators on closed manifolds are Fredholm on Sobolev spaces; kernels are smooth and finite-dimensional; the index depends only on the homotopy class of the symbol (L2). Kernel: the estimate plus Rellich gives finite kernel and closed range.
5. [MOVE:SPLIT] The Hodge theorem proved: $\Omega^k=\mathcal H^k\oplus d\Omega^{k-1}\oplus\delta\Omega^{k+1}$, $H^k_{dR}\cong\mathcal H^k$; finiteness of de Rham cohomology; Poincare duality through the star.
6. [MOVE:BOUND] The Bochner technique: the Weitzenbock formula $\Delta=\nabla^*\nabla+\operatorname{Ric}$ on 1-forms; positive Ricci curvature forces $b_1=0$, nonnegative forces harmonic 1-forms parallel. Kernel: integrate the formula; every term is nonnegative.
7. [NEW] Clifford algebras and Dirac operators (L2); spin structures stated; the Lichnerowicz formula $D^2=\nabla^*\nabla+\tfrac14\operatorname{scal}$; positive scalar curvature forces no harmonic spinors. The index theorem stated, with S06 if taken.
8. [MOVE:APPROXIMATE] The heat kernel of $\Delta$ on a closed manifold (L2): existence and smoothness, the trace $\sum e^{-t\lambda_j}$, the short-time expansion $(4\pi t)^{-n/2}(\operatorname{vol}+\tfrac t6\int\operatorname{scal}+\dots)$; Weyl's law; the McKean-Singer formula for the index (L2).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-1 — Compute the principal symbol of $d+\delta$ on forms on $\mathbb{R}^n$ (exterior minus interior multiplication by $i\xi$, up to a convention), show its square is $|\xi|^2$, and show that $d$ alone is not elliptic. *Why:* ellipticity checked on the operator the Hodge theorem needs.
**P2** [forge · prove · tags: DENSIFY] @beat-2 — On $T^n$ define $H^s$ by $\sum(1+|k|^2)^s|\hat u(k)|^2$. Prove that $H^{s+\varepsilon}\to H^s$ is compact and that $H^s\subseteq C^0$ for $s>n/2$. *Why:* the two embedding theorems in the case where they are one line of Fourier analysis.
**P3** [forge · prove · tags: BOUND] @beat-3 — On $T^n$ prove that $\Delta u\in H^s$ implies $u\in H^{s+2}$, and identify the kernel and cokernel of $\Delta\colon H^{s+2}\to H^s$. *Why:* elliptic regularity and the Fredholm property in the model case.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Show $d/d\theta\colon H^1(S^1)\to L^2(S^1)$ is Fredholm of index 0, then decide whether $d/dx\colon H^1(\mathbb{R})\to L^2(\mathbb{R})$ has closed range and show it is not Fredholm. *Why:* compactness of the manifold is where the Fredholm property comes from.
**P5** [wield · prove · tags: SPLIT] @beat-5 — From the Hodge decomposition prove that each de Rham class has a unique harmonic representative, that it minimizes the $L^2$ norm in its class, and that $b_k=b_{n-k}$ on a closed oriented manifold. *Why:* the theorem's main consequences, derived.
**P6** [wield · prove · tags: BOUND] @beat-6 — Prove that a closed manifold with $\operatorname{Ric}>0$ has $b_1=0$, and check against $S^n$ and the flat torus. *Why:* the Bochner technique in its first and most quoted case.
**P7** [wield · estimate · tags: APPROXIMATE] @beat-8 — On $\mathbb{R}/\mathbb{Z}$ show by Poisson summation that $\sum_k e^{-4\pi^2k^2t}=(4\pi t)^{-1/2}\sum_m e^{-m^2/4t}$, read off the short-time asymptotics, and deduce Weyl's law $N(\lambda)\sim\sqrt\lambda/\pi$. *Why:* the heat trace sees volume; Weyl's law in the case the reader can check.

## Leaves the reader with
- Terms: principal symbol, elliptic operator, Sobolev space on a manifold, elliptic estimate, parametrix, smoothing operator, Fredholm index, harmonic form, Weitzenbock formula, Clifford algebra, Dirac operator, spin structure, heat kernel, heat trace, Weyl's law.
- Notation: $\sigma_P(x,\xi)$, $H^s(M;E)$, $\|u\|_s$, $\mathcal H^k$, $\nabla^*\nabla$, $D$, $e^{-t\Delta}$, $N(\lambda)$.
- Results: elliptic estimate (freeze coefficients, invert the symbol, absorb errors). Regularity (bootstrap the estimate). Fredholm property (estimate plus Rellich). Hodge theorem (Fredholm alternative for $\Delta$). Bochner vanishing (integrate Weitzenbock). Lichnerowicz. Heat expansion, McKean-Singer and Atiyah-Singer (L2, L1).

## Removal test
D-DG and D-CV lose Hodge theory and Bochner arguments; D-AP loses elliptic theory on manifolds; D-SP loses the heat kernel and Weyl's law on manifolds; D-MP and D-SG lose the Fredholm theory under gauge theory and pseudoholomorphic curves; D-KT loses the analytic side of index theory. S08 and S20 cannot start.

## Builder notes
Warner chapter 6 for beats 2 to 5 (a complete proof of Hodge with minimal machinery); Wells chapter IV for the symbol calculus and parametrices; Roe for beats 7 and 8 (written for this reader); Lawson-Michelsohn chapter II for Clifford algebras; Rosenberg for the heat kernel; Petersen chapter 9 for Bochner. Pitfall: P4 is phrased as a decision; the answer is that the range of $d/dx$ on $H^1(\mathbb{R})$ is dense and not closed. Keep pseudodifferential operators at L2; S26 does them in full.

---

---
id: S08
title: 'Complex manifolds and Kahler geometry'
kind: shared
hours: 22
requires: [S01, S07]
destinations: [D-CV, D-AG, D-DG, D-SG, D-MP]
moves_used: [LINEARIZE, SPLIT, LOCALIZE, OBSTRUCT, DUALIZE, BOUND]
cast: [projective-plane, sphere, torus, cubics, three-sphere]
sources: ['Huybrechts, Complex Geometry: An Introduction, Universitext, Springer, 2005', 'Griffiths and Harris, Principles of Algebraic Geometry, Wiley, 1978, ch. 0 and 1', 'Voisin, Hodge Theory and Complex Algebraic Geometry I, Cambridge Studies in Advanced Mathematics 76, Cambridge University Press, 2002', 'Wells, Differential Analysis on Complex Manifolds, 3rd ed., GTM 65, Springer, 2008, ch. V and VI', 'Demailly, Complex Analytic and Differential Geometry, online book, Institut Fourier, 2012', 'Yau, On the Ricci curvature of a compact Kahler manifold and the complex Monge-Ampere equation I, Communications on Pure and Applied Mathematics 31 (1978) 339-411']
---
# S08 Complex manifolds and Kahler geometry

## Purpose
The reader learns the differential geometry of complex manifolds: types of forms, Dolbeault cohomology, holomorphic bundles with Hermitian metrics and the Chern connection, Kahler metrics, the Kahler identities and the Hodge decomposition, the Lefschetz theorems, and Kodaira's vanishing and embedding theorems. Calabi-Yau is stated. This is the analytic half of complex algebraic geometry and the base of Hodge theory, Kahler-Einstein geometry and mirror symmetry.

## Reader arrives knowing
- Holomorphic functions of one variable, maximum modulus, elliptic functions and complex tori $\mathbb{C}/\Lambda$ (T07.01 to T07.06).
- Sheaf cohomology, Cech comparison, and the Dolbeault theorem as sheaf theory (S01).
- Elliptic estimates, the Hodge theorem, the Bochner technique (S07).
- Connections, curvature and $c_1$ by curvature (T08.08).

## Narrative arc
- Hook: On a compact Riemann surface the holomorphic 1-forms and their conjugates fill the first cohomology exactly: $b_1=2g$. Is this an accident of dimension one?
- Turn: When the metric is Kahler, the complex Laplacians are half the real one, so harmonic forms split by type and cohomology splits with them.
- Payoff: Odd Betti numbers of compact Kahler manifolds are even; the Hopf surface is not Kahler; a compact complex manifold with a positive line bundle is projective (Kodaira).

## Beats
1. [NEW] Several complex variables in brief (Cauchy's formula on polydiscs, Hartogs' extension, L1); complex manifolds: $\mathbb{CP}^n$, complex tori $\mathbb{C}^n/\Lambda$, smooth hypersurfaces, the Hopf surface $(\mathbb{C}^2\setminus0)/\mathbb{Z}\cong S^1\times S^3$. Almost complex structures; Newlander-Nirenberg (L1).
2. [MOVE:SPLIT] $T_{\mathbb{C}}M=T^{1,0}\oplus T^{0,1}$; $(p,q)$-forms; $d=\partial+\bar\partial$ by integrability; Dolbeault cohomology $H^{p,q}$; the Dolbeault isomorphism $H^{p,q}(X)\cong H^q(X,\Omega^p)$ recalled from S01.
3. [MOVE:LOCALIZE] Holomorphic vector bundles and their $\bar\partial$-operators; line bundles $\mathcal O(k)$ on $\mathbb{CP}^n$; Hermitian metrics; the Chern connection (unique metric connection with $(0,1)$-part $\bar\partial$); its curvature is a $(1,1)$-form; $c_1$ by curvature.
4. [NEW] Kahler metrics ($d\omega=0$); osculation to the flat metric to second order (L2); examples: Fubini-Study, flat tori, submanifolds of Kahler manifolds. $[\omega]^k\ne0$ on a compact Kahler manifold.
5. [MOVE:DUALIZE] The Kahler identities $[\Lambda,\bar\partial]=-i\partial^*$ (L2: reduce to $\mathbb{C}^n$ by osculation); $\Delta_d=2\Delta_{\bar\partial}$; the Hodge decomposition $H^k(X;\mathbb{C})=\bigoplus_{p+q=k}H^{p,q}$, $h^{p,q}=h^{q,p}$, Serre duality $h^{p,q}=h^{n-p,n-q}$. Hodge diamonds.
6. [NEW] Hard Lefschetz (L2); the Lefschetz theorem on $(1,1)$-classes (L2); Hodge-Riemann bilinear relations (L1); the Hodge conjecture stated (L1).
7. [MOVE:BOUND] The Bochner-Kodaira-Nakano identity (L2); Kodaira vanishing $H^q(X,K_X\otimes L)=0$ for $q>0$ and $L$ positive; the Kodaira embedding theorem (L2, idea: vanishing on the blow-up separates points and tangents); complex tori are projective exactly when they satisfy Riemann's conditions (L1).
8. [MOVE:OBSTRUCT] The Calabi conjecture and Yau's theorem: every form representing $c_1$ is the Ricci form of a Kahler metric in a given class (L1); Ricci-flat metrics when $c_1=0$; Kahler-Einstein metrics for $c_1<0$ (Aubin, Yau) and the Fano case (Chen-Donaldson-Sun, statement).

## Problems
**P1** [wield · prove · tags: LINEARIZE] @beat-1 — Show that a holomorphic function on a compact connected complex manifold is constant, and that $\mathbb{CP}^1$ with charts $z$ and $1/z$ is the Riemann sphere. *Why:* compactness forces global holomorphic objects to be scarce; the theme of the rung.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Show $\bar\partial^2=0$ on $\mathbb{C}^n$ and compute $H^{0,1}$ of $\mathbb{C}/\Lambda$ by Fourier series on the torus: it is spanned by $d\bar z$. *Why:* the first Dolbeault computation, using the cast's torus.
**P3** [wield · compute · tags: LOCALIZE] @beat-3 — Show $H^0(\mathbb{CP}^n,\mathcal O(k))$ is the space of homogeneous polynomials of degree $k$, of dimension $\binom{n+k}{n}$, and that $\mathcal O(-1)$ has no nonzero holomorphic sections. *Why:* the standard line bundles, by Hartogs and Liouville.
**P4** [forge · prove · tags: OBSTRUCT] @beat-4 — Show $\int_X\omega^n>0$ on a compact Kahler manifold of complex dimension $n$, so $H^{2k}(X;\mathbb{R})\ne0$ for $0\le k\le n$. Deduce that $S^1\times S^3$ and $S^6$ carry no Kahler metric. *Why:* the cheapest topological obstruction to being Kahler.
**P5** [wield · compute · tags: SPLIT] @beat-5 — Compute the Hodge diamonds of $\mathbb{CP}^2$ and of a complex 2-torus, where $h^{p,q}=\binom2p\binom2q$. *Why:* the decomposition seen in the cast's examples.
**P6** [connect · prove · tags: DUALIZE] @beat-5 — Show odd Betti numbers of a compact Kahler manifold are even, and that for a compact Riemann surface $h^{1,0}=g$. *Why:* returns to the hook and explains it.
**P7** [wield · compute · tags: BOUND] @beat-7 — On $\mathbb{CP}^1$, compute $H^1(\mathbb{CP}^1,\mathcal O(k))$ by Cech cohomology with two charts and Laurent series; show it vanishes for $k\ge-1$; compare with Kodaira vanishing for $K=\mathcal O(-2)$. *Why:* the vanishing theorem checked by hand where it is sharp.

## Leaves the reader with
- Terms: complex manifold, almost complex structure, integrable, $(p,q)$-form, Dolbeault cohomology, holomorphic vector bundle, Hermitian metric, Chern connection, Kahler form, Fubini-Study metric, Kahler identities, Hodge numbers, Hodge diamond, Lefschetz operator, primitive class, positive line bundle, Kodaira vanishing, Kodaira embedding, Ricci form, Calabi-Yau manifold, Kahler-Einstein metric.
- Notation: $J$, $\Omega^{p,q}$, $\partial$, $\bar\partial$, $H^{p,q}$, $h^{p,q}$, $\mathcal O(k)$, $K_X$, $\omega$, $L$, $\Lambda$, $\operatorname{Ric}(\omega)$.
- Results: Chern connection exists and is unique (prescribe the $(0,1)$-part; metric fixes the rest). Kahler identities (true on $\mathbb{C}^n$; first order in the metric). Hodge decomposition ($\Delta_d=2\Delta_{\bar\partial}$ preserves type). $h^{p,q}=h^{q,p}$, Serre duality. Kodaira vanishing (Bochner-Kodaira-Nakano, L2). Kodaira embedding, hard Lefschetz, Calabi-Yau (L2, L1).

## Removal test
D-CV loses its several-variables geometric core; D-AG loses the analytic proof of the Hodge decomposition and Kodaira vanishing; D-DG loses Kahler geometry and Calabi-Yau; D-SG loses the main source of examples and compatible structures; D-MP loses the geometry of string compactifications and mirror symmetry.

## Builder notes
Huybrechts is the main source throughout (chapters 1 to 5 match beats 1 to 7); Griffiths-Harris chapter 0 for a compact second view; Voisin chapters 5 to 7 for Hodge theory and Lefschetz; Wells chapters V and VI for the analytic details; Demailly chapter VII for Bochner-Kodaira-Nakano. Yau's paper for the statement in beat 8. S01 is written by another helper: check at build time that its Dolbeault beat matches the use in beat 2. Pitfall: sign conventions in the Kahler identities vary; fix one.

---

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

---

---
id: S10
title: 'Algebraic groups'
kind: shared
hours: 22
requires: [T10.08, T08.05, T05.09]
destinations: [D-RT, D-NTA, D-AG, D-GR]
moves_used: [SPLIT, FIX, CHARACTERIZE, GLUE, DOUBLE-COUNT, DUALIZE]
cast: [matrices-2x2, finite-fields, projective-plane, small-groups]
sources: ['Humphreys, Linear Algebraic Groups, GTM 21, Springer, 1975', 'Springer, Linear Algebraic Groups, 2nd ed., Progress in Mathematics 9, Birkhäuser, 1998', 'Borel, Linear Algebraic Groups, 2nd ed., GTM 126, Springer, 1991', 'Milne, Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field, Cambridge Studies in Advanced Mathematics 170, 2017', 'Malle and Testerman, Linear Algebraic Groups and Finite Groups of Lie Type, Cambridge Studies in Advanced Mathematics 133, 2011', 'Carter, Finite Groups of Lie Type: Conjugacy Classes and Complex Characters, Wiley, 1985']
---
# S10 Algebraic groups

## Purpose
The reader learns the algebraic counterpart of compact and complex Lie groups: groups that are
varieties, defined over any field. This is the setting of the Langlands program, of geometric
representation theory and of the finite simple groups of Lie type. Afterwards the reader can
find Borel subgroups, tori and root data of the classical groups, use the Borel fixed point
theorem, decompose flag varieties into Bruhat cells and count their points over finite
fields, and recognize $GL_n(\mathbb F_q)$, $SL_2(\mathbb F_q)$ and their relatives as fixed points
of Frobenius.

## Reader arrives knowing
- Affine and projective varieties, morphisms, dimension, smoothness, completeness of projective varieties (T10.08).
- Root systems, Weyl groups, Dynkin diagrams, the classification statement for semisimple Lie algebras (T08.05).
- Lie groups and their Lie algebras, the exponential map (T08.04).
- Jordan form and the structure theorem for modules over $k[x]$ (T05.07); finite fields (T05.09).

## Narrative arc
- Hook: $SL_2$ and $PGL_2$ have the same Lie algebra and the same roots over $\mathbb C$, yet $SL_2(\mathbb F_q)$ and $PGL_2(\mathbb F_q)$ are different groups. What extra datum distinguishes them?
- Turn: solvable connected groups acting on complete varieties have fixed points; this one theorem produces Borel subgroups, their conjugacy, and the flag variety.
- Payoff: root data classify reductive groups over algebraically closed fields; the Bruhat decomposition counts points of flag varieties; Frobenius fixed points give finite groups of Lie type.

## Beats
1. [NEW] Affine algebraic groups as varieties with group laws, and as functors (S03 not required; T10.08 language suffices); the Hopf algebra $k[G]$; identity component; every affine algebraic group is a closed subgroup of some $GL_n$ (L3; kernel: translation acts locally finitely on $k[G]$; a finite-dimensional stable subspace containing generators gives a faithful representation).
2. [MOVE:SPLIT] Jordan decomposition $g=g_sg_u$ in any affine algebraic group, preserved by homomorphisms (L3 for $GL_n$, L2 in general); semisimple and unipotent elements; unipotent groups are nilpotent.
3. [MOVE:DUALIZE] Diagonalizable groups and tori: the anti-equivalence with finitely generated abelian groups (without $p$-torsion in characteristic $p$) via characters; rigidity of tori; $\operatorname{Aut}(\mathbb G_m^n)=GL_n(\mathbb Z)$.
4. [MOVE:FIX] The Borel fixed point theorem (L3; kernel: an orbit of minimal dimension is closed, hence complete, and induction on the derived series fixes a point). Lie-Kolchin as a corollary; Borel subgroups are conjugate; parabolic subgroups are those $P$ with $G/P$ complete; flag varieties $G/B$.
5. [NEW] Reductive and semisimple groups; maximal tori and roots; root data $(X,\Phi,X^\vee,\Phi^\vee)$; $SL_2$ versus $PGL_2$ versus $GL_2$; the Weyl group $N(T)/T$; the isogeny and isomorphism theorems and the classification statement (L2).
6. [MOVE:GLUE] The Bruhat decomposition $G=\bigsqcup_{w\in W}BwB$; Schubert cells of $G/B$ are affine spaces of dimension $\ell(w)$ (L2 proof, L3 use).
7. [MOVE:CHARACTERIZE] Groups over non-closed fields (L1): forms, $SO(p,q)$, units of quaternion algebras, split versus anisotropic tori, $H^1(k,\operatorname{Aut}G)$ as the classifying set.
8. [MOVE:DOUBLE-COUNT] Finite groups of Lie type (L2): $G(\mathbb F_q)=G^F$ for a Frobenius $F$; Lang's theorem ($g\mapsto g^{-1}F(g)$ is onto for connected $G$) and its consequences; orders of $GL_n(\mathbb F_q)$ and $SL_2(\mathbb F_q)$ from Bruhat cells; Deligne-Lusztig theory named (L1).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that every affine algebraic group is isomorphic to a closed subgroup of some $GL_n$. *Why:* the reader proves the linearity theorem that makes "affine" and "linear" synonyms.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Find the Jordan decomposition of a given non-diagonalizable $3\times3$ matrix; show that in characteristic $p$ every element of order $p$ in $GL_n(k)$ is unipotent. *Why:* fluency, and the characteristic-$p$ phenomenon used in modular representation theory.
**P3** [wield · classify · tags: DUALIZE] @beat-3 — Compute the character groups of $\mathbb G_m^n$ and $\mu_n$; prove $\operatorname{Aut}(\mathbb G_m^n)\cong GL_n(\mathbb Z)$. *Why:* the dictionary between tori and lattices, and rigidity.
**P4** [probe · counterexample · tags: FIX] @beat-4 — Show $SL_2$ acting on $\mathbb P^1$ has no fixed point, and $\mathbb G_a$ acting on $\mathbb A^1$ by translation has none. Which hypothesis of Borel's theorem fails in each case? *Why:* both hypotheses (solvable, complete) are needed.
**P5** [wield · compute · tags: GLUE] @beat-6 — For $GL_3$, list the six Bruhat cells of the flag variety with their dimensions, and show $|GL_3/B(\mathbb F_q)|=(1+q)(1+q+q^2)$. *Why:* Bruhat cells as a counting device.
**P6** [wield · compute · tags: DUALIZE] @beat-5 — Write down the root data of $SL_2$, $PGL_2$ and $GL_2$. Show those of $SL_2$ and $PGL_2$ are dual, and that the isogeny $SL_2\to PGL_2$ has kernel $\mu_2$, which is not reduced in characteristic $2$. *Why:* answers the hook; root data see what the root system cannot.
**P7** [wield · compute · tags: DOUBLE-COUNT] @beat-8 — Compute $|GL_n(\mathbb F_q)|$ by counting bases and again from the Bruhat decomposition; deduce $|SL_2(\mathbb F_q)|=q(q^2-1)$. *Why:* two counts of one number, the second generalizing to every finite group of Lie type.

## Leaves the reader with
- Terms: affine algebraic group; coordinate Hopf algebra; identity component; semisimple and unipotent element; diagonalizable group; torus; character and cocharacter; Borel subgroup; parabolic subgroup; flag variety; reductive and semisimple group; root datum; isogeny; Bruhat cell; Schubert variety; form of a group (L1); Frobenius endomorphism; Lang's theorem; finite group of Lie type.
- Notation: $k[G]$, $G^\circ$, $g_s$, $g_u$, $X^*(T)$, $X_*(T)$, $B$, $P$, $G/B$, $(X,\Phi,X^\vee,\Phi^\vee)$, $BwB$, $\ell(w)$, $G^F$.
- Results: linearity of affine groups (locally finite translation); Jordan decomposition; tori and lattices (characters); Borel fixed point theorem (closed orbit is complete); conjugacy of Borels and maximal tori (L2); classification by root data (statement); Bruhat decomposition (L2); Lang's theorem (L2).

## Removal test
D-RT loses reductive groups, flag varieties and Bruhat cells, the setting of geometric representation theory; D-NTA loses the groups in the Langlands program and Shimura varieties; D-AG loses group actions and homogeneous spaces; D-GR loses arithmetic groups and finite simple groups of Lie type.

## Builder notes
Humphreys or Springer for the main line; Milne for the scheme-theoretic view and the
characteristic-$p$ pitfalls ($\mu_p$, non-reduced kernels); Malle-Testerman for finite groups of
Lie type. Avoid proving the classification. Pitfall: over non-perfect fields "smooth" and
"reduced" differ; state that the rung works over algebraically closed fields unless noted.

---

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

---

---
id: S12
title: 'Higher categories'
kind: shared
hours: 24
requires: [S11, T05.13]
destinations: [D-CT, D-AT, D-AG, D-KT, D-QA]
moves_used: [CHARACTERIZE, GLUE, TRANSLATE, OBSTRUCT, LOCALIZE]
cast: [sphere, circle, integers]
sources: ['Lurie, Higher Topos Theory, Annals of Mathematics Studies 170, Princeton University Press, 2009', 'Lurie, Higher Algebra, online book, version of September 2017', 'Riehl and Verity, Elements of infinity-Category Theory, Cambridge University Press, 2022', 'Cisinski, Higher Categories and Homotopical Algebra, Cambridge University Press, 2019', 'Land, Introduction to Infinity-Categories, Birkhauser, 2021', 'Groth, A short course on infinity-categories, arXiv:1007.2925', 'Goerss and Jardine, Simplicial Homotopy Theory, Progress in Mathematics 174, Birkhauser, 1999']
---
# S12 Higher categories

## Purpose
The reader learns to read papers written in the language of $\infty$-categories: quasi-categories, limits and colimits, adjunctions, stable $\infty$-categories and spectra, operads and $E_n$-algebras, and, at the level of recognition, $\infty$-topoi and derived geometry. The aim is fluency in use, not a rebuilding of foundations. This opens current work in homotopy theory, derived algebraic geometry, algebraic K-theory, factorization algebras and condensed mathematics.

## Reader arrives knowing
- Categories, functors, adjoints, limits and colimits, Yoneda (T05.13).
- Fibrations, Eilenberg-MacLane spaces, spectra and model categories at level L2 (S11).
- Derived categories as triangulated categories, and the failure of cones to be functorial (S02, via S11).
- Simplicial complexes and singular chains (T07.09).

## Narrative arc
- Hook: In the homotopy category of spaces, a homotopy-commutative square does not determine a map of cofibres; in a derived category, cones are not functorial. Passing to homotopy classes too early throws away the homotopies themselves.
- Turn: Keep the homotopies, and the homotopies between them, forever. A simplicial set with fillers for inner horns does this with one simple axiom.
- Payoff: Stable $\infty$-categories, in which fiber and cofibre sequences coincide, explain triangulated categories; the sphere spectrum is a commutative ring in this world; $E_n$-algebras interpolate between associative and commutative.

## Beats
1. [NEW] Simplicial sets: faces, degeneracies, the nerve of a category, the singular complex, geometric realization as left adjoint. Horns; Kan complexes. Nerves are exactly the simplicial sets with unique inner horn fillers (L3). Kernel: composition is the filler of $\Lambda^2_1$; associativity is uniqueness in dimension 3.
2. [MOVE:GLUE] Quasi-categories: inner horn fillers, not unique. Homotopy category $\operatorname{ho}C$; mapping spaces are Kan complexes. Examples: nerves; Kan complexes as $\infty$-groupoids; the $\infty$-category of spaces; the derived $\infty$-category via the dg nerve (L2). Joyal's theorem that a quasi-category whose homotopy category is a groupoid is a Kan complex (statement).
3. [MOVE:CHARACTERIZE] Functor $\infty$-categories; joins and slices; limits and colimits as terminal objects of slices; adjunctions. Colimits in spaces are homotopy colimits. Other models (complete Segal spaces, simplicial categories, localization of a model category) and their equivalence (L1); straightening as the Grothendieck construction (L1).
4. [MOVE:LOCALIZE] Presentable $\infty$-categories and the adjoint functor theorem (L1 to L2); Dwyer-Kan localization: inverting weak equivalences of a model category yields an $\infty$-category.
5. [MOVE:OBSTRUCT] Stable $\infty$-categories: pointed, finite limits and colimits, pullback squares equal pushout squares. The homotopy category is triangulated (statement). Spectra as the stabilization of pointed spaces; the derived $\infty$-category $\mathcal D(A)$ of an abelian category.
6. [MOVE:TRANSLATE] Symmetric monoidal $\infty$-categories (L1); operads; little cubes and $E_n$-operads; $E_1$ as coherently associative, $E_\infty$ as coherently commutative; $n$-fold loop spaces are $E_n$-algebras; Dunn additivity stated. The sphere spectrum and $H\mathbb{Z}$ as $E_\infty$-rings.
7. [NEW] $\infty$-topoi as sheaves of spaces; derived rings and derived intersections; why derived fiber products correct intersection theory (L1). A reading guide: what a paper means by "the $\infty$-category of", "space" and "commutative ring".

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that a simplicial set is isomorphic to the nerve of a category if and only if every inner horn has a unique filler. *Why:* the definition of a quasi-category is read off from this theorem by dropping one word.
**P2** [discover · explain · tags: GLUE] @beat-2 — Take the constant map $c\colon S^1\to S^2$ in both rows of a square with identity vertical maps. Show that each self-homotopy of $c$, a class $k\in\pi_2(S^2)\cong\mathbb{Z}$, induces a map of cofibres $S^2\vee S^2\to S^2\vee S^2$, and that different $k$ give non-homotopic maps. *Why:* creates the need to remember homotopies as data.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — For a quasi-category $C$, show homotopy of 1-simplices is an equivalence relation and that composition in $\operatorname{ho}C$ is well defined and associative, using fillers of $\Lambda^2_1$ and $\Lambda^3_1$, $\Lambda^3_2$. *Why:* the reader does the one hands-on horn-filling computation everyone does once.
**P4** [wield · compute · tags: GLUE] @beat-3 — Compute the pushout of $\ast\leftarrow S^1\to\ast$ in topological spaces and in the $\infty$-category of spaces, and the pullback $\ast\times_X\ast$ in the latter. *Why:* homotopy colimits are the colimits of the $\infty$-category; $\Sigma$ and $\Omega$ appear as a pushout and a pullback.
**P5** [wield · compute · tags: OBSTRUCT] @beat-5 — In $\mathcal D(\mathbb{Z})$ compute the fiber and the cofibre of multiplication by $n$ on $\mathbb{Z}$, and show that in any stable $\infty$-category $\operatorname{fib}(f)\simeq\Sigma^{-1}\operatorname{cofib}(f)$. *Why:* the defining feature of stability in the simplest example.
**P6** [connect · prove · tags: TRANSLATE] @beat-6 — Prove by the Eckmann-Hilton argument that $\pi_2$ is abelian, then explain why $\Omega^2X$ is homotopy commutative while $\Omega X$ need not be, and what an $E_2$-structure records beyond homotopy commutativity. *Why:* $E_n$ as the precise interpolation between associative and commutative.
**P7** [probe · compute · tags: LOCALIZE] @beat-7 — Compute $\operatorname{Tor}^{k[x]}_*(k,k)$ where $k=k[x]/(x)$, and interpret it as the derived self-intersection of the origin in the affine line. *Why:* the ordinary intersection is a point; the derived one remembers a class in degree 1, which is what intersection theory needs.

## Leaves the reader with
- Terms: simplicial set, nerve, horn, Kan complex, quasi-category, $\infty$-groupoid, homotopy category, mapping space, slice, limit and colimit in an $\infty$-category, adjunction, presentable, localization, stable $\infty$-category, spectrum, operad, $E_n$-algebra, $E_\infty$-ring, $\infty$-topos, derived intersection.
- Notation: $\Delta^n$, $\Lambda^n_k$, $N(C)$, $\operatorname{Sing}X$, $\operatorname{ho}C$, $\operatorname{Map}_C(x,y)$, $\mathcal S$, $\operatorname{Sp}$, $\mathcal D(A)$, $E_n$, $\mathbb S$.
- Results: nerve characterization (fillers are compositions; uniqueness gives associativity). Homotopy category of a quasi-category (horn fillers in dimensions 2 and 3). Fiber equals shifted cofibre in stable $\infty$-categories (pullbacks are pushouts). Joyal's theorem, triangulated homotopy categories, Dunn additivity (statements).

## Removal test
D-CT loses the core of modern category theory; D-AT and D-KT lose the language in which stable homotopy theory and algebraic K-theory are written after 2010; D-AG loses access to derived algebraic geometry; D-QA loses factorization algebras and the cobordism hypothesis.

## Builder notes
Follow Groth's short course and Land's book for beats 1 to 5 (both are written for this reader); Riehl-Verity for the model-independent viewpoint in beat 3; Lurie's Higher Algebra chapter 1 for stability and chapter 5 for $E_n$-algebras; Cisinski as an alternative for foundations. Cite Higher Topos Theory by section, never prove from it. At build time check whether condensed mathematics (Clausen-Scholze lecture notes) has become standard enough to merit a forward pointer here. Pitfall: do not let beat 3 grow into foundations; state the hard theorems.

---

---
id: S13
title: 'Galois cohomology and class field theory'
kind: shared
hours: 28
requires: [T10.06, T07.11, T05.09]
destinations: [D-NTA, D-AG, D-KT]
moves_used: [OBSTRUCT, LOCALIZE, COMPLETE, DUALIZE, GLUE]
cast: [padics, roots-of-unity, gaussian, integers, finite-fields]
sources: ['Serre, Local Fields, GTM 67, Springer, 1979', 'Cassels and Fröhlich (eds.), Algebraic Number Theory, Academic Press, 1967 (2nd ed., London Mathematical Society, 2010), chapters by Atiyah-Wall, Serre and Tate', 'Neukirch, Algebraic Number Theory, Grundlehren 322, Springer, 1999, ch. IV-VI', 'Milne, Class Field Theory, lecture notes, www.jmilne.org/math/CourseNotes/cft.html', 'Gille and Szamuely, Central Simple Algebras and Galois Cohomology, Cambridge Studies in Advanced Mathematics 101, 2006', 'Neukirch, Schmidt and Wingberg, Cohomology of Number Fields, 2nd ed., Grundlehren 323, Springer, 2008']
---
# S13 Galois cohomology and class field theory

## Purpose
T10.06 stated class field theory (L1-L2). This rung gives the cohomological machine that proves
the local theory and organizes the global one, the fine theory of ramification, and the
vocabulary (Galois cohomology, Brauer groups, Artin L-functions, duality) of arithmetic geometry.
Afterwards the reader computes cohomology of cyclic groups, differents, ramification groups,
norm groups and quaternion invariants.

## Reader arrives knowing
- Group cohomology $H^n(G;M)$ by resolutions, crossed homomorphisms, spectral sequences (L1) (T07.11).
- Decomposition and inertia groups, Frobenius, completions, profinite groups; Chebotarev, Kronecker-Weber and class field theory stated (T10.06).
- $p$-adic numbers, Hensel's lemma, local fields (T10.02).
- Galois theory, finite fields and cyclotomic fields (T05.08, T05.09); discriminants (T10.05); characters and induction (T05.10, T05.11).

## Narrative arc
- Hook: quadratic extensions of $\mathbb Q_p$ match index-2 subgroups of $\mathbb Q_p^\times$. Coincidence, or the shadow of a theorem on all abelian extensions?
- Turn: Kummer theory turns extensions into cohomology classes; one class in $H^2$, the fundamental class, produces the reciprocity map.
- Payoff: local class field theory proved; the global theory's architecture; quadratic reciprocity inside Artin reciprocity; ramification measured by differents and conductors.

## Beats
1. [NEW] Group cohomology in full: cocycles; restriction, inflation, corestriction; $\operatorname{cor}\circ\operatorname{res}=[G:H]$ (L3; kernel: summing over coset representatives multiplies by the index); inflation-restriction; Shapiro's lemma. Tate cohomology; periodicity for cyclic groups; Herbrand quotient; cup products and Tate-Nakayama (L2).
2. [MOVE:COMPLETE] Profinite groups and continuous cochains; cohomology with discrete coefficients as a colimit over finite quotients; Galois cohomology $H^i(K,M)$.
3. [NEW] Hilbert 90 for $\bar K^\times$ and for $\bar K$ (L3; kernel: independence of characters makes some averaged element nonzero); Kummer theory $K^\times/K^{\times n}\cong H^1(K,\mu_n)$; Artin-Schreier theory in characteristic $p$.
4. [NEW] Brauer groups: central simple algebras, $\operatorname{Br}(K)\cong H^2(K,\bar K^\times)$ (L2); $\operatorname{Br}(\mathbb R)=\mathbb Z/2$ (Hamilton's quaternions), $\operatorname{Br}(\mathbb F_q)=0$, $\operatorname{Br}(\mathbb Q_p)\cong\mathbb Q/\mathbb Z$ via the invariant; cyclic algebras and Hilbert symbols.
5. [NEW] Ramification in depth (L2). The different $\mathcal D_{L/K}$, inverse of the trace-dual of $\mathcal O_L$, with norm the discriminant; $\mathfrak P$ ramifies iff $\mathfrak P\mid\mathcal D$, and $v_\mathfrak P(\mathcal D)\ge e-1$ with equality iff tame ($p\nmid e$). If $\mathcal O_L=\mathcal O_K[\pi]$, $\pi$ a root of Eisenstein $f$, then $\mathcal D=(f'(\pi))$. Higher ramification groups $G_i=\{\sigma:v_L(\sigma x-x)\ge i+1$ on $\mathcal O_L\}$: $G_0$ inertia, $G_1$ its $p$-Sylow (wild inertia), $G_0/G_1$ cyclic; tame iff $G_1=1$; Hilbert's formula $v_L(\mathcal D)=\sum_{i\ge0}(|G_i|-1)$; upper numbering (L1).
6. [MOVE:LOCALIZE] Local class field theory: the reciprocity map $K^\times\to G_K^{\mathrm{ab}}$, the norm-subgroup correspondence, local existence. One proof route: unramified computation of the invariant, then Tate's theorem on class formations (L2 to L3 on the cohomological steps); Lubin-Tate formal groups as the explicit construction for $\mathbb Q_p$ (L2).
7. [MOVE:GLUE] Ideles and the idele class group; global reciprocity and existence theorems (statements); proof architecture: the two inequalities, the Hasse norm principle for cyclic extensions; Artin reciprocity recovers quadratic reciprocity; the Hilbert class field; Brauer-Hasse-Noether sequence $0\to\operatorname{Br}K\to\bigoplus_v\operatorname{Br}K_v\to\mathbb Q/\mathbb Z\to0$. Artin L-functions (L2): Euler factors $\det(1-\rho(\mathrm{Frob}_\mathfrak p)N\mathfrak p^{-s}\mid V^{I_\mathfrak p})^{-1}$; additive and invariant under induction, so $\zeta_L=\prod_\rho L(\rho,s)^{\dim\rho}$; abelian $\rho$ give Hecke L-functions (Artin reciprocity). Artin conductor $f(\rho)=\sum_i\frac{|G_i|}{|G_0|}\dim V/V^{G_i}$ at each prime; conductor-discriminant formula $\mathfrak d_{L/K}=\prod_\rho\mathfrak f(\rho)^{\dim\rho}$.
8. [MOVE:DUALIZE] Local Tate duality and the local Euler characteristic formula, Poitou-Tate global duality and Selmer groups (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Prove that $0\to H^1(G/H;M^H)\to H^1(G;M)\to H^1(H;M)$ is exact. *Why:* inflation-restriction where cocycles are concrete.
**P2** [wield · compute · tags: OBSTRUCT] @beat-1 — Compute $\hat H^i(\mathbb Z/n;M)$ via the periodic resolution. Show $\hat H^0(\operatorname{Gal}(\mathbb C/\mathbb R),\mathbb C^\times)\cong\mathbb Z/2$; relate it to $\operatorname{Br}(\mathbb R)$. *Why:* periodicity and the first Brauer group.
**P3** [connect · prove · tags: OBSTRUCT] @beat-3 — Prove Hilbert 90 for cyclic extensions: norm one means $\sigma(b)/b$. Apply it to $\mathbb Q(i)/\mathbb Q$ to parametrize Pythagorean triples. *Why:* a cohomology vanishing recovers a school result.
**P4** [wield · compute · tags: NTH-T-019, LOCALIZE] @beat-5 — By Kummer theory and T10.02's square classes list the seven quadratic extensions of $\mathbb Q_2$. For $\mathbb Q_2(i)$, with $\pi=1+i$ a root of the Eisenstein $x^2-2x+2$, find $\mathcal D=(f'(\pi))$ with $v_\pi(\mathcal D)=2$, show $G_0=G_1\ne G_2=1$, and check Hilbert's formula and $\mathfrak d=(4)$; contrast tame $\mathbb Q_p(\zeta_p)$, where $v(\mathcal D)=p-2$. *Why:* the different detects ramification and measures wildness.
**P5** [wield · compute · tags: LOCALIZE] @beat-6 — For unramified $L/\mathbb Q_p$ of degree $n$, show every unit is a norm and $\mathbb Q_p^\times/N(L^\times)\cong\mathbb Z/n$, generated by $p$. *Why:* the reciprocity map by hand.
**P6** [connect · explain · tags: LOCALIZE] @beat-7 — Derive quadratic reciprocity from the splitting of an odd prime $q\ne p$ in $\mathbb Q(\sqrt{p^*})\subseteq\mathbb Q(\zeta_p)$, where $p^*=(-1)^{(p-1)/2}p$: compute the Frobenius of $q$ in two ways. *Why:* reciprocity as a statement about Frobenius.
**P7** [probe · counterexample · tags: GLUE] @beat-7 — Show the quaternion algebra $(-1,-1)_{\mathbb Q}$ ramifies exactly at $2$ and $\infty$. By Brauer-Hasse-Noether, none ramifies at exactly one place. *Why:* the global sum of invariants, on Hamilton's quaternions.
**P8** [wield · compute · tags: GLUE] @beat-7 — For $L=\mathbb Q(\sqrt[3]2,\zeta_3)$, $G=S_3$, show $\zeta_L=\zeta\,L(\chi,s)L(\rho,s)^2$ ($\chi$ the sign, $\rho$ the 2-dimensional representation) and, inducing from $C_2$, $\zeta_{\mathbb Q(\sqrt[3]2)}=\zeta\,L(\rho,s)$. From $d_{\mathbb Q(\sqrt[3]2)}=-108$ deduce the conductor of $\rho$. *Why:* induction factors zeta functions; conductors assemble discriminants.

## Leaves the reader with
- Terms: inflation, restriction, corestriction; Shapiro's lemma; Tate cohomology; Herbrand quotient; continuous cohomology; Galois cohomology; Kummer and Artin-Schreier theory; central simple algebra; Brauer group; invariant; Hilbert symbol; different; higher ramification groups; tame and wild ramification; Artin L-function; Artin conductor; reciprocity map; norm group; class formation (L2); Lubin-Tate group (L2); idele class group; Hasse principle; local and global duality (L1); Selmer group (L1).
- Notation: $\hat H^i$, $h(M)$, $H^i(K,M)$, $\operatorname{Br}K$, $\operatorname{inv}_v$, $\mathcal D_{L/K}$, $G_i$, $L(\rho,s)$, $\mathfrak f(\rho)$, $C_K$, $\operatorname{rec}_K$.
- Results: $\operatorname{cor}\circ\operatorname{res}=[G:H]$; inflation-restriction; Hilbert 90 (independence of characters); Kummer theory (Hilbert 90 on the Kummer sequence); $\operatorname{Br}(\mathbb Q_p)\cong\mathbb Q/\mathbb Z$ (L2); different and Eisenstein, Hilbert's formula, inductivity of Artin L-functions, conductor-discriminant (L2); local class field theory (L2, unramified case L3); global reciprocity and existence, Brauer-Hasse-Noether (statements).

## Removal test
D-NTA cannot read about Galois representations, conductors, Selmer groups or Langlands without this rung; S14 and S15 build on it. D-AG loses Brauer groups and descent; D-KT loses the target of norm-residue statements.

## Builder notes
Serre's Local Fields is the spine for beats 1 to 6 (ch. III, IV, VI for beat 5);
Milne for the global theory; Neukirch ch. VII for Artin L-functions and conductors; Gille-Szamuely for Brauer groups; Neukirch-Schmidt-Wingberg only for
statements of duality. Choose one proof route for local class field theory. Pitfall: reciprocity-map normalizations (arithmetic or geometric
Frobenius) differ between sources; fix one and flag it.

---

---
id: S14
title: 'Etale cohomology and the Weil conjectures'
kind: shared
hours: 24
requires: [S05, S13, T10.10]
destinations: [D-NTA, D-AG, D-RT]
moves_used: [LOCALIZE, TRANSFER, FIX, COMPUTE, DOUBLE-COUNT, OBSTRUCT]
cast: [zeta, cubics, finite-fields, integers, projective-plane]
sources: ['Milne, Etale Cohomology, Princeton Mathematical Series 33, Princeton University Press, 1980', 'Milne, Lectures on Etale Cohomology, lecture notes, www.jmilne.org/math/CourseNotes/lec.html', 'Freitag and Kiehl, Etale Cohomology and the Weil Conjecture, Ergebnisse der Mathematik (3) 13, Springer, 1988', 'Szamuely, Galois Groups and Fundamental Groups, Cambridge Studies in Advanced Mathematics 117, 2009, ch. 5', 'Deligne, La conjecture de Weil. I, Publications Mathématiques de l''IHÉS 43 (1974), 273-307', 'Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, Appendix C']
---
# S14 Etale cohomology and the Weil conjectures

## Purpose
The Zariski topology is too coarse to give a variety over a finite field the cohomology of a
manifold (T10.12 showed constant sheaves have no higher Zariski cohomology on irreducible
spaces). This rung builds the étale topology, which fixes this, and uses it to count points over
finite fields. Afterwards the reader can compute étale fundamental groups and étale cohomology
of curves, state and use the formal properties of $\ell$-adic cohomology, prove rationality of
zeta functions from the trace formula, and read statements involving weights, Frobenius
eigenvalues and Galois representations on cohomology.

## Reader arrives knowing
- Étale, smooth and unramified morphisms (S04); cohomology of quasi-coherent sheaves, flatness, base change (S05).
- Sheaf operations, Leray spectral sequence, proper base change on spaces (S01).
- Galois cohomology, Kummer theory, Brauer groups (S13).
- Covering spaces and Rosetta stone R5 (T07.08, T05.08); zeta of a curve over a finite field and the Hasse bound for elliptic curves stated (T10.10).

## Narrative arc
- Hook: counting points of $y^2=x^3-x$ over $\mathbb F_{p^n}$ for growing $n$ gives numbers of the form $p^n+1-\alpha^n-\bar\alpha^n$. Why should point counts be traces?
- Turn: replace open subsets by étale maps; sheaves become functors on étale maps; Frobenius acts on the resulting cohomology, and its fixed points are the rational points.
- Payoff: the Lefschetz trace formula proves rationality; Poincaré duality gives the functional equation; Deligne's theorem gives the Riemann hypothesis.

## Beats
1. [MOVE:LOCALIZE] Étale morphisms revisited: local structure (standard étale algebras), Henselian local rings and strict Henselization as the étale "small neighborhood"; geometric points.
2. [TRANSFER:R5] The étale fundamental group: finite étale covers form a Galois category; $\pi_1(\operatorname{Spec}K)=G_K$; $\pi_1(\operatorname{Spec}\mathbb F_q)=\hat{\mathbb Z}$; the exact sequence $1\to\pi_1(X_{\bar k})\to\pi_1(X)\to G_k\to1$; comparison with the profinite completion of the topological $\pi_1$ over $\mathbb C$ (Riemann existence, L1). Completes R5: Galois groups and deck groups are one object.
3. [NEW] Sites and sheaves on them; the small étale site; representable sheaves $\mathbb G_m$, $\mu_n$, constant sheaves; the Kummer sequence $0\to\mu_n\to\mathbb G_m\to\mathbb G_m\to0$ is exact étale-locally when $n$ is invertible (L3; kernel: adjoining an $n$-th root is an étale cover). $H^1(X,G)$ classifies $G$-torsors.
4. [MOVE:COMPUTE] Étale cohomology of curves: $H^1(X,\mu_n)$ from Kummer and $\operatorname{Pic}$; for a smooth projective curve over an algebraically closed field, $H^0,H^1,H^2$ with $\mathbb Z/\ell$ coefficients have ranks $1,2g,1$ (L2; Tsen's theorem kills the Brauer group). $\ell$-adic cohomology as an inverse limit; Tate twists; $H^1(E_{\bar k},\mathbb Q_\ell)$ is dual to $V_\ell E$.
5. [NEW] Formal properties, stated: finiteness, proper and smooth base change, cohomology with compact supports, Poincaré duality, Künneth, cycle classes, comparison with singular cohomology over $\mathbb C$ (L1-L2).
6. [MOVE:FIX] Grothendieck-Lefschetz trace formula $|X(\mathbb F_{q^n})|=\sum_i(-1)^i\operatorname{tr}(F^n\mid H^i_c(X_{\bar{\mathbb F}_q},\mathbb Q_\ell))$ (L2; kernel: Frobenius fixed points are the rational points, each with multiplicity one because $dF=0$). Rationality of the zeta function follows (L3 from the formula).
7. [RETURN:zeta] The Weil conjectures: rationality, functional equation (from Poincaré duality), Betti numbers, Riemann hypothesis. Deligne's theorem stated, with the idea of weights (L1); the Hasse bound recovered; Ramanujan's conjecture on $\tau(p)$ as a consequence (L1).
8. [NEW] Perverse sheaves and the decomposition theorem (L1): a t-structure (S02) on constructible complexes whose heart behaves like sheaves on a manifold; intersection cohomology of the cone; why representation theory (D-RT) and enumerative geometry use them.

## Problems
**P1** [forge · prove · tags: LOCALIZE] @beat-3 — Prove the Kummer sequence is exact on the étale site of a scheme on which $n$ is invertible, and that it is not exact on the Zariski site of $\mathbb A^1_{\mathbb C}\setminus\{0\}$. *Why:* the reader sees exactly what the finer topology buys.
**P2** [connect · explain · tags: TRANSFER] @beat-2 — Explain why $\pi_1^{\mathrm{et}}(\operatorname{Spec}\mathbb Z)=1$ (Minkowski, T10.06) and compute $\pi_1^{\mathrm{et}}(\operatorname{Spec}\mathbb F_q)$. *Why:* two arithmetic fundamental groups, one from a finiteness theorem.
**P3** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Show that $y^p-y=x$ defines a connected finite étale cover of $\mathbb A^1_{\mathbb F_p}$ of degree $p$, so $\mathbb A^1$ is not simply connected in characteristic $p$. *Why:* the comparison with topology fails in positive characteristic; Artin-Schreier covers are the reason.
**P4** [wield · compute · tags: FIX] @beat-6 — Compute $Z(\mathbb P^n_{\mathbb F_q},t)$ by counting points, and check it against the trace formula with $H^{2i}=\mathbb Q_\ell(-i)$. *Why:* the trace formula verified on the simplest variety.
**P5** [wield · compute · tags: DOUBLE-COUNT] @beat-7 — For $E\colon y^2=x^3-x$, count $E(\mathbb F_p)$ for $p=3,5,7,11,13$ (by hand or with the Number Lab), find $a_p$, check $|a_p|\le2\sqrt p$, and write $Z_E(t)=\frac{1-a_pt+pt^2}{(1-t)(1-pt)}$. What happens to $a_p$ for $p\equiv3\pmod 4$? *Why:* concrete Frobenius eigenvalues on the cast's cubic; the supersingular primes appear.
**P6** [connect · prove · tags: FIX] @beat-7 — Assuming the Riemann hypothesis for a smooth projective curve of genus $g$ over $\mathbb F_q$, prove $\bigl||X(\mathbb F_{q^n})|-q^n-1\bigr|\le2g\,q^{n/2}$. *Why:* the Weil bound from eigenvalue sizes, used across combinatorics and coding theory.
**P7** [connect · explain · tags: LOCALIZE] @beat-4 — For a smooth projective curve $X$ over $\bar{\mathbb F}_p$ and $\ell\ne p$, identify $H^1(X,\mathbb Z/\ell)$ with $\operatorname{Hom}(\pi_1(X),\mathbb Z/\ell)$ and with $\operatorname{Pic}^0(X)[\ell]$ (after twisting), and explain why its dimension is $2g$. *Why:* three descriptions of one group; the genus as a Betti number.

## Leaves the reader with
- Terms: standard étale algebra; Henselian and strictly Henselian ring; geometric point; finite étale cover; Galois category; étale fundamental group; site; étale sheaf; torsor; $\ell$-adic sheaf; Tate twist; compact supports; Frobenius (geometric, arithmetic); weight (L1); perverse sheaf and decomposition theorem (L1).
- Notation: $X_{\mathrm{et}}$, $\pi_1^{\mathrm{et}}(X,\bar x)$, $H^i(X_{\mathrm{et}},\mathcal F)$, $H^i_c$, $\mathbb Q_\ell(n)$, $V_\ell E$, $F$, $Z(X,t)$.
- Results: Kummer exactness (roots by étale covers); $\pi_1$ exact sequence (L2); cohomology of curves (L2); formal properties (stated); Lefschetz trace formula (L2) and rationality (alternating product of characteristic polynomials); Weil conjectures with Deligne's theorem (statement).

## Removal test
D-NTA loses Galois representations on cohomology, the source of nearly all Galois representations studied in arithmetic; D-AG loses point counting and the étale viewpoint on fundamental groups; D-RT loses the $\ell$-adic sheaves behind Kazhdan-Lusztig theory and Deligne-Lusztig characters.

## Builder notes
Milne's lecture notes for the main line and proofs at the right depth; Szamuely ch. 5 for the
fundamental group; Freitag-Kiehl or Deligne's SGA 4 1/2 "Rapport" for the trace formula; Deligne
1974 for the statement of the main theorem. Do not attempt proper base change proofs. Pitfall:
fix geometric versus arithmetic Frobenius once, consistently with S13.

---

---
id: S15
title: 'Automorphic forms and representations'
kind: shared
hours: 26
requires: [T10.11, S13, S09]
destinations: [D-NTA, D-NTB, D-RT]
moves_used: [TRANSLATE, SPLIT, SYMMETRIZE, DUALIZE, LOCALIZE, COMPLETE]
cast: [zeta, cubics, padics, matrices-2x2, gaussian-bell, hyperbolic-plane]
sources: ['Bump, Automorphic Forms and Representations, Cambridge Studies in Advanced Mathematics 55, 1997, ch. 1-4', 'Tate, Fourier analysis in number fields and Hecke''s zeta-functions, in Cassels and Fröhlich (eds.), Algebraic Number Theory, Academic Press, 1967, ch. XV', 'Gelbart, Automorphic Forms on Adele Groups, Annals of Mathematics Studies 83, Princeton University Press, 1975', 'Diamond and Shurman, A First Course in Modular Forms, GTM 228, Springer, 2005, ch. 5-9', 'Gelbart, An elementary introduction to the Langlands program, Bulletin of the AMS 10 (1984), 177-219', 'Goldfeld and Hundley, Automorphic Representations and L-Functions for the General Linear Group, vol. I, Cambridge Studies in Advanced Mathematics 129, 2011']
---
# S15 Automorphic forms and representations

## Purpose
T10.11 left the reader with classical modular forms, Hecke operators and $L$-functions, and the
modularity theorem as a statement. This rung moves the same objects to the adeles, where number
theory and representation theory share one language, and states the Langlands program precisely
enough to read its papers. Afterwards the reader can pass between classical forms and adelic
automorphic representations, compute local factors, read Tate's thesis as the $GL_1$ case of a
general theory, and say which cases of functoriality and reciprocity are known.

## Reader arrives knowing
- Modular forms, Hecke operators, eigenforms, $L(f,s)$ and its functional equation (L2), congruence subgroups, the modularity theorem (L1) (T10.11).
- Galois cohomology, ideles, local and global class field theory (S13).
- Semisimple Lie algebras, compact groups, Peter-Weyl, highest weights (S09).
- Fourier analysis on $\mathbb R$ and Poisson summation (T06.07); $p$-adic numbers (T10.02); Haar measure (T08.04).

## Narrative arc
- Hook: Riemann's functional equation for $\zeta$, Hecke's for $L(f,s)$, and Dirichlet's for $L(s,\chi)$ were three separate theta-function tricks. Is there one proof?
- Turn: on the adeles every place is treated alike; Poisson summation on $\mathbb A/\mathbb Q$ gives all $GL_1$ functional equations at once, and modular forms become vectors in representations of $GL_2(\mathbb A)$ that factor over the places.
- Payoff: the local-global structure of automorphic representations, local factors, and the Langlands correspondence as the conjectural dictionary with Galois representations, of which class field theory is the $GL_1$ case.

## Beats
1. [MOVE:COMPLETE] Adeles in earnest: $\mathbb A_\mathbb Q$ as a restricted product; $\mathbb Q$ discrete and cocompact in $\mathbb A$; self-duality of $\mathbb A$ and of $\mathbb Q_p$; $\mathbb A^\times=\mathbb Q^\times\cdot(\mathbb R_{>0}\times\hat{\mathbb Z}^\times)$; Hecke characters, and Dirichlet characters among them; strong approximation for $SL_2$ (L2).
2. [MOVE:DUALIZE] Tate's thesis: local zeta integrals $Z(f,\chi,s)$, local functional equations, global Poisson summation, meromorphic continuation and functional equation of Hecke $L$-functions (L3 over $\mathbb Q$; kernel: Poisson summation on $\mathbb A/\mathbb Q$ plus multiplicative integration over the idele class group).
3. [MOVE:TRANSLATE] Modular forms as functions on $GL_2(\mathbb Q)\backslash GL_2(\mathbb A)$: the dictionary via strong approximation; cusp forms, the cuspidal spectrum and its discreteness (L2); the space $L^2_{\mathrm{cusp}}$ as a representation.
4. [MOVE:LOCALIZE] Automorphic representations of $GL_2$; the tensor product theorem $\pi=\bigotimes'_v\pi_v$ (stated); representations of $GL_2(\mathbb Q_p)$: principal series, Steinberg, supercuspidal (L1-L2); unramified representations and their Satake parameters; $GL_2(\mathbb R)$ and the role of weight.
5. [MOVE:SYMMETRIZE] Hecke algebras: the spherical Hecke algebra of $GL_2(\mathbb Q_p)$ and the Satake isomorphism (L2); classical $T_p$ recovered; newforms and strong multiplicity one (stated).
6. [MOVE:SPLIT] $L$-functions: local factors from Satake parameters, the standard $L(\pi,s)$ and its functional equation (Jacquet-Langlands, stated; Hecke's proof recalled); Rankin-Selberg convolution as an idea (L1-L2); the Ramanujan conjecture as a statement about local components.
7. [NEW] Galois representations attached to newforms (Eichler-Shimura for weight 2, Deligne for higher weight, stated): $\operatorname{tr}\rho_f(\operatorname{Frob}_p)=a_p$; the modularity theorem as a match of local data.
8. [NEW] The Langlands program: $L$-groups; reciprocity and functoriality conjectures; known cases ($GL_1$ is class field theory; local Langlands for $GL_n$ by Harris-Taylor and Henniart; base change and automorphic induction; symmetric powers for holomorphic $GL_2$ forms by Newton-Thorne); the trace formula as an idea (L1).

## Problems
**P1** [forge · prove · tags: COMPLETE] @beat-1 — Prove $\mathbb A_\mathbb Q^\times=\mathbb Q^\times\times\mathbb R_{>0}\times\hat{\mathbb Z}^\times$ (internal direct product). Deduce that finite-order Hecke characters of $\mathbb Q$ correspond to primitive Dirichlet characters. *Why:* the reader builds the bridge from idele characters to classical ones.
**P2** [wield · compute · tags: DUALIZE] @beat-2 — With $d^\times x$ giving $\mathbb Z_p^\times$ volume one, compute $Z(\mathbf 1_{\mathbb Z_p},|\cdot|^s)=(1-p^{-s})^{-1}$; with $f(x)=e^{-\pi x^2}$ compute the archimedean integral $\pi^{-s/2}\Gamma(s/2)$. *Why:* the local factors of $\zeta$, including the gamma factor, come from one integral.
**P3** [forge · prove · tags: TRANSLATE] @beat-3 — Using strong approximation for $SL_2$ and $\det(GL_2(\hat{\mathbb Z}))=\hat{\mathbb Z}^\times$, show $GL_2(\mathbb A)=GL_2(\mathbb Q)\,GL_2^+(\mathbb R)\,GL_2(\hat{\mathbb Z})$, and attach to $f\in S_k(SL_2(\mathbb Z))$ a function on $GL_2(\mathbb Q)\backslash GL_2(\mathbb A)$. *Why:* the reader makes the classical-to-adelic dictionary themselves.
**P4** [wield · compute · tags: SPLIT] @beat-5 — For $\Delta$ and $p=2$, $\tau(2)=-24$: find the normalized Satake parameters $\alpha,\beta$ with $\alpha+\beta=\tau(2)/2^{11/2}$, $\alpha\beta=1$, and check $|\alpha|=|\beta|=1$. Repeat for $p=3$ ($\tau(3)=252$). *Why:* Ramanujan's conjecture as a statement about local components, checked by hand.
**P5** [connect · compute · tags: LOCALIZE] @beat-7 — For $E\colon y^2=x^3-x$ (conductor 32) compare $a_p=p+1-|E(\mathbb F_p)|$ for small odd $p$ with the coefficients of $\eta(4z)^2\eta(8z)^2$. *Why:* modularity checked numerically on a cast curve; links S14's point counts to this rung.
**P6** [probe · explain · tags: LOCALIZE] @beat-4 — Show that the principal series of $GL_2(\mathbb Q_p)$ induced from $|\cdot|^{1/2}\otimes|\cdot|^{-1/2}$ is reducible, with the trivial and Steinberg representations as constituents. *Why:* finds where principal series fail to be irreducible, and meets Steinberg.
**P7** [connect · explain · tags: TRANSLATE] @beat-8 — State the Langlands correspondence for $GL_1$ over a number field and explain why it is global class field theory (S13). What extra datum appears for $GL_n$, $n\ge2$? *Why:* the reader places the program on the map they already own.

## Leaves the reader with
- Terms: adele ring; restricted product; Hecke character; local zeta integral; Tate's thesis; automorphic form and representation; cuspidal; restricted tensor product; principal series, Steinberg and supercuspidal representations (L1-L2); unramified representation; Satake parameter; spherical Hecke algebra; standard $L$-function; local factor; $L$-group; reciprocity and functoriality; trace formula (L1).
- Notation: $\mathbb A$, $\mathbb A^\times$, $\hat{\mathbb Z}$, $Z(f,\chi,s)$, $\pi=\bigotimes'\pi_v$, $\operatorname{Ind}(\chi_1,\chi_2)$, $\mathrm{St}$, $L(\pi,s)$, ${}^LG$, $\rho_f$.
- Results: idele decomposition over $\mathbb Q$; Tate's functional equation (Poisson on $\mathbb A/\mathbb Q$); adelic lift of modular forms (strong approximation); tensor product theorem, Satake isomorphism, strong multiplicity one, Jacquet-Langlands functional equation, Eichler-Shimura-Deligne (statements); Langlands conjectures and their known cases (statements).

## Removal test
D-NTA loses the automorphic side of the Langlands program and cannot read modularity or Shimura-variety papers; D-NTB loses the representation-theoretic language of modern $L$-function analysis (moments, subconvexity, Kuznetsov); D-RT loses the arithmetic motivation and the representations of $p$-adic groups.

## Builder notes
Bump ch. 3 for Tate's thesis and ch. 3-4 for $GL_2$; Tate's own chapter for the original
argument; Diamond-Shurman for the classical side and Eichler-Shimura; Gelbart (1984) for the
overview. Check at build time the current status of known functoriality cases (Newton-Thorne on
symmetric powers is from 2021; later results may extend it). Pitfall: normalization of Satake
parameters (unitary versus arithmetic) must be fixed and stated.

---

---
id: S16
title: 'Commutative algebra II: homological methods'
kind: shared
hours: 20
requires: [T10.04, T07.11, T10.08]
destinations: [D-AC, D-AG, D-CO]
moves_used: [OBSTRUCT, INDUCT, COMPUTE, DUALIZE, DEFORM]
cast: [polynomials, cubics, projective-plane]
sources: ['Bruns and Herzog, Cohen-Macaulay Rings, revised ed., Cambridge Studies in Advanced Mathematics 39, 1998', 'Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, 1986, ch. 6-7', 'Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, GTM 150, Springer, 1995, ch. 15-21', 'Iyengar, Leuschke, Leykin, Miller, Miller, Singh and Walther, Twenty-Four Hours of Local Cohomology, Graduate Studies in Mathematics 87, AMS, 2007', 'Cox, Little and O''Shea, Ideals, Varieties, and Algorithms, 4th ed., Undergraduate Texts in Mathematics, Springer, 2015']
---
# S16 Commutative algebra II: homological methods

## Purpose
The trunk's commutative algebra (T10.03, T10.04) is ideal-theoretic: dimension, integrality,
regularity by tangent spaces. Research in commutative algebra, and much of algebraic geometry
and algebraic combinatorics, uses homological invariants instead: depth, projective dimension,
Koszul homology and local cohomology. Afterwards the reader can test whether a ring is regular,
Cohen-Macaulay or Gorenstein, compute depth and projective dimension, compute local cohomology
of simple rings, and use Gröbner bases to compute all of these in examples.

## Reader arrives knowing
- Krull dimension, height, regular local rings, completion, Artinian rings, length, flatness (L1) (T10.04).
- Noetherian rings, primary decomposition, associated primes, Hilbert basis theorem (T10.03).
- Projective and injective resolutions, Tor, Ext, long exact sequences (T07.11).
- Hilbert polynomials of projective varieties, Bezout via the Koszul sequence (T10.08).

## Narrative arc
- Hook: the twisted cubic and the rational quartic curve in $\mathbb P^3$ are both smooth rational curves, yet their coordinate rings behave differently: one is Cohen-Macaulay and the other is not. What invariant sees this?
- Turn: depth, the length of a maximal regular sequence, is homological: the first non-vanishing Ext against the residue field, or the last non-vanishing Koszul homology.
- Payoff: Auslander-Buchsbaum and Serre's homological characterization of regular rings; Cohen-Macaulay rings as the class where depth equals dimension; local cohomology as the meeting point with sheaf cohomology.

## Beats
1. [NEW] Regular sequences and depth; in a local ring all maximal $M$-regular sequences in $\mathfrak m$ have the same length, $\operatorname{depth}M=\min\{i:\operatorname{Ext}^i(k,M)\ne0\}$ (L3; kernel: induct on the sequence, using $\operatorname{Hom}(k,M/xM)$ and the long exact sequence). Depth is at most dimension.
2. [MOVE:COMPUTE] The Koszul complex $K(x_1,\dots,x_n;M)$; it resolves $R/(x)$ when $x$ is regular (L3); Koszul homology measures depth: $\operatorname{depth}=n-\max\{i:H_i\ne0\}$ (L2). Regular sequences depend on order outside the local case.
3. [MOVE:INDUCT] Minimal free resolutions over local rings; Betti numbers; the Auslander-Buchsbaum formula $\operatorname{pd}M+\operatorname{depth}M=\operatorname{depth}R$ (L3; kernel: induct on projective dimension through a syzygy and the depth lemma). Hilbert's syzygy theorem as a corollary.
4. [NEW] Serre's theorem: a Noetherian local ring is regular if and only if it has finite global dimension (L3 for "only if": the Koszul complex on a regular system of parameters resolves $k$; L2 for "if"). Corollary that was out of reach in T10.04: a localization of a regular local ring is regular.
5. [NEW] Cohen-Macaulay rings and modules: depth equals dimension; unmixedness; CM is local and stable under quotients by regular sequences and under polynomial extension. Examples and non-examples. Gorenstein rings: finite injective dimension; complete intersection implies Gorenstein implies CM. Canonical modules (L2).
6. [MOVE:OBSTRUCT] Local cohomology $H^i_{\mathfrak a}(M)$ as derived functors of $\mathfrak a$-torsion and by the Čech complex; Grothendieck's vanishing and non-vanishing: $H^i_{\mathfrak m}(M)\ne0$ exactly at $i=\operatorname{depth}M$ and $i=\dim M$, and zero outside that range (L2). Local duality (L1). Link to sheaf cohomology on $\operatorname{Proj}$ (preview for S05).
7. [MOVE:DEFORM] Hilbert functions and Hilbert-Samuel multiplicity; Gröbner bases, Buchberger's algorithm, initial ideals; the flat degeneration to the initial ideal preserves the Hilbert function, so computations reduce to monomial ideals; computing syzygies by machine (Macaulay2).

## Problems
**P1** [probe · counterexample · tags: COMPUTE] @beat-2 — In $k[x,y,z]$ show $x,\ y(1-x),\ z(1-x)$ is a regular sequence but $y(1-x),\ z(1-x),\ x$ is not. Why can this not happen in a local ring? *Why:* finds where regular sequences need the local hypothesis.
**P2** [forge · prove · tags: INDUCT] @beat-3 — Prove the Auslander-Buchsbaum formula for finitely generated modules of finite projective dimension over a Noetherian local ring. *Why:* the reader proves the central homological formula of the rung.
**P3** [wield · compute · tags: COMPUTE] @beat-5 — Compute dimension and depth of $k[x,y]/(x^2,xy)$ and of $k[s^4,s^3t,st^3,t^4]$, localized at the homogeneous maximal ideal. Show neither is Cohen-Macaulay; show $k[s^3,s^2t,st^2,t^3]$ is. *Why:* the classical non-examples, beside the twisted cubic.
**P4** [wield · classify · tags: DUALIZE] @beat-5 — Classify as regular, complete intersection, Gorenstein, Cohen-Macaulay or none: $k[x,y]/(xy)$; $k[x,y,z]/(xy,xz)$; $k[x,y,z,w]/(xz,xw,yz,yw)$; $k[x,y]/(x^2,xy,y^2)$. *Why:* separates the four conditions on small rings.
**P5** [connect · compute · tags: OBSTRUCT] @beat-6 — Compute $H^i_{\mathfrak m}(k[x,y])$ by the Čech complex on $x,y$, and match the graded pieces of $H^2_{\mathfrak m}$ with $H^1(\mathbb P^1,\mathcal O(d))$ from T10.12. *Why:* local cohomology and sheaf cohomology are one computation.
**P6** [wield · compute · tags: DEFORM] @beat-7 — Find the Hilbert-Samuel multiplicity at the origin of the node and the cusp from the cast, and the Hilbert function of $k[x,y,z]/(f)$ for $f$ of degree $d$. *Why:* multiplicity as the leading coefficient, and the cast's singularities measured.
**P7** [wield · algorithm · tags: COMPUTE] @beat-7 — Compute a Gröbner basis of the ideal of the twisted cubic in a graded reverse lexicographic order, its initial ideal, and check that both ideals have the same Hilbert function; then compute the minimal free resolution. *Why:* Buchberger by hand once, and the degeneration principle seen in action.

## Leaves the reader with
- Terms: regular sequence; depth; Koszul complex; minimal free resolution; Betti numbers; projective and global dimension; Cohen-Macaulay; Gorenstein; complete intersection; canonical module (L2); local cohomology; Hilbert-Samuel multiplicity; monomial order; Gröbner basis; initial ideal.
- Notation: $\operatorname{depth}M$, $K_\bullet(x;M)$, $\operatorname{pd}M$, $\operatorname{gldim}R$, $\beta_i$, $H^i_{\mathfrak a}(M)$, $e(R)$, $\operatorname{in}(I)$.
- Results: depth via Ext (induct along the sequence); Koszul resolves regular sequences; Auslander-Buchsbaum (induct through syzygies); Serre's regularity criterion (Koszul resolves $k$); localizations of regular rings are regular; CI implies Gorenstein implies CM; Grothendieck vanishing and non-vanishing (L2); Buchberger's criterion and flat degeneration to the initial ideal (L2).

## Removal test
D-AC loses its basic vocabulary: every field rung (homological conjectures, characteristic-$p$ methods, free resolutions) assumes depth, CM and local cohomology. D-AG loses the algebra behind Serre duality for singular varieties and behind vanishing theorems; D-CO loses the algebraic side of Stanley-Reisner theory.

## Builder notes
Bruns-Herzog ch. 1-3 for beats 1 to 5; Matsumura ch. 6-7 for compact proofs; Eisenbud for the
geometric motivation and Gröbner bases (ch. 15); Twenty-Four Hours for local cohomology. Give a
Macaulay2 transcript for P7. Pitfall: CM for graded rings should be stated for the localization
at the homogeneous maximal ideal, equivalently all localizations.

---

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

---

---
id: S18
title: 'Three-manifolds and hyperbolic geometry'
kind: shared
hours: 22
requires: [T07.12, T08.07]
destinations: [D-GT, D-GR, D-DG]
moves_used: [GLUE, SPLIT, TRANSLATE, SYMMETRIZE, DEFORM, COMPUTE]
cast: [three-sphere, torus, hyperbolic-plane, figure-eight, sphere]
sources: ['Rolfsen, Knots and Links, Publish or Perish, 1976', 'Lickorish, An Introduction to Knot Theory, GTM 175, Springer, 1997', 'Thurston, Three-Dimensional Geometry and Topology, Vol. 1, Princeton University Press, 1997', 'Scott, The geometries of 3-manifolds, Bulletin of the London Mathematical Society 15 (1983) 401-487', 'Hatcher, Notes on Basic 3-Manifold Topology, online notes', 'Purcell, Hyperbolic Knot Theory, Graduate Studies in Mathematics 209, AMS, 2020', 'Hempel, 3-Manifolds, Annals of Mathematics Studies 86, Princeton University Press, 1976']
---
# S18 Three-manifolds and hyperbolic geometry

## Purpose
The reader learns how three-manifolds are built (Heegaard splittings, Dehn surgery), how they are cut into pieces (prime, torus and Seifert decompositions), how hyperbolic structures are put on them (ideal triangulations) and why those structures are rigid (Mostow). Geometrization is stated and understood. Knots are studied through Seifert surfaces and the Alexander and Jones polynomials. This opens low-dimensional topology, knot theory and the study of 3-manifold groups.

## Reader arrives knowing
- Fundamental groups, van Kampen, lens spaces $L(p,q)$, knot groups (T07.08).
- Homology, cohomology, Poincare duality, linking (T07.10, T07.12).
- Curvature, space forms, Gauss-Bonnet, Cartan-Hadamard at level L2 (T08.07).
- The hyperbolic plane and Mobius maps as its isometries (T02.08, T07.05).

## Narrative arc
- Hook: Two solid tori glued along their boundary can give $S^3$, $S^2\times S^1$ or a lens space, depending only on where one meridian goes. Every closed orientable 3-manifold is two handlebodies glued.
- Turn: Cutting along essential spheres and tori splits a 3-manifold into pieces, and each piece carries one of eight geometries; most are hyperbolic.
- Payoff: The complement of the figure-eight knot is two regular ideal tetrahedra glued; by Mostow, its hyperbolic volume is a topological invariant.

## Beats
1. [MOVE:GLUE] Every closed 3-manifold is triangulable (Moise, stated); Heegaard splittings from a triangulation. Genus one: $S^3$, $S^2\times S^1$, lens spaces. Stabilization (L1).
2. [NEW] Dehn surgery on knots and links; framings and slopes $p/q$; the Lickorish-Wallace theorem (L2, idea: Dehn twists generate the mapping class group); Kirby calculus (L1). The Poincare homology sphere by $\pm1$ surgery on a trefoil.
3. [MOVE:SPLIT] Alexander's theorem on spheres in $\mathbb{R}^3$ (L2); prime decomposition (Kneser-Milnor, L2: existence by Kneser's finiteness, uniqueness stated); incompressible surfaces; JSJ decomposition (statement). Seifert fibered spaces as circle fibrations over orbifolds; lens spaces and $S^3$ modulo the binary icosahedral group as examples.
4. [MOVE:SYMMETRIZE] Hyperbolic 3-space in the upper half-space model; $PSL_2(\mathbb{C})$ acting on $\hat{\mathbb{C}}$ by Mobius maps as its isometries; ideal tetrahedra and shape parameters; gluing and completeness equations (L2). The figure-eight knot complement (Thurston); volume via the Lobachevsky function (L1).
5. [MOVE:DEFORM] Mostow rigidity (statement; proof idea, L1: quasi-isometry, boundary map, ergodicity forces conformality); volume as invariant; Thurston's hyperbolic Dehn surgery theorem (L1).
6. [MOVE:TRANSLATE] Thurston's eight geometries; the geometrization theorem (Thurston for Haken manifolds, Perelman in general) stated; the Poincare conjecture as a corollary. Which geometries carry which Seifert and torus-bundle examples.
7. [NEW] Knots: Seifert surfaces by Seifert's algorithm, genus; Seifert matrix; Alexander polynomial $\Delta(t)=\det(V-tV^{\mathsf T})$; the Kauffman bracket and the Jones polynomial by skein relations; chirality detected.

## Problems
**P1** [wield · compute · tags: GLUE] @beat-1 — Show $S^3\subseteq\mathbb{C}^2$ is the union of the solid tori $|z|\le|w|$ and $|z|\ge|w|$, and that the meridian of each is the longitude of the other. Show that gluing two solid tori meridian to meridian gives $S^2\times S^1$. *Why:* the genus one Heegaard splittings seen concretely.
**P2** [wield · compute · tags: TRANSLATE] @beat-2 — Show $p/q$ surgery on the unknot gives a lens space, and that $p/q$ surgery on any knot in $S^3$ has $H_1\cong\mathbb{Z}/p$. *Why:* surgery computations with van Kampen and Mayer-Vietoris.
**P3** [forge · prove · tags: SPLIT] @beat-3 — Show $S^2\times S^1$ is prime but not irreducible. *Why:* the one exception in the prime decomposition, and the difference between the two notions.
**P4** [probe · counterexample · tags: TRANSLATE] @beat-3 — Show $L(5,1)$ and $L(5,2)$ have isomorphic homotopy and homology groups. Using the classification ($L(p,q)\cong L(p,q')$ iff $q'\equiv\pm q^{\pm1}\pmod p$, stated), show they are not homeomorphic. *Why:* the algebraic invariants of T07 stop short; finer invariants are needed.
**P5** [wield · compute · tags: SYMMETRIZE] @beat-4 — Show an ideal tetrahedron in $\mathbb{H}^3$ is determined up to isometry by one complex number $z$ with positive imaginary part, and that its edges carry $z$, $1/(1-z)$, $(z-1)/z$. For the figure-eight complement (two tetrahedra, two edge classes of six edges each) check that $z=e^{i\pi/3}$ makes the angles around each edge sum to $2\pi$. *Why:* the gluing equations in the first case where they can be done by hand.
**P6** [wield · compute · tags: COMPUTE] @beat-7 — Compute $\Delta(t)$ for the trefoil from the Seifert matrix $\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$ and for the figure-eight from $\begin{pmatrix}-1&1\\0&1\end{pmatrix}$, obtaining $t^2-t+1$ and $t^2-3t+1$ up to units. *Why:* the Alexander polynomial from a surface, and a lower bound for genus.
**P7** [wield · compute · tags: DEFORM] @beat-7 — Compute the Kauffman bracket and the Jones polynomial of the Hopf link and of both trefoils, and show the Jones polynomial distinguishes the trefoil from its mirror. *Why:* a skein computation, and an invariant the Alexander polynomial lacks.

## Leaves the reader with
- Terms: handlebody, Heegaard splitting, Dehn surgery, slope, framing, prime, irreducible, incompressible surface, JSJ decomposition, Seifert fibered space, ideal tetrahedron, shape parameter, gluing equations, hyperbolic volume, Mostow rigidity, Thurston geometries, Seifert surface, Seifert matrix, Alexander polynomial, Kauffman bracket, Jones polynomial.
- Notation: $L(p,q)$, $M_K(p/q)$, $\mathbb{H}^3$, $PSL_2(\mathbb{C})$, $\Delta_K(t)$, $\langle D\rangle$, $V_K(t)$.
- Results: genus one splittings (where the meridian goes). Prime decomposition (L2). Figure-eight complement is hyperbolic (two regular ideal tetrahedra). Alexander polynomial from a Seifert matrix (S-equivalence invariance, L2). Jones polynomial is an invariant (Reidemeister moves change the bracket by a power of $A$). Mostow, geometrization, Lickorish-Wallace (statements).

## Removal test
D-GT loses its core: 3-manifold topology, knot theory and hyperbolic structures. D-GR loses 3-manifold groups, the motivating examples for hyperbolic and special cubulated groups. D-DG loses the main application of Ricci flow.

## Builder notes
Rolfsen for beats 1, 2 and 7 (rich in pictures; the surgery chapter is the standard); Hatcher's notes for beat 3; Thurston and Purcell for beats 4 and 5 (Purcell chapters 1 to 4 are a model of what this reader can follow); Scott's survey for beat 6. Lickorish for the Jones polynomial. Pitfalls: sign conventions for surgery coefficients and for $L(p,q)$ differ between sources; fix them and keep the Poincare sphere statement up to sign. Check at build time whether a newer standard text on geometrization should replace Scott for beat 6.

---

---
id: S19
title: 'Geometric group theory'
kind: shared
hours: 20
requires: [T07.08, T08.07]
destinations: [D-GR, D-GT, D-DS, D-MG, D-OA]
moves_used: [TRANSLATE, SYMMETRIZE, BOUND, COMPACTIFY, GLUE, EXTREMIZE, COMPUTE]
cast: [figure-eight, hyperbolic-plane, graphs, matrices-2x2, torus]
sources: ['Löh, Geometric Group Theory: An Introduction, Universitext, Springer, 2017', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Grundlehren 319, Springer, 1999', 'Clay and Margalit (eds.), Office Hours with a Geometric Group Theorist, Princeton University Press, 2017', 'de la Harpe, Topics in Geometric Group Theory, University of Chicago Press, 2000', 'Serre, Trees, Springer, 1980', 'Drutu and Kapovich, Geometric Group Theory, AMS Colloquium Publications 63, 2018', "Bekka, de la Harpe and Valette, Kazhdan's Property (T), Cambridge University Press, 2008"]
---
# S19 Geometric group theory

## Purpose
The reader learns to treat a finitely generated group as a metric space, up to quasi-isometry, and to read algebra from coarse geometry: growth, ends, hyperbolicity, non-positive curvature, actions on trees, amenability and property (T). This opens geometric group theory proper, 3-manifold groups, rigidity of lattices, and the group-theoretic side of dynamics and operator algebras.

## Reader arrives knowing
- Free groups, presentations, amalgamated products, coverings of graphs, Nielsen-Schreier (T07.08).
- Isometries of the hyperbolic plane; tessellations; $SL_2(\mathbb{Z})$ (T02.08, T07.05).
- Curvature, Cartan-Hadamard and Gauss-Bonnet (T08.07).
- Measures and integration, for means and Haar measure (T06.02, T08.04).

## Narrative arc
- Hook: Draw the Cayley graph of $\mathbb{Z}^2$ and of the free group $F_2$: a grid and a tree. From far away, one looks like the plane, the other like the hyperbolic plane. How much of the group does the far view remember?
- Turn: Svarc-Milnor: a group acting nicely on a space looks like that space. So the fundamental group of a closed hyperbolic surface is coarsely $\mathbb{H}^2$, and thin triangles become an algebraic property.
- Payoff: Hyperbolic groups have solvable word problem by Dehn's algorithm; groups acting on trees split as amalgams; non-amenability of $F_2$ is the engine of Banach-Tarski.

## Beats
1. [MOVE:TRANSLATE] Cayley graphs and word metrics; independence of generating set up to bi-Lipschitz equivalence; quasi-isometries; finite-index subgroups and finite kernels do not change the QI class.
2. [MOVE:SYMMETRIZE] The Svarc-Milnor lemma (L3): a proper cocompact isometric action on a proper geodesic space makes the group finitely generated and quasi-isometric to the space. Kernel: a ball whose translates cover gives generators; geodesics are shadowed by words.
3. [MOVE:BOUND] Growth functions; polynomial and exponential growth as QI invariants; Milnor's theorem on growth of fundamental groups of negatively curved manifolds (L2); Gromov's polynomial growth theorem and Grigorchuk's intermediate growth (L1). Ends; Stallings' theorem (L1).
4. [NEW] Gromov hyperbolic spaces: thin triangles; trees, $\mathbb{H}^n$; QI invariance via the Morse lemma for quasi-geodesics (L2). Hyperbolic groups: free, surface and cocompact lattice groups; Dehn's algorithm; linear isoperimetric inequality (L2). The Gromov boundary: a circle for surface groups, a Cantor set for free groups (L2).
5. [MOVE:COMPUTE] Word problem and Dehn functions; the quadratic Dehn function of $\mathbb{Z}^2$; undecidability of the word problem in general (Novikov-Boone, L1).
6. [MOVE:EXTREMIZE] CAT(0) spaces by comparison triangles; Cartan-Hadamard in metric form (L2); the circumcenter fixed point theorem (L3). CAT(0) cube complexes and Gromov's link condition; right-angled Artin groups; special cube complexes and Agol's virtual Haken theorem (L1).
7. [MOVE:GLUE] Bass-Serre theory: graphs of groups; amalgams and HNN extensions act on trees; a group acting on a tree without inversions is the fundamental group of the quotient graph of groups (L2). $PSL_2(\mathbb{Z})\cong\mathbb{Z}/2*\mathbb{Z}/3$.
8. [NEW] Amenability: invariant means, Folner sets, paradoxical decompositions and Tarski's alternative (statement); $\mathbb{Z}^n$ amenable, $F_2$ not. Property (T) (L2): definition by almost invariant vectors, $SL_3(\mathbb{Z})$ has it (statement), (T) implies every action on a tree has a fixed point (L2).

## Problems
**P1** [wield · prove · tags: TRANSLATE] @beat-1 — Show the identity is bi-Lipschitz between word metrics from two finite generating sets, and that inclusion of a finite-index subgroup is a quasi-isometry. *Why:* the invariance that makes the subject coarse.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-2 — Prove the Svarc-Milnor lemma, then deduce that the fundamental group of a closed hyperbolic surface is quasi-isometric to $\mathbb{H}^2$ and $\mathbb{Z}^n$ to $\mathbb{R}^n$. *Why:* the bridge between groups and spaces, built by the reader.
**P3** [wield · compute · tags: BOUND] @beat-3 — For standard generators, show the ball of radius $n$ in $\mathbb{Z}^2$ has $2n^2+2n+1$ elements and in $F_2$ has $2\cdot3^n-1$. Conclude that $\mathbb{Z}^2$ and $F_2$ are not quasi-isometric. *Why:* growth as the first QI invariant.
**P4** [forge · prove · tags: BOUND] @beat-4 — Show that trees are 0-hyperbolic and that $\mathbb{Z}^2$ is not hyperbolic, using large squares. *Why:* the definition tested on its two extreme examples.
**P5** [wield · prove · tags: EXTREMIZE] @beat-6 — Show a bounded subset of a complete CAT(0) space has a unique circumcenter; deduce that a group of isometries with a bounded orbit fixes a point, and that a finite group acting on a tree fixes a vertex or the midpoint of an edge. *Why:* the fixed point theorem behind Bass-Serre theory and property (T).
**P6** [wield · construct · tags: GLUE] @beat-7 — Describe the Bass-Serre tree of $\mathbb{Z}/2*\mathbb{Z}/3$ (vertices of degree 2 and 3) and identify it with the tree dual to the Farey tessellation of $\mathbb{H}^2$ on which $PSL_2(\mathbb{Z})$ acts. *Why:* a splitting read off from geometry.
**P7** [probe · prove · tags: SYMMETRIZE] @beat-8 — Show $\mathbb{Z}$ is amenable using the Folner sets $[-n,n]$ and that $F_2$ is not, by a paradoxical decomposition by first letters of reduced words. *Why:* the dichotomy that separates the figure-eight's group from abelian groups.

## Leaves the reader with
- Terms: Cayley graph, word metric, quasi-isometry, growth function, ends, Gromov hyperbolic, thin triangles, quasi-geodesic, Gromov boundary, Dehn function, CAT(0), cube complex, right-angled Artin group, graph of groups, HNN extension, Bass-Serre tree, amenable, Folner set, paradoxical, property (T).
- Notation: $|g|_S$, $d_S$, $\operatorname{Cay}(G,S)$, $\partial G$, $\beta_S(n)$, $A*_CB$, $A*_C$.
- Results: Svarc-Milnor (translates of a ball cover; words shadow geodesics). Growth is a QI invariant. Morse lemma (L2). Dehn's algorithm for hyperbolic groups (L2). Circumcenter fixed point (uniqueness by strict convexity). Fundamental theorem of Bass-Serre theory (L2). $F_2$ non-amenable (paradoxical decomposition). Gromov, Stallings, Agol (statements).

## Removal test
D-GR loses its central geometric half; D-GT loses the coarse view of 3-manifold groups; D-DS loses amenability and the groups acting in dynamics; D-MG loses quasi-isometric and CAT(0) geometry; D-OA loses amenability and property (T), which classification of group von Neumann algebras uses.

## Builder notes
Löh's book is the main source for beats 1 to 5 and 8, and is written for this reader; Clay-Margalit for pictures and problems; Bridson-Haefliger part II for CAT(0) and part III.H for hyperbolic groups; Serre for beat 7; Bekka-de la Harpe-Valette chapter 1 for property (T). Druţu-Kapovich as the reference for full proofs. At build time check the status of recent work on cubulation and on hyperbolic groups to keep beat 6's L1 statements current.

---

---
id: S20
title: 'Geometric analysis toolkit'
kind: shared
hours: 22
requires: [S07, T08.07]
destinations: [D-DG, D-AP, D-MG, D-MP]
moves_used: [BOUND, EXTREMIZE, DEFORM, COMPACTIFY, LINEARIZE]
cast: [sphere, hyperbolic-plane, torus, three-sphere]
sources: ['Petersen, Riemannian Geometry, 3rd ed., GTM 171, Springer, 2016', 'Schoen and Yau, Lectures on Differential Geometry, International Press, 1994', 'Colding and Minicozzi, A Course in Minimal Surfaces, Graduate Studies in Mathematics 121, AMS, 2011', 'Chow and Knopf, The Ricci Flow: An Introduction, Mathematical Surveys and Monographs 110, AMS, 2004', 'Topping, Lectures on the Ricci Flow, LMS Lecture Note Series 325, Cambridge University Press, 2006', 'Mantegazza, Lecture Notes on Mean Curvature Flow, Progress in Mathematics 290, Birkhauser, 2011', 'Lee and Parker, The Yamabe problem, Bulletin of the AMS 17 (1987) 37-91', 'Eells and Sampson, Harmonic mappings of Riemannian manifolds, American Journal of Mathematics 86 (1964) 109-160']
---
# S20 Geometric analysis toolkit

## Purpose
The reader learns the standard tools for proving theorems about Riemannian manifolds by PDE: maximum principles and comparison geometry, volume comparison and its consequences, harmonic functions and harmonic maps, the variational theory of minimal surfaces, and the geometric flows (mean curvature and Ricci) at the level of short-time existence and basic estimates. The Yamabe problem and the Einstein constraint equations are met as examples. This opens geometric analysis, comparison geometry, and the analytic side of general relativity.

## Reader arrives knowing
- Curvature, Jacobi fields, Bonnet-Myers, Rauch and Cartan-Hadamard at level L2 (T08.07).
- Geodesics, exponential map, first variation (T08.06).
- Elliptic estimates on manifolds, the Bochner technique, the heat kernel (S07).
- Maximum principles and parabolic equations on domains (T09.05, T09.08).

## Narrative arc
- Hook: A lower bound on Ricci curvature is an inequality about averages. How can such a weak condition control volume, topology and the fundamental group?
- Turn: Along each geodesic from a point, curvature enters a Riccati inequality for the Laplacian of distance; integrate it, and all comparison theorems follow. The same move, BOUND, applied to the right quantity under a flow, controls the flow.
- Payoff: The monotonicity formula for minimal surfaces; Ricci flow shrinks a round sphere to a point in finite time and preserves positive scalar curvature; Schoen-Yau's minimal surface argument that the 3-torus carries no metric of positive scalar curvature.

## Beats
1. [MOVE:BOUND] Strong maximum principle on manifolds; Laplacian comparison $\Delta r\le(n-1)\,\mathrm{sn}_k'/\mathrm{sn}_k$ under $\operatorname{Ric}\ge(n-1)k$ via the Riccati inequality (L3, smooth points; Calabi's barrier trick L2).
2. [NEW] Bishop-Gromov volume comparison (L3); Myers again; Milnor's polynomial growth for $\operatorname{Ric}\ge0$ (L2); the Cheeger-Gromoll splitting theorem (statement; proof idea via harmonic Busemann functions, L2).
3. [MOVE:BOUND] Harmonic functions: Yau's gradient estimate and the Liouville theorem for $\operatorname{Ric}\ge0$ (L2). Harmonic maps: energy, tension field, the Bochner formula; Eells-Sampson existence by heat flow into nonpositively curved targets (L2).
4. [MOVE:EXTREMIZE] Minimal submanifolds: first variation gives $H=0$; second variation, Jacobi operator and stability; catenoid, helicoid, the Clifford torus in $S^3$; the monotonicity formula (L3 in $\mathbb{R}^n$). Kernel: test the first variation with the position vector field cut off radially.
5. [NEW] Bernstein's theorem in dimension 2 (L2); Plateau's problem by Douglas and Rado (L1); stable minimal surfaces and positive scalar curvature: the Schoen-Yau argument for $T^3$ (L2 sketch).
6. [MOVE:DEFORM] Mean curvature flow as gradient flow of area; shrinking spheres; avoidance principle; Huisken's theorem on convex hypersurfaces (L1). Ricci flow $\partial_tg=-2\operatorname{Ric}$; short-time existence by DeTurck's trick (L2); evolution of scalar curvature and its maximum principle (L3); Hamilton's theorem on $\operatorname{Ric}>0$ in dimension 3 and Perelman's work (L1).
7. [MOVE:LINEARIZE] The Yamabe problem (L1): the conformal Laplacian, the Yamabe invariant, the Trudinger-Aubin-Schoen solution. The Einstein constraint equations and the conformal method (L1); the positive mass theorem (L1).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Compute $\Delta r$ for the distance from a point in $S^n$, $\mathbb{R}^n$ and $\mathbb{H}^n$, getting $(n-1)\cot r$, $(n-1)/r$, $(n-1)\coth r$; then prove $\Delta r\le(n-1)/r$ at smooth points when $\operatorname{Ric}\ge0$, from the Riccati inequality along geodesics. *Why:* the engine of every comparison theorem in the rung.
**P2** [wield · prove · tags: BOUND] @beat-2 — From Bishop-Gromov, show $\operatorname{vol}B(p,R)/\operatorname{vol}B(p,r)\le(R/r)^n$ when $\operatorname{Ric}\ge0$, and deduce that every finitely generated subgroup of $\pi_1$ of a compact manifold with $\operatorname{Ric}\ge0$ has polynomial growth. *Why:* curvature controls algebra; links to S19.
**P3** [forge · prove · tags: BOUND] @beat-3 — Using the Bochner formula for harmonic maps, show that a harmonic map from a closed manifold with $\operatorname{Ric}\ge0$ to a manifold with sectional curvature $\le0$ is totally geodesic. *Why:* the Bochner technique of S07 for maps.
**P4** [wield · compute · tags: EXTREMIZE] @beat-4 — Show the catenoid and the helicoid are minimal in $\mathbb{R}^3$ and the Clifford torus $S^1(1/\sqrt2)\times S^1(1/\sqrt2)$ is minimal in $S^3$. *Why:* the standard examples, computed.
**P5** [forge · prove · tags: BOUND] @beat-4 — For a minimal $k$-dimensional submanifold $\Sigma$ of $\mathbb{R}^n$, prove that $r^{-k}$ times the area of $\Sigma\cap B_r(x)$ is nondecreasing, and deduce the lower bound $\omega_kr^k$ when $x\in\Sigma$ and $\Sigma$ is properly embedded in $B_r(x)$. *Why:* monotonicity, the basic tool of regularity theory (S21 uses it).
**P6** [wield · compute · tags: DEFORM] @beat-6 — Show that the round sphere of radius $r_0$ under Ricci flow has $r(t)^2=r_0^2-2(n-1)t$, and under mean curvature flow in $\mathbb{R}^{n+1}$ has $r(t)^2=r_0^2-2nt$. What does Ricci flow do to a hyperbolic metric? *Why:* the exact solutions that every estimate is tested against.
**P7** [wield · prove · tags: BOUND] @beat-6 — From $\partial_tR=\Delta R+2|\operatorname{Ric}|^2$ and $|\operatorname{Ric}|^2\ge R^2/n$, show that $\min R$ is nondecreasing and that if $\min R(0)>0$ the flow must become singular by time $n/(2\min R(0))$. *Why:* the maximum principle applied to a flow, in the form Hamilton used.

## Leaves the reader with
- Terms: Laplacian comparison, Riccati inequality, volume comparison, Busemann function, splitting, gradient estimate, harmonic map, tension field, minimal submanifold, Jacobi operator, stability, monotonicity, mean curvature flow, Ricci flow, DeTurck trick, Yamabe invariant, conformal Laplacian, constraint equations, ADM mass.
- Notation: $\mathrm{sn}_k$, $\tau(u)$, $E(u)$, $\vec H$, $L=\Delta+|A|^2+\operatorname{Ric}(\nu,\nu)$, $\partial_tg=-2\operatorname{Ric}$, $Y(M,[g])$.
- Results: Laplacian comparison (Riccati plus Cauchy-Schwarz on the Hessian). Bishop-Gromov (integrate the comparison over spheres). Monotonicity (first variation with the position field). Scalar curvature lower bound under Ricci flow (maximum principle). Yau's estimate, Cheeger-Gromoll, Eells-Sampson, DeTurck (L2). Huisken, Hamilton, Yamabe, positive mass (L1).

## Removal test
D-DG loses its analytic toolkit; D-AP loses the geometric PDEs that are its most visible applications; D-MG loses comparison geometry, which the synthetic theory of S34 abstracts; D-MP loses the geometric side of general relativity.

## Builder notes
Petersen chapters 7 and 9 for beats 1 and 2; Schoen-Yau chapters I to III for beats 1 to 3 and 5; Colding-Minicozzi chapters 1 to 3 for beats 4 and 5; Topping and Chow-Knopf for Ricci flow, Mantegazza for mean curvature flow; Lee-Parker for the Yamabe problem. Pitfall: the distance function is not smooth on the cut locus; state comparison in the barrier sense and do not hide the issue. At build time check recent progress (mean curvature flow singularities, scalar curvature rigidity) for the forward pointers.

---

---
id: S21
title: 'Geometric measure theory'
kind: shared
hours: 20
requires: [T06.08, T09.07]
destinations: [D-DG, D-AP, D-MG, D-CA]
moves_used: [BOUND, COMPACTIFY, APPROXIMATE, DOUBLE-COUNT, LOCALIZE, EXTREMIZE]
cast: [cantor-set, sphere, monsters, delta-and-bump]
sources: ['Evans and Gariepy, Measure Theory and Fine Properties of Functions, revised ed., CRC Press, 2015', 'Maggi, Sets of Finite Perimeter and Geometric Variational Problems, Cambridge Studies in Advanced Mathematics 135, Cambridge University Press, 2012', 'Simon, Lectures on Geometric Measure Theory, Proceedings of the Center for Mathematical Analysis 3, Australian National University, 1983', 'Mattila, Geometry of Sets and Measures in Euclidean Spaces, Cambridge Studies in Advanced Mathematics 44, Cambridge University Press, 1995', 'Federer, Geometric Measure Theory, Grundlehren 153, Springer, 1969', 'Morgan, Geometric Measure Theory: A Beginner''s Guide, 5th ed., Academic Press, 2016', 'Ambrosio, Fusco and Pallara, Functions of Bounded Variation and Free Discontinuity Problems, Oxford University Press, 2000']
---
# S21 Geometric measure theory

## Purpose
The reader learns the measure-theoretic language of geometry without smoothness: Hausdorff measures and dimension, covering and density theorems, Lipschitz maps and the area and coarea formulas, rectifiability, functions of bounded variation and sets of finite perimeter, the isoperimetric inequality in its sharp general form, and, at the level of ideas, currents, varifolds and the existence and regularity of area minimizers. This opens the calculus of variations of surfaces, regularity theory, fractal geometry and the analysis of singular spaces.

## Reader arrives knowing
- Vitali covering lemma, maximal function, Lebesgue differentiation, bounded variation in one variable, Hausdorff dimension at level L2 (T06.08).
- Sobolev spaces, weak derivatives, Rellich, Gagliardo-Nirenberg-Sobolev (T09.07).
- Radon measures and Riesz-Markov (T06.08); differential forms and Stokes (T08.03).
- The isoperimetric inequality from T06.06 and T11.05 (keystone `isoperimetric`).

## Narrative arc
- Hook: Soap films have corners and triple junctions; minimizing sequences of smooth surfaces can converge to something that is not a surface at all. Where do the minimizers live?
- Turn: Treat a surface as a measure, or as a functional on forms. Lower semicontinuity plus compactness then produce minimizers; the hard part moves to proving that they are almost smooth.
- Payoff: The isoperimetric inequality for every set of finite perimeter, with balls as the only minimizers, and its equivalence with the sharp $L^1$ Sobolev inequality.

## Beats
1. [NEW] Hausdorff measures by Caratheodory's construction; $\mathcal H^n=\lambda$ on $\mathbb{R}^n$ (isodiametric inequality, L2); mass distribution principle; Frostman's lemma (L2); self-similar sets under the open set condition (L2).
2. [MOVE:COMPACTIFY] Besicovitch's covering theorem (statement, L2); differentiation of Radon measures; upper and lower densities and their consequences.
3. [MOVE:APPROXIMATE] Lipschitz functions: Rademacher's theorem (L3), Kirszbraun extension (L1); the area formula (L3) and the coarea formula (L2). Kernel for Rademacher: directional derivatives exist a.e. along a countable dense set of directions; the Lipschitz bound upgrades them to a full derivative.
4. [MOVE:LOCALIZE] Rectifiable sets: countably rectifiable, approximate tangent planes; purely unrectifiable sets and the four-corner Cantor set; the Besicovitch-Federer projection theorem (L1).
5. [NEW] BV functions and sets of finite perimeter: total variation as a supremum over test fields, lower semicontinuity, compactness in $L^1_{\mathrm{loc}}$ (L3 from Rellich), approximation by smooth functions; De Giorgi's structure theorem (reduced boundary is rectifiable, L2).
6. [RETURN:isoperimetric] The isoperimetric inequality for sets of finite perimeter with sharp constant; balls as the only minimizers (L2); the equivalence with the sharp $L^1$ Sobolev inequality by the coarea formula (Federer-Fleming, Maz'ya). Kernel: level sets of $u$ are sets of finite perimeter; integrate the isoperimetric inequality over levels.
7. [MOVE:EXTREMIZE] Currents and varifolds (L2): currents as functionals on forms, mass, boundary; the Federer-Fleming compactness theorem (L1); existence of area minimizers in a homology class; regularity (L1): area-minimizing hypersurfaces are smooth outside a set of codimension at least 8 in the ambient space, sharp by the Simons cone (Bombieri, De Giorgi, Giusti).

## Problems
**P1** [wield · estimate · tags: BOUND] @beat-1 — Show the middle-thirds Cantor set has Hausdorff dimension $\log2/\log3$: the upper bound by explicit covers, the lower bound by the mass distribution principle with the Cantor measure. *Why:* both halves of a dimension computation, on the cast's Cantor set.
**P2** [forge · prove · tags: APPROXIMATE] @beat-3 — Prove Rademacher's theorem in one variable from T06.08, then carry out the $n$-dimensional proof along the kernel above. *Why:* the theorem that makes Lipschitz maps the right category for nonsmooth geometry.
**P3** [wield · compute · tags: DOUBLE-COUNT] @beat-3 — Apply the coarea formula with $f(x)=|x|$ to obtain integration in polar coordinates, and deduce $\mathcal H^{n-1}(S^{n-1})=n\omega_n$. *Why:* coarea as Fubini along level sets, checked on a known case.
**P4** [probe · counterexample · tags: LOCALIZE] @beat-4 — Let $K$ be the four-corner Cantor set (keep the four corner squares of side $1/4$, repeat). Show $0<\mathcal H^1(K)<\infty$ and that its projections on both coordinate axes have length zero; compare with a segment, whose projections vanish in only one direction. *Why:* a set of finite length that is not rectifiable, and projections as the test.
**P5** [forge · prove · tags: COMPACTIFY] @beat-5 — Prove that total variation is lower semicontinuous under $L^1_{\mathrm{loc}}$ convergence and that sets of bounded BV norm are precompact in $L^1_{\mathrm{loc}}$. Compute the perimeter of a square from the definition. *Why:* the compactness that will produce minimizers.
**P6** [connect · prove · tags: DOUBLE-COUNT] @beat-6 — Show that the isoperimetric inequality $P(E)\ge n\omega_n^{1/n}|E|^{(n-1)/n}$ implies $\|u\|_{n/(n-1)}\le(n\omega_n^{1/n})^{-1}\|\nabla u\|_1$ for $u\in C_c^1$, via coarea and the layer-cake formula. *Why:* geometry and analysis as one inequality.
**P7** [wield · explain · tags: EXTREMIZE] @beat-7 — Explain why minimizing area among smooth surfaces with a given boundary can fail to attain a minimum, and how compactness of integral currents with lower semicontinuity of mass produces one. State what is known about the Simons cone $\{x_1^2+\dots+x_4^2=x_5^2+\dots+x_8^2\}$. *Why:* the direct method of T09.08 in its geometric form, and the limit of regularity.

## Leaves the reader with
- Terms: Caratheodory construction, Hausdorff measure, Frostman measure, density, Besicovitch covering, Lipschitz map, Jacobian, area formula, coarea formula, rectifiable, purely unrectifiable, approximate tangent plane, BV function, total variation measure, perimeter, reduced boundary, current, mass, varifold, area minimizer.
- Notation: $\mathcal H^s$, $\Theta^s(\mu,x)$, $Jf$, $|Du|$, $P(E)$, $\partial^*E$, $\mathbf M(T)$, $\partial T$.
- Results: mass distribution principle. Rademacher (directional derivatives plus Lipschitz). Area formula (linearize on small sets). BV compactness (mollify, Rellich). De Giorgi structure (L2). Sharp isoperimetric inequality and its Sobolev equivalent (coarea over level sets). Federer-Fleming compactness and codimension-8 regularity (L1).

## Removal test
D-DG and D-MG lose the language of minimal surfaces with singularities and of nonsmooth spaces; D-AP loses BV and free-boundary tools; D-CA loses Hausdorff dimension, rectifiability and projection theorems, which restriction and Kakeya problems use.

## Builder notes
Evans-Gariepy for beats 1 to 3 and 5 (complete and readable); Mattila for beats 1, 2 and 4; Maggi for beats 5 and 6 (the best modern treatment of finite perimeter and the isoperimetric problem); Simon for beat 7; Morgan for pictures and the big picture. Pitfall: normalizations of $\mathcal H^s$ differ (Evans-Gariepy normalize so that $\mathcal H^n=\lambda$); fix one. The codimension count in beat 7 is the singular set of dimension at most $n-8$ for hypersurfaces in $\mathbb{R}^n$; state it carefully.

---

---
id: S22
title: 'Harmonic analysis: the real-variable toolkit'
kind: shared
hours: 24
requires: [T06.08, T06.07]
destinations: [D-CA, D-AP, D-NTB, D-PR, D-FA, D-CV]
moves_used: [DENSIFY, LOCALIZE, SPLIT, DUALIZE, BOUND, APPROXIMATE]
cast: [delta-and-bump, gaussian-bell, function-spaces, sphere]
sources: ['L. Grafakos, Classical Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 249, Springer, 2014', 'L. Grafakos, Modern Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 250, Springer, 2014', 'E. M. Stein, Harmonic Analysis: Real-Variable Methods, Orthogonality, and Oscillatory Integrals, Princeton University Press, 1993', 'J. Duoandikoetxea, Fourier Analysis, Graduate Studies in Mathematics 29, AMS, 2001', 'C. Demeter, Fourier Restriction, Decoupling, and Applications, Cambridge Studies in Advanced Mathematics 184, Cambridge University Press, 2020']
---
# S22 Harmonic analysis: the real-variable toolkit

## Purpose
The reader can prove $L^p$ bounds for the operators that run through analysis: maximal functions, singular integrals, square functions, Fourier multipliers and oscillatory integrals. Afterwards they can read papers on singular integrals, restriction and decoupling, the harmonic analysis inside PDE (S24), and the exponential-sum estimates of analytic number theory.

## Reader arrives knowing
- The Hardy-Littlewood maximal function, Vitali covering, weak $(1,1)$ and Lebesgue differentiation (T06.08).
- The Fourier transform on $\mathbb{R}^n$, Plancherel, distributions and principal values; Hausdorff-Young stated (T06.07).
- $L^p$ spaces, duality and Riesz-Thorin and Marcinkiewicz stated without proof (T06.04).
- Stationary phase as a formal method (T09.14); Calderón-Zygmund $W^{2,p}$ estimates named (T09.08).
- Dvir's finite-field Kakeya theorem (T11.04).

## Narrative arc
- Hook: the Hilbert transform is bounded on $L^2$ by Plancherel, yet maps $\mathbf 1_{[0,1]}$ to a function with logarithmic spikes and a $1/x$ tail. Is it bounded on $L^p$ at all?
- Turn: cut $f$ at a height into a good part (use $L^2$) and a bad part with mean zero on disjoint cubes (use cancellation of the kernel). One decomposition, then interpolation, gives every $1<p<\infty$.
- Payoff: the same split-and-cancel scheme gives square functions and multipliers; curvature, through oscillatory integrals, opens the restriction and Kakeya problems, where the field works now.

## Beats
1. [MOVE:DENSIFY] Interpolation proved: Riesz-Thorin by the three lines lemma, Marcinkiewicz by cutting $f$ at height $t$. Kernels: $\log\|T\|_{p\to q}$ is convex in $(1/p,1/q)$ because analytic families obey three-lines; weak bounds at both ends integrate to a strong bound between. Hausdorff-Young and Young now proved.
2. [MOVE:LOCALIZE] Covering in depth: dyadic cubes, the dyadic maximal function, Besicovitch (L2). The Calderón-Zygmund decomposition $f=g+\sum b_Q$. Kernel: stop at the maximal dyadic cubes whose average exceeds $t$; their total measure is at most $\|f\|_1/t$.
3. [NEW] Singular integrals: the Hilbert and Riesz transforms; the Calderón-Zygmund theorem ($L^2$ bound plus Hörmander's smoothness condition gives weak $(1,1)$, hence $L^p$ for $1<p<\infty$ by interpolation and duality). Kernel: on each bad cube, mean zero lets kernel smoothness pay; the enlarged cubes are thrown away. Payoff: $\|\partial_i\partial_ju\|_p\le C_p\|\Delta u\|_p$.
4. [MOVE:SPLIT] Littlewood-Paley theory: dyadic frequency pieces, the square function $\|Sf\|_p\approx\|f\|_p$, Bernstein inequalities, the Mikhlin-Hörmander multiplier theorem (L2 proof). Kernel: the square function is a vector-valued singular integral.
5. [MOVE:DUALIZE] Hardy space $H^1$ (atomic) and BMO: the endpoint substitutes for $L^1$ and $L^\infty$; singular integrals map $H^1\to L^1$ and $L^\infty\to\mathrm{BMO}$; John-Nirenberg proved by iterated Calderón-Zygmund decomposition; Fefferman's duality $(H^1)^*=\mathrm{BMO}$ (L2).
6. [MOVE:BOUND] Oscillatory integrals: van der Corput's lemma, stationary phase with error bounds in one and several variables (Morse lemma), decay $|\widehat{\sigma}(\xi)|\le C|\xi|^{-(n-1)/2}$ for surface measure on the sphere. Kernel: integrate by parts where the phase moves fast; the region where it is slow is short.
7. [NEW] Restriction and Kakeya (L2): the restriction conjecture; Tomas-Stein proved by $TT^*$, decay of $\widehat\sigma$ and interpolation; the Knapp example shows the exponent is sharp; Besicovitch sets of measure zero; the Kakeya conjecture and its link to restriction stated.
8. [NEW] Decoupling (L1): the Bourgain-Demeter $\ell^2$ decoupling theorem for the paraboloid stated, and its use to prove the Vinogradov mean value conjecture (Bourgain-Demeter-Guth).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-1 — Prove the three lines lemma, then derive Hausdorff-Young $\|\hat f\|_{p'}\le\|f\|_p$ for $1\le p\le2$ from the cases $p=1$ and $p=2$. *Why:* the reader proves the interpolation theorem that the trunk only stated.
**P2** [forge · prove · tags: LOCALIZE] @beat-2 — Carry out the Calderón-Zygmund decomposition of $f\in L^1(\mathbb{R}^n)$ at height $t$; show $|g|\le2^nt$ and $\|g\|_2^2\le2^nt\|f\|_1$. *Why:* the stopping-time argument used in every later beat.
**P3** [probe · counterexample · tags: BOUND] @beat-3 — Compute the Hilbert transform of $\mathbf 1_{[a,b]}$ and show it lies in no $L^1$ and in no $L^\infty$ neighborhood of the endpoints. *Why:* the endpoints really fail, which is why weak $(1,1)$ and BMO are needed.
**P4** [wield · prove · tags: SPLIT] @beat-3 — Using Riesz transforms, prove $\|\partial_i\partial_ju\|_p\le C_p\|\Delta u\|_p$ for $u\in C_c^\infty(\mathbb{R}^n)$, $1<p<\infty$. *Why:* the bridge from singular integrals to the elliptic regularity of T09.08.
**P5** [forge · prove · tags: SPLIT, BOUND] @beat-4 — With a smooth partition $\sum_j\psi(2^{-j}\xi)^2=1$, prove $\|Sf\|_2=\|f\|_2$; then prove Bernstein's inequality $\|f\|_\infty\le CR^{n/p}\|f\|_p$ when $\hat f$ is supported in $|\xi|\le R$. *Why:* the two facts every Littlewood-Paley argument starts from.
**P6** [forge · prove · tags: BOUND] @beat-6 — Prove van der Corput: if $\varphi''\ge\lambda>0$ on $[a,b]$ then $|\int_a^be^{i\varphi}|\le8\lambda^{-1/2}$. Deduce $|\widehat\sigma(\xi)|\le C|\xi|^{-1/2}$ for the circle. *Why:* curvature turned into decay.
**P7** [probe · counterexample · tags: BOUND] @beat-7 — Knapp example: test $g=\mathbf 1$ on a cap of radius $\delta$ to show that $\|\widehat{g\,d\sigma}\|_{L^q(\mathbb{R}^n)}\le C\|g\|_{L^2(S^{n-1})}$ forces $q\ge2(n+1)/(n-1)$. *Why:* shows Tomas-Stein is sharp.
**P8** [connect · explain · tags: APPROXIMATE] @beat-7 — Recall Dvir's proof for Kakeya sets in $\mathbb F_q^n$ (T11.04). Say which step has no Euclidean analog and what tubes of width $\delta$ change. *Why:* places the finite-field model beside the real problem.

## Leaves the reader with
- Terms: Calderón-Zygmund decomposition, kernel, operator; Hörmander condition; Hilbert and Riesz transforms; Littlewood-Paley pieces, square function; Fourier multiplier; Hardy space $H^1$, atom, BMO; van der Corput lemma; extension operator; restriction, Kakeya and decoupling conjectures; Knapp example.
- Notation: $H$, $R_j$, $P_j$ or $\Delta_j$, $Sf$, $\|\cdot\|_{\mathrm{BMO}}$, $\widehat{g\,d\sigma}$.
- Results: Riesz-Thorin and Marcinkiewicz (three lines; cut at height). Calderón-Zygmund theorem (mean zero on bad cubes pays for kernel smoothness). Littlewood-Paley inequality (vector-valued singular integral). John-Nirenberg (iterate the decomposition). Van der Corput (integrate by parts where the phase moves). Tomas-Stein ($TT^*$ plus decay). Mikhlin, Fefferman duality (L2). Decoupling (L1).

## Removal test
D-CA loses its foundation (restriction, Kakeya and weights all start here). D-AP loses the Strichartz and Littlewood-Paley machinery used by S24. D-NTB loses van der Corput, stationary phase and the decoupling route to Vinogradov. D-FA and D-PR lose interpolation and square functions; D-CV loses BMO and $H^p$ as endpoint spaces.

## Builder notes
Follow Grafakos (Classical) for beats 1 to 4, Stein 1993 chapters IV and VIII for BMO and oscillatory integrals, and Demeter's book for beats 7 and 8. Duoandikoetxea is the right density for a 24-hour rung. At build time, check the state of Kakeya: Wang and Zahl's preprint arXiv:2502.17655 (2025) claims the Kakeya set conjecture in $\mathbb{R}^3$; report its status, not as settled unless refereed. Pitfall: keep the Fourier normalization of the conventions, so Plancherel has no constants.

---

---
id: S23
title: 'Nonlinear elliptic and parabolic equations'
kind: shared
hours: 22
requires: [T09.08]
destinations: [D-AP, D-DG, D-MP, D-AM, D-NA]
moves_used: [LOCALIZE, INDUCT, BOUND, EXTREMIZE, DEFORM, COMPACTIFY]
cast: [string-drum-rod, delta-and-bump, sphere]
sources: ['D. Gilbarg and N. S. Trudinger, Elliptic Partial Differential Equations of Second Order, Classics in Mathematics, Springer, 2001', 'Q. Han and F. Lin, Elliptic Partial Differential Equations, 2nd ed., Courant Lecture Notes 1, AMS, 2011', 'L. A. Caffarelli and X. Cabré, Fully Nonlinear Elliptic Equations, AMS Colloquium Publications 43, 1995', 'M. G. Crandall, H. Ishii and P.-L. Lions, User''s guide to viscosity solutions of second order partial differential equations, Bull. Amer. Math. Soc. 27 (1992), 1-67', 'M. Struwe, Variational Methods, 4th ed., Springer, 2008', 'L. C. Evans, Partial Differential Equations, 2nd ed., Graduate Studies in Mathematics 19, AMS, 2010']
---
# S23 Nonlinear elliptic and parabolic equations

## Purpose
The reader can prove the regularity estimates that make nonlinear equations solvable, and can find solutions by minimization and minimax. Afterwards they can read papers on regularity theory, the calculus of variations, geometric flows (D-DG) and pattern formation (D-AM).

## Reader arrives knowing
- Weak solutions, Sobolev spaces, Rellich compactness (T09.07).
- Interior regularity by difference quotients, maximum principles, Hopf lemma, method of continuity, the direct method (T09.08).
- Harmonic functions, the heat kernel and the mean-value property (T09.05).
- Phase-plane analysis (T09.09).

## Narrative arc
- Hook: to solve a nonlinear equation by continuity one needs estimates that do not depend on the smoothness of the coefficients, because the coefficients are built from the unknown.
- Turn: De Giorgi and Nash showed that bounded measurable coefficients already force Hölder continuity. That one estimate breaks the circle.
- Payoff: Hilbert's nineteenth problem, viscosity solutions for equations with no divergence form, and existence by minimax when no minimizer exists.

## Beats
1. [MOVE:LOCALIZE] Schauder estimates: $\|u\|_{C^{2,\alpha}}\le C(\|Lu\|_{C^\alpha}+\|u\|_\infty)$ for Hölder coefficients; proved for $\Delta$ by the Newtonian potential, for variable coefficients by freezing (L2). Kernel: frozen coefficients give a constant-coefficient problem; the error is small on small balls.
2. [MOVE:INDUCT] De Giorgi-Nash-Moser: weak solutions of $\operatorname{div}(A\nabla u)=0$, $A$ bounded measurable and elliptic, are bounded and Hölder. Moser iteration proved. Kernel: Caccioppoli for powers of $u$ plus Sobolev gains a fixed factor of integrability; iterate on shrinking balls.
3. [RETURN:heat] Harnack inequalities, elliptic (proved) and parabolic with its time lag (L2); oscillation decay gives Hölder continuity; Liouville. Application: Hilbert's nineteenth problem (minimizers of smooth uniformly convex Lagrangians are smooth). Kernel: derivatives of a minimizer solve a divergence-form equation with merely bounded coefficients.
4. [NEW] Viscosity solutions: definition by smooth functions touching from above and below; stability under uniform limits; comparison by doubling variables (L2); Perron existence. Fully nonlinear $F(D^2u)=0$ (L2): Krylov-Safonov Harnack and Evans-Krylov $C^{2,\alpha}$ for concave $F$ stated; Monge-Ampère as the model.
5. [MOVE:EXTREMIZE] Constrained minimization: the first Dirichlet eigenfunction as a minimizer, positive and simple; ground states of $-\Delta u=|u|^{p-1}u$ by minimizing on a constraint; the Lagrange multiplier as an eigenvalue.
6. [MOVE:DEFORM] Mountain pass (Ambrosetti-Rabinowitz) with the Palais-Smale condition, proved by the deformation lemma. Kernel: if no critical level lay between, the flow of $-\nabla J$ would push every path below the pass.
7. [MOVE:COMPACTIFY] Loss of compactness at the critical exponent $2^*=2n/(n-2)$: scaling and translation; Lions' concentration-compactness trichotomy (L2); Pohozaev identity and nonexistence on star-shaped domains; Brezis-Nirenberg (L1).
8. [NEW] Reaction-diffusion: Fisher-KPP traveling waves and minimal speed $2$; comparison principles; Turing instability (L2). Free boundaries (L1): the obstacle problem, $C^{1,1}$ regularity, Caffarelli's classification of free-boundary points; the Stefan problem.

## Problems
**P1** [forge · prove · tags: INDUCT, BOUND] @beat-2 — For a nonnegative subsolution prove the one-step bound $\|u\|_{L^{\chi p}(B_r)}\le(C/(R-r))^{2/p}\|u\|_{L^p(B_R)}$ with $\chi=n/(n-2)$, then sum over radii $R_k\downarrow R/2$ and exponents $p\chi^k$ to bound $\sup_{B_{R/2}}u$. *Why:* the reader builds Moser iteration.
**P2** [probe · counterexample · tags: BOUND] @beat-2 — In one dimension solve $(a u')'=0$ with $a=1$ for $x<0$ and $a=2$ for $x>0$. Show $u$ is Lipschitz but not $C^1$. *Why:* Hölder, not differentiability, is the right conclusion for rough coefficients.
**P3** [wield · prove · tags: BOUND] @beat-3 — Apply Harnack ($\sup\le C\inf$ for nonnegative solutions) to $M-u$ and $u-m$ to get $\operatorname{osc}_{B_{r/2}}u\le\frac{C-1}{C+1}\operatorname{osc}_{B_r}u$, and deduce Hölder continuity and Liouville. *Why:* the standard route from Harnack to regularity.
**P4** [discover · classify · tags: LOCALIZE] @beat-4 — Show $u=1-|x|$ is a viscosity solution of $|u'|-1=0$ on $(-1,1)$ with zero boundary values, and $u=|x|-1$ is not. *Why:* the definition chooses the physically right kink.
**P5** [wield · prove · tags: EXTREMIZE, COMPACTIFY] @beat-5 — Minimize $\int|\nabla u|^2$ on $\{u\in H^1_0(\Omega):\int u^2=1\}$; show a minimizer exists, solves $-\Delta u=\lambda_1u$, and can be taken nonnegative. *Why:* the direct method with a constraint.
**P6** [forge · prove · tags: DEFORM] @beat-6 — For $J(u)=\frac12\int|\nabla u|^2-\frac1{p+1}\int|u|^{p+1}$ on $H^1_0(\Omega)$ with $1<p<(n+2)/(n-2)$, verify the mountain-pass geometry and the Palais-Smale condition. *Why:* existence of a nontrivial solution where no minimizer exists.
**P7** [probe · counterexample · tags: COMPACTIFY] @beat-7 — Show the rescalings $u_\lambda(x)=\lambda^{(n-2)/2}u(\lambda x)$ of a fixed bump keep $\|\nabla u_\lambda\|_2$ and $\|u_\lambda\|_{2^*}$ fixed and converge weakly to $0$ as $\lambda\to\infty$. *Why:* the exact way compactness fails at the critical exponent.
**P8** [wield · model · tags: LINEARIZE] @beat-8 — For traveling waves $u(x-ct)$ of $u_t=u_{xx}+u(1-u)$, linearize at $u=0$ and show nonnegative fronts need $c\ge2$. *Why:* the minimal speed from the phase plane.

## Leaves the reader with
- Terms: Schauder estimate; Moser iteration; Harnack inequality; oscillation lemma; viscosity sub- and supersolution; fully nonlinear and concave operator; Palais-Smale condition; mountain pass; critical Sobolev exponent; concentration-compactness; Pohozaev identity; traveling wave; obstacle problem.
- Notation: $C^{k,\alpha}$, $\operatorname{osc}$, $2^*$, $F(D^2u)$.
- Results: Schauder (freeze coefficients). De Giorgi-Nash-Moser (Caccioppoli plus Sobolev, iterated). Harnack and Hölder (oscillation decays geometrically). Comparison for viscosity solutions (L2). Mountain pass (deformation along $-\nabla J$). Pohozaev nonexistence (multiply by $x\cdot\nabla u$). Krylov-Safonov, Evans-Krylov, concentration-compactness (L2); free-boundary regularity (L1).

## Removal test
D-AP loses regularity theory and the calculus of variations, half of its field rungs. D-DG loses the elliptic and parabolic estimates behind minimal surfaces and geometric flows. D-AM loses reaction-diffusion and traveling waves; D-MP loses variational existence; D-NA loses the regularity that convergence proofs assume.

## Builder notes
Gilbarg-Trudinger chapters 6 and 8 for Schauder and De Giorgi-Nash-Moser; Han-Lin is the gentler text for beats 1 to 3. Crandall-Ishii-Lions for beat 4, Caffarelli-Cabré for the fully nonlinear statements, Struwe for beats 5 to 7, Evans for beat 8. Pitfall: P2 shows a jump coefficient; do not suggest it shows the Hölder exponent can be small (that needs Meyers' two-dimensional example, which the builder may add as an aside).

---

---
id: S24
title: 'Dispersive equations and fluids'
kind: shared
hours: 24
requires: [T09.08, S22]
destinations: [D-AP, D-MP, D-AM, D-DS]
moves_used: [DUALIZE, FIX, BOUND, APPROXIMATE, COMPACTIFY]
cast: [gaussian-bell, torus, string-drum-rod]
sources: ['T. Tao, Nonlinear Dispersive Equations: Local and Global Analysis, CBMS Regional Conference Series in Mathematics 106, AMS, 2006', 'T. Cazenave, Semilinear Schrodinger Equations, Courant Lecture Notes 10, AMS, 2003', 'A. J. Majda and A. L. Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'J. C. Robinson, J. L. Rodrigo and W. Sadowski, The Three-Dimensional Navier-Stokes Equations, Cambridge University Press, 2016', 'M. Keel and T. Tao, Endpoint Strichartz estimates, Amer. J. Math. 120 (1998), 955-980', 'C. De Lellis and L. Szekelyhidi Jr., The h-principle and the equations of fluid dynamics, Bull. Amer. Math. Soc. 49 (2012), 347-375']
---
# S24 Dispersive equations and fluids

## Purpose
The reader can prove local well-posedness for nonlinear wave and Schrödinger equations, reason with scaling and criticality, and state precisely what is known and unknown about Euler and Navier-Stokes. Afterwards they can read papers on dispersive PDE, fluid regularity and convex integration.

## Reader arrives knowing
- Fourier transform, Littlewood-Paley pieces, stationary phase, Hardy-Littlewood-Sobolev-type fractional integration (S22).
- Energy methods, Gronwall, Galerkin approximation, semigroups, blow-up for $a'\ge a^2$ (T09.08).
- Sobolev spaces, Sobolev embedding and Rellich (T09.07); waves and characteristics (T09.06).
- Contraction mapping principle (T04.08).

## Narrative arc
- Hook: on $\mathbb{R}^n$ the free Schrödinger flow conserves the $L^2$ norm yet its waves spread out and their height decays like $|t|^{-n/2}$. Can that decay control a nonlinearity?
- Turn: averaged in time, decay becomes the Strichartz estimates, and a contraction in Strichartz spaces solves the equation whenever the data are at or above the scaling-critical regularity.
- Payoff: the same scaling count says why three-dimensional Navier-Stokes is open: the only controlled quantity, energy, is supercritical.

## Beats
1. [RETURN:gaussian-bell] Dispersion: the kernel of $e^{it\Delta}$ by complex Gaussians, $\|e^{it\Delta}f\|_\infty\le(4\pi|t|)^{-n/2}\|f\|_1$; wave decay $|t|^{-(n-1)/2}$ from stationary phase on the sphere.
2. [MOVE:DUALIZE] Strichartz estimates for admissible $2/q+n/r=n/2$ by the $TT^*$ argument; inhomogeneous version by Christ-Kiselev (L2); Keel-Tao endpoint stated. Kernel: $TT^*$ is a time convolution with the decay bound; fractional integration in time finishes.
3. [MOVE:FIX] Local well-posedness of $iu_t+\Delta u=\pm|u|^{p-1}u$ by contraction on Duhamel's formula; scaling and the critical index $s_c=n/2-2/(p-1)$; subcritical, critical, supercritical; blow-up alternative and persistence of regularity.
4. [MOVE:BOUND] Global theory: mass and energy conservation; global $H^1$ solutions for defocusing subcritical problems; the virial identity and Glassey blow-up for focusing problems; Morawetz estimates and scattering (L2); Kenig-Merle concentration-compactness and rigidity (L1). Nonlinear waves: energy, finite speed of propagation (L2).
5. [NEW] Euler and Navier-Stokes: derivation, pressure as a Lagrange multiplier, vorticity and Biot-Savart; global regularity in two dimensions (vorticity is transported); vortex stretching in three. Leray weak solutions by Galerkin and Aubin-Lions; local strong solutions; weak-strong uniqueness (L2).
6. [MOVE:APPROXIMATE] The regularity problem: critical spaces for Navier-Stokes; Beale-Kato-Majda (blow-up only if $\int_0^T\|\omega\|_\infty=\infty$; proof via a logarithmic Sobolev inequality); Prodi-Serrin conditions; Caffarelli-Kohn-Nirenberg partial regularity (L1); the Clay problem statement.
7. [NEW] Weak solutions of Euler and Onsager's conjecture (L1-L2): energy conservation for velocity in $C^\alpha$, $\alpha>1/3$, by the Constantin-E-Titi commutator argument (L2); non-uniqueness and dissipative solutions below $1/3$ by convex integration (De Lellis-Székelyhidi, Isett, L1). Kinetic equations (L1): Vlasov, Boltzmann, the H-theorem, Landau damping.

## Problems
**P1** [wield · compute · tags: APPROXIMATE] @beat-1 — Compute $e^{it\Delta}$ on $e^{-a|x|^2}$ for $a>0$, then let the width vary to obtain the kernel $(4\pi it)^{-n/2}e^{i|x|^2/4t}$ and the dispersive bound. *Why:* dispersion from the cast's Gaussian.
**P2** [forge · prove · tags: DUALIZE] @beat-2 — Assuming the dispersive bound and Hardy-Littlewood-Sobolev in time, prove the non-endpoint Strichartz estimate $\|e^{it\Delta}f\|_{L^q_tL^r_x}\le C\|f\|_2$. *Why:* the reader owns the central estimate.
**P3** [wield · compute · tags: BOUND] @beat-3 — Find $s_c$ for the cubic equation in $\mathbb{R}^2$ and $\mathbb{R}^3$ and the quintic in $\mathbb{R}^3$; which are mass-critical, which energy-critical? *Why:* scaling decides which norm a theory must use.
**P4** [forge · prove · tags: FIX] @beat-3 — Prove local well-posedness in $H^s(\mathbb{R}^n)$ for $s>n/2$ using only that $H^s$ is an algebra; say why this fails to give anything at $H^1(\mathbb{R}^3)$. *Why:* shows what Strichartz adds.
**P5** [wield · prove · tags: BOUND] @beat-4 — For $iu_t+\Delta u+|u|^{p-1}u=0$ with $p\ge1+4/n$, show $\frac{d^2}{dt^2}\int|x|^2|u|^2\le16E(u)$, and deduce blow-up for negative energy and finite variance. *Why:* Glassey's convexity argument.
**P6** [forge · prove · tags: BOUND] @beat-5 — On $T^2$ derive $\omega_t+u\cdot\nabla\omega=0$ for smooth Euler flows and conclude that every $\|\omega\|_p$ is conserved; in three dimensions derive the stretching term $\omega\cdot\nabla u$. *Why:* why dimension two is easy.
**P7** [probe · explain · tags: BOUND] @beat-6 — Under $u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)$ show $\|u_\lambda(t)\|_{L^2(\mathbb{R}^3)}^2=\lambda^{-1}\|u(\lambda^2t)\|_2^2$, and explain why energy cannot control small scales. *Why:* the supercriticality behind the open problem.
**P8** [connect · estimate · tags: APPROXIMATE] @beat-7 — With velocity increments $\delta u\sim\ell^\alpha$ at scale $\ell$, estimate the energy flux $\sim(\delta u)^3/\ell$ and find the exponent above which it vanishes as $\ell\to0$. *Why:* the heuristic behind Onsager's $1/3$.

## Leaves the reader with
- Terms: dispersive estimate; Strichartz estimate, admissible pair; Duhamel formula; critical regularity; well-posedness, blow-up alternative, scattering; virial and Morawetz identities; vorticity, Biot-Savart law; Leray weak solution; Prodi-Serrin and Beale-Kato-Majda criteria; Onsager's conjecture; convex integration.
- Notation: $e^{it\Delta}$, $L^q_tL^r_x$, $s_c$, $\dot H^s$, $\omega=\operatorname{curl}u$.
- Results: dispersive decay (explicit kernel). Strichartz ($TT^*$ plus decay). Local well-posedness (contraction in Strichartz space). Glassey blow-up (variance is concave). Two-dimensional Euler regularity (vorticity transported). Leray existence (Galerkin plus compactness). Beale-Kato-Majda (log-Sobolev closes the estimate). Onsager positive direction (commutator, L2).

## Removal test
D-AP loses the dispersive and fluid halves of its frontier. D-MP loses nonlinear Schrödinger and the Euler equations. D-AM loses the mathematical theory under fluid modeling; D-DS loses the infinite-dimensional dynamics of fluids.

## Builder notes
Tao's CBMS book chapters 2 and 3 for beats 1 to 4; Cazenave for NLS details; Majda-Bertozzi for beats 5 and 6; Robinson-Rodrigo-Sadowski for Leray theory; the De Lellis-Székelyhidi survey for beat 7. At build time check the current state of the Onsager and Navier-Stokes non-uniqueness literature (Isett, Ann. of Math. 2018; Buckmaster-Vicol) and of computer-assisted blow-up results for Euler with boundary.

---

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

---

---
id: S26
title: 'Spectral theory and microlocal analysis'
kind: shared
hours: 24
requires: [T09.04, T09.08]
destinations: [D-SP, D-FA, D-AP, D-MP, D-DG, D-CA]
moves_used: [SPLIT, EXTREMIZE, LOCALIZE, APPROXIMATE, LINEARIZE, TRANSFER]
cast: [oscillator, string-drum-rod, delta-and-bump, function-spaces]
sources: ['M. Reed and B. Simon, Methods of Modern Mathematical Physics, vols. I-IV, Academic Press, 1972-1979', 'G. Teschl, Mathematical Methods in Quantum Mechanics, 2nd ed., Graduate Studies in Mathematics 157, AMS, 2014', 'P. D. Hislop and I. M. Sigal, Introduction to Spectral Theory, Applied Mathematical Sciences 113, Springer, 1996', 'M. Zworski, Semiclassical Analysis, Graduate Studies in Mathematics 138, AMS, 2012', 'A. Grigis and J. Sjostrand, Microlocal Analysis for Differential Operators, LMS Lecture Note Series 196, Cambridge University Press, 1994', 'L. Hormander, The Analysis of Linear Partial Differential Operators I and III, Springer, 1983 and 1985']
---
# S26 Spectral theory and microlocal analysis

## Purpose
The reader can set up a differential operator as a self-adjoint operator, locate its spectrum, count its eigenvalues, and analyze it locally in position and frequency at once. Afterwards they can read papers on Schrödinger operators, spectral geometry, scattering and semiclassical analysis.

## Reader arrives knowing
- The spectral theorem for bounded self-adjoint operators, functional calculus; unbounded, closed, symmetric and self-adjoint operators defined; Stone's theorem (L2); the quantum oscillator (T09.04).
- Compact operators and Fredholm theory (T09.03).
- Sobolev spaces, weak solutions, elliptic regularity by difference quotients (T09.07, T09.08).
- Stationary phase (T09.14); the Fourier transform and distributions (T06.07).

## Narrative arc
- Hook: $-i\,d/dx$ on $[0,1]$ looks self-adjoint, yet it has no real spectrum theory until a boundary condition is chosen, and each choice gives a different spectrum.
- Turn: quadratic forms choose the extension, min-max reads off eigenvalues, and Dirichlet-Neumann bracketing proves Weyl's law: eigenvalue counts see only volume.
- Payoff: pseudodifferential operators make "locally in phase space" precise, so singularities and high-energy eigenfunctions follow the classical flow.

## Beats
1. [NEW] Unbounded self-adjoint operators: adjoints, deficiency indices and von Neumann's extension theory (L2), essential self-adjointness, Kato-Rellich. Spectral theorem in multiplication form proved. Kernel: apply the bounded theorem to the resolvent $(A+i)^{-1}$, a normal operator, and transport back.
2. [NEW] Quadratic forms: closed semibounded forms correspond to self-adjoint operators; Friedrichs extension; Dirichlet and Neumann Laplacians as the forms on $H^1_0$ and $H^1$; KLMN (L1).
3. [MOVE:EXTREMIZE] Min-max principle; Dirichlet-Neumann bracketing; Weyl's law $N(\lambda)\sim(2\pi)^{-n}\omega_n|\Omega|\lambda^{n/2}$ proved. Kernel: cubes are explicit; inner cubes undercount and outer cubes overcount by min-max.
4. [NEW] Schrödinger operators $-\Delta+V$: Weyl's criterion; essential spectrum stable under relatively compact perturbations; hydrogen bound states (L2); HVZ and Cwikel-Lieb-Rozenblum (L1). Analytic perturbation theory and the Rayleigh-Schrödinger series (L2).
5. [NEW] Scattering (L2): wave operators, existence by Cook's method, asymptotic completeness stated; absolutely continuous, singular continuous and point spectrum; RAGE theorem (L1).
6. [MOVE:LOCALIZE] Pseudodifferential operators: symbol classes $S^m$, quantization, composition and adjoint by asymptotic expansion (L2, from stationary phase), Calderón-Vaillancourt stated; elliptic parametrix and elliptic regularity. Kernel: invert the principal symbol, correct order by order, sum asymptotically.
7. [NEW] Wavefront sets: definition by localized Fourier decay; microlocal elliptic regularity; propagation of singularities for real principal type operators (L2). Kernel: a positive commutator with an escape function along a bicharacteristic.
8. [MOVE:TRANSFER] Semiclassical analysis (L2): $h$-quantization; the dictionary between classical and quantum (symbols and operators, flows and propagators); Egorov's theorem; Weyl's law with $h$; quasimodes; quantum ergodicity stated (L1).

## Problems
**P1** [discover · classify · tags: EXTREMIZE] @beat-1 — For $T=-i\,d/dx$ on $C_c^\infty(0,1)$, compute $T^*$, show the deficiency indices are $(1,1)$, and find all self-adjoint extensions: $\psi(1)=e^{i\theta}\psi(0)$. Compute each spectrum. *Why:* boundary conditions are choices of extension.
**P2** [wield · prove · tags: EXTREMIZE] @beat-2 — On $[0,\pi]$ compute the Dirichlet and Neumann eigenvalues from their forms, and prove $\mu_k\le\lambda_k$ by min-max. *Why:* the inequality that drives bracketing.
**P3** [forge · prove · tags: EXTREMIZE, BOUND] @beat-3 — Prove Weyl's law for a rectangle by counting lattice points in a quarter ellipse, then for a general bounded planar domain by bracketing with squares. *Why:* the reader proves Weyl's law.
**P4** [wield · prove · tags: APPROXIMATE] @beat-4 — Build approximate eigenfunctions $R^{-n/2}e^{2\pi ix\cdot\xi}\chi(x/R)$ to show the spectrum of $-\Delta$ on $\mathbb{R}^n$ is $[0,\infty)$. *Why:* Weyl's criterion in use.
**P5** [wield · compute · tags: SPLIT] @beat-4 — Show $\psi=e^{-|x|}$ satisfies $-\Delta\psi-\frac{2}{|x|}\psi=-\psi$ on $\mathbb{R}^3$. Why is $-1$ the bottom of the spectrum? *Why:* the hydrogen ground state; a bound state below the essential spectrum.
**P6** [forge · construct · tags: LOCALIZE] @beat-6 — For $P=-\sum a_{ij}(x)\partial_i\partial_j$ elliptic with smooth coefficients, build $Q$ with symbol $\chi(\xi)/(a_{ij}\xi_i\xi_j)$ and show $PQ-I$ has order $-1$; iterate to a parametrix. *Why:* the construction behind elliptic regularity.
**P7** [wield · compute · tags: LOCALIZE] @beat-7 — Compute the wavefront sets of $\delta_0$ and of $\mathbf 1_{\{x_1>0\}}$ in $\mathbb{R}^n$. *Why:* singularities have directions.
**P8** [connect · compute · tags: TRANSFER] @beat-8 — For $-h^2\partial_x^2+x^2$, eigenvalues are $h(2k+1)$. Count those $\le E$ and compare with the phase-space area of $\{\xi^2+x^2\le E\}$ divided by $2\pi h$. *Why:* semiclassical Weyl law checked on the cast's oscillator.

## Leaves the reader with
- Terms: deficiency indices; essential self-adjointness; closed form, Friedrichs extension; min-max; bracketing; essential and discrete spectrum; Weyl sequence; wave operator; symbol, principal symbol, pseudodifferential operator, parametrix; wavefront set; bicharacteristic; semiclassical quantization; quasimode.
- Notation: $D(A)$, $n_\pm$, $N(\lambda)$, $\sigma_{\rm ess}$, $\sigma_{\rm disc}$, $\Omega_\pm$, $S^m$, $\operatorname{Op}(a)$, $\operatorname{Op}_h(a)$, $\operatorname{WF}(u)$.
- Results: spectral theorem for unbounded operators (resolvent is normal). Form representation theorem. Min-max. Weyl's law (bracketing by cubes). Weyl's criterion and stability of essential spectrum. Elliptic parametrix (invert the symbol). Propagation of singularities and Egorov (positive commutator; symbols follow the flow) (L2). Quantum ergodicity (L1).

## Removal test
D-SP loses its foundation. D-AP loses microlocal methods for wave equations. D-MP loses the mathematics of Schrödinger operators; D-DG loses spectral geometry and Weyl's law; D-FA loses unbounded operator theory; D-CA loses pseudodifferential operators.

## Builder notes
Teschl (free online) for beats 1 to 5, with Reed-Simon IV section XIII.15 for bracketing; Hislop-Sigal for scattering; Grigis-Sjöstrand for beats 6 and 7; Zworski chapters 4, 11 and 15 for beat 8. Pitfall: Zworski uses $e^{ix\xi/h}$ without $2\pi$; state the convention change from the trunk's Fourier normalization explicitly.

---

---
id: S27
title: 'Stochastic analysis'
kind: shared
hours: 24
requires: [T06.12, T06.10]
destinations: [D-PR, D-AP, D-MP, D-ST, D-OC, D-ML, D-DS, D-AM]
moves_used: [DENSIFY, LOCALIZE, TRANSLATE, FIX, APPROXIMATE]
cast: [random-walk, gaussian-bell, string-drum-rod]
sources: ['I. Karatzas and S. E. Shreve, Brownian Motion and Stochastic Calculus, 2nd ed., Graduate Texts in Mathematics 113, Springer, 1991', 'D. Revuz and M. Yor, Continuous Martingales and Brownian Motion, 3rd ed., Grundlehren 293, Springer, 1999', 'J.-F. Le Gall, Brownian Motion, Martingales, and Stochastic Calculus, Graduate Texts in Mathematics 274, Springer, 2016', 'B. Oksendal, Stochastic Differential Equations, 6th ed., Springer, 2003', 'P. K. Friz and M. Hairer, A Course on Rough Paths, 2nd ed., Universitext, Springer, 2020', 'D. Nualart, The Malliavin Calculus and Related Topics, 2nd ed., Springer, 2006']
---
# S27 Stochastic analysis

## Purpose
The reader can integrate against any continuous semimartingale, change measure, solve stochastic differential equations and pass between diffusions and second-order PDE. Afterwards they can read papers in diffusion theory, stochastic control and filtering, mathematical finance, diffusion models in machine learning, and the entrances to SPDE.

## Reader arrives knowing
- Brownian motion, quadratic variation, the Itô integral for Brownian motion, Itô's formula, SDE existence (L2) (T06.12).
- Discrete martingales, stopping times, optional stopping, Doob's inequalities, uniform integrability (T06.10).
- Markov chains, generators $Q$ and $P_t=e^{tQ}$ (T06.11); $C_0$ semigroups and generators (T09.08).
- The heat equation and its kernel (T09.05).

## Narrative arc
- Hook: Brownian motion and $\int B\,dB$ are not enough: in filtering, finance and physics one integrates against other noises and changes the probability measure in mid-problem.
- Turn: localization by stopping times reduces every continuous local martingale to a bounded one, and one isometry builds the integral; Lévy and Dambis-Dubins-Schwarz show every such martingale is a time-changed Brownian motion.
- Payoff: SDEs as fixed points, diffusions as the probabilistic face of elliptic and parabolic operators, and Feynman-Kac as the dictionary.

## Beats
1. [MOVE:LOCALIZE] Continuous-time martingales: regularization, optional stopping; local martingales and localizing sequences; quadratic variation $\langle M\rangle$ (existence L2); Burkholder-Davis-Gundy (L2); semimartingales.
2. [MOVE:DENSIFY] Stochastic integration in full: simple predictable integrands, the isometry $\mathbb E[(\int H\,dM)^2]=\mathbb E\int H^2\,d\langle M\rangle$, extension by density, localization to locally bounded predictable integrands. Kernel: isometry on simple integrands, extend, then stop.
3. [NEW] Itô's formula for continuous semimartingales in several dimensions; product rule; Stratonovich integral and the conversion rule. Lévy's characterization proved; Dambis-Dubins-Schwarz (L2). Kernel: $\exp(i\theta M_t+\theta^2t/2)$ is a martingale.
4. [MOVE:TRANSLATE] Girsanov: under $d\mathbb Q=\mathcal E(\int\theta\,dB)_T\,d\mathbb P$, $B-\int\theta\,dt$ is Brownian; Novikov's condition (L2); Cameron-Martin. Uses: removing drift, likelihoods for diffusions, risk-neutral pricing (L1).
5. [MOVE:FIX] Stochastic differential equations: strong existence and uniqueness under Lipschitz coefficients by Picard iteration; weak solutions; Tanaka's example; Yamada-Watanabe (L2); the Stroock-Varadhan martingale problem (L2).
6. [RETURN:heat] Markov processes and generators: Feller semigroups, Hille-Yosida stated, generator $\frac12a_{ij}\partial_{ij}+b_i\partial_i$; Kolmogorov backward and forward (Fokker-Planck) equations; Feynman-Kac proved; Dirichlet problem by exit points.
7. [NEW] Local time (L2): Tanaka's formula, occupation density, Lévy's identity in law between $|B|$ and $\sup B-B$.
8. [NEW] Beyond (L1): Malliavin derivative and integration by parts on Wiener space, with Hörmander's hypoellipticity as application; rough paths (Lyons): why the iterated integral must be supplied as data; stochastic PDE: the stochastic heat equation, KPZ, regularity structures (Hairer).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-2 — Prove the isometry for simple predictable integrands against a continuous square-integrable martingale, and extend $\int H\,dM$ to all predictable $H$ with $\mathbb E\int H^2\,d\langle M\rangle<\infty$. *Why:* the reader builds the integral.
**P2** [probe · counterexample · tags: LOCALIZE] @beat-1 — For Brownian motion $B$ in $\mathbb{R}^3$ started at $x\ne0$, show $1/|B_t|$ is a local martingale with $\mathbb E[1/|B_t|]\to0$, hence not a martingale. *Why:* localization is not a formality.
**P3** [wield · prove · tags: TRANSLATE] @beat-3 — Prove Lévy's characterization: a continuous local martingale with $M_0=0$ and $\langle M\rangle_t=t$ is Brownian motion. *Why:* the theorem behind every time change.
**P4** [wield · compute · tags: TRANSLATE] @beat-4 — Use Girsanov and the reflection principle to find the density of the first time $B_t+\mu t$ hits $a>0$: $\frac{a}{\sqrt{2\pi t^3}}e^{-(a-\mu t)^2/2t}$. *Why:* change of measure turns a drifted problem into a solved one.
**P5** [probe · counterexample · tags: FIX] @beat-5 — For $dX=\operatorname{sgn}(X)\,dB$, $X_0=0$, show a weak solution exists and pathwise uniqueness fails. *Why:* weak and strong solutions differ.
**P6** [forge · prove · tags: TRANSLATE] @beat-6 — For bounded continuous $V$ and $f$, assuming $u$ smooth and bounded on $[0,T]\times\mathbb{R}^n$ solves $u_t=\frac12\Delta u+Vu$, $u(0)=f$, apply Itô to $u(T-s,B_s)e^{\int_0^sV(B_r)dr}$ to prove Feynman-Kac. *Why:* the PDE-probability dictionary.
**P7** [wield · compute · tags: APPROXIMATE] @beat-7 — From Tanaka's formula $|B_t|=\int_0^t\operatorname{sgn}(B_s)\,dB_s+L_t$, compute $\mathbb E[L_t]=\sqrt{2t/\pi}$. *Why:* local time made concrete.
**P8** [connect · explain · tags: APPROXIMATE] @beat-8 — Compute the limits of left-point and midpoint Riemann sums for $\int_0^tB\,dB$ and explain why no pathwise Stieltjes integral exists. *Why:* the gap that rough paths fill.

## Leaves the reader with
- Terms: local martingale, localizing sequence, semimartingale, quadratic covariation; predictable integrand; Stratonovich integral; exponential martingale; Girsanov transform; strong and weak solution; pathwise uniqueness; martingale problem; Feller semigroup, generator; Fokker-Planck equation; local time.
- Notation: $\langle M\rangle$, $\langle M,N\rangle$, $\int H\,dM$, $\circ\,dB$, $\mathcal E(M)$, $L_t^a$, $\mathcal L$.
- Results: stochastic integral (isometry, density, localization). Itô's formula. Lévy characterization (complex exponential martingale). Girsanov. Strong solutions (Picard in $L^2$). Feynman-Kac (Itô on a weighted solution). BDG, Yamada-Watanabe, Tanaka (L2); Malliavin, rough paths, regularity structures (L1).

## Removal test
D-PR loses continuous-time stochastic processes. D-ST and D-ML lose diffusion limits, Langevin sampling and the mathematics of diffusion generative models. D-OC loses stochastic control; D-AP, D-MP and D-AM lose probabilistic representations of PDE; D-DS loses random dynamical systems.

## Builder notes
Le Gall's book is the closest fit for beats 1 to 6; Karatzas-Shreve or Revuz-Yor for details and local time; Øksendal for applied examples; Friz-Hairer chapter 1 and Nualart chapter 1 for beat 8. T06.10 is added to `requires` because the discrete martingale theory is used throughout.

---

---
id: S28
title: 'Statistical mechanics and random structures'
kind: shared
hours: 24
requires: [T06.11, T06.12, T11.04]
destinations: [D-PR, D-MP, D-CO, D-ML]
moves_used: [BOUND, RANDOMIZE, DOUBLE-COUNT, COMPACTIFY, TRANSLATE]
cast: [graphs, random-walk, gaussian-bell, fibonacci-catalan]
sources: ['S. Friedli and Y. Velenik, Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction, Cambridge University Press, 2017', 'G. Grimmett, Percolation, 2nd ed., Grundlehren 321, Springer, 1999', 'G. Grimmett, Probability on Graphs, 2nd ed., Cambridge University Press, 2018', 'G. W. Anderson, A. Guionnet and O. Zeitouni, An Introduction to Random Matrices, Cambridge University Press, 2010', 'S. Janson, T. Luczak and A. Rucinski, Random Graphs, Wiley, 2000', 'G. F. Lawler, Conformally Invariant Processes in the Plane, Mathematical Surveys and Monographs 114, AMS, 2005', 'H. Duminil-Copin and V. Tassion, A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model, Comm. Math. Phys. 343 (2016), 725-745']
---
# S28 Statistical mechanics and random structures

## Purpose
The reader can define and analyze the basic models of statistical mechanics and random geometry: Gibbs measures, the Ising model, percolation, random graphs and random matrices, and can say what phase transitions and universality mean. Afterwards they can read papers in probability, mathematical physics and probabilistic combinatorics.

## Reader arrives knowing
- Markov chains, stationary laws, Glauber and Metropolis dynamics, the Ising model named (T06.11).
- Brownian motion and Gaussian processes (T06.12).
- Random graphs $G(n,p)$, thresholds, the giant component (L2), second moment, Azuma (T11.04).
- Branching processes and extinction probability as a fixed point (T06.10).

## Narrative arc
- Hook: magnetize iron, heat it, and above a temperature the magnetism vanishes. A sum of $e^{-\beta H}$ over finitely many configurations is analytic in $\beta$; where can a sharp transition come from?
- Turn: only in infinite volume. Several limiting measures can share the same local rule, and a contour count (Peierls) proves this happens at low temperature.
- Payoff: the same counting runs percolation, the random-cluster model ties the two together, and at criticality appear universal objects: semicircle and Tracy-Widom laws, SLE curves.

## Beats
1. [MOVE:COMPACTIFY] Gibbs measures: finite-volume measures with boundary conditions; the DLR conditions; infinite-volume limits by compactness; phase transition as non-uniqueness. Free energy exists by subadditivity (L2). One-dimensional Ising has no transition (transfer matrix).
2. [MOVE:BOUND] Peierls' argument: in $\mathbb{Z}^2$ at large $\beta$, plus and minus boundary conditions give different limits. Kernel: a minus spin at the origin needs a contour around it; contours of length $n$ cost $e^{-2\beta n}$ and number at most exponentially in $n$.
3. [NEW] Correlation inequalities: FKG (proved via Holley's coupling), GKS (L2); monotonicity in $\beta$, existence of $\beta_c$; uniqueness at high temperature (Dobrushin's condition, L2).
4. [NEW] Percolation on $\mathbb{Z}^d$: $0<p_c<1$; Harris-Kesten $p_c=1/2$ for bond percolation on $\mathbb{Z}^2$ (proof outline, RSW stated); uniqueness of the infinite cluster (Burton-Keane, proved); sharpness of the transition by Duminil-Copin and Tassion (L2).
5. [MOVE:TRANSLATE] The random-cluster representation: Edwards-Sokal coupling of Ising and Potts with FK percolation; spin correlations as connection probabilities.
6. [RETURN:graphs] Random graphs in depth: the phase transition of $G(n,c/n)$ by exploration and branching comparison; giant fraction solving $1-\rho=e^{-c\rho}$; the critical window, components of order $n^{2/3}$ (L2).
7. [MOVE:DOUBLE-COUNT] Random matrices (L2): Wigner's semicircle law by moments, counted by trees; GOE and GUE, the GUE eigenvalue density, determinantal structure (L1); Tracy-Widom law for the top eigenvalue stated; universality named.
8. [NEW] Conformal invariance (L1-L2): Cardy's formula and Smirnov's theorem for critical site percolation on the triangular lattice stated; Loewner evolution and SLE$_\kappa$ defined. KPZ universality (L1): fluctuations of order $t^{1/3}$ with Tracy-Widom limits. Spin glasses (L1): the Sherrington-Kirkpatrick model and the Parisi formula (Talagrand).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-2 — Show there are at most $4n\,3^{n-1}$ dual contours of length $n$ around the origin, and deduce $\mathbb P^+_\beta(\sigma_0=-1)<1/2$ for large $\beta$, uniformly in the box. *Why:* the reader proves a phase transition.
**P2** [wield · compute · tags: SPLIT] @beat-1 — Compute the free energy of the one-dimensional Ising model by its $2\times2$ transfer matrix and show the zero-field magnetization vanishes for every $\beta$. *Why:* dimension one has no transition.
**P3** [wield · prove · tags: BOUND] @beat-4 — For bond percolation on $\mathbb{Z}^2$ prove $1/3\le p_c\le2/3$: count self-avoiding paths for the lower bound and dual circuits for the upper. *Why:* Peierls again, now for percolation.
**P4** [forge · prove · tags: DOUBLE-COUNT] @beat-4 — Prove Burton-Keane: a trifurcation-counting argument in a box rules out infinitely many infinite clusters. *Why:* a celebrated short counting proof.
**P5** [connect · compute · tags: TRANSLATE] @beat-5 — Using Edwards-Sokal show $\langle\sigma_x\sigma_y\rangle_\beta=\phi_{p,2}(x\leftrightarrow y)$ with $p=1-e^{-2\beta}$. *Why:* spins become connections.
**P6** [wield · compute · tags: RANDOMIZE] @beat-6 — Justify $1-\rho=e^{-c\rho}$ by the Poisson branching approximation and solve it numerically for $c=2$ ($\rho\approx0.797$). *Why:* the giant component from extinction probabilities.
**P7** [forge · prove · tags: DOUBLE-COUNT] @beat-7 — Show $\mathbb E\,\frac1n\operatorname{tr}(W/\sqrt n)^{2k}\to C_k$, the Catalan number, for Wigner matrices, by counting closed walks whose shape is a tree. *Why:* the semicircle law by the method of moments.
**P8** [wield · compute · tags: APPROXIMATE] @beat-8 — Solve the Loewner equation $\partial_tg_t=2/(g_t-W_t)$ with $W\equiv0$ and identify the growing hull. *Why:* the simplest Loewner chain, before random driving.

## Leaves the reader with
- Terms: Gibbs measure, DLR condition, boundary condition, phase transition; contour; FKG and GKS inequalities; critical temperature; percolation, $p_c$, infinite cluster; random-cluster model; giant component, critical window; Wigner matrix, GOE, GUE, semicircle law, Tracy-Widom law; Loewner chain, SLE; KPZ class; Parisi formula.
- Notation: $\mu_{\Lambda,\beta}^{\pm}$, $\beta_c$, $p_c$, $\theta(p)$, $\phi_{p,q}$, $x\leftrightarrow y$, $\rho(c)$, $\mathrm{SLE}_\kappa$.
- Results: Peierls (contours cost more than they count). FKG (monotone coupling). Percolation bounds and Burton-Keane (path counting; trifurcations). Edwards-Sokal (joint measure). Semicircle by moments (trees and Catalan numbers). Harris-Kesten, sharpness, critical random graph (L2); Smirnov, Tracy-Widom, Parisi (L1).

## Removal test
D-PR loses its classical models and the route to random matrices, SLE and KPZ. D-MP loses rigorous statistical mechanics. D-CO loses random graphs and percolation methods; D-ML loses the spin-glass and random-matrix ideas used for high-dimensional learning.

## Builder notes
Friedli-Velenik chapters 3 and 4 for beats 1 to 3; Grimmett's Probability on Graphs for 4 and 5, with the Duminil-Copin-Tassion paper for sharpness; Janson-Łuczak-Ruciński chapter 5 for 6; Anderson-Guionnet-Zeitouni chapter 2 for 7; Lawler chapter 4 for SLE. `requires` adds T11.04 for random graphs. At build time check current surveys on KPZ and on the 2D Ising and percolation scaling limits.

---

---
id: S29
title: 'High-dimensional probability and learning theory'
kind: shared
hours: 22
requires: [T06.14, T06.10]
destinations: [D-ST, D-ML, D-PR, D-IT, D-CS, D-NA, D-FA]
moves_used: [BOUND, RANDOMIZE, COMPACTIFY, APPROXIMATE, INDUCT, DUALIZE]
cast: [gaussian-bell, sphere, random-walk]
sources: ['R. Vershynin, High-Dimensional Probability: An Introduction with Applications in Data Science, Cambridge University Press, 2018', 'M. J. Wainwright, High-Dimensional Statistics: A Non-Asymptotic Viewpoint, Cambridge University Press, 2019', 'S. Boucheron, G. Lugosi and P. Massart, Concentration Inequalities: A Nonasymptotic Theory of Independence, Oxford University Press, 2013', 'S. Shalev-Shwartz and S. Ben-David, Understanding Machine Learning: From Theory to Algorithms, Cambridge University Press, 2014', 'A. B. Tsybakov, Introduction to Nonparametric Estimation, Springer, 2009', 'S. Foucart and H. Rauhut, A Mathematical Introduction to Compressive Sensing, Birkhauser, 2013']
---
# S29 High-dimensional probability and learning theory

## Purpose
The reader can prove non-asymptotic bounds: tail bounds for sums and Lipschitz functions, norms of random matrices, suprema of random processes, generalization bounds and minimax lower bounds. Afterwards they can read papers in high-dimensional statistics, learning theory, compressed sensing and randomized algorithms.

## Reader arrives knowing
- Hoeffding and Azuma-Hoeffding, martingale methods (T06.10); Chernoff bounds, characteristic functions (T06.09).
- Estimation, risk, minimax and Bayes rules, Glivenko-Cantelli (L2) (T06.14).
- Probabilistic method and union bounds (T11.04).
- Singular values and operator norms (T03.07, T09.11).

## Narrative arc
- Hook: in $\mathbb{R}^n$ with $n$ large, almost all of a Gaussian's mass lies in a thin shell of radius $\sqrt n$, and two random vectors are almost orthogonal. Classical limit theorems say nothing about a fixed large $n$.
- Turn: concentration of measure gives explicit tails, nets turn infinitely many directions into finitely many, and chaining refines nets scale by scale.
- Payoff: a theory that predicts how many samples a learning algorithm needs, and matching lower bounds that say no algorithm can do better.

## Beats
1. [MOVE:BOUND] Sub-Gaussian and sub-exponential variables: equivalent definitions, $\psi_2$ and $\psi_1$ norms; Hoeffding and Bernstein; the maximum of $N$ sub-Gaussians is of order $\sqrt{\log N}$.
2. [RETURN:isoperimetric] Concentration of Lipschitz functions: Gaussian concentration (proof by Gaussian interpolation, L3; via log-Sobolev and Herbst, L2); Lévy on the sphere and its source in spherical isoperimetry (L2); bounded differences (McDiarmid) from Azuma.
3. [MOVE:COMPACTIFY] Nets: covering numbers of the sphere by volume; operator norm of an $m\times n$ sub-Gaussian matrix is at most $C(\sqrt m+\sqrt n)$ with high probability; covariance estimation; the Johnson-Lindenstrauss lemma.
4. [MOVE:APPROXIMATE] Chaining: Dudley's entropy integral proved; Sudakov minoration (L2); generic chaining and Talagrand's majorizing-measure theorem stated (L1). Kernel: approximate each point by a chain of nets at scales $2^{-k}$ and union-bound each link.
5. [MOVE:INDUCT] Uniform laws: VC dimension and the Sauer-Shelah lemma; symmetrization and Rademacher complexity; uniform law of large numbers; generalization bounds for empirical risk minimization; Glivenko-Cantelli with rate (DKW, L1).
6. [MOVE:DUALIZE] Minimax lower bounds: Le Cam's two-point method, Fano's inequality with KL divergence, Assouad (L1). Example: estimating a Gaussian mean in $\mathbb{R}^d$ from $n$ samples has minimax risk of order $d/n$.
7. [NEW] Sparse recovery: $\ell^1$ minimization; null space and restricted isometry properties; Gaussian matrices satisfy RIP with $m\gtrsim s\log(n/s)$ rows (nets plus union bound); the Lasso rate stated (L2).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show $\mathbb E\max_{i\le N}g_i\le\sqrt{2\log N}$ for standard Gaussians (not necessarily independent), by Jensen on $e^{\lambda\max g_i}$. *Why:* the first maximal inequality, used in every later beat.
**P2** [wield · prove · tags: BOUND] @beat-2 — For $g$ standard Gaussian in $\mathbb{R}^n$, use Lipschitz concentration to show $|\,\|g\|-\sqrt n\,|$ is sub-Gaussian with constant independent of $n$. *Why:* the thin-shell phenomenon proved.
**P3** [forge · prove · tags: RANDOMIZE] @beat-3 — Prove Johnson-Lindenstrauss: a scaled Gaussian map to $k\ge C\varepsilon^{-2}\log N$ dimensions preserves all pairwise distances among $N$ points within factor $1\pm\varepsilon$, with high probability. *Why:* dimension reduction from concentration plus a union bound.
**P4** [wield · prove · tags: COMPACTIFY] @beat-3 — Show the unit sphere in $\mathbb{R}^n$ has an $\varepsilon$-net of size at most $(1+2/\varepsilon)^n$, and $\|A\|\le2\max_{x\in\mathcal N}\|Ax\|$ for a $\frac12$-net $\mathcal N$. *Why:* the net argument in two lines.
**P5** [forge · prove · tags: INDUCT] @beat-5 — Prove Sauer-Shelah: a class of VC dimension $d$ cuts at most $\sum_{i\le d}\binom ni$ subsets from $n$ points. *Why:* the combinatorial heart of uniform laws.
**P6** [wield · compute · tags: RANDOMIZE] @beat-5 — Find the VC dimension of intervals in $\mathbb{R}$, half-planes in $\mathbb{R}^2$, and axis-parallel rectangles in $\mathbb{R}^2$. *Why:* calibrates the definition.
**P7** [wield · prove · tags: DUALIZE] @beat-6 — By Le Cam's two-point method, show any estimator of the mean of $N(\theta,1)$ from $n$ samples has worst-case expected error at least $c/\sqrt n$. *Why:* the simplest lower bound, matching the sample mean.
**P8** [forge · prove · tags: EXTREMIZE] @beat-7 — Prove that $\ell^1$ minimization recovers every $s$-sparse $x$ from $Ax$ exactly when $A$ has the null space property of order $s$. *Why:* the exact condition behind compressed sensing.

## Leaves the reader with
- Terms: sub-Gaussian, sub-exponential, $\psi_2$ norm; concentration of measure; $\varepsilon$-net, covering number; Gaussian width; chaining, entropy integral; VC dimension, shattering, growth function; Rademacher complexity; generalization gap; minimax lower bound, KL divergence, Fano method; restricted isometry and null space properties.
- Notation: $\|X\|_{\psi_2}$, $N(T,d,\varepsilon)$, $\mathcal R_n(\mathcal F)$, $\operatorname{VC}(\mathcal F)$, $D(P\|Q)$, $\delta_s$.
- Results: Hoeffding and Bernstein (moment generating function). Gaussian concentration (interpolation). Random matrix norm (net plus union bound). Johnson-Lindenstrauss. Dudley (chaining). Sauer-Shelah (induction on a point). Symmetrization bound. Le Cam and Fano (testing is easier than estimating). Null space property. Talagrand's theorem (L1).

## Removal test
D-ST and D-ML lose the non-asymptotic language their papers are written in. D-PR loses concentration of measure; D-IT loses Fano and KL methods; D-CS loses random projections and sampling bounds; D-NA loses randomized linear algebra; D-FA loses the probabilistic side of Banach-space geometry.

## Builder notes
Vershynin chapters 2 to 5 and 8 are the backbone; Wainwright chapter 15 for lower bounds, Tsybakov chapter 2 for Le Cam and Fano; Shalev-Shwartz and Ben-David chapters 6 and 26 for VC and Rademacher; Foucart-Rauhut chapters 4 and 9 for sparse recovery. T06.10 is added to `requires` for Azuma and martingale differences.

---

---
id: S30
title: 'Convex optimization and first-order methods'
kind: shared
hours: 20
requires: [T09.13]
destinations: [D-OC, D-ML, D-ST, D-NA, D-IT, D-CS, D-AM]
moves_used: [DUALIZE, BOUND, FIX, RANDOMIZE, COMPUTE, LINEARIZE]
cast: [matrices-2x2, function-spaces, geometric-series]
sources: ['Y. Nesterov, Lectures on Convex Optimization, 2nd ed., Springer Optimization and Its Applications 137, Springer, 2018', 'A. Beck, First-Order Methods in Optimization, MOS-SIAM Series on Optimization 25, SIAM, 2017', 'S. Bubeck, Convex Optimization: Algorithms and Complexity, Foundations and Trends in Machine Learning 8 (2015), 231-357, arXiv:1405.4980', 'S. Boyd and L. Vandenberghe, Convex Optimization, Cambridge University Press, 2004', 'R. T. Rockafellar, Convex Analysis, Princeton University Press, 1970', 'E. Hazan, Introduction to Online Convex Optimization, Foundations and Trends in Optimization 2 (2016), 157-325']
---
# S30 Convex optimization and first-order methods

## Purpose
The reader can choose and analyze an algorithm for a convex problem: derive its dual, prove its convergence rate, know the matching lower bound, and handle nonsmooth, stochastic and online settings. Afterwards they can read papers in optimization theory, learning algorithms and signal processing.

## Reader arrives knowing
- Convex sets and functions, separation, Lagrange and KKT conditions, strong duality under Slater, conjugates and the biconjugate theorem, subdifferentials, gradient descent rates by the descent lemma, the barrier method and central path (T09.13).
- Fenchel duality and weak-* compactness (T09.02).
- Conditioning and conjugate gradient (T09.11).

## Narrative arc
- Hook: gradient descent on a smooth convex function gets within $\varepsilon$ in $O(1/\varepsilon)$ steps. Is that the best any method using gradients can do?
- Turn: no. A hard quadratic shows $\Omega(1/\sqrt\varepsilon)$ is necessary, and Nesterov's momentum attains it. Rates and lower bounds become a single subject: oracle complexity.
- Payoff: proximal splitting for nonsmooth structure, stochastic and mirror methods for data and for games, interior-point methods for high accuracy, each with a proved rate.

## Beats
1. [MOVE:DUALIZE] Subdifferential calculus (sum and linear-composition rules under qualification); conjugates of norms, indicators, log-sum-exp and negative entropy; Fenchel-Rockafellar duality proved; Moreau envelope, proximal map and Moreau's decomposition.
2. [MOVE:BOUND] Rates: gradient descent $O(LR^2/k)$ for $L$-smooth convex, linear rate $(1-\mu/L)^k$ for strongly convex; condition number; Polyak-Łojasiewicz (L2); subgradient method $O(1/\sqrt k)$ for Lipschitz nonsmooth functions.
3. [NEW] Lower bounds and acceleration: the black-box oracle model; Nesterov's tridiagonal quadratic gives $\Omega(LR^2/k^2)$ for $k<n/2$; accelerated gradient attains $O(LR^2/k^2)$, proved by a Lyapunov function; link to conjugate gradient and Chebyshev polynomials (L2).
4. [MOVE:FIX] Proximal gradient (ISTA, FISTA) for $f+g$; Douglas-Rachford splitting and ADMM as Douglas-Rachford on the dual (L2); monotone operators and averaged iterations (Krasnosel'skii-Mann, L2). Kernel: minimizers are fixed points of a firmly nonexpansive map.
5. [MOVE:RANDOMIZE] Stochastic gradient methods: $O(1/\sqrt k)$ for convex and $O(1/k)$ for strongly convex with decreasing steps; minibatches; variance reduction (L1).
6. [NEW] Mirror descent and online learning (L2): Bregman divergences; entropic mirror descent is multiplicative weights; regret $O(\sqrt{T\log n})$ on the simplex and $O(\sqrt T)$ for online gradient descent; online-to-batch conversion; zero-sum games by no-regret dynamics.
7. [MOVE:COMPUTE] Interior-point theory: self-concordant functions and barriers; affine invariance and the quadratic convergence region of Newton's method; path following in $O(\sqrt\nu\log(1/\varepsilon))$ Newton steps (proof outline); linear and semidefinite programs as instances.
8. [NEW] Nonconvex landscapes (L1): strict saddles; gradient descent from random initialization avoids strict saddles almost surely; benign landscapes for principal components and low-rank recovery.

## Problems
**P1** [wield · compute · tags: DUALIZE] @beat-1 — Compute the conjugates of $\frac12\|x\|^2$, $\|x\|_1$ and $\log\sum e^{x_i}$, and the prox of $\lambda\|\cdot\|_1$ (soft thresholding). *Why:* the dictionary every later beat uses.
**P2** [forge · prove · tags: BOUND] @beat-2 — For $L$-smooth convex $f$ and step $1/L$, prove $f(x_k)-f^*\le L\|x_0-x^*\|^2/(2k)$. *Why:* the basic rate, from descent lemma plus convexity.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — For $f=\frac12x^{\mathsf T}Ax$ with spectrum in $[\mu,L]$, show step $2/(L+\mu)$ contracts by $(\kappa-1)/(\kappa+1)$, $\kappa=L/\mu$, and no fixed step does better. *Why:* conditioning as the governing constant.
**P4** [forge · construct · tags: BOUND] @beat-3 — For Nesterov's tridiagonal quadratic, show any method with iterates in $x_0+\operatorname{span}$ of past gradients has $x_k$ supported on the first $k$ coordinates, and derive the $\Omega(1/k^2)$ bound. *Why:* the lower bound that makes acceleration optimal.
**P5** [forge · prove · tags: FIX] @beat-4 — Prove the prox map is firmly nonexpansive and that the fixed points of $x\mapsto\operatorname{prox}_{tg}(x-t\nabla f(x))$ are the minimizers of $f+g$. *Why:* splitting methods as fixed-point iterations.
**P6** [wield · prove · tags: RANDOMIZE] @beat-6 — For losses in $[0,1]$ prove Hedge has regret at most $\frac{\ln n}\eta+\frac{\eta T}8$, and optimize $\eta$. *Why:* the regret bound that drives online learning and game solving.
**P7** [wield · compute · tags: COMPUTE] @beat-7 — Show $-\log x$ is self-concordant and that $-\sum_{i\le m}\log(b_i-a_i^{\mathsf T}x)$ is a barrier with parameter $m$. *Why:* the constant in the interior-point count.
**P8** [probe · counterexample · tags: RANDOMIZE] @beat-8 — For $f(x,y)=\frac12x^2+\frac14y^4-\frac12y^2$, find the critical points and show gradient descent with small step converges to the saddle only from a set of measure zero. *Why:* why saddles are rarely a problem in practice.

## Leaves the reader with
- Terms: oracle complexity; $L$-smooth, $\mu$-strongly convex, condition number; Polyak-Łojasiewicz condition; acceleration; Moreau envelope, proximal map, firmly nonexpansive; splitting, ADMM; stochastic gradient; Bregman divergence, mirror descent, regret; self-concordant barrier, Newton decrement; strict saddle.
- Notation: $\operatorname{prox}_{tg}$, $D_\psi(x,y)$, $\kappa$, $\nu$, $\lambda(x)$, $\mathrm{Regret}_T$.
- Results: Fenchel-Rockafellar duality. Gradient rates (descent lemma telescopes). Lower bound $\Omega(1/k^2)$ (Krylov support). Accelerated rate (Lyapunov). Proximal fixed points. SGD rates (expected one-step inequality). Hedge regret (potential $\log\sum w_i$). Path following (Newton in the quadratic region) (L2). Saddle avoidance (L1).

## Removal test
D-OC loses the core of continuous optimization. D-ML loses the analysis of training algorithms and online learning. D-ST loses convex estimators and their computation; D-NA, D-IT, D-CS and D-AM lose the standard solvers and their guarantees.

## Builder notes
Nesterov's Lectures chapters 2 to 5 for beats 2, 3 and 7; Beck for beats 1 and 4; Bubeck's monograph for beats 3, 5 and 6 in compact form; Hazan for beat 6; Boyd-Vandenberghe for examples. For beat 8 cite Lee, Simchowitz, Jordan and Recht (COLT 2016) after checking the reference at build time.

---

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

---

---
id: S32
title: 'Additive combinatorics and higher-order Fourier analysis'
kind: shared
hours: 20
requires: [T11.04]
destinations: [D-CO, D-NTB, D-CS, D-DS]
moves_used: [DOUBLE-COUNT, RANDOMIZE, SPLIT, INDUCT, BOUND, OBSTRUCT]
cast: [integers, finite-fields, graphs, roots-of-unity]
sources: ['T. Tao and V. Vu, Additive Combinatorics, Cambridge Studies in Advanced Mathematics 105, Cambridge University Press, 2006', 'Y. Zhao, Graph Theory and Additive Combinatorics: Exploring Structure and Randomness, Cambridge University Press, 2023', 'W. T. Gowers, A new proof of Szemeredi''s theorem, Geom. Funct. Anal. 11 (2001), 465-588', 'B. Green and T. Tao, The primes contain arbitrarily long arithmetic progressions, Ann. of Math. 167 (2008), 481-547', 'J. S. Ellenberg and D. Gijswijt, On large subsets of F_q^n with no three-term arithmetic progression, Ann. of Math. 185 (2017), 339-343', 'Z. Kelley and R. Meka, Strong bounds for 3-progressions, arXiv:2302.05537 (2023)']
---
# S32 Additive combinatorics and higher-order Fourier analysis

## Purpose
The reader can manipulate sumsets, prove structure theorems for sets with little additive growth, count arithmetic progressions with Fourier analysis and Gowers norms, and use polynomial methods. Afterwards they can read papers in additive combinatorics, its number-theoretic applications, and its uses in theoretical computer science.

## Reader arrives knowing
- Sumsets, doubling constant, Plünnecke-Ruzsa (L2), Roth's theorem (L2), cap sets (L2), Szemerédi, Green-Tao and Freiman stated (L1) (T11.04).
- Characters of finite abelian groups and the discrete Fourier transform (T05.10).
- Szemerédi-Trotter (L2) and the regularity lemma (T11.03, T11.05).
- Finite fields and polynomial arithmetic (T05.06).

## Narrative arc
- Hook: a set $A$ of integers with $|A+A|\le K|A|$ must be structured. An arithmetic progression is. What else is, and how much structure is forced?
- Turn: Fourier analysis sees 3-term progressions (a large coefficient is a correlation with a linear phase), but not 4-term progressions: a quadratic phase can hide them. The Gowers norms are the measure that sees them, and their inverse theorems say what the obstructions are.
- Payoff: the dichotomy of structure and randomness, and the polynomial method that broke the cap-set problem in a page.

## Beats
1. [MOVE:DOUBLE-COUNT] Sumset calculus: Ruzsa's triangle inequality, Ruzsa covering, Plünnecke-Ruzsa proved by Petridis' argument; Freiman homomorphisms.
2. [MOVE:RANDOMIZE] Additive energy and Balog-Szemerédi-Gowers: large energy gives a large subset with small doubling. Kernel: in the graph of popular sums, many paths of length three, found by dependent random choice.
3. [NEW] Freiman's theorem: small doubling in $\mathbb{Z}$ means density in a generalized progression; Ruzsa's proof outline: model in $\mathbb{Z}/N$, Bogolyubov's lemma (proved by Fourier), geometry of numbers. In $\mathbb F_2^n$: the polynomial Freiman-Ruzsa conjecture, proved by Gowers, Green, Manners and Tao (2023, L1).
4. [MOVE:INDUCT] Quantitative Roth by density increment: the counting identity for $x+y+z=0$ in terms of $\hat{\mathbf 1}_A$; a large coefficient gives a denser subspace (Meshulam, $\mathbb F_3^n$) or a denser progression (Roth, $\mathbb{Z}/N$); Behrend's construction for the lower bound; Kelley-Meka quasi-polynomial bounds (L1).
5. [MOVE:OBSTRUCT] Gowers norms $U^k$: the generalized von Neumann theorem (4-term progressions are controlled by $U^3$); a quadratic example that Fourier cannot see; inverse theorem for $U^3$ (L2) and $U^{k}$ (Green-Tao-Ziegler, L1); nilsequences named.
6. [RETURN:graphs] Regularity: graph regularity and the triangle removal lemma give Roth (proved); Green's arithmetic regularity lemma in $\mathbb F_2^n$ (L2).
7. [NEW] Polynomial and slice-rank methods: Croot-Lev-Pach and Ellenberg-Gijswijt cap set bound $|A|\le3\cdot(2.756)^n$ in $\mathbb F_3^n$ by slice rank; Dvir's Kakeya proof recalled as the same idea.
8. [NEW] Sum-product: Elekes' bound $\max(|A+A|,|AA|)\gtrsim|A|^{5/4}$ from Szemerédi-Trotter; the Erdős-Szemerédi conjecture. Transference and Green-Tao (L1): primes as a dense subset of a pseudorandom set.

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-1 — Prove Ruzsa's triangle inequality $|A||B-C|\le|A-B||A-C|$ by an injection. *Why:* the first tool of sumset calculus.
**P2** [discover · compute · tags: BOUND] @beat-1 — Show $|A+A|\ge2|A|-1$ for finite $A\subseteq\mathbb{Z}$, with equality exactly for progressions; compute $|A+A|$ for $A=\{1,2,4,\dots,2^{n-1}\}$. *Why:* the two extremes of additive growth.
**P3** [probe · counterexample · tags: RANDOMIZE] @beat-2 — Let $A$ be the union of a progression of length $n$ and a geometric progression of length $n$. Show its additive energy is at least $cn^3$ but $|A+A|\ge cn^2$. *Why:* large energy does not give small doubling; it gives a structured subset, which is BSG's statement.
**P4** [forge · prove · tags: SPLIT, INDUCT] @beat-4 — Prove Meshulam's bound: a set in $\mathbb F_3^n$ with no nontrivial 3-term progression has size $O(3^n/n)$, by counting with Fourier coefficients and incrementing density on a hyperplane. *Why:* the density-increment strategy in its cleanest setting.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — In $\mathbb F_5^n$ let $A=\{x:x\cdot x=0\}$. Show all nontrivial Fourier coefficients of $\mathbf 1_A$ are small, yet the count of 4-term progressions in $A$ differs from that of a random set of the same density. *Why:* why higher-order uniformity is needed.
**P6** [wield · prove · tags: DOUBLE-COUNT] @beat-6 — Build a tripartite graph from $A\subseteq\mathbb{Z}/N$ whose triangles correspond to solutions of $x+y=2z$ in $A$, and deduce Roth from triangle removal. *Why:* combinatorics proves an arithmetic theorem.
**P7** [forge · prove · tags: BOUND] @beat-7 — Show the slice rank of $\delta(x+y+z=0)$ restricted to $A^3$ is $|A|$ and is at most $3$ times the number of monomials of degree at most $2n/3$ in $n$ variables with exponents in $\{0,1,2\}$; conclude the cap-set bound. *Why:* the reader proves a theorem that ended a long-standing question.
**P8** [wield · prove · tags: DOUBLE-COUNT] @beat-8 — Apply Szemerédi-Trotter to the points $(A+A)\times(AA)$ and the lines $y=a(x-b)$, $a,b\in A$, to obtain $|A+A||AA|\gtrsim|A|^{5/2}$. *Why:* incidence geometry solves an arithmetic problem.

## Leaves the reader with
- Terms: Ruzsa distance, Freiman homomorphism, additive energy, generalized arithmetic progression, Bohr set, density increment, Behrend set, Gowers norm, nilsequence, arithmetic regularity, slice rank, sum-product phenomenon, transference.
- Notation: $E(A,B)$, $\|f\|_{U^k}$, $r_3(N)$, $r_3(\mathbb F_3^n)$, $\operatorname{slice-rank}$.
- Results: Ruzsa triangle (injection). Plünnecke-Ruzsa (Petridis' minimal ratio). Balog-Szemerédi-Gowers (paths of length three). Bogolyubov (Fourier). Meshulam and Roth (density increment). Generalized von Neumann (Cauchy-Schwarz repeatedly). Roth via triangle removal. Cap-set bound (slice rank). Elekes (incidences). Freiman, $U^3$ inverse (L2); PFR, Green-Tao-Ziegler, Kelley-Meka, Green-Tao (L1).

## Removal test
D-CO loses additive combinatorics, a major part of its frontier. D-NTB loses Gowers norms and transference, which run through current work on primes. D-CS loses the additive tools behind property testing and pseudorandomness; D-DS loses the combinatorial side of multiple recurrence.

## Builder notes
Zhao's book chapters 6 to 9 cover nearly every beat at the right level; Tao-Vu for Freiman and BSG; Gowers 2001 for beat 5; Ellenberg-Gijswijt and Tao's 2016 blog note on slice rank for beat 7. At build time check later work: the polynomial Freiman-Ruzsa proof (Gowers-Green-Manners-Tao, arXiv:2311.05762) and improvements to Kelley-Meka (Bloom-Sisask).

---

---
id: S33
title: 'Advanced complexity and pseudorandomness'
kind: shared
hours: 22
requires: [T11.07, T11.05]
destinations: [D-CS, D-CO, D-IT, D-ML]
moves_used: [TRANSLATE, RANDOMIZE, SPLIT, OBSTRUCT, BOUND, COMPUTE]
cast: [machines, graphs, finite-fields, polynomials]
sources: ['S. Arora and B. Barak, Computational Complexity: A Modern Approach, Cambridge University Press, 2009', 'S. Hoory, N. Linial and A. Wigderson, Expander graphs and their applications, Bull. Amer. Math. Soc. 43 (2006), 439-561', 'S. P. Vadhan, Pseudorandomness, Foundations and Trends in Theoretical Computer Science 7 (2012), 1-336', 'I. Dinur, The PCP theorem by gap amplification, J. ACM 54 (2007), article 12', 'A. Rao and A. Yehudayoff, Communication Complexity and Applications, Cambridge University Press, 2020', 'A. A. Razborov and S. Rudich, Natural proofs, J. Comput. System Sci. 55 (1997), 24-35', 'R. O''Donnell, Analysis of Boolean Functions, Cambridge University Press, 2014']
---
# S33 Advanced complexity and pseudorandomness

## Purpose
The reader can follow the central arguments of modern complexity theory: probabilistically checkable proofs and hardness of approximation, expanders, pseudorandom generators and derandomization, communication and circuit lower bounds, and the barriers that explain why lower bounds are hard. Afterwards they can read papers in complexity theory, pseudorandomness and the parts of combinatorics and information theory they draw on.

## Reader arrives knowing
- Turing machines, P, NP, reductions, Cook-Levin, hierarchy theorems, randomized classes; circuits, barriers, interactive proofs and PCP named (L1); quantum computation (L2) (T11.07, per its skeleton entry).
- Spectral graph theory, Cheeger's inequality, the expander mixing lemma, expanders (L2) (T11.05).
- Randomized algorithms and polynomial identity testing (T11.06).
- Finite fields and the Schwartz-Zippel style counting of roots (T05.06, T11.04).

## Narrative arc
- Hook: a proof of a theorem can be rewritten so that a verifier, reading three random bits of it, catches any error with constant probability. Why should that be possible, and why does it mean approximate answers are as hard as exact ones?
- Turn: robustness comes from codes and expanders: local tests for global structure. The same objects make randomness cheap.
- Payoff: hardness and randomness turn out to be two faces of one thing, and the attempts to prove lower bounds meet precise barriers.

## Beats
1. [MOVE:SPLIT] Fourier analysis on $\{0,1\}^n$: Walsh characters, Parseval, influences; the Blum-Luby-Rubinfeld linearity test proved; Kahn-Kalai-Linial and hypercontractivity (L1).
2. [NEW] The PCP theorem: as NP-hardness of gap constraint satisfaction; the exponential-size PCP from the Hadamard code proved; Dinur's gap amplification outlined (degree reduction by expanders, powering, composition) (L2).
3. [MOVE:TRANSLATE] Hardness of approximation: no PTAS for MAX-3SAT; clique by the FGLSS graph (L2); label cover; Håstad's optimal $7/8$ (L1); the Unique Games Conjecture and its consequences (L1).
4. [RETURN:graphs] Expanders: spectral, edge and vertex expansion; existence by random regular graphs; explicit families: Margulis-Gabber-Galil stated, the zig-zag product (L2), Ramanujan graphs (L1); random walks on expanders and error reduction; Reingold's $\mathrm{SL}=\mathrm{L}$ (L1).
5. [MOVE:RANDOMIZE] Pseudorandomness: $k$-wise independence from polynomials over $\mathbb F_q$; small-bias spaces; extractors and the leftover hash lemma (proved); pseudorandom generators; Nisan-Wigderson hardness versus randomness (L2); Impagliazzo-Wigderson (L1).
6. [MOVE:BOUND] Communication complexity: deterministic and randomized models; fooling sets and rank; equality in $O(\log n)$ randomized bits; disjointness needs $\Omega(n)$ (stated); lower bounds for streaming algorithms.
7. [MOVE:OBSTRUCT] Circuit lower bounds: Shannon's counting argument; parity is not in $\mathrm{AC}^0$ by Håstad's switching lemma (L2); Razborov-Smolensky (L2); monotone lower bounds for clique (L1). Barriers: relativization, natural proofs (Razborov-Rudich), algebrization (L1).
8. [NEW] Further fields (L1 unless marked): proof complexity (resolution, Haken's pigeonhole lower bound); fine-grained complexity (the strong exponential time hypothesis and edit distance); quantum classes (L2): BQP, $\mathrm{BQP}\subseteq\mathrm{PSPACE}$ by path sums, QMA and the local Hamiltonian problem.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove BLR: if $f\colon\mathbb F_2^n\to\mathbb F_2$ passes $f(x)+f(y)=f(x+y)$ with probability $1-\varepsilon$, then $f$ agrees with some linear function on at least a $1-\varepsilon$ fraction of inputs. *Why:* local testing via Fourier, the seed of PCPs.
**P2** [wield · construct · tags: TRANSLATE] @beat-2 — Build a verifier for satisfiability of quadratic equations over $\mathbb F_2$ that reads $O(1)$ bits of a proof made of the Hadamard encodings of $x$ and $x\otimes x$. *Why:* NP has exponentially long, constantly checkable proofs.
**P3** [wield · prove · tags: RANDOMIZE] @beat-3 — Show a random assignment satisfies $7/8$ of the clauses of an exact 3-CNF in expectation, and derandomize by conditional expectations. Then explain why the PCP theorem excludes a PTAS for MAX-3SAT unless $\mathrm P=\mathrm{NP}$. *Why:* the easy algorithm that Håstad proved optimal.
**P4** [wield · prove · tags: BOUND] @beat-4 — On a $d$-regular graph with normalized second eigenvalue $\lambda$, show a $t$-step random walk from the stationary law stays in a set of density $\mu$ with probability at most $(\mu+\lambda)^t$. *Why:* why expander walks save random bits.
**P5** [forge · prove · tags: RANDOMIZE] @beat-5 — Show $h_{a,b}(x)=ax+b$ over $\mathbb F_q$ is pairwise independent, and prove the leftover hash lemma: universal hashing extracts $k-2\log(1/\varepsilon)$ nearly uniform bits from min-entropy $k$. *Why:* randomness purified with a few seeds.
**P6** [wield · prove · tags: BOUND] @beat-6 — Show deterministic equality on $n$ bits needs $n+1$ bits of communication (fooling set), while polynomial fingerprints over $\mathbb F_p$ with $p>n^2$ give a randomized $O(\log n)$ protocol with error below $1/n$. *Why:* the gap between deterministic and randomized communication.
**P7** [forge · prove · tags: OBSTRUCT] @beat-7 — Count circuits of size $s$ to show that most Boolean functions on $n$ inputs need circuits of size at least $2^n/(10n)$ for large $n$. *Why:* hard functions exist, yet none is known explicitly.
**P8** [probe · critique · tags: OBSTRUCT] @beat-7 — A proposed lower-bound proof uses a property of truth tables that is easy to compute and holds for a random function. Identify these as constructivity and largeness, and explain why, if pseudorandom functions exist, such a proof cannot separate P from NP. *Why:* the natural-proofs barrier from inside.

## Leaves the reader with
- Terms: Walsh character, influence, linearity test; PCP, gap CSP, label cover, Unique Games; spectral expansion, zig-zag product, Ramanujan graph; $k$-wise independence, small-bias space, min-entropy, extractor, pseudorandom generator; communication protocol, fooling set; $\mathrm{AC}^0$, switching lemma; relativization, natural property; resolution; SETH; BQP, QMA.
- Notation: $\hat f(S)$, $\mathrm{PCP}(r,q)$, $\lambda(G)$, $H_\infty(X)$, $D(f)$, $R_\varepsilon(f)$, $\mathrm{AC}^0$, BQP.
- Results: BLR (Fourier mass on one character). Hadamard PCP. Inapproximability of MAX-3SAT from PCP. Expander walk bound. Leftover hash lemma (collision probability). Equality bounds. Shannon counting. PCP theorem by gap amplification, Nisan-Wigderson, switching lemma, $\mathrm{BQP}\subseteq\mathrm{PSPACE}$ (L2); Håstad $7/8$, UGC, natural proofs, Reingold (L1).

## Removal test
D-CS loses the core of complexity theory beyond the trunk. D-CO loses expanders and Boolean Fourier analysis. D-IT loses the coding-theoretic content of PCPs and extractors; D-ML loses hardness of learning and the computational barriers discussed in its frontier.

## Builder notes
Arora-Barak chapters 11, 18 to 22 and 13 for beats 2 to 7; O'Donnell chapters 1 and 7 for beats 1 and 2; Hoory-Linial-Wigderson for beat 4; Vadhan chapters 3, 6 and 7 for beat 5; Rao-Yehudayoff for beat 6; Razborov-Rudich for P8. T11.07 is being written now; check its final "Leaves the reader with" and drop from beat 2 any material it already proves.

---

---
id: S34
title: 'Optimal transport and metric measure spaces'
kind: shared
hours: 20
requires: [T09.13, T08.07, T06.09]
destinations: [D-MG, D-AP, D-PR, D-DG, D-ML, D-OC]
moves_used: [EXTREMIZE, DUALIZE, COMPACTIFY, BOUND, DEFORM, COMPUTE]
cast: [gaussian-bell, random-walk, torus, sphere]
sources: ['Villani, Topics in Optimal Transportation, Graduate Studies in Mathematics 58, AMS, 2003', 'Villani, Optimal Transport: Old and New, Grundlehren 338, Springer, 2009', 'Santambrogio, Optimal Transport for Applied Mathematicians, Progress in Nonlinear Differential Equations and Their Applications 87, Birkhauser, 2015', 'Ambrosio, Gigli and Savare, Gradient Flows in Metric Spaces and in the Space of Probability Measures, 2nd ed., Birkhauser, 2008', 'Figalli and Glaudo, An Invitation to Optimal Transport, Wasserstein Distances, and Gradient Flows, EMS Press, 2021', 'Jordan, Kinderlehrer and Otto, The variational formulation of the Fokker-Planck equation, SIAM Journal on Mathematical Analysis 29 (1998) 1-17', 'Brenier, Polar factorization and monotone rearrangement of vector-valued functions, Communications on Pure and Applied Mathematics 44 (1991) 375-417', 'Lott and Villani, Ricci curvature for metric-measure spaces via optimal transport, Annals of Mathematics 169 (2009) 903-991', 'Sturm, On the geometry of metric measure spaces I and II, Acta Mathematica 196 (2006) 65-131 and 133-177', 'Burago, Burago and Ivanov, A Course in Metric Geometry, Graduate Studies in Mathematics 33, AMS, 2001']
---
# S34 Optimal transport and metric measure spaces

## Purpose
The reader learns the theory of optimal transport: the Monge and Kantorovich problems, duality, Brenier's theorem, the Wasserstein distance and its geodesics, displacement convexity, gradient flows in Wasserstein space, and the functional inequalities that follow. Then the metric side: Gromov-Hausdorff convergence and the synthetic definition of Ricci curvature bounded below. This opens a meeting point of analysis, geometry, probability, statistics and machine learning.

## Reader arrives knowing
- Linear programming duality, Farkas, convex conjugates and the biconjugate theorem, subdifferentials (T09.13).
- Convergence in distribution, tightness and Prokhorov, relative entropy (T06.09).
- Ricci curvature, Jacobi fields, Bishop-Gromov at level L2 (T08.07).
- Weak-star compactness and the direct method (T09.02); push-forward measures (T06.01).

## Narrative arc
- Hook: Move a pile of sand into a hole at least cost. Monge posed it in 1781; there may be no optimal map at all.
- Turn: Allow mass to split (Kantorovich), and the problem becomes an infinite-dimensional linear program with a dual. For quadratic cost the solution is the gradient of a convex function.
- Payoff: The heat equation is the gradient flow of entropy for the Wasserstein distance; Ricci curvature bounded below is equivalent, on manifolds, to convexity of entropy along transport geodesics, which makes sense on any metric measure space and survives limits.

## Beats
1. [MOVE:EXTREMIZE] The Monge problem and its failure (a Dirac cannot be split by a map); couplings and the Kantorovich problem; the discrete case as an assignment problem; existence of optimal plans by tightness and lower semicontinuity.
2. [MOVE:DUALIZE] Kantorovich duality (L2 in general, L3 for finitely supported measures via LP duality); $c$-concave potentials; $c$-cyclical monotonicity of optimal supports; Kantorovich-Rubinstein: $W_1$ as a supremum over 1-Lipschitz functions.
3. [NEW] Brenier's theorem: for quadratic cost and absolutely continuous source the optimal plan is a map $\nabla\varphi$ with $\varphi$ convex, unique (L3 modulo duality); the Monge-Ampere equation (L1); monotone rearrangement in one dimension; Gaussians move by linear maps.
4. [MOVE:COMPACTIFY] The Wasserstein space $P_2$ with $W_2$: a metric; convergence equals weak convergence plus second moments (L2); displacement interpolation as geodesics; Otto's formal Riemannian structure (L2).
5. [MOVE:BOUND] Displacement convexity of entropy (McCann); Brunn-Minkowski by transport (L2); logarithmic Sobolev and Talagrand's inequality $W_2(\mu,\gamma)^2\le2D(\mu\|\gamma)$ for the standard Gaussian (L2); concentration of measure from transport inequalities (L2).
6. [MOVE:DEFORM] Gradient flows in metric spaces by minimizing movements; the Jordan-Kinderlehrer-Otto scheme: Fokker-Planck as the gradient flow of free energy (L2); exponential convergence to equilibrium from convexity.
7. [MOVE:COMPUTE] Entropic regularization and Sinkhorn's algorithm (L1), as used in statistics and machine learning. Gromov-Hausdorff distance; Gromov precompactness under $\operatorname{Ric}\ge K$ and $\dim\le n$ (L2); measured Gromov-Hausdorff convergence; the curvature-dimension condition $CD(K,N)$ of Sturm and Lott-Villani and its stability (L2); RCD spaces (L1).

## Problems
**P1** [discover · counterexample · tags: EXTREMIZE] @beat-1 — Show no map pushes $\delta_0$ to $\tfrac12\delta_{-1}+\tfrac12\delta_1$, and describe all couplings of the two. *Why:* creates the need for Kantorovich's relaxation.
**P2** [wield · algorithm · tags: COMPUTE] @beat-1 — Show transport between two uniform $n$-point measures is a linear program over doubly stochastic matrices, and by Birkhoff-von Neumann has an optimal plan that is a permutation. *Why:* Monge and Kantorovich agree in the discrete case; LP from T09.13 at work.
**P3** [forge · prove · tags: DUALIZE] @beat-2 — For finitely supported measures, prove that the support of an optimal plan is $c$-cyclically monotone; for quadratic cost show this is cyclical monotonicity and, by Rockafellar's theorem (stated), lies in the subdifferential of a convex function. *Why:* the route from optimality to Brenier's convex potential.
**P4** [wield · compute · tags: EXTREMIZE] @beat-3 — In one dimension show the optimal map for any convex cost is $F_\nu^{-1}\circ F_\mu$, and that $W_2(N(m_1,\sigma_1^2),N(m_2,\sigma_2^2))^2=(m_1-m_2)^2+(\sigma_1-\sigma_2)^2$. *Why:* the explicit cases every claim is checked against.
**P5** [wield · prove · tags: BOUND] @beat-5 — For $\mu_t$ the law of $(1-t)X+tT(X)$ with $T(x)=ax+b$, $a>0$, show the entropy $\int\rho_t\log\rho_t$ equals $\int\rho_0\log\rho_0-\log((1-t)+ta)$, a convex function of $t$. *Why:* displacement convexity where the computation is one line.
**P6** [connect · compute · tags: DEFORM] @beat-6 — Do one JKO step for the heat equation within centered Gaussians: minimize $W_2^2/(2\tau)$ plus entropy over $N(0,s^2)$, starting from $N(0,s_k^2)$. Show $s^2-s\,s_k=\tau$, and that as $\tau\to0$ the variance grows at rate 2, as for $\partial_t\rho=\Delta\rho$. *Why:* the heat equation recovered as a gradient flow by hand.
**P7** [probe · counterexample · tags: COMPACTIFY] @beat-7 — Show the flat tori $\mathbb{R}^2/(\mathbb{Z}\times\varepsilon\mathbb{Z})$ converge in the Gromov-Hausdorff sense to a circle as $\varepsilon\to0$, so dimension can drop under limits with $\operatorname{Ric}=0$; explain why the measures must be renormalized for measured convergence. *Why:* why synthetic curvature must carry a dimension parameter and a measure.

## Leaves the reader with
- Terms: transport map, coupling, transport plan, Kantorovich duality, $c$-concave, cyclical monotonicity, Brenier map, Monge-Ampere equation, Wasserstein distance, displacement interpolation, displacement convexity, Talagrand inequality, logarithmic Sobolev inequality, minimizing movement, JKO scheme, entropic regularization, Gromov-Hausdorff distance, measured Gromov-Hausdorff convergence, curvature-dimension condition, RCD space.
- Notation: $T_\#\mu$, $\Pi(\mu,\nu)$, $W_p$, $P_2(X)$, $\mu_t$, $D(\mu\|\nu)$, $d_{GH}$, $CD(K,N)$.
- Results: existence of optimal plans (tightness plus lower semicontinuity). Discrete duality (LP). Cyclical monotonicity of optimal supports (reroute along a cycle). Brenier (cyclical monotonicity plus Rockafellar). One-dimensional transport by quantiles. JKO (L2). Gromov precompactness and stability of $CD(K,N)$ (L2).

## Removal test
D-MG loses the synthetic theory of curvature, its central current topic; D-AP loses Wasserstein gradient flows; D-PR loses transport inequalities and concentration; D-DG loses the transport characterization of Ricci bounds; D-ML and D-OC lose Wasserstein distances, Sinkhorn and the transport view of generative models.

## Builder notes
Figalli-Glaudo for beats 1 to 4 and 6 (shortest complete path); Villani 2003 for beats 1 to 5 with many exercises; Santambrogio for the applied and computational side (beat 7, Sinkhorn); Ambrosio-Gigli-Savare for gradient flows in full; Villani 2009 part III with Sturm and Lott-Villani for beat 7; Burago-Burago-Ivanov for Gromov-Hausdorff. Pitfall: Talagrand's constant depends on the normalization of relative entropy and of the Gaussian; state the standard Gaussian case only.

---

---
id: S35
title: 'Quantum field theory for mathematicians'
kind: shared
hours: 24
requires: [T09.04, T08.09, T08.08]
destinations: [D-MP, D-QA, D-GT, D-SG, D-AG, D-RT]
moves_used: [SYMMETRIZE, ENCODE, DOUBLE-COUNT, APPROXIMATE, TRANSFER, CHARACTERIZE, BOUND]
cast: [oscillator, gaussian-bell, string-drum-rod, figure-eight, torus]
sources: ['Folland, Quantum Field Theory: A Tourist Guide for Mathematicians, Mathematical Surveys and Monographs 149, AMS, 2008', 'Deligne, Etingof, Freed, Jeffrey, Kazhdan, Morgan, Morrison and Witten (eds.), Quantum Fields and Strings: A Course for Mathematicians, AMS and IAS, 1999', 'Atiyah, Topological quantum field theories, Publications Mathematiques de l''IHES 68 (1988) 175-186', 'Witten, Quantum field theory and the Jones polynomial, Communications in Mathematical Physics 121 (1989) 351-399', 'Frenkel and Ben-Zvi, Vertex Algebras and Algebraic Curves, 2nd ed., Mathematical Surveys and Monographs 88, AMS, 2004', 'Schottenloher, A Mathematical Introduction to Conformal Field Theory, 2nd ed., Lecture Notes in Physics 759, Springer, 2008', 'Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry, Clay Mathematics Monographs 1, AMS, 2003']
---
# S35 Quantum field theory for mathematicians

## Purpose
The reader learns what physicists mean by a quantum field theory and which parts of it are mathematics today: free fields and Fock space, Gaussian integrals and Feynman diagrams as combinatorics, the idea of renormalization, gauge theory, two-dimensional conformal field theory and vertex algebras, and topological field theories. Afterwards the reader can follow the physical motivation in papers on knot invariants, mirror symmetry, vertex algebras, gauge-theoretic invariants and geometric Langlands, and knows what is proved and what is not.

## Reader arrives knowing
- Lagrangian and Hamiltonian mechanics, Noether's theorem, Minkowski space and the Lorentz group (T08.09).
- Self-adjoint operators, Stone's theorem, the harmonic oscillator by ladder operators (T09.04).
- Connections, curvature, gauge transformations, Chern classes (T08.08).
- Multivariate normal laws and characteristic functions (T06.09); distributions (T06.07).

## Narrative arc
- Hook: A vibrating string is infinitely many oscillators. Quantize each, and the vacuum has infinite energy. Something must be thrown away, and the rules for throwing it away are the subject.
- Turn: The path integral is not defined, but its Gaussian part is: all of perturbation theory is Wick's theorem, and Feynman diagrams are the bookkeeping of pairings.
- Payoff: When the theory does not see a metric, the path integral becomes a functor from cobordisms to vector spaces; Chern-Simons theory explains the Jones polynomial of S18 as a three-dimensional invariant.

## Beats
1. [MOVE:SYMMETRIZE] Classical field theory: action functionals, Euler-Lagrange equations as PDE (Klein-Gordon, Maxwell), Noether currents and the stress-energy tensor; Poincare symmetry.
2. [TRANSFER:R12] Canonical quantization of the free scalar field as an infinite family of oscillators; Fock space, creation and annihilation operators, normal ordering; the vacuum energy divergence. Kernel: each Fourier mode is an independent oscillator.
3. [MOVE:ENCODE] Gaussian integrals and Wick's theorem in finite dimensions; the perturbative expansion of $\int e^{-S(x)/\hbar}dx$; Feynman diagrams with weights $1/|\operatorname{Aut}\Gamma|$; logarithm keeps connected diagrams. Kernel: moments of a Gaussian are sums over pairings.
4. [MOVE:APPROXIMATE] Path integrals as heuristic; Euclidean and Minkowski signature; divergent loop integrals, regularization, counterterms, running couplings; Wilson's effective field theory view (L1); Osterwalder-Schrader axioms (L1).
5. [MOVE:BOUND] Gauge theories: the Yang-Mills action, gauge invariance, instantons as self-dual connections, the instanton number as a Chern class; Faddeev-Popov (L1). Donaldson and Seiberg-Witten invariants as outcomes (L1).
6. [NEW] Two-dimensional conformal field theory (L2): the Witt algebra and its central extension, the Virasoro algebra; operator product expansions; vertex algebra axioms; the Heisenberg vertex algebra; lattice vertex algebras (L1).
7. [MOVE:CHARACTERIZE] Topological field theories by Atiyah's axioms: symmetric monoidal functors from cobordisms to vector spaces; two-dimensional TQFTs are commutative Frobenius algebras (L3 with the cobordism generators stated). Chern-Simons theory and Witten's account of the Jones polynomial (L1 to L2); Reshetikhin-Turaev as the rigorous construction (L1). Mirror symmetry stated (L1).

## Problems
**P1** [forge · compute · tags: ENCODE] @beat-3 — For a centered Gaussian on $\mathbb{R}^n$ with covariance $C$, prove that $\mathbb E[x_{i_1}\cdots x_{i_{2k}}]$ is the sum over pairings of products of entries of $C$. Count the pairings, $(2k-1)!!$. *Why:* the whole of perturbation theory rests on this.
**P2** [wield · compute · tags: DOUBLE-COUNT] @beat-3 — For $Z(g)=\int e^{-x^2/2-gx^4/24}\,dx/\sqrt{2\pi}$ as a formal series, show the coefficient of $g$ is $-1/8$ and that of $g^2$ is $35/384=1/128+1/48+1/16$, and match each term to a graph with four-valent vertices and weight $1/|\operatorname{Aut}\Gamma|$. *Why:* Feynman diagrams as a double count, checked by hand.
**P3** [connect · compute · tags: TRANSFER] @beat-2 — Write the free scalar field on a circle of length $L$ as oscillators of frequency $\omega_k=\sqrt{(2\pi k/L)^2+m^2}$, compute the formal vacuum energy $\sum\omega_k/2$, see that it diverges, and explain what normal ordering does. *Why:* the string of the cast, quantized.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-1 — Derive the conserved current of the complex scalar field $\mathcal L=|\partial\phi|^2-m^2|\phi|^2$ under $\phi\mapsto e^{i\theta}\phi$ and verify conservation from the field equations. *Why:* Noether's theorem from T08.09, now for fields.
**P5** [wield · compute · tags: BOUND] @beat-5 — On a closed oriented 4-manifold, split $F=F^++F^-$ into self-dual and anti-self-dual parts and show $\|F\|^2\ge c\,\bigl|\int\operatorname{tr}(F\wedge F)\bigr|$ for a constant $c>0$, with equality exactly when $F=\pm{*F}$. *Why:* instantons minimize the Yang-Mills action in their topological class.
**P6** [wield · prove · tags: CHARACTERIZE] @beat-6 — Verify that $[L_m,L_n]=(m-n)L_{m+n}+\tfrac{c}{12}(m^3-m)\delta_{m+n,0}$ satisfies the Jacobi identity. *Why:* the central extension that makes conformal field theory interesting.
**P7** [forge · prove · tags: CHARACTERIZE] @beat-7 — Show that a two-dimensional TQFT gives a commutative Frobenius algebra $A=Z(S^1)$, and compute $Z(T^2)=\dim A$. *Why:* the classification of 2D TQFTs, the first theorem of the functorial view.

## Leaves the reader with
- Terms: action, field, Noether current, Fock space, normal ordering, Wick's theorem, Feynman diagram, symmetry factor, regularization, counterterm, renormalization, effective field theory, Yang-Mills, instanton, Virasoro algebra, central charge, vertex algebra, TQFT, Frobenius algebra, Chern-Simons theory, mirror symmetry.
- Notation: $S[\phi]$, $a_k$, $a_k^*$, $:\ :$, $\langle\ \rangle$, $|\operatorname{Aut}\Gamma|$, $F^\pm$, $L_n$, $c$, $Y(a,z)$, $Z\colon\operatorname{Cob}_n\to\operatorname{Vect}$.
- Results: Wick's theorem (differentiate the Gaussian generating function). Diagram expansion (expand the exponential; pairings become graphs). Instanton bound (Pythagoras for $F^\pm$). Virasoro is the unique nontrivial central extension of Witt (L2). 2D TQFT equals commutative Frobenius algebra (pants and discs generate). Witten's Jones polynomial and mirror symmetry (statements).

## Removal test
D-MP loses its standard entry to field theory; D-QA loses the source of vertex algebras and TQFTs; D-GT loses the origin of quantum invariants and gauge-theoretic invariants; D-SG and D-AG lose the motivation for Gromov-Witten theory and mirror symmetry; D-RT loses the physics behind geometric Langlands.

## Builder notes
Folland for beats 1 to 4 (it says plainly what is and is not rigorous); the Deligne et al. volumes (Etingof's and Kazhdan's lectures) for beat 3 and for perspective; Frenkel and Ben-Zvi chapters 1 to 5 and Schottenloher for beat 6; Atiyah's paper and Witten's paper for beat 7. Pitfall: the rung must mark which statements are theorems, which are physics predictions now proved (for example the mirror-symmetry count of rational curves on the quintic), and which remain conjectural. Fix the normalization of the instanton number in P5 before building.

---

---
id: S36
title: 'Quivers, Hopf algebras and quantum groups'
kind: shared
hours: 22
requires: [T08.05, T05.11, T07.11]
destinations: [D-RA, D-QA, D-RT, D-CO]
moves_used: [SYMMETRIZE, DEFORM, DUALIZE, ENCODE, COMPUTE, LINEARIZE]
cast: [solids, small-groups, matrices-2x2, figure-eight, fibonacci-catalan]
sources: ['Schiffler, Quiver Representations, CMS Books in Mathematics, Springer, 2014', 'Assem, Simson and Skowroński, Elements of the Representation Theory of Associative Algebras, vol. 1, LMS Student Texts 65, Cambridge, 2006', 'Etingof, Golberg, Hensel, Liu, Schwendner, Vaintrob and Yudovina, Introduction to Representation Theory, Student Mathematical Library 59, AMS, 2011', 'Kassel, Quantum Groups, GTM 155, Springer, 1995', 'Jantzen, Lectures on Quantum Groups, Graduate Studies in Mathematics 6, AMS, 1996', 'Hong and Kang, Introduction to Quantum Groups and Crystal Bases, Graduate Studies in Mathematics 42, AMS, 2002', 'Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories, Mathematical Surveys and Monographs 205, AMS, 2015', 'Fomin, Williams and Zelevinsky, Introduction to Cluster Algebras. Chapters 1-3, arXiv:1608.05735']
---
# S36 Quivers, Hopf algebras and quantum groups

## Purpose
Two chapters of algebra beyond the trunk: representations of finite-dimensional algebras, via
quivers, and quantum groups, via Hopf algebras. Afterwards the reader can classify representations of Dynkin quivers,
compute with path algebras and Auslander-Reiten quivers, work with $U_q(\mathfrak{sl}_2)$ and
its $R$-matrix, and read the definitions in current papers on cluster algebras, crystals and
tensor categories.

## Reader arrives knowing
- Root systems, Weyl groups, Dynkin diagrams and the ADE classification by positive definiteness (T08.05).
- Semisimple algebras, Artin-Wedderburn, Jacobson radical, induced representations (T05.11).
- Representations of $\mathfrak{sl}_2$ and highest weights (T08.04, T08.05).
- Tensor products and categories, functors, exactness (T05.12, T05.13); Ext and projective resolutions (T07.11).

## Narrative arc
- Hook: three lines in a plane have finitely many configurations up to change of basis; four lines have a continuous family. Why does the dividing line fall exactly on the Dynkin diagrams?
- Turn: dimension vectors live in a root lattice and the quadratic form counting parameters is the Tits form; reflection functors are Weyl group reflections. Deforming $U(\mathfrak{sl}_2)$ keeps its representations but turns the swap of tensor factors into a braiding.
- Payoff: Gabriel's theorem; quantum groups produce braid group representations and knot invariants; crystals and cluster algebras are combinatorial shadows of both.

## Beats
1. [NEW] Quivers and their representations; the path algebra $kQ$ and the equivalence $\operatorname{Rep}(Q)\simeq kQ$-mod; simple, projective and injective representations; Krull-Schmidt; path algebras are hereditary, the standard resolution and the Euler form $\langle d,e\rangle$ (L3).
2. [RETURN:solids] Gabriel's theorem: a connected quiver has finitely many indecomposables if and only if its underlying graph is of type $A$, $D$ or $E$, and then the dimension vector is a bijection onto positive roots (L3 on the finite-type direction; kernel: reflection functors act on dimension vectors as simple reflections until a simple module appears). The Kronecker quiver and the extended diagrams as the boundary; McKay's correspondence with finite subgroups of $SU(2)$ (L1).
3. [NEW] Auslander-Reiten theory (L2): almost split sequences, the translate $\tau$, the AR quiver computed by knitting for $A_n$ and $D_4$.
4. [MOVE:DUALIZE] Hopf algebras: coproduct, counit, antipode; $kG$, $k[G]$ and $U(\mathfrak g)$; duality between $kG$ and functions on $G$; tensor products and duals of modules; Sweedler notation.
5. [MOVE:DEFORM] The quantum group $U_q(\mathfrak{sl}_2)$: generators $E,F,K^{\pm1}$, relations, coproduct; $q$-integers; for $q$ not a root of unity the finite-dimensional simple modules of type 1 are $q$-analogues $V_n$ of the classical ones (L3); the classical limit; roots of unity (L1).
6. [MOVE:SYMMETRIZE] Quasitriangular Hopf algebras and the universal $R$-matrix; the Yang-Baxter equation; braid group representations on $V^{\otimes n}$; the Jones polynomial from $V_1$ (L2).
7. [MOVE:ENCODE] Crystal bases (L2): the $q\to0$ limit as a colored graph; the tensor product rule; crystals of $\mathfrak{sl}_2$ and $\mathfrak{sl}_n$ via tableaux; Littlewood-Richardson coefficients read off crystals.
8. [MOVE:COMPUTE] Cluster algebras (L2): seeds, mutation, the Laurent phenomenon, finite type classified by Dynkin diagrams again; tensor and fusion categories (L2): rigidity, Frobenius-Perron dimension, representation categories of Hopf algebras as the basic examples.

## Problems
**P1** [wield · classify · tags: LINEARIZE] @beat-1 — Classify the indecomposable representations of the quiver $\bullet\to\bullet$, then of the linearly oriented $A_3$. Compare their number with the number of positive roots. *Why:* Gabriel's correspondence seen before it is stated.
**P2** [probe · counterexample · tags: DEFORM] @beat-2 — For the Kronecker quiver (two arrows $1\rightrightarrows2$), show the indecomposables of dimension vector $(1,1)$ form a family parametrized by $\mathbb P^1$; compute the Tits form and show it is only semi-definite. *Why:* finds the edge of finite type.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-2 — For a $D_4$ quiver with central vertex as sink, write the Euler form, list the 12 positive roots, and realize the root with dimension 1 at the three outer vertices and 2 at the center as three lines in $k^2$ in general position. Why do four lines in $k^2$ (the extended diagram $\tilde D_4$) give a one-parameter family? *Why:* the subspace problem of the hook solved by root combinatorics; the cross-ratio is the parameter.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Verify the Hopf axioms for $kG$ and for $U(\mathfrak g)$ with $\Delta(x)=x\otimes1+1\otimes x$ and $S(x)=-x$; show that the antipode is what makes duals of modules into modules. *Why:* the reader checks why the axioms are what they are.
**P5** [wield · compute · tags: DEFORM] @beat-5 — Write the two-dimensional module $V_1$ of $U_q(\mathfrak{sl}_2)$, check the relations, and decompose $V_1\otimes V_1$. Show the quantum dimension of $V_n$ is $[n+1]_q$. *Why:* the deformation keeps the classical decomposition.
**P6** [wield · compute · tags: SYMMETRIZE] @beat-6 — With the standard $R$-matrix on $V_1\otimes V_1$, check the braid relation for $\check R=P\circ R$ and find its two eigenvalues; deduce a skein relation and compute the resulting invariant of the Hopf link. *Why:* from an algebra to a knot invariant in one computation.
**P7** [wield · compute · tags: COMPUTE] @beat-8 — For the type $A_2$ cluster recurrence $x_{n+1}x_{n-1}=x_n+1$ starting from $x_1,x_2$, show the sequence has period 5 and every term is a Laurent polynomial with nonnegative coefficients. *Why:* the Laurent phenomenon and finite type in the smallest case.
**P8** [wield · compute · tags: ENCODE] @beat-7 — Draw the crystal graphs of $B(1)\otimes B(1)$ and $B(1)\otimes B(1)\otimes B(1)$ for $\mathfrak{sl}_2$ by the tensor product rule, and decompose them. *Why:* crystals compute tensor products by a combinatorial rule.

## Leaves the reader with
- Terms: quiver; path algebra; dimension vector; Euler and Tits form; hereditary algebra; finite representation type; reflection functor; almost split sequence and AR quiver (L2); Hopf algebra; antipode; $U_q(\mathfrak{sl}_2)$; $q$-integer; quantum dimension; quasitriangular Hopf algebra; $R$-matrix; Yang-Baxter equation; crystal (L2); cluster algebra and mutation (L2); tensor and fusion category (L2).
- Notation: $kQ$, $\operatorname{Rep}(Q)$, $\underline{\dim}V$, $\langle d,e\rangle$, $q(d)$, $\tau$, $\Delta$, $\varepsilon$, $S$, $U_q(\mathfrak g)$, $[n]_q$, $R$, $\check R$, $B(\lambda)$, $\mu_k$.
- Results: $kQ$ is hereditary (standard resolution); Gabriel's theorem (reflection functors as Weyl reflections); representations of $U_q(\mathfrak{sl}_2)$ for generic $q$ (L3); braid group representations from $R$-matrices (L2); Laurent phenomenon and finite-type classification of cluster algebras (L2).

## Removal test
D-RA loses its central topic; D-QA loses its foundation, quantum groups; D-RT loses quiver varieties, crystals and categorification inputs; D-CO loses cluster algebras and crystal combinatorics.

## Builder notes
Schiffler for quivers and AR theory; Etingof et al. ch. 6 for a short proof of
Gabriel's theorem; Kassel for Hopf algebras and $U_q(\mathfrak{sl}_2)$; Jantzen for
representations; Hong-Kang for crystals; Fomin-Williams-Zelevinsky for cluster algebras; EGNO
only for definitions. Pitfall: conventions for $U_q$ (generators $K$ versus $q^H$, coproduct
side) vary; choose Jantzen's and keep it.
