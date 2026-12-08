---
id: R-NTA-01
title: 'Elliptic curves, abelian varieties and Diophantine geometry'
kind: field
hours: 26
requires: [S05, S13, T10.10]
destinations: [D-NTA]
moves_used: [OBSTRUCT, LOCALIZE, APPROXIMATE, TRANSFER, COMPUTE]
cast: [cubics, torus, finite-fields, integers]
sources: ['Silverman, The Arithmetic of Elliptic Curves, 2nd ed., GTM 106, Springer 2009, ch. VIII-X', 'Hindry and Silverman, Diophantine Geometry: An Introduction, GTM 201, Springer 2000', 'Milne, Abelian Varieties (course notes, jmilne.org)', 'McCallum and Poonen, The method of Chabauty and Coleman, in Explicit Methods in Number Theory, Panoramas et Syntheses 36, SMF 2012', 'Bhargava and Shankar, arXiv:1006.1002']
---
# R-NTA-01 Elliptic curves, abelian varieties and Diophantine geometry

## Purpose
The reader can run a descent by Galois cohomology, define and use heights, state what Faltings proved and what the rank conjectures say, and read current papers on ranks of elliptic curves and on uniform bounds for rational points. This is the first of the field rungs: it turns the trunk's elliptic curve (T10.10) into the general theory of abelian varieties over number fields.

## Reader arrives knowing
- Group cohomology, Kummer theory and the cohomology of profinite groups (S13).
- Cohomology of coherent sheaves, Riemann-Roch on curves, divisors and line bundles on schemes (S04, S05).
- Elliptic curves over $\mathbb{Q}$: group law, reduction modulo $p$, Mordell-Weil by full 2-descent, the Birch and Swinnerton-Dyer conjecture as a statement (T10.10).
- Number fields, class groups and the finiteness of $S$-unit groups (T10.05, T10.06).

## Narrative arc
- Hook: the old descent counted solutions of quartics. In the language of $H^1$ it becomes one exact sequence, and the failure of descent to finish is a group named after Shafarevich and Tate.
- Turn: points of an abelian variety can be given a size (a height) that makes the group of rational points a lattice. The same size, used on curves of genus at least 2, turns finiteness of rational points into a question about how rational points can cluster.
- Payoff: Faltings's theorem, the Chabauty-Coleman method, and the 2018-2020 results that make Mordell's conjecture effective in examples and uniform in families.

## Beats
1. [MOVE:OBSTRUCT] The Kummer sequence $0\to E(K)/mE(K)\to H^1(K,E[m])\to H^1(K,E)[m]\to0$ from $0\to E[m]\to E\to E\to0$. Selmer group and Shafarevich-Tate group: the Selmer group is what local conditions cannot rule out. Kernel: descent fails exactly where a global class is everywhere locally a point but not globally.
2. [MOVE:LOCALIZE] Local images, the Selmer group as a subgroup cut out by local conditions at every place, finiteness from finiteness of the unramified-outside-$S$ extensions (L3). Cassels-Tate pairing and parity (L1).
3. [NEW] Abelian varieties: Jacobians, the dual abelian variety, polarizations, the Weil pairing, the Tate module (L2). Good reduction and the Neron-Ogg-Shafarevich criterion (L2); Neron models and semistable reduction (L1).
4. [MOVE:APPROXIMATE] Heights: Weil height on projective space, Northcott finiteness, the canonical height as a limit $\hat h(P)=\lim 4^{-n}h(x(2^nP))$, positive definite quadratic form; the Mordell-Weil theorem for abelian varieties (L2).
5. [NEW] Faltings's theorem (Mordell conjecture): curves of genus at least 2 have finitely many rational points. Statement of the Shafarevich and Tate conjectures that Faltings proved; the strategy via Vojta and Bombieri (L1). Chabauty-Coleman: if the rank is less than the genus, $|C(\mathbb{Q})|\le|C(\mathbb{F}_p)|+2g-2$ for $p>2g$ (L2). Lawrence-Venkatesh: $p$-adic period maps give a new proof (L1).
6. [TRANSFER:R10] Function fields over number fields: Manin-Mumford, Mordell-Lang, the uniform Mordell-Lang theorem of Dimitrov-Gao-Habegger (L1), and where the number field case needs heights that the function field case gets from geometry.
7. [NEW] Ranks and the BSD conjecture: Gross-Zagier and Kolyvagin in rank 0 and 1 (L1); Bhargava-Shankar average Selmer size by geometry of numbers (L2 on the idea); Smith's work on Goldfeld's conjecture and Alpoge-Bhargava-Shnidman on sums of two rational cubes (L1).
8. [RETURN:cubics] The congruent number problem through Tunnell's criterion and BSD.

