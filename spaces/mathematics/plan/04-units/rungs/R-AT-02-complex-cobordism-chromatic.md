---
id: R-AT-02
title: 'Complex cobordism and chromatic homotopy theory'
kind: field
hours: 24
requires: [R-AT-01, S06, S12]
destinations: [D-AT]
moves_used: [LOCALIZE, SPLIT, CHARACTERIZE, TRANSLATE, OBSTRUCT]
cast: [circle, finite-fields, padics]
sources: ['Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (2nd ed., AMS Chelsea, 2004)', 'Lurie, Chromatic Homotopy Theory (Harvard course 252x, lecture notes, online)', 'Quillen, On the formal group laws of unoriented and complex cobordism theory, Bull. AMS 75 (1969)', 'Devinatz, Hopkins and Smith, Nilpotence and stable homotopy theory I, Ann. of Math. 128 (1988)', 'Hopkins and Smith, Nilpotence and stable homotopy theory II, Ann. of Math. 148 (1998)', 'Hovey and Strickland, Morava K-theories and localization, Mem. AMS 139 (1999)', 'Burklund, Hahn, Levy and Schlank, K-theoretic counterexamples to Ravenel telescope conjecture, arXiv:2310.17459']
---
# R-AT-02 Complex cobordism and chromatic homotopy theory

## Purpose
The reader learns the organizing principle of stable homotopy: formal group laws stratify spectra into layers by height. Afterwards they can read the statements and abstracts of chromatic papers (nilpotence, telescope conjecture, redshift, chromatic Nullstellensatz) and place each in the picture.

## Reader arrives knowing
- The Adams spectral sequence and the Steenrod algebra as a Hopf algebra (R-AT-01).
- Thom spectra, Thom isomorphism, complex orientation of K-theory and Chern classes (S06).
- $E_\infty$-rings and the $\infty$-category of spectra; Bousfield localization at L2 (S12, S11).
- Formal power series, $p$-adic numbers (T10.02), and $\mathbb{F}_p$ and its extensions (cast `finite-fields`).

## Narrative arc
- Hook: the sphere spectrum is hard, but the complex cobordism spectrum $MU$ has homotopy $\mathbb{Z}[x_1,x_2,\dots]$, a polynomial ring. How much of the sphere can be recovered from it?
- Turn: $MU$ carries the universal formal group law. Orientations of a ring spectrum are formal group laws, so questions about spectra become questions about one-dimensional commutative groups, and these have an invariant, height.
- Payoff: the chromatic filtration of the stable category, the nilpotence theorem, and the news that the telescope conjecture is false.

