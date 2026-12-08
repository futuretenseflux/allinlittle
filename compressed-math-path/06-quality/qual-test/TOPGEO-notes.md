# TOPGEO qualifying-problem test: notes

## URLs used (all read through WebFetch; the shell was blocked by the proxy for these hosts)
- Iowa Topology PhD qualifying exam, Aug 2024: https://math.uiowa.edu/sites/math.uiowa.edu/files/2026-04/Fall-2024_1.pdf (only 3 problems were returned; first/middle/last = 1,2,3 taken)
- Iowa Topology PhD qualifying exam, Aug 2025 (Parts A and B, numbered separately; 1,3,5 taken from each part): https://math.uiowa.edu/sites/math.uiowa.edu/files/2026-04/Fall-2025_2.pdf
- USC Math 540 qualifying exams 2012-2025 (one PDF; papers used: Fall 2024, Spring 2025, Spring 2024, Fall 2023, Spring 2023): https://dornsife.usc.edu/mathematics/wp-content/uploads/sites/53/2025/02/540_2012-2025.pdf. Fall 2024 and Spring 2025 have 4 problems each, so first/middle/last (1,2,4) were taken.
- Temple Differential Geometry/Topology exam, Fall 2025 (7 problems; 1,3,5 = I.1, I.3, II.1): https://cst.temple.edu/sites/cst/files/media/document/DiffGeoTopFall2025.pdf
- Northwestern Geometry/Topology prelim, Sept 2025, Part I (1,3,5): https://www.math.northwestern.edu/documents/graduate/prelims/topology/gtprelim_sept25.pdf
- Also seen but not sampled (surplus): Temple Spring 2025, Fall 2023, Fall 2021, Fall 2018; UMD 2004-2009 exams; UCLA Mar 2025; index pages at Temple. UCLA/Northwestern/MSU hosts were refused by the shell proxy, so only WebFetch summaries were available.
- Caveat: WebFetch returns a model's summary, not raw text, so a few "needs" entries are inferred from short descriptions, not read from the exact statements.

## Counts
- Fetched 30, memory 0. Four universities (Iowa, USC, Temple, Northwestern), all papers 2023 to 2025 (selection came from the newest files that fetched).
- Verdicts: covered 25, partial 5, not covered 0.

## Three most important things the trunk lacks
1. Topological groups / H-spaces: the Eckmann-Hilton (pointwise product of loops) argument that pi_1 of a topological group is abelian. It appears in 2 of 30 sampled problems (and in a further USC paper, Spring 2017, outside the sample) and is not taught anywhere in T07.03/T07.08/T08.04.
2. Homotopy-theoretic bridge results: Hurewicz beyond degree one, Whitehead, [X,S^1]=H^1(X;Z) and direct-limit spaces like S^infinity are only L1 or absent (problems on contractibility of S^infinity and on realizing an integral class by a map to S^1). Ladder S11 (Homotopy theory) is the home; a short L2 treatment in T07.08/T07.12 would remove them from the trunk gap.
3. Quotients by free proper actions of non-discrete groups (orbit spaces of flows): T08.01 covers discrete groups only, T08.04 covers G/H. Add a quotient-manifold theorem for proper free actions (L2) to T08.01 or T08.02.

Other observations: the sample is dominated by algebraic and differential topology (van Kampen, cellular and Mayer-Vietoris homology, regular value theorem, de Rham/Stokes): the trunk handles these well. Only 1 of 30 problems is Riemannian (Koszul formula), so this sample says little about curvature, Jacobi fields and comparison theory.
