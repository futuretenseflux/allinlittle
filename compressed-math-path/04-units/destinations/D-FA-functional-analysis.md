---
id: D-FA
title: 'Functional analysis'
arxiv: math.FA
msc: ['46', '47', '41']
ladder: [S25, S26, S22, S29, R-FA-01, R-FA-02, R-FA-03, F1, F2]
optional: [S27, S34]
hours: 220
as_of: '2026-12'
---
# D-FA Functional analysis

## Scope
Functional analysis studies spaces of functions, or of sequences, as geometric objects, and the linear maps between them. Its subfields, as arXiv math.FA organizes them, are the structure theory of Banach spaces (what subspaces, bases and operators a space can have), the local theory and asymptotic geometric analysis (how finite-dimensional normed spaces behave as dimension grows, tied to convex geometry and probability), operator theory and semigroups (the linear tools behind evolution equations), function spaces and interpolation, topological vector spaces and distributions, and nonlinear functional analysis. Its neighbors in this canopy are D-OA (algebras of operators), D-SP (spectral theory of single operators), D-AP (PDE), D-MG (convex and metric geometry), D-PR and D-CS (high-dimensional probability and computation).

## The ladder
Trunk prerequisites: T09.01 to T09.04, T06.05, T06.07 and T06.08. A reader who skipped Book 9 must read T09.01 to T09.03 first.
1. S25 Operator algebras (22 h). Gelfand-Naimark and $C^*$-algebras are the commutative-algebra side of the field and give the spectral language for the rest.
2. S26 Spectral theory and microlocal analysis (24 h). Unbounded operators, quadratic forms and perturbation; used in the semigroup rung.
3. S22 Harmonic analysis: the real-variable toolkit (24 h, light use). Interpolation, singular integrals and multipliers; needed for vector-valued analysis.
4. S29 High-dimensional probability and learning theory (22 h, light use). Concentration and nets; needed for the local theory.
5. R-FA-01 Banach space structure (22 h). Bases, weak compactness, approximation property, exotic spaces, Lipschitz-free spaces.
6. R-FA-02 Local theory and convex geometry (22 h). Dvoretzky-Milman, type and cotype, Grothendieck, slicing and KLS.
7. R-FA-03 Semigroups, interpolation and vector-valued analysis (22 h). Hille-Yosida, analytic semigroups, $K$-method, UMD, fixed-point methods.
8. F1 Frontier map (20 h).
9. F2 Apprenticeship (40 h or more).
Total about 220 hours. The optional shared rungs are S27 (stochastic localization and Brownian methods appear in current convex-geometry proofs) and S34 (optimal transport and metric measure spaces, for the nonlinear-geometry strand).

## Frontier seed
Dated 2026-12; each item below was opened on arXiv during the search unless marked.

### Landmark results
- **Kadison-Singer problem solved.** Marcus, Spielman and Srivastava prove Weaver's conjecture $KS_2$ and an explicit form of Anderson's paving conjecture, hence a positive answer to the Kadison-Singer problem, by the method of interlacing families of real-rooted polynomials. "Interlacing families II: mixed characteristic polynomials and the Kadison-Singer problem", arXiv:1306.3969 (2013; Annals of Mathematics 2015 [from memory]).
- **Scalar-plus-compact.** Argyros and Haydon construct a hereditarily indecomposable $\mathcal L_\infty$ space whose dual is $\ell^1$ and on which every bounded operator is a scalar multiple of the identity plus a compact operator, answering a question of Lindenstrauss. arXiv:0903.3921 (2009; Acta Mathematica 2011 [from memory]).
- **Slicing and KLS up to $\sqrt{\log n}$.** Klartag shows Bourgain's slicing conjecture and the KLS isoperimetric conjecture hold up to a factor $\sqrt{\log n}$, via an improved log-concave Lichnerowicz inequality. arXiv:2303.14938 (2023).
- **Slicing problem resolved.** Guan bounds the slicing constant by a universal constant times $\log\log n$ (arXiv:2412.09075, December 2024); Klartag and Lehec then prove that every convex body of volume one in $\mathbb R^n$ has a hyperplane section of $(n-1)$-volume bounded below by a universal constant, using Guan's bound, Milman's $M$-ellipsoids, stochastic localization and stability of the Shannon-Stam inequality. arXiv:2412.15044 (2024).
- **Extreme points of Lipschitz-free spaces.** Aliaga, Pernecka and Smith show every element of a Lipschitz-free space is a convex series of compactly supported elements, which settles that extreme points of the unit ball are elementary molecules, using Choquet theory. arXiv:2412.04312 (2024).
- **Descriptive complexity and Lipschitz-free spaces.** R. J. Smith, using Bossard's reduction argument, shows that some Lipschitz-free spaces over countable complete discrete metric spaces lack the bounded approximation property and computes descriptive complexities of related classes. arXiv:2509.00722 (2025).
- **Invariant subspace problem.** Still open for Hilbert space as far as the sources opened here say; Chalendar and Partington survey the last fifteen years, covering almost-invariant subspaces, universal operators and Banach-space results. arXiv:2507.21834 (2025). Several claimed solutions have circulated; none opened here has been accepted. [Status of the Hilbert space problem not verified beyond the survey.]

