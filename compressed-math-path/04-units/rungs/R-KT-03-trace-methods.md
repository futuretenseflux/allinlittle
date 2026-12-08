---
id: R-KT-03
title: 'Trace methods: topological Hochschild and cyclic homology'
kind: field
hours: 24
requires: [R-KT-01, S11, S12]
destinations: [D-KT]
moves_used: [APPROXIMATE, LINEARIZE, FIX, COMPUTE, OBSTRUCT]
cast: [circle, finite-fields, padics]
sources: ['Nikolaus and Scholze, On topological cyclic homology, arXiv:1707.01799', 'Hesselholt and Nikolaus, Topological cyclic homology, in Handbook of Homotopy Theory (CRC, 2020)', 'Krause and Nikolaus, Lectures on topological Hochschild homology and cyclotomic spectra (lecture notes, online)', 'Loday, Cyclic Homology (Springer Grundlehren 301, 1998)', 'Dundas, Goodwillie and McCarthy, The Local Structure of Algebraic K-Theory (Springer, 2013)', 'Clausen, Mathew and Morrow, K-theory and topological cyclic homology of henselian pairs, arXiv:1803.10897', 'Antieau, Krause and Nikolaus, On the K-theory of Z/p^n, arXiv:2405.04329']
---
# R-KT-03 Trace methods: topological Hochschild and cyclic homology

## Purpose
The reader learns the approximation of algebraic K-theory by computable traces: Hochschild and cyclic homology, their topological versions, and topological cyclic homology $TC$. Afterwards they can read papers that compute K-theory of rings such as $\mathbb{Z}/p^n$, and the papers that connect $TC$ to prismatic cohomology and to $p$-adic Hodge theory.

## Reader arrives knowing
- K-theory as a localizing, additive invariant of stable $\infty$-categories (R-KT-01), with the failure of nil-invariance.
- $E_\infty$-ring spectra, module spectra, relative smash products and colimits in $\infty$-categories (S12).
- Spectra with circle action and homotopy fixed points; $S^1=\mathbb{R}/\mathbb{Z}$ (cast `circle`); Tate construction at L2 (S11).
- Hochschild and cyclic homology of algebras as Tor and Ext over $A\otimes A^{\mathrm{op}}$ (T07.11).

## Narrative arc
- Hook: K-theory of a ring does not change much under nilpotent thickening, rationally; integrally it changes a lot. What is the invariant that sees the difference, and can it be computed?
- Turn: replace Hochschild homology $HH$ by its spectrum-level version $THH$, which has an $S^1$-action; its homotopy fixed points and Tate construction give $TC^-$ and $TP$, and a Frobenius map between them. The equalizer is $TC$. APPROXIMATE $K$ by $TC$: the Dundas-Goodwillie-McCarthy theorem says the error is the same as for nilpotent thickenings.
- Payoff: computations of $K_*(\mathbb{Z}/p^n)$ and $K_*(\mathbb{Z}_p)$ with prismatic cohomology doing the algebra.