## Beats
1. [NEW] Complex orientations: a ring spectrum $E$ is complex oriented if $E^*(\mathbb{CP}^\infty)=E^*[[x]]$. Then $E^*(\mathbb{CP}^\infty\times\mathbb{CP}^\infty)$ gives a formal group law $F(x,y)=x+y+\cdots$. Examples: $H\mathbb{Z}$ (additive), $KU$ (multiplicative, with the Bott element). Kernel: the tensor product of line bundles gives $\mathbb{CP}^\infty\times\mathbb{CP}^\infty\to\mathbb{CP}^\infty$.
2. [MOVE:CHARACTERIZE] $MU$ is the universal complex-oriented theory, and Quillen's theorem: $\pi_*MU$ is the Lazard ring $L$, the ring classifying formal group laws, and $L\cong\mathbb{Z}[x_1,x_2,\dots]$ with $|x_i|=2i$. Proof architecture at L2 (Lazard's theorem from the cohomology of the formal group, Quillen's computation). Kernel: the universal property of $MU$ and of $L$ match because both classify the same data.
3. [NEW] $MU_*MU=MU_*[b_1,b_2,\dots]$ as a Hopf algebroid: pairs of formal group laws with a strict isomorphism. The Adams-Novikov spectral sequence $\operatorname{Ext}_{MU_*MU}(MU_*,MU_*)\Rightarrow\pi_*S$ as the cobordism-based analog of R-AT-01; $p$-typical formal group laws and $BP$ (L2).
4. [MOVE:LOCALIZE] Height: over a field of characteristic $p$, $[p](x)=ux^{p^n}+\cdots$ defines the height $n$ of a formal group law (the multiplicative law over $\mathbb{F}_p$ has height 1). Lubin-Tate theory and the classification of height-$n$ laws over a separably closed field (Lazard, stated), Morava $E$-theory $E_n$ and Morava K-theory $K(n)$ (L2); Landweber exactness (statement and use).
5. [NEW] The chromatic filtration and the ladder $L_nS$: Bousfield localization at $E(n)$ and at $K(n)$; chromatic fracture squares (L2); chromatic convergence of Hopkins and Ravenel (statement). Examples: height 0 is rational homotopy; height 1 is the $J$-spectrum seen in R-AT-01.
6. [MOVE:OBSTRUCT] The nilpotence theorem (Devinatz, Hopkins and Smith): a self-map of a finite spectrum is nilpotent exactly when it is nilpotent in $MU$-homology; a ring spectrum element killed by $MU$ is nilpotent. Corollaries: Nishida's theorem, the thick subcategory theorem and the periodicity theorem, with $v_n$ self-maps (L1 for proofs).
7. [RETURN:circle] The frontier picture: the telescope conjecture, true at heights 0 and 1 and shown in 2023 to fail at every height at least 2 (Burklund, Hahn, Levy, Schlank), the chromatic Nullstellensatz (Burklund, Schlank, Yuan), and redshift (Hahn-Wilson, Land-Mathew-Meier-Tamme, seen again in D-KT). Statement level only; the reader leaves able to say what each result changes.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-1 — Show that the multiplicative formal group law of $KU$ is $x+y+\beta xy$ (up to sign convention for the Bott class $\beta$) and compute $[2](x)$. *Why:* the first nontrivial formal group law, which also appears in D-KT.
**P2** [wield · compute · tags: LOCALIZE] @beat-4 — Show that $F(x,y)=x+y+xy$ over $\mathbb{F}_p$ has $[p](x)=x^p$, hence height 1, and that the additive law over $\mathbb{F}_p$ has $[p](x)=0$ (height $\infty$). *Why:* the first two heights by direct computation.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that $L_1\cong\mathbb{Z}$, generated by the coefficient of $xy$ in the universal law, and that this coefficient is the class of $\mathbb{CP}^1$ in $\pi_2MU$ up to sign. *Why:* the reader sees degree 2 of Quillen's theorem by hand.
**P4** [connect · prove · tags: OBSTRUCT] @beat-6 — Assume the nilpotence theorem. Show that every element of positive degree in $\pi_*S$ is nilpotent (Nishida's theorem), using that $MU_*$ is concentrated in even degrees and torsion-free, and that $\pi_*S$ is torsion in positive degrees. *Why:* a theorem the reader met in R-AT-01 gets a conceptual proof.
**P5** [wield · explain · tags: LOCALIZE, SPLIT] @beat-5 — State the chromatic fracture square for $L_nX$ in terms of $L_{n-1}X$, $L_{K(n)}X$ and $L_{n-1}L_{K(n)}X$, and explain in words why it reduces computing $L_nS$ to a $K(n)$-local part and gluing data. *Why:* SPLIT and LOCALIZE together, in the setting where they do the most work.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — Say what the telescope conjecture asserts, what is true at height 1, and what the 2023 result changes about the relation between $T(n)$-local and $K(n)$-local theories. *Why:* separates the proved from the refuted.

## Leaves the reader with
- Terms: complex orientation; formal group law; Lazard ring; $MU$, $BP$; Hopf algebroid; height; Lubin-Tate theory; Morava $K$- and $E$-theory; chromatic localization; $v_n$-self map; telescope conjecture.
- Results: $\pi_*MU\cong L\cong\mathbb{Z}[x_1,x_2,\dots]$ (kernel: universality on both sides). The nilpotence theorem (statement and corollaries, L1 for proof). The chromatic tower and chromatic convergence (statements).
- Moves: LOCALIZE as chromatic localization; SPLIT as the fracture square.

## Removal test
Without it, D-AT cannot read any modern work on $K(n)$-local homotopy, redshift or purity; D-KT loses the language of height and the telescope conjecture used in its trace-methods papers.

## Builder notes
Ravenel is the full reference; Lurie's lecture notes are shorter and in the $\infty$-categorical style used by recent papers, and should guide the narrative. Prove nothing from the nilpotence theorem beyond its corollaries. At build time check the current status of the telescope conjecture and of the redshift theorem (Hahn-Wilson and Land-Mathew-Meier-Tamme) against the live literature. Pitfall: grading conventions for formal group laws; fix one.