### Active programs and open problems
- Hilbert-space invariant subspace problem (above); the corresponding Banach space problem has counterexamples (Enflo, Read) [from memory].
- KLS isoperimetric conjecture beyond $\sqrt{\log n}$: status after the slicing resolution to be checked at build time.
- The distortion and unconditional basic sequence questions for Banach spaces (Gowers-Maurey and successors) [from memory, not opened].
- Quantitative structure of Lipschitz-free spaces: approximation properties, isomorphism types, descriptive set theory (Smith, Aliaga-Pernecka).
- Dvoretzky-type and Grothendieck-type constants: exact values of the Grothendieck constant remain open [from memory].
- Maximal regularity and vector-valued harmonic analysis on UMD spaces [from memory].

### On-ramps
Albiac and Kalton, *Topics in Banach Space Theory*, 2nd ed., GTM 233 (2016). Artstein-Avidan, Giannopoulos and Milman, *Asymptotic Geometric Analysis, Part I*, AMS 2015. Pisier, "Grothendieck's theorem, past and present", Bull. AMS 49 (2012). Engel and Nagel, *One-Parameter Semigroups for Linear Evolution Equations*, GTM 194. Hytonen, van Neerven, Veraar and Weis, *Analysis in Banach Spaces*, vols. I and II, Springer. Benyamini and Lindenstrauss, *Geometric Nonlinear Functional Analysis I*, AMS Colloquium Publications 48 (2000). The survey of Chalendar and Partington above.

### Where the field talks
arXiv math.FA (and math.MG, math.PR cross-lists); journals Studia Mathematica, Journal of Functional Analysis, Israel Journal of Mathematics, GAFA, Advances in Mathematics, Annals of Probability for the high-dimensional side. Recurring meetings: the Banach spaces conferences (Conference on Banach space theory, Texas A&M Workshop in Analysis and Probability), the Geometric Aspects of Functional Analysis seminar (Tel Aviv; its Lecture Notes in Mathematics volumes) [from memory].

## F1 Frontier map: instructions for this field
Search the last 24 months of arXiv math.FA, with cross-lists in math.MG, math.OA and math.PR. Check first: whether the slicing resolution (arXiv:2412.15044 with Guan 2412.09075) has been accepted, whether the KLS conjecture has moved, and any new claims on the invariant subspace problem; read reports before accepting a claim. Ensure coverage of: structure theory (Lipschitz-free spaces, exotic constructions of Argyros-Haydon type), asymptotic geometric analysis (stochastic localization, isotropic constants), operator theory (semigroups, invariant subspaces, Kadison-Singer consequences and follow-ups), and nonlinear functional analysis. Tie each thread to R-FA-01 through R-FA-03; say where stochastic analysis (S27) is needed and the ladder stops.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (refresh at build time):
1. Marcus-Spielman-Srivastava, arXiv:1306.3969. Reproduce the real-rootedness and interlacing argument for mixed characteristic polynomials in the simplest case, and the passage to the paving bound.
2. Aliaga-Pernecka-Smith, arXiv:2412.04312. Reproduce the convex-series decomposition for a simple metric space and check the extreme-point claim by hand.
3. Klartag, arXiv:2303.14938 (or the Klartag-Lehec paper for a reader with S27). Reproduce the reduction from isoperimetry to a spectral-gap inequality.
4. Introduction and Section 1 of Argyros-Haydon, arXiv:0903.3921. Reproduce the verification that a toy version of the construction kills one given operator.
Starter exercises:
- Compute numerically the sharp constant in Dvoretzky for $\ell_\infty^n$ for small $n$ and compare to $\log n$. Probably known; a computation.
- Write the Bourgain embedding on a given finite metric space and measure the distortion for graphs. Known.
- Find which Banach spaces have the property that every Lipschitz-free space over a given metric class has the approximation property, for a family you can define. Possibly open in some cases.
- Run the interlacing-family construction on random small matrices and see how tight the paving bound is. Computation; probably known to experts.
- Extend a result in the Lipschitz-free literature to a weaker hypothesis on the metric space. Check the literature first.

## Honest notes
- The ladder reaches the language of Banach space theory, asymptotic geometric analysis and semigroups. It does not reach the heavy set-theoretic constructions (Gowers-Maurey, Argyros-Haydon proofs), stochastic localization proofs, or deep nonlinear geometry (Ribe program); each is named and left to F1.
- The skeleton lists topological vector spaces and distribution theory in depth as a field-rung topic. I dropped it as a separate rung because T06.07, T09.02 and S26 cover most of what the frontier uses; the remainder is optional reading. Operator theory beyond semigroups (Toeplitz, Hankel, invariant subspaces) is in R-FA-03 only as pointers.
- Unverified: journal data for MSS and Argyros-Haydon; the Hilbert-space invariant subspace problem's status beyond the survey; the "from memory" items above.
