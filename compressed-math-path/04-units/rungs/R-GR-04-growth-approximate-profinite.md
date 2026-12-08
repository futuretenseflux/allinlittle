---
id: R-GR-04
title: 'Growth, approximate groups and profinite methods'
kind: field
hours: 22
requires: [S19, T10.06, T05.10]
destinations: [D-GR]
moves_used: [BOUND, COMPLETE, APPROXIMATE, DOUBLE-COUNT, ENCODE, OBSTRUCT]
cast: [figure-eight, padics, integers]
sources: ['de la Harpe, Topics in Geometric Group Theory, University of Chicago Press, 2000', 'Tao, Hilbert''s Fifth Problem and Related Topics, AMS Graduate Studies in Mathematics 153, 2014', 'Breuillard, Green and Tao, The structure of approximate groups, arXiv:1110.5008', 'Helfgott, Growth and generation in SL_2(Z/pZ), arXiv:math/0509024 (Annals of Mathematics 167, 2008)', 'Dixon, du Sautoy, Mann and Segal, Analytic pro-p Groups, Cambridge University Press, 1999', 'Ribes and Zalesskii, Profinite Groups, Springer, 2010', 'Bridson, McReynolds, Reid and Spitler, Absolute profinite rigidity and hyperbolic geometry, arXiv:1811.04394', 'Luck, L2-Invariants: Theory and Applications to Geometry and K-Theory, Springer, 2002']
---
# R-GR-04 Growth, approximate groups and profinite methods

## Purpose
The reader learns the quantitative and profinite viewpoint on infinite groups: how fast balls grow, which sets are almost subgroups, what finite quotients can tell, and how $L^2$-invariants measure infinite groups. After it the reader can read papers on growth, Burnside-type problems, expansion, profinite rigidity and Atiyah-type conjectures.

## Reader arrives knowing
- Cayley graphs, word metric, growth, hyperbolic groups, amenability (S19).
- Profinite Galois groups and inverse limits (T10.06, T04.01).
- Characters of finite groups, Fourier analysis on finite groups (T05.10).
- Sumsets and Fourier transform on $\mathbb{Z}/n$ (T11.04, optionally S32).

## Narrative arc
- Hook: the number of elements of word length at most $n$ is a polynomial for the integers and exponential for free groups. What lies between?
- Turn: Gromov showed polynomial growth forces virtually nilpotent; Grigorchuk built a group of intermediate growth, solving Milnor's problem.
- Payoff: a finite set $A$ with $|A\cdot A|\le K|A|$ is, by Breuillard-Green-Tao, close to a coset of a nilpotent group of bounded step; Helfgott's theorem for $SL_2(\mathbb{F}_p)$ is the model.
- Cliffhanger: a group is encoded by its finite quotients, yet some groups are determined by them (profinite rigid) and some pairs are not.

