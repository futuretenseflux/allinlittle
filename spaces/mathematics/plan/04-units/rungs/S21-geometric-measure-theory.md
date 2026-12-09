---
id: S21
title: 'Geometric measure theory'
kind: shared
hours: 20
requires: [T06.08, T09.07]
destinations: [D-DG, D-AP, D-MG, D-CA]
moves_used: [BOUND, COMPACTIFY, APPROXIMATE, DOUBLE-COUNT, LOCALIZE, EXTREMIZE]
cast: [cantor-set, sphere, monsters, delta-and-bump]
sources: ['Evans and Gariepy, Measure Theory and Fine Properties of Functions, revised ed., CRC Press, 2015', 'Maggi, Sets of Finite Perimeter and Geometric Variational Problems, Cambridge Studies in Advanced Mathematics 135, Cambridge University Press, 2012', 'Simon, Lectures on Geometric Measure Theory, Proceedings of the Center for Mathematical Analysis 3, Australian National University, 1983', 'Mattila, Geometry of Sets and Measures in Euclidean Spaces, Cambridge Studies in Advanced Mathematics 44, Cambridge University Press, 1995', 'Federer, Geometric Measure Theory, Grundlehren 153, Springer, 1969', 'Morgan, Geometric Measure Theory: A Beginner''s Guide, 5th ed., Academic Press, 2016', 'Ambrosio, Fusco and Pallara, Functions of Bounded Variation and Free Discontinuity Problems, Oxford University Press, 2000']
---
# S21 Geometric measure theory

## Purpose
The reader learns the measure-theoretic language of geometry without smoothness: Hausdorff measures and dimension, covering and density theorems, Lipschitz maps and the area and coarea formulas, rectifiability, functions of bounded variation and sets of finite perimeter, the isoperimetric inequality in its sharp general form, and, at the level of ideas, currents, varifolds and the existence and regularity of area minimizers. This opens the calculus of variations of surfaces, regularity theory, fractal geometry and the analysis of singular spaces.

## Reader arrives knowing
- Vitali covering lemma, maximal function, Lebesgue differentiation, bounded variation in one variable, Hausdorff dimension at level L2 (T06.08).
- Sobolev spaces, weak derivatives, Rellich, Gagliardo-Nirenberg-Sobolev (T09.07).
- Radon measures and Riesz-Markov (T06.08); differential forms and Stokes (T08.03).
- The isoperimetric inequality from T06.06 and T11.05 (keystone `isoperimetric`).

## Narrative arc
- Hook: Soap films have corners and triple junctions; minimizing sequences of smooth surfaces can converge to something that is not a surface at all. Where do the minimizers live?
- Turn: Treat a surface as a measure, or as a functional on forms. Lower semicontinuity plus compactness then produce minimizers; the hard part moves to proving that they are almost smooth.
- Payoff: The isoperimetric inequality for every set of finite perimeter, with balls as the only minimizers, and its equivalence with the sharp $L^1$ Sobolev inequality.

