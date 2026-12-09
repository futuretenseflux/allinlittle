---
id: R-FA-01
title: 'Banach space structure: bases, weak compactness and exotic spaces'
kind: field
hours: 22
requires: [T09.01, T09.02, T09.03]
destinations: [D-FA]
moves_used: [COMPLETE, COMPACTIFY, DUALIZE, OBSTRUCT, CHARACTERIZE]
cast: [function-spaces, monsters]
sources: ['Albiac and Kalton, Topics in Banach Space Theory, 2nd ed., GTM 233, Springer 2016', 'Lindenstrauss and Tzafriri, Classical Banach Spaces I: Sequence Spaces, Springer 1977', 'Diestel, Sequences and Series in Banach Spaces, GTM 92, Springer 1984', 'Godefroy and Kalton, Lipschitz-free Banach spaces, Studia Math. 159 (2003)', 'Argyros and Haydon, arXiv:0903.3921 (Acta Math. 2011)']
---
# R-FA-01 Banach space structure: bases, weak compactness and exotic spaces

## Purpose
The reader learns to take a Banach space apart: find a basis, find copies of $\ell^p$ or $c_0$ inside it, decide what is weakly compact, and see where infinite-dimensional pathologies live. This is the vocabulary of every paper in the structure theory of Banach spaces, and it makes the Argyros-Haydon solution of the scalar-plus-compact problem readable in outline.

## Reader arrives knowing
- Banach spaces, duals, Hahn-Banach, the three Baire consequences, reflexivity (T09.01).
- Weak and weak-star topologies, Banach-Alaoglu, Krein-Milman, weak lower semicontinuity (T09.02).
- Compact operators, finite-rank approximation, spectrum (T09.03).
- The failures of the monster list: a norm-bounded sequence with no convergent subsequence (monsters).

## Narrative arc
- Hook: in $\ell^2$ every vector is a sum of its coordinates. Which Banach spaces allow this, and what does a space without it look like?
- Turn: coordinates exist (Schauder bases) but can behave conditionally; weak compactness, not norm compactness, is the right notion of smallness, and it is detected by sequences inside $\ell^1$ and $c_0$.
- Payoff: a space whose only operators are scalars plus compacts exists.
- Cliffhanger: how far can a space be from Hilbert space locally? That is the next rung.

