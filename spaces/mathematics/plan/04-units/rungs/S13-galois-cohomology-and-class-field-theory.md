---
id: S13
title: 'Galois cohomology and class field theory'
kind: shared
hours: 28
requires: [T10.06, T07.11, T05.09]
destinations: [D-NTA, D-AG, D-KT]
moves_used: [OBSTRUCT, LOCALIZE, COMPLETE, DUALIZE, GLUE]
cast: [padics, roots-of-unity, gaussian, integers, finite-fields]
sources: ['Serre, Local Fields, GTM 67, Springer, 1979', 'Cassels and Fröhlich (eds.), Algebraic Number Theory, Academic Press, 1967 (2nd ed., London Mathematical Society, 2010), chapters by Atiyah-Wall, Serre and Tate', 'Neukirch, Algebraic Number Theory, Grundlehren 322, Springer, 1999, ch. IV-VI', 'Milne, Class Field Theory, lecture notes, www.jmilne.org/math/CourseNotes/cft.html', 'Gille and Szamuely, Central Simple Algebras and Galois Cohomology, Cambridge Studies in Advanced Mathematics 101, 2006', 'Neukirch, Schmidt and Wingberg, Cohomology of Number Fields, 2nd ed., Grundlehren 323, Springer, 2008']
---
# S13 Galois cohomology and class field theory

## Purpose
T10.06 stated class field theory (L1-L2). This rung gives the cohomological machine that proves
the local theory and organizes the global one, the fine theory of ramification, and the
vocabulary (Galois cohomology, Brauer groups, Artin L-functions, duality) of arithmetic geometry.
Afterwards the reader computes cohomology of cyclic groups, differents, ramification groups,
norm groups and quaternion invariants.

## Reader arrives knowing
- Group cohomology $H^n(G;M)$ by resolutions, crossed homomorphisms, spectral sequences (L1) (T07.11).
- Decomposition and inertia groups, Frobenius, completions, profinite groups; Chebotarev, Kronecker-Weber and class field theory stated (T10.06).
- $p$-adic numbers, Hensel's lemma, local fields (T10.02).
- Galois theory, finite fields and cyclotomic fields (T05.08, T05.09); discriminants (T10.05); characters and induction (T05.10, T05.11).

## Narrative arc
- Hook: quadratic extensions of $\mathbb Q_p$ match index-2 subgroups of $\mathbb Q_p^\times$. Coincidence, or the shadow of a theorem on all abelian extensions?
- Turn: Kummer theory turns extensions into cohomology classes; one class in $H^2$, the fundamental class, produces the reciprocity map.
- Payoff: local class field theory proved; the global theory's architecture; quadratic reciprocity inside Artin reciprocity; ramification measured by differents and conductors.

