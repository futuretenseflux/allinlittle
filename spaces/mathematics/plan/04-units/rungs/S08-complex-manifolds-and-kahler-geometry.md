---
id: S08
title: 'Complex manifolds and Kahler geometry'
kind: shared
hours: 22
requires: [S01, S07]
destinations: [D-CV, D-AG, D-DG, D-SG, D-MP]
moves_used: [LINEARIZE, SPLIT, LOCALIZE, OBSTRUCT, DUALIZE, BOUND]
cast: [projective-plane, sphere, torus, cubics, three-sphere]
sources: ['Huybrechts, Complex Geometry: An Introduction, Universitext, Springer, 2005', 'Griffiths and Harris, Principles of Algebraic Geometry, Wiley, 1978, ch. 0 and 1', 'Voisin, Hodge Theory and Complex Algebraic Geometry I, Cambridge Studies in Advanced Mathematics 76, Cambridge University Press, 2002', 'Wells, Differential Analysis on Complex Manifolds, 3rd ed., GTM 65, Springer, 2008, ch. V and VI', 'Demailly, Complex Analytic and Differential Geometry, online book, Institut Fourier, 2012', 'Yau, On the Ricci curvature of a compact Kahler manifold and the complex Monge-Ampere equation I, Communications on Pure and Applied Mathematics 31 (1978) 339-411']
---
# S08 Complex manifolds and Kahler geometry

## Purpose
The reader learns the differential geometry of complex manifolds: types of forms, Dolbeault cohomology, holomorphic bundles with Hermitian metrics and the Chern connection, Kahler metrics, the Kahler identities and the Hodge decomposition, the Lefschetz theorems, and Kodaira's vanishing and embedding theorems. Calabi-Yau is stated. This is the analytic half of complex algebraic geometry and the base of Hodge theory, Kahler-Einstein geometry and mirror symmetry.

## Reader arrives knowing
- Holomorphic functions of one variable, maximum modulus, elliptic functions and complex tori $\mathbb{C}/\Lambda$ (T07.01 to T07.06).
- Sheaf cohomology, Cech comparison, and the Dolbeault theorem as sheaf theory (S01).
- Elliptic estimates, the Hodge theorem, the Bochner technique (S07).
- Connections, curvature and $c_1$ by curvature (T08.08).

## Narrative arc
- Hook: On a compact Riemann surface the holomorphic 1-forms and their conjugates fill the first cohomology exactly: $b_1=2g$. Is this an accident of dimension one?
- Turn: When the metric is Kahler, the complex Laplacians are half the real one, so harmonic forms split by type and cohomology splits with them.
- Payoff: Odd Betti numbers of compact Kahler manifolds are even; the Hopf surface is not Kahler; a compact complex manifold with a positive line bundle is projective (Kodaira).

## Beats
1. [NEW] Several complex variables in brief (Cauchy's formula on polydiscs, Hartogs' extension, L1); complex manifolds: $\mathbb{CP}^n$, complex tori $\mathbb{C}^n/\Lambda$, smooth hypersurfaces, the Hopf surface $(\mathbb{C}^2\setminus0)/\mathbb{Z}\cong S^1\times S^3$. Almost complex structures; Newlander-Nirenberg (L1).
2. [MOVE:SPLIT] $T_{\mathbb{C}}M=T^{1,0}\oplus T^{0,1}$; $(p,q)$-forms; $d=\partial+\bar\partial$ by integrability; Dolbeault cohomology $H^{p,q}$; the Dolbeault isomorphism $H^{p,q}(X)\cong H^q(X,\Omega^p)$ recalled from S01.
3. [MOVE:LOCALIZE] Holomorphic vector bundles and their $\bar\partial$-operators; line bundles $\mathcal O(k)$ on $\mathbb{CP}^n$; Hermitian metrics; the Chern connection (unique metric connection with $(0,1)$-part $\bar\partial$); its curvature is a $(1,1)$-form; $c_1$ by curvature.
4. [NEW] Kahler metrics ($d\omega=0$); osculation to the flat metric to second order (L2); examples: Fubini-Study, flat tori, submanifolds of Kahler manifolds. $[\omega]^k\ne0$ on a compact Kahler manifold.
5. [MOVE:DUALIZE] The Kahler identities $[\Lambda,\bar\partial]=-i\partial^*$ (L2: reduce to $\mathbb{C}^n$ by osculation); $\Delta_d=2\Delta_{\bar\partial}$; the Hodge decomposition $H^k(X;\mathbb{C})=\bigoplus_{p+q=k}H^{p,q}$, $h^{p,q}=h^{q,p}$, Serre duality $h^{p,q}=h^{n-p,n-q}$. Hodge diamonds.
6. [NEW] Hard Lefschetz (L2); the Lefschetz theorem on $(1,1)$-classes (L2); Hodge-Riemann bilinear relations (L1); the Hodge conjecture stated (L1).
7. [MOVE:BOUND] The Bochner-Kodaira-Nakano identity (L2); Kodaira vanishing $H^q(X,K_X\otimes L)=0$ for $q>0$ and $L$ positive; the Kodaira embedding theorem (L2, idea: vanishing on the blow-up separates points and tangents); complex tori are projective exactly when they satisfy Riemann's conditions (L1).
8. [MOVE:OBSTRUCT] The Calabi conjecture and Yau's theorem: every form representing $c_1$ is the Ricci form of a Kahler metric in a given class (L1); Ricci-flat metrics when $c_1=0$; Kahler-Einstein metrics for $c_1<0$ (Aubin, Yau) and the Fano case (Chen-Donaldson-Sun, statement).

