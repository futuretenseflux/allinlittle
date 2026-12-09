---
id: R-KT-01
title: 'Algebraic K-theory: from K_0 to the Waldhausen and stable-category construction'
kind: field
hours: 22
requires: [S11, S12, S02, T05.07]
destinations: [D-KT]
moves_used: [LINEARIZE, CHARACTERIZE, LOCALIZE, OBSTRUCT, COMPUTE]
cast: [integers, finite-fields, polynomials]
sources: ['Weibel, The K-book: an introduction to algebraic K-theory (AMS, GSM 145, 2013)', 'Milnor, Introduction to Algebraic K-theory (Princeton, 1971)', 'Quillen, Higher algebraic K-theory I, Lecture Notes in Math. 341 (1973)', 'Blumberg, Gepner and Tabuada, A universal characterization of higher algebraic K-theory, arXiv:1001.2282', 'Land and Tamme, On the K-theory of pullbacks, arXiv:1808.05559', 'Burklund and Levy, On the K-theory of regular coconnective rings, arXiv:2112.14723']
---
# R-KT-01 Algebraic K-theory: from K_0 to the Waldhausen and stable-category construction

## Purpose
The reader learns what algebraic K-theory measures, can compute its low-degree groups, and can use K-theory as a functor on stable $\infty$-categories with its localization and additivity properties. This is the language of every later rung and of the trace-methods literature.

## Reader arrives knowing
- Modules, projective modules and the Grothendieck group of a monoid at the level of T05.07 and T05.13.
- Homotopy theory: the plus construction and loop spaces at L2, the stable category (S11).
- Stable $\infty$-categories and the $\infty$-category of spectra (S12).
- Derived categories, spectral sequences and localization sequences (S02).
- Ext, Tor and group homology (T07.11).

## Narrative arc
- Hook: three invariants of a ring $R$ look unrelated: the class group of projective modules, the units modulo elementary matrices, and the tame symbol. They are $K_0$, $K_1$ and $K_2$. What is the space of which they are the homotopy?
- Turn: build the group completion of a symmetric monoidal category and then do it again, LINEARIZE the category of modules into a spectrum. Quillen's plus and $Q$ constructions give the same answer as Waldhausen's $S_\bullet$ and the stable-category formulation.
- Payoff: K-theory as a functor from stable $\infty$-categories to spectra characterized by additivity and localization, so that computations reduce to fiber sequences.

