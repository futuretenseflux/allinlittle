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