## Beats
1. [NEW] Hochschild homology as a trace: $HH(A)=A\otimes_{A\otimes A^{\mathrm{op}}}A$, the cyclic bar construction, the circle action, Connes' operator $B$, and cyclic homology $HC$, negative cyclic $HC^-$ and periodic $HP$ (L3 for the definitions, L2 for the Connes sequence). Kernel: the cyclic bar construction is the free loop space on $BG$ for $A=\mathbb{Z}[G]$.
2. [MOVE:LINEARIZE] The Dennis trace $K\to HH$ (statement) and the Goodwillie theorem that rationally relative K-theory of a nilpotent thickening equals relative $HC$ shifted (statement, L2). Why Hochschild homology is a linearization of K-theory (the tangent space at the identity).
3. [NEW] $THH(R)=R\otimes_{R\otimes_S R^{\mathrm{op}}}R$ for $E_\infty$ and $E_1$-rings as an object with $S^1$-action; Bökstedt periodicity $\pi_*THH(\mathbb{F}_p)=\mathbb{F}_p[u]$ with $|u|=2$ (statement, L2); $THH(\mathbb{Z})$ and the role of the sphere spectrum (statement).
4. [MOVE:FIX] Cyclotomic spectra and $TC$: Frobenius $\varphi_p\colon X\to X^{tC_p}$; the Nikolaus-Scholze formula $TC(X)=\operatorname{fib}(X^{hS^1}\xrightarrow{\varphi_p^{hS^1}-\mathrm{can}}(X^{tC_p})^{hS^1})$ (statement, L3 for the formula, L2 for the proof idea that it replaces the older definition by a limit over $\mathrm{TR}$). Kernel: a fixed point of Frobenius is a point at which Frobenius and the canonical map agree, so it is an equalizer.
5. [MOVE:APPROXIMATE] The Dundas-Goodwillie-McCarthy theorem: $K\to TC$ is an equivalence on relative terms for nilpotent extensions (statement), and its generalization by Clausen-Mathew-Morrow to henselian pairs, which makes $K$ and $TC$ agree after profinite completion for many rings. Consequence: the fiber of $K\to TC$ is, after $p$-completion, unchanged by passing from $R$ to $R/I$ for a henselian pair $(R,I)$, so K-theory of $R$ is computed by $TC$ and the K-theory of the quotient.
6. [MOVE:COMPUTE] The Bokstedt-Madsen and Hesselholt-Madsen computations of $K_*(\mathbb{Z}_p;\mathbb{Z}/p)$ and of truncated polynomial algebras $K(k[x]/x^n)$ in outline; the passage from these hand computations to the algorithmic approach of Antieau, Krause and Nikolaus for $K_*(\mathbb{Z}/p^n)$ via prismatic cohomology and syntomic cohomology (statement of the theorem, L1; the computed vanishing of even K-groups in high degrees).
7. [MOVE:OBSTRUCT] Limits of the method: $TC$ is only $p$-adically meaningful, the relation with prismatic cohomology (Bhatt-Morrow-Scholze) explains why, and rationalization uses cyclic homology instead; the open problem of describing $K_*(\mathbb{Z})$ by these methods is left as a frontier note.

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-1 — Compute $HH_*(k[x])$ and $HH_*(k[x]/x^2)$ over a field $k$ of characteristic 0 and compare with Kahler differentials. *Why:* the reader sees HKR in the smooth case and the singular case failing.
**P2** [forge · prove · tags: LINEARIZE] @beat-1 — For $A=\mathbb{Z}[G]$ with $G$ a group, show $HH_*(A)=\bigoplus_{[g]}H_*(C_G(g))$ over conjugacy classes. *Why:* the loop-space interpretation, concretely.
**P3** [wield · explain · tags: COMPUTE] @beat-3 — Given $\pi_*THH(\mathbb{F}_p)=\mathbb{F}_p[u]$, write the $E_2$ page $\mathbb{F}_p[u,t]$ ($|t|=-2$) of the homotopy fixed point spectral sequence for $S^1$ and explain how the answer $\pi_*TC^-(\mathbb{F}_p)=\mathbb{Z}_p[u,v]/(uv-p)$ requires a hidden multiplicative extension. *Why:* the first explicit use of $S^1$-homotopy fixed points on a computable object.
**P4** [wield · compute · tags: COMPUTE] @beat-1 — For a field $k$ of characteristic 0 compute $HC_*(k)$, $HC^-_*(k)$ and $HP_*(k)$ from the circle action on $HH_*(k)=k$, and check that $HP_*(k)=k[u^{\pm1}]$ with $|u|=2$. *Why:* the three flavors of cyclic homology on the simplest ring, where all spectral sequences collapse.
**P5** [connect · explain · tags: APPROXIMATE] @beat-5 — State the Dundas-Goodwillie-McCarthy theorem and the Clausen-Mathew-Morrow rigidity statement, and give a nilpotent extension and a henselian pair for which the second applies but the first does not. *Why:* locates each theorem on the map.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A reader asserts that the equivalence $K\simeq TC$ holds for $\mathbb{Z}$ integrally. Find the error and say what is true. *Why:* separates completion and henselization from integral claims.

## Leaves the reader with
- Terms: Hochschild, cyclic, negative cyclic and periodic homology; Dennis trace; $THH$; cyclotomic spectrum; $TC^-$, $TP$, $TC$; Bokstedt periodicity; syntomic cohomology; DGM theorem.
- Results: Nikolaus-Scholze formula for $TC$ (kernel: equalizer of Frobenius and canonical maps). DGM and CMM rigidity (statements). The structure of $K_*(\mathbb{Z}/p^n)$ (statement).
- Moves: FIX used for Frobenius fixed points; APPROXIMATE for K by $TC$.

## Removal test
Without it, D-KT cannot reach the main current research thread (K-theory of $p$-adic rings by prismatic methods), and D-NTA loses a route to $p$-adic Hodge theory.

## Builder notes
Follow Hesselholt-Nikolaus and Krause-Nikolaus for beats 3 to 5 and Loday for beats 1 and 2. Keep every spectral sequence explicit. Check the status of the $K(\mathbb{Z}/p^n)$ results against the live literature; the announcement and full paper are both listed above. Operator K-theory and index theory are not covered by this ladder's field rungs; the optional rung S25 and the frontier unit F1 supply pointers.
