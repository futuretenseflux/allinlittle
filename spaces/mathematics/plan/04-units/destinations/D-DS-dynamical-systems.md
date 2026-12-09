---
id: D-DS
title: 'Dynamical systems'
arxiv: math.DS
msc: ['37']
ladder: [S31, R-DS-01, R-DS-02, R-DS-03, R-DS-04, R-DS-05, F1, F2]
optional: [S19, S27, S32]
hours: 210
as_of: '2026-12'
---
# D-DS Dynamical systems

## Scope
Dynamical systems studies what happens when a rule is applied again and again: the long-time behavior of maps and flows, their invariant sets and measures, their statistics, and how all of this changes under perturbation. The field has several communities that share tools: smooth and hyperbolic dynamics and ergodic theory, one-dimensional and holomorphic dynamics, Hamiltonian dynamics and KAM theory, homogeneous and Teichmuller dynamics, and topological dynamics. Neighbors: D-PR (ergodic theory and random dynamics), D-NTB (homogeneous dynamics and Diophantine problems), D-GR (group actions and rigidity), D-CV (complex dynamics), D-SG (Hamiltonian dynamics, Floer theory), D-SP (quantum chaos), D-MP.

## The ladder
Trunk prerequisites: T09.09 and T09.10 (the two dynamics units), T08.04 for Lie groups, T07.05 for conformal maps, T08.09 for Hamiltonian mechanics, T07.07 and T10.09 for surfaces.
- S31 Ergodic theory and homogeneous dynamics (22 h): entropy, mixing, Howe-Moore, Ratner's theorems stated.
- R-DS-01 Hyperbolic dynamics and thermodynamic formalism (22 h): Anosov systems, shadowing, Markov partitions, equilibrium states, decay of correlations.
- R-DS-02 Smooth ergodic theory, Lyapunov exponents and rigidity (22 h): Oseledets, Pesin, entropy formulas, surface diffeomorphisms, the Zimmer programme. Uses R-DS-01.
- R-DS-03 One-dimensional and complex dynamics (22 h): Sharkovskii, renormalization, Fatou-Julia, Mandelbrot set.
- R-DS-04 Hamiltonian dynamics, KAM theory and billiards (22 h): KAM by Newton's method, Aubry-Mather, Arnold diffusion, the Birkhoff conjecture.
- R-DS-05 Translation surfaces and Teichmuller dynamics (24 h): flat surfaces, $SL_2(\mathbb R)$ orbit closures, Lyapunov spectrum.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h).
Optional: S19 (geometric group theory, for Zimmer and rigidity), S27 (random dynamical systems), S32 (additive combinatorics, for Furstenberg-style recurrence and fractal projections).
The five field rungs are nearly independent; only R-DS-02 needs R-DS-01. A reader targeting dynamics on moduli spaces can go S31, R-DS-05, R-DS-01.

## Frontier seed
All identifiers below were opened in December 2026 unless marked.