## Beats
1. [NEW] Schauder bases and basic sequences (L3). Coordinate functionals are continuous and partial-sum projections are uniformly bounded (basis constant). Bases of $\ell^p$, $c_0$; the Schauder system in $C[0,1]$; the Haar basis in $L^p$, $1<p<\infty$ (L2). Kernel: renorm by $\sup_n\|P_nx\|$ and apply the closed graph theorem.
2. [MOVE:COMPLETE] Perturbation and selection (L3): small perturbations of basic sequences stay basic; Mazur's theorem that every infinite-dimensional Banach space has an infinite basic sequence; the Bessaga-Pelczynski selection principle (L2). Unconditional bases, the summing basis of $c_0$ as a conditional one.
3. [MOVE:COMPACTIFY] Weak compactness (L3 for Eberlein-Smulian, L2 for James): a set is weakly compact exactly when weakly sequentially compact; James's theorem that a space is reflexive iff every functional attains its norm. Schur property of $\ell^1$; Rosenthal's $\ell^1$ theorem (L2): a bounded sequence has a weakly Cauchy subsequence or a subsequence equivalent to the $\ell^1$ basis. Kernel of the dichotomy: Ramsey theory on subsequences.
4. [MOVE:DUALIZE] Universality (L3): every separable Banach space embeds isometrically in $C[0,1]$ and is a quotient of $\ell^1$. Complemented subspaces, Pelczynski decomposition, $\ell^p$ and $c_0$ are prime (L2); Sobczyk's theorem and the failure of complementation of $c_0$ in $\ell^\infty$ (L2).
5. [MOVE:OBSTRUCT] The approximation property: when compact operators are limits of finite-rank ones. Grothendieck's reformulation; Enflo's counterexample and Szankowski's for $\mathcal B(H)$ (L1). The obstruction is a failure of finite-dimensional structure to assemble.
6. [NEW] Exotic spaces (L1-L2): Tsirelson's space (no $\ell^p$ or $c_0$ inside), hereditarily indecomposable spaces, Gowers's dichotomy, and the Argyros-Haydon space on which every operator is scalar plus compact. Say plainly what is built (a tree-indexed norm by iterated constraints) and why it kills operators.
7. [MOVE:CHARACTERIZE] Lipschitz-free spaces (L2): the universal Banach space $F(M)$ linearizing Lipschitz maps out of a pointed metric space $M$; Mazur-Ulam; the dictionary between metric and Banach structure, and the extreme point and approximation questions that are live now.

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — If $(e_n)$ is a Schauder basis, show that $\sup_n\|P_n\|<\infty$ by showing that $X$ is complete under the larger norm $|||x|||=\sup_n\|P_nx\|$ and applying the open mapping theorem to the identity map. *Why:* this is the proof that coordinates are continuous, used in every later basis argument.
**P2** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Show that the vectors $s_n=e_1+\dots+e_n$ form a basis of $c_0$ that is not unconditional, using that $\|\sum a_ns_n\|=\sup_k|\sum_{n\ge k}a_n|$ and comparing the coefficients $a_n=(-1)^n$ with $a_n=1$ for $n\le N$. *Why:* shows a basis can exist and coordinates still not be summable in any order.
**P3** [wield · prove · tags: COMPACTIFY] @beat-3 — Prove that $\ell^1$ has the Schur property: weakly convergent sequences converge in norm. *Why:* a first gliding-hump argument, and the reason weak compactness in $\ell^1$ is subtle.
**P4** [wield · prove · tags: DUALIZE] @beat-4 — Show that every separable Banach space is a quotient of $\ell^1$ and embeds in $\ell^\infty$. *Why:* the two universality statements, with their dual pair of proofs.
**P5** [connect · explain · tags: COMPACTIFY] @beat-3 — Explain why the unit ball of a reflexive space is weakly sequentially compact, why the unit ball of $\ell^1$ is not, and what Rosenthal's theorem says it must contain instead. *Why:* ties the new theorem to the direct method of T09.02.
**P6** [probe · prove · tags: OBSTRUCT] @beat-5 — If $X$ has the approximation property and $T\colon Y\to X$ is compact, show $T$ is a norm limit of finite-rank operators. *Why:* the reason the property matters for compact operators.
**P7** [forge · prove · tags: CHARACTERIZE] @beat-7 — Show that the pair $(F(M),\delta)$ with the universal property for Lipschitz maps vanishing at the base point is unique up to isometric isomorphism. *Why:* practice CHARACTERIZE in a new setting before constructing anything.

## Leaves the reader with
- Terms: Schauder basis, basis constant, basic sequence, unconditional, weakly compact, Schur property, approximation property, hereditarily indecomposable, Lipschitz-free space.
- Results: Eberlein-Smulian; James (L2); Rosenthal's $\ell^1$ theorem (L2); every separable space is a quotient of $\ell^1$; Enflo's example exists (L1); scalar-plus-compact spaces exist (L1).

## Removal test
Without this rung the reader cannot read the structure-theory half of math.FA, and F2 candidates on Banach-space constructions are closed.

## Builder notes
Follow Albiac-Kalton chapters 1, 2, 3 and 5 for beats 1 to 4, Diestel for weak compactness, Godefroy-Kalton for beat 7. For beat 6 give the construction idea from the introduction to Argyros-Haydon; do not attempt the proof. Check the current status of the Lipschitz-free extreme point problem (Aliaga-Pernecka-Smith, arXiv:2412.04312) before writing it.
