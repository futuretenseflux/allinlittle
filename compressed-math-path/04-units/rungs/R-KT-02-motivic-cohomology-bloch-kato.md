---
id: R-KT-02
title: 'Motivic cohomology and the Bloch-Kato theorem'
kind: field
hours: 22
requires: [R-KT-01, T10.06, T10.08, T07.11]
destinations: [D-KT]
moves_used: [TRANSLATE, LINEARIZE, OBSTRUCT, CHARACTERIZE, DUALIZE]
cast: [cubics, padics, finite-fields]
sources: ['Mazza, Voevodsky and Weibel, Lecture Notes on Motivic Cohomology (Clay Math. Monographs 2, AMS, 2006)', 'Haesemeyer and Weibel, The Norm Residue Theorem in Motivic Cohomology (Annals of Math. Studies 200, Princeton, 2019)', 'Voevodsky, On motivic cohomology with Z/l-coefficients, arXiv:0805.4430 (Ann. of Math. 174, 2011)', 'Weibel, The K-book, ch. III and V', 'Morel and Voevodsky, A^1-homotopy theory of schemes, Publ. IHES 90 (1999)', 'Elmanto and Morrow, Motivic cohomology of equicharacteristic schemes, arXiv:2309.08463']
---
# R-KT-02 Motivic cohomology and the Bloch-Kato theorem

## Purpose
The reader meets the arithmetic-geometric side of K-theory: Milnor K-theory, Galois cohomology, motivic cohomology and the norm residue isomorphism theorem. Afterwards the reader can read statements and architecture of the proof of the Bloch-Kato conjecture and the modern papers that extend motivic cohomology to singular and mixed-characteristic schemes.

## Reader arrives knowing
- Milnor K-theory and Steinberg symbols, localization and dévissage for K-theory (R-KT-01).
- Galois cohomology of fields: $H^1$ and Kummer theory, Hilbert 90 (T05.08, T10.06), group cohomology (T07.11). Shared rung S13 is recommended but not required.
- Smooth varieties, cycles and Chow groups at the level of T10.08.
- Spectral sequences from a filtration (S02).

## Narrative arc
- Hook: for a field $F$ containing a primitive $\ell$th root of unity, Kummer theory gives $F^\times/\ell\cong H^1(F,\mu_\ell)$. Cup products turn this into a map $K_n^M(F)/\ell\to H^n(F,\mu_\ell^{\otimes n})$. Is it an isomorphism for all $n$?
- Turn: motivic cohomology $H^{p,q}(X,\mathbb{Z})$ refines Chow groups and K-theory by a weight $q$. The conjecture becomes a statement about weight $n$ in degree $n$ and the Beilinson-Lichtenbaum comparison with etale cohomology.
- Payoff: Voevodsky's and Rost's proof, and the consequence for K-groups of fields and of rings of integers.

## Beats
1. [MOVE:TRANSLATE] Milnor K-theory to Galois cohomology: the norm residue map $K_n^M(F)/\ell\to H^n_{\mathrm{et}}(F,\mu_\ell^{\otimes n})$ is well defined because the Steinberg relation holds in Galois cohomology (Kummer and cup products, L3). Kernel: $a\cup(1-a)=0$ in $H^2(F,\mu_\ell^{\otimes2})$ because $x^\ell=a$ and $y^\ell=1-a$ define a norm from a cyclic extension.
2. [NEW] The statement of Bloch-Kato (the norm residue isomorphism theorem) and its special cases: $n=1$ (Hilbert 90), $n=2$ (Merkurjev-Suslin), $\ell=2$ (Milnor conjecture, Voevodsky, Fields Medal 2002). Applications: structure of Galois cohomology of fields is generated in degree 1; $K$-groups of local fields. Quadratic form consequences (Pfister forms and the Milnor conjecture on quadratic forms, statement).
3. [NEW] Motivic cohomology: Bloch's cycle complex $\mathbb{Z}(q)$ and Suslin-Voevodsky's construction via finite correspondences (statements); $H^{p,q}$ of a point recovers $K_q^M$ when $p=q$; Beilinson-Soulé vanishing conjecture (statement, open). Kernel: motivic cohomology of weight $q$ is homotopy invariant and has transfers.
4. [MOVE:LINEARIZE] The motivic spectral sequence from $H^{p,q}$ to $K_{2q-p}$ for smooth varieties (Bloch-Lichtenbaum, Friedlander-Suslin, Levine), the weight filtration of K-theory; $K_1,K_2$ in this language. Chow groups as $H^{2q,q}$.
5. [MOVE:CHARACTERIZE] Beilinson-Lichtenbaum: $\mathbb{Z}/\ell(q)\to R\varepsilon_*\mu_\ell^{\otimes q}$ is a quasi-isomorphism in degrees at most $q$; its equivalence with the Bloch-Kato conjecture (statement, L2), and the structure of the proof by Voevodsky and Rost: Steenrod operations on motivic cohomology, norm varieties, the Rost motive, and the motivic homotopy category (all L1; the architecture only).
6. [MOVE:OBSTRUCT] Consequences for K-theory: the Quillen-Lichtenbaum conjecture and its resolution; values of $K_*(\mathbb{Z})$ at odd primes, with the connection to Bernoulli numbers and the Vandiver conjecture (statements); failure of motivic cohomology for singular schemes with classical definitions and the Elmanto-Morrow cure via cyclic homology.
7. [NEW] The motivic homotopy category (Morel-Voevodsky): $\mathbb{A}^1$-homotopy theory and $\mathbf{SH}(k)$ as a stable $\infty$-category in which motivic cohomology is represented (L1); how $\mathbb{A}^1$-invariance forces the use of trace methods in the next rung.