### Landmark results
1. Measure classification on moduli space. Eskin-Mirzakhani proved that every ergodic $SL_2(\mathbb R)$-invariant measure on a stratum of translation surfaces is affine (arXiv:1302.3320); with Mohammadi, every orbit closure is an affine invariant manifold (arXiv:1305.3015). Filip proved such manifolds are algebraic (arXiv:1311.2350); Mirzakhani-Wright classified the full-rank ones (arXiv:1608.02147, Duke Math. J. 167, 2018); Eskin-Filip-Wright studied the algebraic hull of the Kontsevich-Zorich cocycle (arXiv:1702.02074). Eskin-Kontsevich-Zorich computed the sum of the Lyapunov exponents (arXiv:1112.5872, Publ. IHES 2014); Avila-Viana proved the spectrum is simple (arXiv:math/0508508).
2. The Zimmer programme. Brown-Fisher-Hurtado proved Zimmer's conjecture on smooth actions of higher-rank lattices in low dimension: cocompact case (arXiv:1608.04995) and non-uniform case (arXiv:2105.14541). Survey: Fisher, arXiv:0809.4849.
3. Birkhoff conjecture. Avila-De Simoi-Kaloshin: integrable deformations of ellipses of small eccentricity are ellipses (arXiv:1412.2853); Kaloshin-Sorrentino: the local Birkhoff conjecture (arXiv:1612.09194).
4. Exponential mixing. Tsujii-Zhang: smooth mixing Anosov flows in dimension three are exponentially mixing (arXiv:2006.04293).
5. Furstenberg's $\times p,\times q$ intersection conjecture. Shmerkin (arXiv:1609.07802, Ann. of Math. 189, 2019) and Wu (arXiv:1609.08053) proved it independently; related is Hochman's work on self-similar sets with overlaps and inverse theorems for entropy (arXiv:1212.1873, Ann. of Math. 180, 2014).
6. Julia sets of positive area. Buff-Cheritat: quadratic polynomials with Julia sets of positive Lebesgue measure (arXiv:math/0605514); Avila-Lyubich: Feigenbaum quadratics with Julia sets of positive Lebesgue measure (arXiv:1504.02986).
7. Measures of maximal entropy. Buzzi-Crovisier-Sarig: $C^\infty$ surface diffeomorphisms of positive entropy have finitely many ergodic measures of maximal entropy, at most one if transitive (arXiv:1811.02240).
8. Arnold diffusion. Bernard-Kaloshin-Zhang: diffusion in arbitrary degrees of freedom (arXiv:1112.2773).
9. Effective equidistribution. Einsiedler-Lindenstrauss-Mohammadi-Wieser: fully effective adelic equidistribution of semisimple periods, with explicit counts of representations by quadratic forms (arXiv:2503.21068, 2025); Lindenstrauss-Mohammadi: polynomial effective density in quotients of $\mathbb H^3$ and $\mathbb H^2\times\mathbb H^2$ (arXiv:2112.14562).
10. Typical periodic optimization. Huang-Jenkinson-Xu-Zhang: for typical Lipschitz functions the maximizing measure is periodic or on the Markov boundary in shift spaces (Invent. Math. 245, 2026; arXiv:2603.07224).
11. Fractal uncertainty. Cohen proved the fractal uncertainty principle in higher dimensions under line porosity (arXiv:2305.05022; published in Ann. of Math. 2025 according to Quanta's account, not checked against the journal).

### Active programs and open problems
- The full Birkhoff conjecture: only ellipses are integrable (open; local results only).
- Local connectivity of the Mandelbrot set (MLC) and density of hyperbolicity in the complex quadratic family [open, from memory].
- Palis's conjecture on density of hyperbolicity or finitely many attractors (Crovisier-Pujals, arXiv:1011.3836, for strongly dissipative diffeomorphisms) [wider status from memory].
- Classification of affine invariant manifolds in each stratum; effective versions of the orbit-closure theorem.
- Furstenberg's $\times2\times3$ measure rigidity conjecture: invariant measures of zero entropy [open, from memory].
- Zimmer's programme beyond the dimension bound and for rank-one groups; classification of actions in the borderline dimensions [from memory].
- Classification of Anosov flows in three dimensions (recent work of Barthelme, Frankel and Mann; known to us only through a Cornell news item, arXiv ids not retrieved) [unverified].
- Arnold diffusion for generic smooth Hamiltonians and quantitative speeds [from memory].
- Effective and quantitative versions of Ratner-type theorems, with applications to counting and to Diophantine problems (item 9).

### On-ramps
- Zorich, Flat surfaces, arXiv:math/0609392; Wright, Translation surfaces and their orbit closures, arXiv:1411.1827; Forni-Matheus, arXiv:1311.2758.
- Fisher, arXiv:0809.4849.
- Viana, Lectures on Lyapunov Exponents (CUP, 2014); Barreira-Pesin, Nonuniform Hyperbolicity (CUP, 2007).
- Milnor, Dynamics in One Complex Variable (Princeton, 3rd ed. 2006).
- Sorrentino, Action-Minimizing Methods in Hamiltonian Dynamics (Princeton, 2015); Tabachnikov, Geometry and Billiards (AMS, 2005).
- Einsiedler and Ward, Ergodic Theory with a View Toward Number Theory (Springer GTM 259, 2011).

### Where the field talks
arXiv math.DS; Ergodic Theory and Dynamical Systems, Inventiones, Annals, Journal of Modern Dynamics, Commentarii, Acta; the ICM dynamical systems section; the Banff, Oberwolfach, MSRI/SLMath and CIRM programmes; the Cornell and Chicago dynamics seminars [event lists unverified].

## F1 Frontier map: instructions for this field
Search the arXiv math.DS listing for the last 24 months and the ICM 2026 dynamics talks. Organize by question: (1) rigidity and the classification of invariant measures (moduli space, homogeneous spaces, Zimmer); (2) statistical properties of hyperbolic and nonuniformly hyperbolic systems; (3) holomorphic dynamics; (4) Hamiltonian dynamics and billiards; (5) effective and quantitative results; (6) fractal geometry and projections; (7) classification of Anosov and partially hyperbolic systems. Refresh items 1 to 11; verify the Barthelme-Frankel-Mann papers directly. Tie each technique to R-DS-01 to R-DS-05 or to S31.

## F2 Apprenticeship: candidate papers and starter questions
Candidates:
- Buzzi-Crovisier-Sarig, arXiv:1811.02240: the finiteness argument given Sarig's coding.
- Kaloshin-Sorrentino, arXiv:1612.09194: the local Birkhoff result for ellipses of small eccentricity, via KAM and Lazutkin coordinates.
- Avila-Viana, arXiv:math/0508508 (simplicity of the spectrum): the argument for the model case.
- Buff-Cheritat, arXiv:math/0605514: the construction of a Siegel disc with Julia set of positive area.
Starter exercises:
1. Compute the $SL_2(\mathbb Z)$-orbit sizes of square-tiled surfaces in $\mathcal H(2)$ and $\mathcal H(1,1)$ with $n\le8$ squares and tabulate their Lyapunov-related data (known; compare with the literature).
2. Compute numerically the hyperbolic components of the Mandelbrot set up to period 8 and test a conjecture on how their number grows (known).
3. Estimate by simulation the decay of correlations for a nonuniformly expanding map $x\mapsto x+x^{1+\alpha}$ and compare with the rate $n^{-(1/\alpha-1)}$ (known).
4. Compute rotation-number Arnold tongues of the standard family and test KAM predictions (known).

## Honest notes
A ladder of about 210 hours reaches the language and the principal techniques of each subfield but not the proofs of the landmark theorems; those in items 1, 2, 5 and 9 are read for architecture. It omits topological dynamics (symbolic and Cantor dynamics beyond R-DS-01), partially hyperbolic and robust dynamics, random and nonautonomous dynamics, dynamics on infinite-dimensional spaces, and ergodic Ramsey theory beyond what S31 and S32 touch. The skeleton's five topics were rearranged: smooth ergodic theory and rigidity share a rung, and thermodynamic formalism joins hyperbolic dynamics. Unverified items are marked. Published-journal details were checked against arXiv journal references only where stated.