## Problems
**P1** [wield · prove · tags: LINEARIZE] @beat-1 — Show that a holomorphic function on a compact connected complex manifold is constant, and that $\mathbb{CP}^1$ with charts $z$ and $1/z$ is the Riemann sphere. *Why:* compactness forces global holomorphic objects to be scarce; the theme of the rung.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Show $\bar\partial^2=0$ on $\mathbb{C}^n$ and compute $H^{0,1}$ of $\mathbb{C}/\Lambda$ by Fourier series on the torus: it is spanned by $d\bar z$. *Why:* the first Dolbeault computation, using the cast's torus.
**P3** [wield · compute · tags: LOCALIZE] @beat-3 — Show $H^0(\mathbb{CP}^n,\mathcal O(k))$ is the space of homogeneous polynomials of degree $k$, of dimension $\binom{n+k}{n}$, and that $\mathcal O(-1)$ has no nonzero holomorphic sections. *Why:* the standard line bundles, by Hartogs and Liouville.
**P4** [forge · prove · tags: OBSTRUCT] @beat-4 — Show $\int_X\omega^n>0$ on a compact Kahler manifold of complex dimension $n$, so $H^{2k}(X;\mathbb{R})\ne0$ for $0\le k\le n$. Deduce that $S^1\times S^3$ and $S^6$ carry no Kahler metric. *Why:* the cheapest topological obstruction to being Kahler.
**P5** [wield · compute · tags: SPLIT] @beat-5 — Compute the Hodge diamonds of $\mathbb{CP}^2$ and of a complex 2-torus, where $h^{p,q}=\binom2p\binom2q$. *Why:* the decomposition seen in the cast's examples.
**P6** [connect · prove · tags: DUALIZE] @beat-5 — Show odd Betti numbers of a compact Kahler manifold are even, and that for a compact Riemann surface $h^{1,0}=g$. *Why:* returns to the hook and explains it.
**P7** [wield · compute · tags: BOUND] @beat-7 — On $\mathbb{CP}^1$, compute $H^1(\mathbb{CP}^1,\mathcal O(k))$ by Cech cohomology with two charts and Laurent series; show it vanishes for $k\ge-1$; compare with Kodaira vanishing for $K=\mathcal O(-2)$. *Why:* the vanishing theorem checked by hand where it is sharp.

## Leaves the reader with
- Terms: complex manifold, almost complex structure, integrable, $(p,q)$-form, Dolbeault cohomology, holomorphic vector bundle, Hermitian metric, Chern connection, Kahler form, Fubini-Study metric, Kahler identities, Hodge numbers, Hodge diamond, Lefschetz operator, primitive class, positive line bundle, Kodaira vanishing, Kodaira embedding, Ricci form, Calabi-Yau manifold, Kahler-Einstein metric.
- Notation: $J$, $\Omega^{p,q}$, $\partial$, $\bar\partial$, $H^{p,q}$, $h^{p,q}$, $\mathcal O(k)$, $K_X$, $\omega$, $L$, $\Lambda$, $\operatorname{Ric}(\omega)$.
- Results: Chern connection exists and is unique (prescribe the $(0,1)$-part; metric fixes the rest). Kahler identities (true on $\mathbb{C}^n$; first order in the metric). Hodge decomposition ($\Delta_d=2\Delta_{\bar\partial}$ preserves type). $h^{p,q}=h^{q,p}$, Serre duality. Kodaira vanishing (Bochner-Kodaira-Nakano, L2). Kodaira embedding, hard Lefschetz, Calabi-Yau (L2, L1).

## Removal test
D-CV loses its several-variables geometric core; D-AG loses the analytic proof of the Hodge decomposition and Kodaira vanishing; D-DG loses Kahler geometry and Calabi-Yau; D-SG loses the main source of examples and compatible structures; D-MP loses the geometry of string compactifications and mirror symmetry.

## Builder notes
Huybrechts is the main source throughout (chapters 1 to 5 match beats 1 to 7); Griffiths-Harris chapter 0 for a compact second view; Voisin chapters 5 to 7 for Hodge theory and Lefschetz; Wells chapters V and VI for the analytic details; Demailly chapter VII for Bochner-Kodaira-Nakano. Yau's paper for the statement in beat 8. S01 is written by another helper: check at build time that its Dolbeault beat matches the use in beat 2. Pitfall: sign conventions in the Kahler identities vary; fix one.