## Problems
**P1** [forge · prove · tags: TRANSLATE] @beat-1 — Show that cup product of Kummer classes $(a)\cup(1-a)$ vanishes in $H^2(F,\mu_\ell^{\otimes2})$ when $\mu_\ell\subseteq F$ (the Steinberg relation). *Why:* the reader checks that the norm residue map is well defined.
**P2** [wield · compute · tags: COMPUTE] @beat-2 — For $F=\mathbb{Q}_p$ and $\ell\mid p-1$, compute $H^2(F,\mu_\ell^{\otimes2})$ by local duality and check $K_2^M(\mathbb{Q}_p)/\ell\cong\mu_\ell$. *Why:* the norm residue isomorphism in a case the reader owns from local class field theory.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — Show that for a finite field $F$ containing $\mu_\ell$, $K_n^M(F)/\ell=0$ for $n\ge2$ and compare with Galois cohomology $H^n(F,\mu_\ell^{\otimes n})$ for $n\ge 2$. *Why:* the easiest nontrivial agreement.
**P4** [forge · prove · tags: LINEARIZE] @beat-4 — Given the motivic spectral sequence $E_2^{p,q}=H^{p-q,-q}(X,\mathbb{Z})\Rightarrow K_{-p-q}(X)$, show that for a smooth projective curve $X$ over a field, $K_0(X)\otimes\mathbb{Q}$ has graded pieces $CH^0(X)_{\mathbb{Q}}$ and $CH^1(X)_{\mathbb{Q}}$ (rank and determinant). *Why:* the weight filtration made concrete on a curve.
**P5** [probe · explain · tags: OBSTRUCT] @beat-6 — Explain why the naive definition of motivic cohomology by Bloch cycle complexes would give a $\mathbb{A}^1$-invariant theory and so cannot see $NK_0$ of a singular ring; say what the trace-method definition keeps. *Why:* the transition from classical to modern motivic cohomology.
**P6** [connect · explain · tags: DUALIZE] @beat-5 — State Poincare duality in motivic cohomology for smooth projective varieties of dimension $d$ with the shifts $(d)[2d]$, and recover the pairing on $CH^*$. *Why:* ties the new cohomology to the duality the reader has used since T07.12.

## Leaves the reader with
- Terms: norm residue map; Bloch-Kato conjecture; motivic cohomology $H^{p,q}$; cycle complex; weight; Beilinson-Lichtenbaum; motivic spectral sequence; $\mathbb{A}^1$-homotopy.
- Results: the Steinberg relation holds in Galois cohomology (kernel: $a\cup(1-a)=0$ through a norm). Norm residue isomorphism theorem (statement, architecture of proof). Beilinson-Lichtenbaum (statement).
- Moves: TRANSLATE between K-theory and cohomology of the Galois group.

## Removal test
Without it, D-KT loses the Bloch-Kato theorem and the Quillen-Lichtenbaum conclusions; D-NTA loses the arithmetic of $K_2$ and $K_3$; D-AG loses weight filtrations on K-theory.

## Builder notes
Weibel's K-book ch. III and V for symbols; Mazza-Voevodsky-Weibel for beats 3 and 4; Haesemeyer-Weibel for the architecture of beat 5. Check dates and the status of the Vandiver conjecture and of Beilinson-Soulé at build time. The proofs beyond statements are outside this ladder; say so plainly.
