---
id: R-NTA-02
title: 'Galois representations and modularity'
kind: field
hours: 24
requires: [S15, S14, S13, T10.11]
destinations: [D-NTA]
moves_used: [DEFORM, OBSTRUCT, LOCALIZE, TRANSLATE, SYMMETRIZE]
cast: [roots-of-unity, matrices-2x2, cubics, zeta]
sources: ['Darmon, Diamond and Taylor, Fermat’s Last Theorem, in Current Developments in Mathematics 1995, International Press 1997', 'Cornell, Silverman and Stevens (eds.), Modular Forms and Fermat’s Last Theorem, Springer 1997', 'Diamond and Shurman, A First Course in Modular Forms, GTM 228, Springer 2005', 'Wiles, Modular elliptic curves and Fermat’s Last Theorem, Annals of Math. 141 (1995) 443-551', 'Taylor and Wiles, Ring-theoretic properties of certain Hecke algebras, Annals of Math. 141 (1995) 553-572', 'Allen et al., Potential automorphy over CM fields, arXiv:1812.09999']
---
# R-NTA-02 Galois representations and modularity

## Purpose
The reader can say what a modularity lifting theorem is, run the deformation-theoretic skeleton of the Taylor-Wiles method, and read the statements of the potential automorphy, symmetric power and abelian surface results that define the current state of the Langlands program for $GL_n$ and $GSp_4$ over number fields.

## Reader arrives knowing
- Continuous $\ell$-adic representations of Galois groups, Frobenius elements and Chebotarev (S13, S14, T10.06).
- Modular forms, Hecke algebras and their Galois representations as statements (T10.11, S15).
- Galois cohomology of $G_{\mathbb{Q},S}$ and local and global duality as statements (S13).
- Etale cohomology and the idea of weights (S14).

## Narrative arc
- Hook: a Galois representation is determined by its traces on Frobenius elements, which are infinitely many numbers, so it can be identified with a list of Hecke eigenvalues. When is the list that of a modular form?
- Turn: deform. The space of all lifts of a mod-$p$ representation is itself a ring $R$; Hecke eigenvalues give a ring $T$. Showing $R=T$ is a numerical coincidence of two measurements of the same finite group.
- Payoff: modularity of elliptic curves, Fermat's last theorem, and the 2019-2025 theorems that extend the method to symmetric powers and abelian surfaces.

## Beats
1. [NEW] Representations attached to modular forms and elliptic curves; compatible systems; odd, irreducible, two-dimensional representations; Serre's conjecture as a statement (L1). Brauer-Nesbitt and Chebotarev: traces of Frobenius determine a semisimple representation (L3).
2. [MOVE:LOCALIZE] Local conditions: unramified, flat, ordinary, crystalline (statement; defined properly in R-NTA-03). The global group $G_{\mathbb{Q},S}$. Local-global compatibility as a statement.
3. [MOVE:DEFORM] Deformation functors of a residual representation, representability (Mazur), tangent space $H^1(G_S,\operatorname{ad}\bar\rho)$, obstructions in $H^2$ (OBSTRUCT). Selmer and dual Selmer groups and the Greenberg-Wiles formula (L2). Kernel: a lift to $A[\epsilon]$ differs from the trivial one by a cocycle.
4. [NEW] Hecke algebras and the Taylor-Wiles-Kisin method: patching, Taylor-Wiles primes that cut down the dual Selmer group, the numerical criterion $R\to T$ is an isomorphism (L2 on proof, L3 on statement of the criterion). The 3-5 switch (L1).
5. [NEW] Modularity of elliptic curves over $\mathbb{Q}$ and Fermat's last theorem from the Frey curve (L2). Khare-Wintenberger on Serre's conjecture (L1).
6. [MOVE:TRANSLATE] Potential automorphy: the Taylor trick of moving to an extension where an automorphic point exists, then descending by Brauer's theorem; the results of Allen-Calegari-Caraiani-Gee-Helm-Le Hung-Newton-Scholze-Taylor-Thorne for CM fields (L1).
7. [NEW] Case studies (L1): Newton-Thorne, symmetric powers of modular forms are automorphic; Boxer-Calegari-Gee-Pilloni, modularity of a positive proportion of abelian surfaces over $\mathbb{Q}$, with the new ingredient of a classicality theorem for $p$-adic Siegel forms.
8. [RETURN:reciprocity] Artin reciprocity as the $GL_1$ case of everything above.

