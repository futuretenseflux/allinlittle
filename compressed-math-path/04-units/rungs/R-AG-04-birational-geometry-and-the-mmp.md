---
id: R-AG-04
title: 'Birational geometry and the minimal model program'
kind: field
hours: 22
requires: [S05, S08, R-AG-01, R-AG-02]
destinations: [D-AG]
moves_used: [EXTREMIZE, DEFORM, LINEARIZE, OBSTRUCT, COMPACTIFY, TRANSFER]
cast: [projective-plane, cubics, sphere]
sources: ['Kollar and Mori, Birational Geometry of Algebraic Varieties, Cambridge Tracts in Math. 134, Cambridge University Press, 1998', 'Lazarsfeld, Positivity in Algebraic Geometry I and II, Springer, 2004', 'Kollar, Singularities of the Minimal Model Program, Cambridge Tracts in Math. 200, Cambridge University Press, 2013', 'Debarre, Higher-Dimensional Algebraic Geometry, Springer Universitext, 2001', 'Birkar, Cascini, Hacon and McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), arXiv:math/0610203', 'Matsuki, Introduction to the Mori Program, Springer Universitext, 2002']
---
# R-AG-04 Birational geometry and the minimal model program

## Purpose
The reader meets the program that extends the surface classification of R-AG-01 to all dimensions: contract curves that have negative intersection with the canonical class, and keep going until the canonical class is nef or the variety is a Fano fibration. Afterwards the reader can read the statements and the strategy of the Birkar-Cascini-Hacon-McKernan theorem, the boundedness of Fano varieties, and current work on K-stability and on positive and mixed characteristic.

## Reader arrives knowing
- Divisors, ample and nef classes, linear systems, blow-ups, canonical class, adjunction (S04).
- Kodaira vanishing and Hodge theory on Kahler manifolds (S08).
- Minimal models of surfaces, $(-1)$-curves, Kodaira dimension (R-AG-01).
- Intersection numbers, Chern classes and Riemann-Roch (R-AG-02).

## Narrative arc
- Hook: in dimension $3$ the contraction of a curve $C$ with $K\cdot C<0$ can produce a variety that is not even $\mathbb{Q}$-factorial; a divisor and its pullback fail to correspond. Surgery on a threefold is not blow-down.
- Turn: allow mild singularities (terminal, canonical, klt) and replace contraction by the flip, a birational surgery that trades a $K$-negative curve for a $K$-positive one. Control the whole process with vanishing theorems and the cone of curves.
- Payoff: the cone and contraction theorems, Kawamata-Viehweg vanishing, the singularities of pairs, and the statement and architecture of the theorem of Birkar-Cascini-Hacon-McKernan: existence of flips and finite generation of the canonical ring for varieties of general type.
- Cliffhanger: abundance, termination of flips in general, boundedness of Fano varieties (Birkar), K-stable Fano varieties and their moduli, and the program in positive and mixed characteristic: these form the field's present.

