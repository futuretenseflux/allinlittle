---
id: R-CA-01
title: 'Weights, sparse domination and time-frequency analysis'
kind: field
hours: 20
requires: [S22]
destinations: [D-CA]
moves_used: [BOUND, DENSIFY, LOCALIZE, SPLIT, INDUCT, DUALIZE]
cast: [circle, monsters, delta-and-bump]
sources: ['Lerner and Nazarov, Intuitive dyadic calculus: the basics, Expositiones Mathematicae 37 (2019)', 'Hytonen, The sharp weighted bound for general Calderon-Zygmund operators, arXiv:1007.4330', 'Lerner, A simple proof of the A_2 conjecture, arXiv:1202.2824', 'Lacey, An elementary proof of the A_2 bound, arXiv:1501.05818', 'Lacey and Thiele, A proof of boundedness of the Carleson operator, Mathematical Research Letters 7 (2000)', 'Muscalu and Schlag, Classical and Multilinear Harmonic Analysis, vol. II, Cambridge University Press, 2013', 'Grafakos, Classical Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 249, Springer, 2014']
---
# R-CA-01 Weights, sparse domination and time-frequency analysis

## Purpose
S22 proves that singular integrals are bounded on $L^p$. This rung asks for sharp quantitative forms: on $L^p$ with a weight, with the best dependence on the weight, and for the operators that are not Calderón-Zygmund at all (Carleson's maximal operator, the bilinear Hilbert transform). It teaches the dyadic and sparse viewpoint that replaced earlier proofs, and the time-frequency method for Carleson's theorem.

## Reader arrives knowing
- Maximal functions, Calderón-Zygmund decomposition, singular integral bounds, interpolation, Littlewood-Paley theory (S22).
- Convergence of Fourier series, the Dirichlet kernel, Carleson's theorem as a statement (T06.06).
- Duality of $L^p$ and $L^q$ (T06.04).

## Narrative arc
- Hook: Replace Lebesgue measure by $w\,dx$. For which $w$ is the Hilbert transform still bounded on $L^2(w)$, and how does its norm grow with $w$?
- Turn: Every Calderón-Zygmund operator is, in a precise sense, an average of dyadic model operators, and each is pointwise (or in the bilinear form) dominated by a sparse operator, an operator built from a Carleson family of cubes.
- Payoff: the $A_2$ theorem (norm $\lesssim[w]_{A_2}$, sharp) with a short proof; then a different decomposition, into wave packets, proves Carleson's theorem.

## Beats
1. [NEW] Muckenhoupt weights. The $A_p$ condition $\sup_Q\langle w\rangle_Q\langle w^{-1/(p-1)}\rangle_Q^{p-1}<\infty$; the maximal operator is bounded on $L^p(w)$ iff $w\in A_p$; reverse Hölder, openness. Kernel of necessity: test on $f=\mathbf 1_Q$. (L3 necessity, L2 sufficiency.)
2. [MOVE:LOCALIZE] Dyadic grids and the one-third trick; the Haar basis; dyadic maximal function; Haar shifts and the dyadic square function as model operators. Kernel: averaging a translated pair of grids captures every cube. (L2.)
3. [MOVE:BOUND] Sparse domination. A family $\mathcal S$ of cubes is sparse if each $Q$ has a subset $E_Q$ with $|E_Q|\ge\tfrac12|Q|$, pairwise disjoint. Then $\langle|Tf|,g\rangle\lesssim\sum_{Q\in\mathcal S}\langle|f|\rangle_Q\langle|g|\rangle_Q|Q|$. The sharp bound for the sparse form on $L^2(w)$. Proofs of Lerner and Lacey. (L2.)
4. [NEW] The $A_2$ theorem and its history: Petermichl for the Hilbert transform, Hytönen for general operators, then the simplifications by Lerner and Lacey; why linear dependence on $[w]_{A_2}$ is optimal. (L2.)
5. [MOVE:SPLIT] Carleson's theorem by time-frequency analysis. The Carleson operator as a supremum of modulated Hilbert transforms; tiles in phase space, wave packets, organizing tiles into trees; size and density estimates; the combinatorial selection of trees. Kernel: sort the phase-space tiles by energy, extract trees of large energy, and show the remaining tiles contribute little by orthogonality. (L2, architecture only.)
6. [NEW] The bilinear Hilbert transform (Lacey-Thiele) and the family of operators with modulation symmetry; what is open (two-weight problems, bounds on $L^1$-type endpoints, higher-dimensional Carleson). (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show that if the Hardy-Littlewood maximal function is bounded on $L^p(w)$ then $w\in A_p$, by testing on $f=\mathbf 1_Q$. *Why:* the reader proves the necessity half, which explains the exact shape of the $A_p$ condition.
**P2** [wield · compute · tags: LOCALIZE] @beat-1 — Show $|x|^a\in A_p(\mathbb R)$ if and only if $-1<a<p-1$. *Why:* gives the model weights and shows that an $A_p$ weight may vanish or blow up.
**P3** [forge · prove · tags: INDUCT] @beat-3 — If $\mathcal S$ is a sparse family with the disjoint sets $E_Q\subseteq Q$ of measure at least $\tfrac12|Q|$, prove $\sum_{Q\in\mathcal S,\,Q\subseteq R}|Q|\le2|R|$ for every $R\in\mathcal S$. *Why:* sparse equals Carleson, which makes the next problem work.
**P4** [wield · prove · tags: BOUND, DUALIZE] @beat-3 — For a sparse family and $A_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q\mathbf 1_Q$, show $\langle A_{\mathcal S}f,g\rangle\le2\int Mf\,Mg$ and deduce $L^2$ boundedness. *Why:* the first sparse estimate, with duality and the maximal function doing all the work.
**P5** [connect · explain · tags: DENSIFY] @beat-4 — Read the abstracts of arXiv:1007.4330, arXiv:1202.2824 and arXiv:1501.05818. For each, say what class of operators is treated and what tool replaces the earlier one. *Why:* places the three proofs of one theorem on a map.
**P6** [wield · prove · tags: SPLIT] @beat-5 — Write the partial sum $S_Nf(x)$ of a Fourier series as a combination of two modulated Hilbert transforms, and conclude that $\sup_N|S_Nf|$ is controlled by a supremum of modulated Hilbert transforms. *Why:* reduces Carleson's theorem to a time-frequency statement.
**P7** [probe · explain · tags: BOUND] @beat-5 — Recall the example of an $L^1$ function with an almost everywhere divergent Fourier series. Why does the time-frequency proof not contradict it? *Why:* locates the role of $p>1$.

## Leaves the reader with
- Terms: $A_p$ weight, dyadic grid, Haar shift, sparse family, sparse form, tile, tree, wave packet, modulation invariance.
- Results: characterization of weights for the maximal operator (L3 necessity, L2); sparse domination and the $A_2$ theorem (L2); Carleson's theorem and its time-frequency architecture (L2).

## Removal test
Without it D-CA readers cannot read the modern weighted theory, and D-NTB loses the maximal-function and sparse-bound technology used in arithmetic harmonic analysis.

## Builder notes
Use Lerner-Nazarov for beats 1 to 4 (self-contained and short) and Muscalu-Schlag II or the Lacey-Thiele paper for beat 5. Check the current statement of the weak endpoint and mixed-norm sparse results at build time. Do not attempt a full proof of Carleson here; the reader should understand tiles, trees and the role of orthogonality.