## Beats
1. [NEW] $K_0$ and $K_1$: the Grothendieck group of finitely generated projectives; $K_0$ of a field, of a Dedekind domain ($\mathbb{Z}\oplus\operatorname{Pic}$); $K_1(R)=GL(R)^{\mathrm{ab}}$, Whitehead's lemma and $SK_1$; $K_1$ of a field is the unit group. Kernel: Whitehead's lemma, that the elementary matrices are the commutator subgroup of $GL$.
2. [NEW] $K_2$ and Milnor's symbols: $K_2$ as the central extension of $E(R)$ (Steinberg group); for a field, Matsumoto's theorem presents $K_2(F)$ by symbols $\{a,b\}$ with bilinearity and the Steinberg relation $\{a,1-a\}=1$ (statement, L2). Milnor K-theory $K^M_n(F)$ as the tensor algebra of units modulo Steinberg relations, defined for use in R-KT-02.
3. [MOVE:LINEARIZE] Higher K-theory: Quillen's plus construction $K_n(R)=\pi_n(BGL(R)^+)$ (L2), Quillen's $Q$-construction for exact categories (statement); the theorem $K_{2i-1}(\mathbb{F}_q)=\mathbb{Z}/(q^i-1)$, $K_{2i}(\mathbb{F}_q)=0$ (statement and idea, L2). Kernel: the plus construction kills the perfect commutator subgroup without changing homology.
4. [MOVE:CHARACTERIZE] Waldhausen's $S_\bullet$ and the modern definition: algebraic K-theory as a functor $K\colon\mathrm{Cat}^{\mathrm{perf}}_\infty\to\mathrm{Sp}$ from small stable $\infty$-categories, characterized as the universal additive invariant (additivity theorem; Blumberg-Gepner-Tabuada). The nonconnective version via the Bass construction and the fundamental theorem $K(R[t,t^{-1}])\simeq K(R)\oplus\Sigma K(R)\oplus NK_+(R)\oplus NK_-(R)$ (statement). Kernel: split exact sequences go to direct sums.
5. [MOVE:LOCALIZE] The localization sequence $K(\mathcal{A})\to K(\mathcal{B})\to K(\mathcal{B}/\mathcal{A})$ for Verdier sequences of stable $\infty$-categories, dévissage and the projective bundle formula as consequences; localizing invariants. Examples: $K(R)\to K(R[1/f])$ with fiber $K$ of $f$-torsion modules (proof sketch, L2).
6. [MOVE:OBSTRUCT] What K-theory does not satisfy: $\mathbb{A}^1$-invariance fails for singular rings (the failure is $NK$), excision fails; Land-Tamme's formula for K-theory of pullbacks as the corrected version; Burklund-Levy's regularity statement for coconnective rings; nilpotent extensions and the need for trace methods (R-KT-03). Kernel: an invariant that is not nil-invariant forces nonzero relative terms.
7. [RETURN:integers] Rational and arithmetic computations of $K_*(\mathbb{Z})$: Borel's rank theorem (statement); $K_1(\mathbb{Z})=\mathbb{Z}/2$, $K_2(\mathbb{Z})=\mathbb{Z}/2$, and the pointer from the torsion of $K_*(\mathbb{Z})$ to Bernoulli numbers and the Quillen-Lichtenbaum conjecture (L1; proved from the Bloch-Kato theorem in R-KT-02).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-1 — Compute $K_0(\mathbb{Z}[\sqrt{-5}])$ and $K_0(k[x,y]/(y^2-x^3))$ in terms of the Picard group, and show that for the cusp the Picard group is the additive group of $k$, so $K_0$ is not $\mathbb{Z}$. *Why:* the reader meets the class group as $K_0$ and a singular example.
**P2** [forge · prove · tags: ALG-T-027] @beat-1 — Prove Whitehead's lemma: the elementary matrices $E_n(R)$ equal the commutator subgroup of $GL_n(R)$ for $n\ge3$. *Why:* the kernel of $K_1$, and the first use of the commutator-identity method.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — From the Steinberg relation $\{a,1-a\}=1$ deduce $\{a,-a\}=1$ and $\{a,b\}\{b,a\}=1$ in $K_2^M(F)$. *Why:* the standard symbol manipulations used in R-KT-02.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Use $K_{2i-1}(\mathbb{F}_q)=\mathbb{Z}/(q^i-1)$ to compute $K_1(\mathbb{F}_5)$, $K_3(\mathbb{F}_5)$ and $K_5(\mathbb{F}_5)$, and check $K_1$ against the unit group. *Why:* the first computed higher K-groups.
**P5** [wield · explain · tags: LOCALIZE] @beat-5 — For a Dedekind domain $A$ with fraction field $F$, use the localization sequence and dévissage to produce an exact sequence $K_1(A)\to K_1(F)\to\bigoplus_{\mathfrak p}K_0(A/\mathfrak p)\to K_0(A)\to K_0(F)$ and recognize the tame symbol. *Why:* the localization sequence at work on a ring the reader owns.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Show that $K_0(R)\to K_0(R[t])$ need not be an isomorphism for singular $R$, or say what fails in the standard proof for regular $R$; name the group $NK_0$. *Why:* the point where K-theory is not $\mathbb{A}^1$-invariant.

## Leaves the reader with
- Terms: $K_0$, $K_1$, $K_2$, Steinberg group; Milnor K-theory; plus construction; additivity; localizing invariant; nonconnective K-theory; dévissage; $NK$.
- Results: Whitehead's lemma (elementary matrices are commutators). Quillen's computation for finite fields (statement). K-theory is the universal additive invariant (statement). Localization sequence. Excision and nil-invariance fail (and how).
- Moves: LINEARIZE and LOCALIZE for K-theory.

## Removal test
Without it, all of D-KT's later rungs lose their object; D-AG and D-NTA lose a standard tool for Chow groups and class groups.

## Builder notes
Weibel's K-book for beats 1 to 3; the BGT paper and the lecture notes of the modern school for 4 and 5; keep the ground ring commutative. Check the current formulation of Land-Tamme and Burklund-Levy at build time. Pitfall: sign and indexing conventions for nonconnective K-theory.