## Beats
1. [NEW] Group cohomology in full: cocycles; restriction, inflation, corestriction; $\operatorname{cor}\circ\operatorname{res}=[G:H]$ (L3; kernel: summing over coset representatives multiplies by the index); inflation-restriction; Shapiro's lemma. Tate cohomology; periodicity for cyclic groups; Herbrand quotient; cup products and Tate-Nakayama (L2).
2. [MOVE:COMPLETE] Profinite groups and continuous cochains; cohomology with discrete coefficients as a colimit over finite quotients; Galois cohomology $H^i(K,M)$.
3. [NEW] Hilbert 90 for $\bar K^\times$ and for $\bar K$ (L3; kernel: independence of characters makes some averaged element nonzero); Kummer theory $K^\times/K^{\times n}\cong H^1(K,\mu_n)$; Artin-Schreier theory in characteristic $p$.
4. [NEW] Brauer groups: central simple algebras, $\operatorname{Br}(K)\cong H^2(K,\bar K^\times)$ (L2); $\operatorname{Br}(\mathbb R)=\mathbb Z/2$ (Hamilton's quaternions), $\operatorname{Br}(\mathbb F_q)=0$, $\operatorname{Br}(\mathbb Q_p)\cong\mathbb Q/\mathbb Z$ via the invariant; cyclic algebras and Hilbert symbols.
5. [NEW] Ramification in depth (L2). The different $\mathcal D_{L/K}$, inverse of the trace-dual of $\mathcal O_L$, with norm the discriminant; $\mathfrak P$ ramifies iff $\mathfrak P\mid\mathcal D$, and $v_\mathfrak P(\mathcal D)\ge e-1$ with equality iff tame ($p\nmid e$). If $\mathcal O_L=\mathcal O_K[\pi]$, $\pi$ a root of Eisenstein $f$, then $\mathcal D=(f'(\pi))$. Higher ramification groups $G_i=\{\sigma:v_L(\sigma x-x)\ge i+1$ on $\mathcal O_L\}$: $G_0$ inertia, $G_1$ its $p$-Sylow (wild inertia), $G_0/G_1$ cyclic; tame iff $G_1=1$; Hilbert's formula $v_L(\mathcal D)=\sum_{i\ge0}(|G_i|-1)$; upper numbering (L1).
6. [MOVE:LOCALIZE] Local class field theory: the reciprocity map $K^\times\to G_K^{\mathrm{ab}}$, the norm-subgroup correspondence, local existence. One proof route: unramified computation of the invariant, then Tate's theorem on class formations (L2 to L3 on the cohomological steps); Lubin-Tate formal groups as the explicit construction for $\mathbb Q_p$ (L2).
7. [MOVE:GLUE] Ideles and the idele class group; global reciprocity and existence theorems (statements); proof architecture: the two inequalities, the Hasse norm principle for cyclic extensions; Artin reciprocity recovers quadratic reciprocity; the Hilbert class field; Brauer-Hasse-Noether sequence $0\to\operatorname{Br}K\to\bigoplus_v\operatorname{Br}K_v\to\mathbb Q/\mathbb Z\to0$. Artin L-functions (L2): Euler factors $\det(1-\rho(\mathrm{Frob}_\mathfrak p)N\mathfrak p^{-s}\mid V^{I_\mathfrak p})^{-1}$; additive and invariant under induction, so $\zeta_L=\prod_\rho L(\rho,s)^{\dim\rho}$; abelian $\rho$ give Hecke L-functions (Artin reciprocity). Artin conductor $f(\rho)=\sum_i\frac{|G_i|}{|G_0|}\dim V/V^{G_i}$ at each prime; conductor-discriminant formula $\mathfrak d_{L/K}=\prod_\rho\mathfrak f(\rho)^{\dim\rho}$.
8. [MOVE:DUALIZE] Local Tate duality and the local Euler characteristic formula, Poitou-Tate global duality and Selmer groups (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Prove that $0\to H^1(G/H;M^H)\to H^1(G;M)\to H^1(H;M)$ is exact. *Why:* inflation-restriction where cocycles are concrete.
**P2** [wield · compute · tags: OBSTRUCT] @beat-1 — Compute $\hat H^i(\mathbb Z/n;M)$ via the periodic resolution. Show $\hat H^0(\operatorname{Gal}(\mathbb C/\mathbb R),\mathbb C^\times)\cong\mathbb Z/2$; relate it to $\operatorname{Br}(\mathbb R)$. *Why:* periodicity and the first Brauer group.
**P3** [connect · prove · tags: OBSTRUCT] @beat-3 — Prove Hilbert 90 for cyclic extensions: norm one means $\sigma(b)/b$. Apply it to $\mathbb Q(i)/\mathbb Q$ to parametrize Pythagorean triples. *Why:* a cohomology vanishing recovers a school result.
**P4** [wield · compute · tags: NTH-T-019, LOCALIZE] @beat-5 — By Kummer theory and T10.02's square classes list the seven quadratic extensions of $\mathbb Q_2$. For $\mathbb Q_2(i)$, with $\pi=1+i$ a root of the Eisenstein $x^2-2x+2$, find $\mathcal D=(f'(\pi))$ with $v_\pi(\mathcal D)=2$, show $G_0=G_1\ne G_2=1$, and check Hilbert's formula and $\mathfrak d=(4)$; contrast tame $\mathbb Q_p(\zeta_p)$, where $v(\mathcal D)=p-2$. *Why:* the different detects ramification and measures wildness.
**P5** [wield · compute · tags: LOCALIZE] @beat-6 — For unramified $L/\mathbb Q_p$ of degree $n$, show every unit is a norm and $\mathbb Q_p^\times/N(L^\times)\cong\mathbb Z/n$, generated by $p$. *Why:* the reciprocity map by hand.
**P6** [connect · explain · tags: LOCALIZE] @beat-7 — Derive quadratic reciprocity from the splitting of an odd prime $q\ne p$ in $\mathbb Q(\sqrt{p^*})\subseteq\mathbb Q(\zeta_p)$, where $p^*=(-1)^{(p-1)/2}p$: compute the Frobenius of $q$ in two ways. *Why:* reciprocity as a statement about Frobenius.
**P7** [probe · counterexample · tags: GLUE] @beat-7 — Show the quaternion algebra $(-1,-1)_{\mathbb Q}$ ramifies exactly at $2$ and $\infty$. By Brauer-Hasse-Noether, none ramifies at exactly one place. *Why:* the global sum of invariants, on Hamilton's quaternions.
**P8** [wield · compute · tags: GLUE] @beat-7 — For $L=\mathbb Q(\sqrt[3]2,\zeta_3)$, $G=S_3$, show $\zeta_L=\zeta\,L(\chi,s)L(\rho,s)^2$ ($\chi$ the sign, $\rho$ the 2-dimensional representation) and, inducing from $C_2$, $\zeta_{\mathbb Q(\sqrt[3]2)}=\zeta\,L(\rho,s)$. From $d_{\mathbb Q(\sqrt[3]2)}=-108$ deduce the conductor of $\rho$. *Why:* induction factors zeta functions; conductors assemble discriminants.

## Leaves the reader with
- Terms: inflation, restriction, corestriction; Shapiro's lemma; Tate cohomology; Herbrand quotient; continuous cohomology; Galois cohomology; Kummer and Artin-Schreier theory; central simple algebra; Brauer group; invariant; Hilbert symbol; different; higher ramification groups; tame and wild ramification; Artin L-function; Artin conductor; reciprocity map; norm group; class formation (L2); Lubin-Tate group (L2); idele class group; Hasse principle; local and global duality (L1); Selmer group (L1).
- Notation: $\hat H^i$, $h(M)$, $H^i(K,M)$, $\operatorname{Br}K$, $\operatorname{inv}_v$, $\mathcal D_{L/K}$, $G_i$, $L(\rho,s)$, $\mathfrak f(\rho)$, $C_K$, $\operatorname{rec}_K$.
- Results: $\operatorname{cor}\circ\operatorname{res}=[G:H]$; inflation-restriction; Hilbert 90 (independence of characters); Kummer theory (Hilbert 90 on the Kummer sequence); $\operatorname{Br}(\mathbb Q_p)\cong\mathbb Q/\mathbb Z$ (L2); different and Eisenstein, Hilbert's formula, inductivity of Artin L-functions, conductor-discriminant (L2); local class field theory (L2, unramified case L3); global reciprocity and existence, Brauer-Hasse-Noether (statements).

## Removal test
D-NTA cannot read about Galois representations, conductors, Selmer groups or Langlands without this rung; S14 and S15 build on it. D-AG loses Brauer groups and descent; D-KT loses the target of norm-residue statements.

## Builder notes
Serre's Local Fields is the spine for beats 1 to 6 (ch. III, IV, VI for beat 5);
Milne for the global theory; Neukirch ch. VII for Artin L-functions and conductors; Gille-Szamuely for Brauer groups; Neukirch-Schmidt-Wingberg only for
statements of duality. Choose one proof route for local class field theory. Pitfall: reciprocity-map normalizations (arithmetic or geometric
Frobenius) differ between sources; fix one and flag it.
