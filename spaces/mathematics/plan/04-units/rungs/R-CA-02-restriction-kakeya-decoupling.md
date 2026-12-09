---
id: R-CA-02
title: 'Restriction, Kakeya and decoupling'
kind: field
hours: 22
requires: [S22]
destinations: [D-CA]
moves_used: [COMPACTIFY, INDUCT, LOCALIZE, DOUBLE-COUNT, BOUND, RANDOMIZE]
cast: [polynomials, finite-fields, cantor-set, gaussian-bell]
sources: ['Demeter, Fourier Restriction, Decoupling and Applications, Cambridge Studies in Advanced Mathematics 184, Cambridge University Press, 2020', 'Guth, Polynomial Methods in Combinatorics, University Lecture Series 64, AMS, 2016', 'Bourgain and Demeter, The proof of the l^2 decoupling conjecture, arXiv:1403.5335', 'Guth, A restriction estimate using polynomial partitioning, arXiv:1407.1916', 'Wang and Zahl, Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions, arXiv:2502.17655', 'Wang and Wu, Restriction estimates using decoupling theorems and two-ends Furstenberg inequalities, arXiv:2411.08871', 'Wolff, Recent work connected with the Kakeya problem, in Prospects in Mathematics, AMS, 1999']
---
# R-CA-02 Restriction, Kakeya and decoupling

## Purpose
Three problems about the Fourier transform and geometry of lines: which Lebesgue norms control the Fourier transform of a measure on a curved surface (restriction), how small can a set containing a unit line segment in every direction be (Kakeya), and how much do waves with frequencies on a curved surface interact (decoupling). They are linked, and the 2010s brought a new set of tools. Afterwards the reader can read current papers, including those behind the 2025 proof of the Kakeya set conjecture in three dimensions.

## Reader arrives knowing
- Stationary phase and the decay of the Fourier transform of surface measure (S22).
- Maximal functions, interpolation, Littlewood-Paley theory (S22).
- Hausdorff dimension and Minkowski dimension (T06.08; more in S21).
- Polynomials over fields and the Schwartz-Zippel viewpoint (T01.09, T05.04).

## Narrative arc
- Hook: A set in the plane containing a unit segment in every direction can have measure zero (Besicovitch). Is the same true of its dimension, in $\mathbb R^3$?
- Turn: Polynomials, long assumed to be useless for continuum geometry, vanish on finite sets and cut space into cells (Dvir, then Guth-Katz). Parallel to this, decoupling replaces orthogonality, which fails, by an inequality that loses only $\varepsilon$ powers.
- Payoff: Bourgain-Demeter decoupling (2014); Guth's polynomial partitioning restriction estimate; and Wang-Zahl's proof (2025) that Kakeya sets in $\mathbb R^3$ have dimension 3.

