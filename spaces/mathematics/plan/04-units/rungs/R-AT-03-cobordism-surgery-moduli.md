---
id: R-AT-03
title: 'Cobordism, surgery and moduli of manifolds'
kind: field
hours: 24
requires: [R-AT-01, S06, S11]
destinations: [D-AT]
moves_used: [TRANSLATE, DEFORM, OBSTRUCT, COMPUTE, GLUE]
cast: [sphere, torus, three-sphere]
sources: ['Milnor and Stasheff, Characteristic Classes (Princeton, 1974)', 'Kervaire and Milnor, Groups of homotopy spheres I, Ann. of Math. 77 (1963)', 'Lueck, A basic introduction to surgery theory (ICTP lecture notes, 2002)', 'Wall, Surgery on Compact Manifolds (2nd ed., AMS, 1999)', 'Galatius and Randal-Williams, Moduli spaces of manifolds: a user guide, arXiv:1811.08151', 'Galatius and Randal-Williams, Monoids of moduli spaces of manifolds, arXiv:0905.2855', 'Galatius and Randal-Williams, Homological stability for moduli spaces of high dimensional manifolds, arXiv:1203.6830']
---
# R-AT-03 Cobordism, surgery and moduli of manifolds

## Purpose
The reader sees how the homotopy theory of R-AT-01 and R-AT-02 classifies manifolds: Thom's cobordism rings, Kervaire and Milnor's exotic spheres, surgery theory in outline, and the modern theory that identifies classifying spaces of diffeomorphism groups with infinite loop spaces of Thom spectra. Afterwards the reader can read the abstracts and introductions of papers on moduli spaces of manifolds and homological stability.

## Reader arrives knowing
- Smooth manifolds, transversality, Sard (T08.01, T08.02) and the degree.
- Characteristic classes, Thom spaces, Thom isomorphism and the Pontryagin and Stiefel-Whitney classes (S06).
- Stable homotopy groups, the Adams spectral sequence and the $J$-homomorphism (R-AT-01).
- Representability and the stable category at level L2 (S11).

## Narrative arc
- Hook: there are exactly 28 smooth structures on $S^7$ up to orientation-preserving diffeomorphism. Why that number?
- Turn: Pontryagin and Thom turn a geometric question (which manifolds bound) into a homotopy question (maps into a Thom spectrum). TRANSLATE once and the machinery of stable homotopy applies.
- Payoff: the classification of homotopy spheres through surgery and stable stems, and Madsen-Weiss and its descendants, where $B\mathrm{Diff}$ becomes a loop space of a Thom spectrum.