## Problems
**P1** [discover · compute · tags: OBSTRUCT, COMPUTE] @beat-1 — For $y^2=x^3-x$ show the 2-Selmer group has $\mathbb{F}_2$-dimension 2 and conclude rank 0. For $y^2=x^3-25x$ exhibit three independent classes in $E(\mathbb{Q})/2E(\mathbb{Q})$ using the point $(-4,6)$. *Why:* the trunk's descent is rerun in the new language and its inconclusive cases are seen.
**P2** [forge · prove · tags: OBSTRUCT] @beat-1 — Derive the Kummer sequence from the long exact sequence of $0\to E[m]\to E\xrightarrow{m}E\to0$. *Why:* the reader builds the tool that every later descent uses.
**P3** [forge · prove · tags: APPROXIMATE, BOUND] @beat-4 — Assuming $h(x(2P))=4h(x(P))+O(1)$, prove that $4^{-n}h(x(2^nP))$ converges and that the limit differs from $h(x(P))$ by a bounded amount. *Why:* the canonical height is a telescoping limit, the pattern of APPROXIMATE.
**P4** [wield · prove · tags: LOCALIZE, BOUND] @beat-2 — Using finiteness of $K(S,m)$ (the classes in $K^\times/K^{\times m}$ unramified outside $S$), prove that the $m$-Selmer group is finite when $E[m]\subseteq E(K)$. *Why:* the weak Mordell-Weil theorem as the finite output of local conditions.
**P5** [wield · compute · tags: COMPUTE] @beat-5 — Count points of $y^2=x^5-x$ modulo 7 and apply the Chabauty-Coleman bound, assuming the Jacobian has rank at most 1; compare with the rational points you can find. *Why:* the bound is concrete and the reader sees how much room it leaves.
**P6** [probe · explain · tags: TRANSFER] @beat-5 — Compute the genus of the Fermat curve $x^n+y^n=z^n$. Explain why Faltings's theorem gives finitely many primitive solutions for each $n\ge4$ and why it does not prove Fermat's last theorem. *Why:* the theorem's reach and its limit.
**P7** [wield · compute · tags: COMPUTE] @beat-8 — Tunnell's criterion says that if odd squarefree $n$ is congruent then $\#\{2x^2+y^2+8z^2=n\}=\tfrac12\#\{2x^2+y^2+32z^2=n\}$, with the converse under BSD. Test $n=1,3,5,7$. *Why:* a computable shadow of an $L$-value.

## Leaves the reader with
- Terms: Selmer group, Shafarevich-Tate group, abelian variety, dual, Weil pairing, Neron model, Weil height, canonical (Neron-Tate) height, Chabauty-Coleman, Mordell-Lang.
- Results: Kummer sequence (the failure of descent is $\text{Sha}[m]$); Mordell-Weil for abelian varieties (heights make the group a lattice); Faltings's theorem (genus at least 2 gives finitely many rational points); Coleman's point bound (a rank below the genus bounds points by a count modulo $p$); Bhargava-Shankar (average 2-Selmer size is 3, so average rank is bounded).

## Removal test
Without it, D-NTA readers have no route from elliptic curves to the heights, Selmer arguments and Diophantine finiteness that carry papers on ranks, Mordell-Lang and $p$-adic methods in rational points.

## Builder notes
Follow Silverman for beats 1 to 4 and Hindry-Silverman for beats 4 to 6. Use McCallum-Poonen for Chabauty. For beat 7 read the abstracts and introductions of arXiv:1006.1002 and arXiv:2210.10730. Check at build time whether the Dimitrov-Gao-Habegger uniformity statement (arXiv:2001.10276) has been extended. Pitfall: keep Selmer and Sha separate; do not call the Selmer group finite-generation data of the curve itself.