## Beats
1. [NEW] Hausdorff measures by Caratheodory's construction; $\mathcal H^n=\lambda$ on $\mathbb{R}^n$ (isodiametric inequality, L2); mass distribution principle; Frostman's lemma (L2); self-similar sets under the open set condition (L2).
2. [MOVE:COMPACTIFY] Besicovitch's covering theorem (statement, L2); differentiation of Radon measures; upper and lower densities and their consequences.
3. [MOVE:APPROXIMATE] Lipschitz functions: Rademacher's theorem (L3), Kirszbraun extension (L1); the area formula (L3) and the coarea formula (L2). Kernel for Rademacher: directional derivatives exist a.e. along a countable dense set of directions; the Lipschitz bound upgrades them to a full derivative.
4. [MOVE:LOCALIZE] Rectifiable sets: countably rectifiable, approximate tangent planes; purely unrectifiable sets and the four-corner Cantor set; the Besicovitch-Federer projection theorem (L1).
5. [NEW] BV functions and sets of finite perimeter: total variation as a supremum over test fields, lower semicontinuity, compactness in $L^1_{\mathrm{loc}}$ (L3 from Rellich), approximation by smooth functions; De Giorgi's structure theorem (reduced boundary is rectifiable, L2).
6. [RETURN:isoperimetric] The isoperimetric inequality for sets of finite perimeter with sharp constant; balls as the only minimizers (L2); the equivalence with the sharp $L^1$ Sobolev inequality by the coarea formula (Federer-Fleming, Maz'ya). Kernel: level sets of $u$ are sets of finite perimeter; integrate the isoperimetric inequality over levels.
7. [MOVE:EXTREMIZE] Currents and varifolds (L2): currents as functionals on forms, mass, boundary; the Federer-Fleming compactness theorem (L1); existence of area minimizers in a homology class; regularity (L1): area-minimizing hypersurfaces are smooth outside a set of codimension at least 8 in the ambient space, sharp by the Simons cone (Bombieri, De Giorgi, Giusti).

## Problems
**P1** [wield · estimate · tags: BOUND] @beat-1 — Show the middle-thirds Cantor set has Hausdorff dimension $\log2/\log3$: the upper bound by explicit covers, the lower bound by the mass distribution principle with the Cantor measure. *Why:* both halves of a dimension computation, on the cast's Cantor set.
**P2** [forge · prove · tags: APPROXIMATE] @beat-3 — Prove Rademacher's theorem in one variable from T06.08, then carry out the $n$-dimensional proof along the kernel above. *Why:* the theorem that makes Lipschitz maps the right category for nonsmooth geometry.
**P3** [wield · compute · tags: DOUBLE-COUNT] @beat-3 — Apply the coarea formula with $f(x)=|x|$ to obtain integration in polar coordinates, and deduce $\mathcal H^{n-1}(S^{n-1})=n\omega_n$. *Why:* coarea as Fubini along level sets, checked on a known case.
**P4** [probe · counterexample · tags: LOCALIZE] @beat-4 — Let $K$ be the four-corner Cantor set (keep the four corner squares of side $1/4$, repeat). Show $0<\mathcal H^1(K)<\infty$ and that its projections on both coordinate axes have length zero; compare with a segment, whose projections vanish in only one direction. *Why:* a set of finite length that is not rectifiable, and projections as the test.
**P5** [forge · prove · tags: COMPACTIFY] @beat-5 — Prove that total variation is lower semicontinuous under $L^1_{\mathrm{loc}}$ convergence and that sets of bounded BV norm are precompact in $L^1_{\mathrm{loc}}$. Compute the perimeter of a square from the definition. *Why:* the compactness that will produce minimizers.
**P6** [connect · prove · tags: DOUBLE-COUNT] @beat-6 — Show that the isoperimetric inequality $P(E)\ge n\omega_n^{1/n}|E|^{(n-1)/n}$ implies $\|u\|_{n/(n-1)}\le(n\omega_n^{1/n})^{-1}\|\nabla u\|_1$ for $u\in C_c^1$, via coarea and the layer-cake formula. *Why:* geometry and analysis as one inequality.
**P7** [wield · explain · tags: EXTREMIZE] @beat-7 — Explain why minimizing area among smooth surfaces with a given boundary can fail to attain a minimum, and how compactness of integral currents with lower semicontinuity of mass produces one. State what is known about the Simons cone $\{x_1^2+\dots+x_4^2=x_5^2+\dots+x_8^2\}$. *Why:* the direct method of T09.08 in its geometric form, and the limit of regularity.

## Leaves the reader with
- Terms: Caratheodory construction, Hausdorff measure, Frostman measure, density, Besicovitch covering, Lipschitz map, Jacobian, area formula, coarea formula, rectifiable, purely unrectifiable, approximate tangent plane, BV function, total variation measure, perimeter, reduced boundary, current, mass, varifold, area minimizer.
- Notation: $\mathcal H^s$, $\Theta^s(\mu,x)$, $Jf$, $|Du|$, $P(E)$, $\partial^*E$, $\mathbf M(T)$, $\partial T$.
- Results: mass distribution principle. Rademacher (directional derivatives plus Lipschitz). Area formula (linearize on small sets). BV compactness (mollify, Rellich). De Giorgi structure (L2). Sharp isoperimetric inequality and its Sobolev equivalent (coarea over level sets). Federer-Fleming compactness and codimension-8 regularity (L1).

## Removal test
D-DG and D-MG lose the language of minimal surfaces with singularities and of nonsmooth spaces; D-AP loses BV and free-boundary tools; D-CA loses Hausdorff dimension, rectifiability and projection theorems, which restriction and Kakeya problems use.

## Builder notes
Evans-Gariepy for beats 1 to 3 and 5 (complete and readable); Mattila for beats 1, 2 and 4; Maggi for beats 5 and 6 (the best modern treatment of finite perimeter and the isoperimetric problem); Simon for beat 7; Morgan for pictures and the big picture. Pitfall: normalizations of $\mathcal H^s$ differ (Evans-Gariepy normalize so that $\mathcal H^n=\lambda$); fix one. The codimension count in beat 7 is the singular set of dimension at most $n-8$ for hypersurfaces in $\mathbb{R}^n$; state it carefully.