## Beats
1. [MOVE:EXTREMIZE] The cone of curves $\overline{NE}(X)$ and extremal rays; the cone theorem and contraction theorem for klt pairs (statements, with the proof by Kawamata's base point free theorem sketched, L2); the three kinds of contraction (divisorial, small, fiber type). The delta from surfaces: small contractions occur. Kernel: a ray on which $K$ is negative is cut out by a nef divisor that is positive on the rest of the cone, and its base point freeness comes from vanishing.
2. [NEW] Singularities of pairs: discrepancy, terminal, canonical, klt and log canonical singularities; log resolutions; how blow-ups change the canonical class; examples (cone over a conic, ordinary double point, quotient singularities); inversion of adjunction (statement, L2). Kernel: the discrepancy of an exceptional divisor over a smooth point of codimension $c$ is $c-1$.
3. [MOVE:LINEARIZE] Kawamata-Viehweg vanishing derived from Kodaira vanishing by the covering trick (L3); the base point free and rationality theorems (L2); Nadel and multiplier-ideal vanishing (statement, as in R-AC-04). Kernel: pass to a cyclic cover on which the fractional part of the divisor becomes integral.
4. [MOVE:OBSTRUCT] Flips and flops: the failure of $\mathbb{Q}$-factoriality after a small contraction; the Atiyah flop as the model case; existence of threefold flips (Mori, statement), termination of flips in dimension $3$ (Shokurov, statement) and the problem in higher dimension. Bend-and-break and rational curves on Fano varieties (L2).
5. [NEW] The MMP with scaling, the BCHM theorem (L2): for a klt pair with big boundary, the log canonical ring is finitely generated; the MMP with scaling terminates for pairs of log general type; the architecture of the proof (induction on dimension through special termination and extension of pluricanonical forms, Hacon-McKernan). Birational boundedness and the ACC for log canonical thresholds (Hacon-McKernan-Xu), stated.
6. [MOVE:COMPACTIFY] Fano varieties: rationally connected, boundedness (Birkar: $\epsilon$-lc Fano varieties of fixed dimension form a bounded family, statement and the role of the BAB conjecture); degenerations to the boundary of a moduli space and K-stability as the criterion for a Kahler-Einstein metric (L1 on Chen-Donaldson-Sun; L2 on the algebraic definition by test configurations and $\beta$-invariants).
7. [MOVE:TRANSFER] The program over fields of positive characteristic and in mixed characteristic (L1): Frobenius splitting replaces Kodaira vanishing; perfectoid methods give threefold results; the dictionary with R-AC-01 and R-AC-02.
8. [NEW] Open problems: abundance, termination of flips in dimension $\ge4$, effective birationality, Fano boundedness in positive characteristic (L1).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-2 — Compute the discrepancies of the blow-up of $\mathbb{A}^3$ at the origin and of the cone $x^2+y^2+z^2=0$, and say which are terminal. *Why:* hands-on discrepancies and the definition of mild singularity.
**P2** [wield · classify · tags: EXTREMIZE] @beat-1 — Describe the cone of curves of $\mathbb{P}^1\times\mathbb{P}^1$, of the blow-up of $\mathbb{P}^2$ at one point and of a cubic surface, and name the contractions. *Why:* the cone theorem in cases the reader can see.
**P3** [forge · prove · tags: LINEARIZE] @beat-3 — Prove Kawamata-Viehweg vanishing for a nef and big integral divisor $D$ with $H^i(K_X+D)=0$ for $i>0$ from Kodaira vanishing by the cyclic cover trick, assuming a general member of $|mD|$ is smooth. *Why:* the reader derives the stronger vanishing from the weaker one and sees the covering trick.
**P4** [wield · construct · tags: OBSTRUCT] @beat-4 — Construct the Atiyah flop of the cone over $\mathbb{P}^1\times\mathbb{P}^1$ by two small resolutions and show the two small resolutions are not isomorphic over the cone. *Why:* the simplest instance of surgery that is not a blow-up.
**P5** [probe · explain · tags: OBSTRUCT] @beat-4 — For the small contraction of a curve $C\cong\mathbb{P}^1$ with normal bundle $\mathcal O(-1)\oplus\mathcal O(-1)$ show that $K\cdot C=0$ and that the target is not $\mathbb{Q}$-factorial; then explain why a $K$-negative small contraction would force a flip and not a flop. *Why:* motivates flips by the failure of $\mathbb{Q}$-factoriality.
**P6** [connect · explain · tags: COMPACTIFY] @beat-6 — For smooth del Pezzo surfaces, state which have a Kahler-Einstein metric and say which invariant of the automorphism group an obstruction would involve. *Why:* ties the moduli of Fano varieties to a computable obstruction (Matsushima).
**P7** [probe · explain · tags: TRANSFER] @beat-7 — List exactly which steps of the proof of the base point free theorem use vanishing, and say what replaces them in characteristic $p$. *Why:* shows what a new characteristic has to supply.

## Leaves the reader with
- Terms: nef, big, cone of curves, extremal ray; discrepancy, terminal, canonical, klt, log canonical; flip, flop; log general type; canonical ring; Fano variety; K-stability; log canonical threshold.
- Results: cone and contraction theorem (statement); Kawamata-Viehweg vanishing; base point free theorem; BCHM (statement and architecture); boundedness of Fano varieties (statement).
- Moves: EXTREMIZE on the cone of curves; OBSTRUCT as the failure of a contraction to exist; COMPACTIFY as extension over a boundary.

## Removal test
Without it D-AG has no entry to birational geometry, to Fano varieties and their moduli, nor to the vocabulary of singularities in R-AC-04; D-CV and D-DG readers on Kahler-Einstein metrics lose the algebraic side.

## Builder notes
Follow Kollar-Mori for beats 1 to 4 and Lazarsfeld II for vanishing. For BCHM read the paper's introduction and Hacon and Kovacs, Classification of Higher Dimensional Algebraic Varieties, Oberwolfach Seminars 41, Birkhauser, 2010 [from memory, check at build time]. Check at build time every statement in beat 6 and 7 against current literature: Birkar's theorem, mixed-characteristic MMP progress (Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron, Witaszek, arXiv:2012.15801), and the K-stability literature after 2021. Pitfall: terminal singularities are not "mild" in the sense of being quotient singularities; do not blur the hierarchy.
