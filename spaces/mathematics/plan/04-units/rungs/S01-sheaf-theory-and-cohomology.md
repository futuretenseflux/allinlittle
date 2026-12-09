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