## Beats
1. [MOVE:BOUND] (L3 then L2) Growth functions; Bass-Guivarc'h formula for nilpotent groups; Gromov's theorem on polynomial growth (L2: statement and the Kleiner and Shalom-Tao proofs in outline); Grigorchuk's group via a self-similar action on the binary tree and its intermediate growth (L2, with the contraction argument). Kernel: length shrinks by a factor under the self-similarity.
2. [NEW] (L2) Burnside problems: the general problem (Golod-Shafarevich, Novikov-Adian, Ol'shanskii), the restricted problem (Zelmanov; statement). Golod-Shafarevich inequality for pro-$p$ groups and its proof by generating functions (L2); infinite finitely generated torsion groups.
3. [MOVE:APPROXIMATE] (L2) Approximate groups: Ruzsa covering and Plunnecke inequalities (L3), Freiman for abelian groups (statement); the Helfgott product theorem for $SL_2(\mathbb{F}_p)$; Breuillard-Green-Tao structure theorem (statement); ultraproduct and model-theoretic strategy in outline; use in expanders and in diameter bounds for Cayley graphs of finite simple groups.
4. [MOVE:COMPLETE] (L2) Profinite groups: inverse limits, Haar measure, Sylow theory, $\hat{\mathbb{Z}}$, pro-$p$ groups, Lazard's analytic pro-$p$ groups and $p$-adic Lie groups (statements), Nikolov-Segal on finitely generated profinite groups (L1).
5. [NEW] (L2) Residual finiteness, LERF, profinite completion of discrete groups; Grothendieck pairs (Platonov-Tavgen's example in $F_2\times F_2$); profinite rigidity: Bridson-McReynolds-Reid-Spitler's absolutely profinitely rigid Kleinian groups (arXiv:1811.04394) as a statement with the main ideas (L1).
6. [MOVE:ENCODE] (L1 to L2) $L^2$-invariants: group von Neumann algebra (S25, light), $L^2$-Betti numbers, Atiyah conjecture, Luck approximation, $L^2$-methods in virtual fibring; Jaikin-Zapirain and Lopez-Alvarez for one-relator groups (arXiv:1810.12135); Kielak's criterion for virtual fibring (arXiv:1809.09386).
7. [MOVE:OBSTRUCT] (L1) Decision problems: the word problem and Novikov-Boone; Higman embedding; why hyperbolic and CAT(0) groups avoid it; Sela and Kharlampovich-Myasnikov on the first-order theory of free groups.

## Problems
**P1** [discover · compute · tags: BOUND] @beat-1 — Compute the growth function of $\mathbb{Z}^2$ and of $F_2$ and show the Heisenberg group has quartic growth. *Why:* the three types of growth side by side.
**P2** [forge · prove · tags: BOUND] @beat-1 — Define Grigorchuk's generators $a,b,c,d$ as automorphisms of the binary tree, verify $a^2=b^2=c^2=d^2=bcd=1$, and compute their action on the second level. *Why:* the group must be held in the hand before its growth is discussed.
**P3** [wield · prove · tags: APPROXIMATE] @beat-3 — Prove the Ruzsa covering lemma and use it to show a set of small tripling is covered by few translates of a subgroup-like set. *Why:* the engine of Freiman-type theorems.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Show that a profinite group is the inverse limit of its finite quotients and that open subgroups are exactly closed subgroups of finite index. *Why:* basic dictionary for the profinite viewpoint.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Prove that groups with isomorphic profinite completions have the same finite quotients, and say where finite generation is needed for the converse. Explain why a group with no proper finite quotients cannot be profinitely rigid unless it is trivial. *Why:* fixes what profinite rigidity does and does not say.
**P6** [connect · explain · tags: DOUBLE-COUNT] @beat-3 — Explain why Helfgott's theorem implies that $SL_2(\mathbb{F}_p)$ generated by two elements has diameter polylogarithmic in $p$. *Why:* shows the application.
**P7** [probe · compute · tags: ENCODE] @beat-6 — Compute the $L^2$-Betti numbers of $F_2$ and of $\mathbb{Z}^2$ from their classifying complexes and say what each says about virtual fibering by Kielak's criterion. *Why:* the simplest evaluation of $L^2$-invariants.

## Leaves the reader with
- Terms: growth function, intermediate growth, self-similar group, approximate group, doubling, pro-$p$ group, profinite completion, Grothendieck pair, profinite rigidity, $L^2$-Betti number.
- Results: Gromov's theorem (statement); Golod-Shafarevich inequality; Helfgott; Breuillard-Green-Tao (statement); Platonov-Tavgen; absolute profinite rigidity examples.

## Removal test
D-GR loses its asymptotic and profinite half: growth, approximate groups, profinite rigidity and $L^2$-methods.

## Builder notes
Follow de la Harpe for beats 1 and 2, Tao for beat 3, Ribes-Zalesskii for beat 4. Check whether the Atiyah conjecture and Kielak's criterion have been extended since 2019 [unverified]. The statement of Platonov-Tavgen is from memory; open the source before building beat 5.