## Beats
1. [NEW] The restriction problem: $\|\widehat{f\,d\sigma}\|_{L^p(\mathbb R^d)}\lesssim\|f\|_{L^q(\sigma)}$ on the sphere or paraboloid; Stein's conjecture; the Knapp example for necessity; the Tomas-Stein theorem by the $TT^*$ method. Kernel: $TT^*$ is convolution with $\widehat\sigma$, which decays like $|x|^{-(d-1)/2}$. (L3 for Tomas-Stein.)
2. [MOVE:COMPACTIFY] The Kakeya problem: Besicovitch sets, the Kakeya maximal function conjecture, Bourgain's link from restriction to Kakeya. Wolff's hairbrush and the bound $(d+2)/2$; the bush argument. (L2.)
3. [MOVE:DOUBLE-COUNT] The polynomial method. Dvir's theorem for Kakeya in $\mathbb F_q^n$ by counting dimensions of polynomials of degree below $q$. Polynomial partitioning (Guth-Katz): divide a finite point set by the zero set of a polynomial so that each cell has few points. Kernel: a polynomial of degree $D$ vanishes at any $\binom{D+n}{n}-1$ prescribed points, and the ham-sandwich theorem makes the cells balanced. (L3 for Dvir, L2 for partitioning.)
4. [MOVE:INDUCT] Induction on scales: Bourgain-Guth broad-narrow method, multilinear Kakeya of Bennett-Carbery-Tao, and Guth's restriction estimate in $\mathbb R^3$ by partitioning (range $p>3.25$). (L2.)
5. [MOVE:LOCALIZE] Decoupling for the parabola and paraboloid, $\ell^2$ and $\ell^p$ forms; parabolic rescaling; Bourgain-Demeter's iteration using multilinear Kakeya and rescaling. Consequences: Strichartz estimates on tori, discrete restriction, Vinogradov mean value bounds. (L2.)
6. [NEW] Kakeya in $\mathbb R^3$: statement of Wang-Zahl (every Kakeya set has Minkowski and Hausdorff dimension 3), the reformulation as a volume estimate for unions of $\delta$-tubes, the two-ends Furstenberg estimate and its role in the new restriction bound of Wang-Wu. What remains open: Kakeya and restriction in dimension $\ge4$. (L1-L2.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show $|\widehat\sigma(x)|\lesssim|x|^{-1/2}$ for arc length on the circle by stationary phase, and deduce $\widehat\sigma\in L^q(\mathbb R^2)$ exactly for $q>4$. *Why:* the decay that powers the $TT^*$ argument, with the first necessary exponent.
**P2** [forge · prove · tags: DOUBLE-COUNT] @beat-3 — Prove Dvir's theorem: if $K\subseteq\mathbb F_q^n$ contains a line in every direction, then $|K|\ge\binom{q+n-1}{n}$. Method: if $|K|$ is smaller, find a nonzero polynomial of degree at most $q-1$ vanishing on $K$, then look at its top-degree part. *Why:* a three-line proof of Kakeya over finite fields that opens the polynomial method.
**P3** [wield · compute · tags: COMPACTIFY] @beat-1 — Test the extension operator $f\mapsto\widehat{f\,d\sigma}$ on the sphere in $\mathbb R^d$ against $f=\mathbf 1$ of a cap of radius $\rho$ (the Knapp example). Show it forces $p\ge\frac{(d+1)q'}{d-1}$, and that $q=2$ gives the Tomas-Stein exponent $\frac{2(d+1)}{d-1}$. *Why:* shows how the conjectured range is forced and why Tomas-Stein is sharp at $q=2$.
**P4** [wield · compute · tags: BOUND] @beat-4 — Compare the exponents $p>3.25$ (Guth), $p>22/7$ (Wang-Wu) and the conjecture $p>3$ for the paraboloid in $\mathbb R^3$: express each as a fraction of the gap from the Tomas-Stein exponent $p=4$. *Why:* sees how much each paper closes.
**P5** [connect · prove · tags: INDUCT] @beat-5 — Assuming the $\ell^2$ decoupling inequality for the parabola, deduce $\int_{\mathbb T^2}\big|\sum_{n\le N}e^{2\pi i(nx+n^2t)}\big|^6\lesssim_\varepsilon N^{3+\varepsilon}$. *Why:* the standard use of decoupling in number theory.
**P6** [probe · explain · tags: RANDOMIZE] @beat-6 — Explain why the Besicovitch construction (measure zero) does not contradict the Kakeya conjecture (dimension full). *Why:* separates measure from dimension, the central distinction of the field.

## Leaves the reader with
- Terms: restriction, extension operator, Knapp example, Besicovitch set, Kakeya maximal function, polynomial partitioning, decoupling, $\delta$-tube.
- Results: Tomas-Stein (L3); Dvir's theorem (L3); Bourgain-Demeter decoupling statement and architecture (L2); Guth's restriction estimate (L2); Wang-Zahl theorem statement (L1-L2).

## Removal test
D-CA loses its flagship thread; D-AP loses the tools of Strichartz and decoupling; D-NTB loses the mean value theorems; D-MG and D-CO lose the polynomial method.

## Builder notes
Follow Demeter's book for beats 1, 4 and 5 and Guth's lecture notes for beat 3. Beat 6 is the research end: open arXiv:2502.17655 and arXiv:2411.08871 and check the later status (publication, follow-ups in four dimensions).