## Problems
**P1** [discover · compute · tags: ENCODE, SPLIT] @beat-1 — Check that $\tau(2)=-24$ and $\tau(3)=252$ are congruent to $\sigma_{11}(2)$ and $\sigma_{11}(3)$ modulo 691. What does this say about the mod-691 representation of $\Delta$? *Why:* a visible reducible representation, the case where the method does not apply.
**P2** [forge · prove · tags: LOCALIZE] @beat-1 — Show that two continuous semisimple representations of a profinite group into $GL_n(\overline{\mathbb{Q}}_\ell)$ with the same characteristic polynomials on a dense set of elements are isomorphic. Deduce the role of Chebotarev. *Why:* it is why Hecke eigenvalues can stand for Galois representations.
**P3** [forge · prove · tags: DEFORM, LINEARIZE] @beat-3 — Show that deformations of $\bar\rho\colon G\to GL_n(k)$ to $k[\epsilon]$ correspond to $Z^1(G,\operatorname{ad}\bar\rho)$ modulo coboundaries. *Why:* the tangent space of the deformation ring.
**P4** [wield · compute · tags: LOCALIZE, COMPUTE] @beat-5 — For the Frey curve $y^2=x(x-A)(x+B)$ with $A+B=C$ show $\Delta=16(ABC)^2$. Take $A=a^p$, $B=b^p$, $C=c^p$ and describe the minimal discriminant away from 2. *Why:* it shows why a counterexample to Fermat would give a semistable curve with a strange mod-$p$ representation.
**P5** [probe · explain · tags: DEFORM] @beat-4 — Explain why the Taylor-Wiles method needs the residual representation restricted to $\mathbb{Q}(\zeta_p)$ to be absolutely irreducible, and where in the existence of Taylor-Wiles primes it is used. *Why:* hypotheses on the image mark the edge of the method.
**P6** [connect · explain · tags: TRANSLATE] @beat-8 — For a finite-order character $\chi$ of $G_{\mathbb{Q}}$ show the Euler factor of the Artin $L$-function at an unramified $p$ is $(1-\chi(\mathrm{Frob}_p)p^{-s})^{-1}$, and identify $\chi$ with a Dirichlet character by Kronecker-Weber. *Why:* reciprocity for $GL_1$, the template.
**P7** [probe · critique · tags: SYMMETRIZE] @beat-7 — A student argues that $\operatorname{Sym}^3$ is automorphic because $\operatorname{Sym}^2\otimes\mathrm{Std}=\operatorname{Sym}^3\oplus\mathrm{Std}$. Find the gap. *Why:* tensor products are not known to be automorphic; this is why functoriality is hard.

## Leaves the reader with
- Terms: residual representation, deformation ring, universal deformation, Hecke algebra $T$, Taylor-Wiles prime, patching, modularity lifting, potential automorphy.
- Results: the numerical criterion ($R=T$ from an equality of sizes); modularity of semistable elliptic curves (so Fermat); potential automorphy and its descent argument; symmetric power functoriality and modularity of abelian surfaces as the current frontier.

## Removal test
Without it, D-NTA readers cannot read any paper on automorphy of Galois representations; the shared rungs give the objects but not the method.

## Builder notes
Follow Darmon-Diamond-Taylor for beats 3 to 5. Beats 6 and 7 are overviews of arXiv:1812.09999, arXiv:1912.11261, arXiv:2009.07180 and arXiv:2502.20645; read the introductions at build time and recheck hypotheses. Pitfall: keep "automorphic" and "modular" distinct from beat 6 on.