## Beats
1. [MOVE:TRANSLATE] The Pontryagin-Thom construction: framed cobordism classes of $n$-manifolds in $\mathbb{R}^{n+k}$ equal $\pi_{n+k}(S^k)$, and so framed cobordism is $\pi_n^s$. Generalization: $\Omega_n^\xi\cong\pi_n(M\xi)$ for a stable normal structure $\xi$ (L3 for the framed case, L2 in general). Kernel: collapse the complement of a tubular neighborhood to the Thom space, and transversality inverts the construction.
2. [MOVE:COMPUTE] Thom's computation: $\Omega_*^O$ is a polynomial ring over $\mathbb{F}_2$ (statement, L2); $\Omega_*^{SO}\otimes\mathbb{Q}=\mathbb{Q}[\mathbb{CP}^2,\mathbb{CP}^4,\dots]$ via Pontryagin numbers; the signature as a cobordism invariant (L2). Tie to $MU$ of R-AT-02.
3. [NEW] Exotic spheres: the group $\Theta_n$ of homotopy $n$-spheres under connected sum; Kervaire and Milnor's exact sequence $0\to bP_{n+1}\to\Theta_n\to\pi_n^s/\operatorname{im}J$ (statement, L2), with $bP_{4k}$ cyclic and of order given by a Bernoulli-number formula; $|\Theta_7|=28$. Kernel: a homotopy sphere bounds a parallelizable manifold up to the stable obstruction in coker $J$.
4. [MOVE:DEFORM] Surgery: modify a manifold by cutting out $S^p\times D^{q}$ and gluing in $D^{p+1}\times S^{q-1}$; the Wall surgery exact sequence in outline (L2); the h-cobordism theorem and the Poincare conjecture in dimension at least 5 as consequences (statements); the Kervaire invariant as the obstruction in dimension $4k+2$, which connects back to the elements $h_j^2$ of R-AT-01.
5. [NEW] The cobordism category and Galatius-Madsen-Tillmann-Weiss: $B\mathrm{Cob}_d\simeq\Omega^{\infty-1}MTO(d)$, where $MTO(d)$ is the Thom spectrum of the negative of the tautological bundle; Madsen-Weiss as the corollary that the stable cohomology of the mapping class groups is that of $\Omega^\infty MTSO(2)$ (statement; proof architecture L1).
6. [MOVE:GLUE] Homological stability and the group completion of moduli of manifolds: the monoid of moduli spaces under boundary connected sum, $\Omega B M\simeq\mathbb{Z}\times M_\infty^+$ (Galatius and Randal-Williams, statement), and the modern high-dimensional version for $W_g=\#^g(S^n\times S^n)$. This is the passage from Madsen-Weiss to the research literature of D-AT and D-GT.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-1 — Show that framed cobordism classes of 1-manifolds in $\mathbb{R}^{2+k}$, with the Lie group framing of the circle, give a generator of $\pi_1^s\cong\mathbb{Z}/2$, and explain why the other framing is null-cobordant. *Why:* the reader sees $\eta$ geometrically.
**P2** [wield · prove · tags: COMPUTE] @beat-2 — Prove that the signature is a cobordism invariant of closed oriented $4k$-manifolds and that $\sigma(\mathbb{CP}^2)=1$, so $\Omega_4^{SO}$ has an element of infinite order. *Why:* first computation in an oriented cobordism ring.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Using $|bP_{4k}|=2^{2k-2}(2^{2k-1}-1)\cdot\operatorname{num}(4B_{2k}/k)$, where $B_j$ is the $j$th Bernoulli number and num denotes the numerator in lowest terms, compute $|bP_8|=28$ and $|bP_{12}|=992$. *Why:* the 28 of the hook, from a formula.
**P4** [forge · construct · tags: DEFORM] @beat-4 — Carry out surgery on an embedded $S^1\subseteq T^2$ that is not null-homotopic and say what manifold results; do the same for a null-homotopic circle. *Why:* the smallest example of DEFORM and of the effect of surgery on topology.
**P5** [wield · explain · tags: TRANSLATE] @beat-5 — Show that the Thom spectrum $MTSO(2)$ has rational cohomology of rank one in each even degree starting from $-2$, and deduce that the rational cohomology of $\Omega^\infty_0MTSO(2)$ is a polynomial ring on classes of degrees $2,4,6,\dots$ (the Mumford classes $\kappa_i$). *Why:* the rational shadow of Madsen-Weiss, computable from Thom iso and rational stable homotopy equals homology.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A student claims that $B\mathrm{Diff}(\Sigma_g)$ stabilizes as $g\to\infty$ for the same reason $\pi_n^s$ stabilizes. Say what is true (homology stabilizes, homotopy does not) and where the group completion enters. *Why:* distinguishes homological stability from Freudenthal.

## Leaves the reader with
- Terms: framed and oriented cobordism; Pontryagin-Thom construction; $M\xi$ and $MTO(d)$; homotopy sphere; $bP_{n+1}$; surgery; the cobordism category; homological stability.
- Results: $\Omega_n^{fr}\cong\pi_n^s$ (collapse onto the Thom space); Kervaire-Milnor sequence; $B\mathrm{Cob}_d\simeq\Omega^{\infty-1}MTO(d)$ (statement); rational Madsen-Weiss.
- Moves: TRANSLATE, from geometry to stable homotopy.

## Removal test
Without it, D-AT loses the manifold-facing half of the field and D-GT loses the homotopy-theoretic route to exotic spheres and moduli spaces. D-DG loses nothing essential.

## Builder notes
Milnor-Stasheff for beats 1 and 2; Kervaire-Milnor and Lueck for 3 and 4; the user guide for 5 and 6 (it is a survey, so use it as a guide to the original papers). Check the $bP$ formula against Kervaire-Milnor and Brumfiel at build time. State clearly which parts are only outlined. The 2023 to 2026 literature on diffeomorphism groups of discs and spheres moves quickly; leave it to F1.
