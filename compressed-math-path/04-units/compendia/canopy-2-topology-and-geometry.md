# canopy-2-topology-and-geometry: destinations and their field rungs

Reading copy; originals are in `04-units/destinations/` and `04-units/rungs/`.


---

---
id: D-AT
title: 'Algebraic topology'
arxiv: math.AT
msc: ['55', '57R90', '18N']
ladder: [S01, S02, S11, S06, S12, R-AT-01, R-AT-02, R-AT-03, F1, F2]
optional: [S07]
hours: 240
as_of: '2026-12'
---
# D-AT Algebraic topology

## Scope
Algebraic topology studies spaces up to deformation through algebraic invariants: homotopy groups, homology and cohomology, and their refinements. Its modern core is homotopy theory, the study of the category of spaces and of its linearization, spectra. Main subfields: stable homotopy theory (stable stems, the Adams spectral sequence, chromatic homotopy theory), unstable and rational homotopy theory, equivariant and motivic homotopy theory, the topology of manifolds (cobordism, surgery, moduli spaces of manifolds), higher-categorical and operadic methods, and applied topology (persistent homology). Neighbors: D-KT (K-theory is a cohomology theory studied with the same machinery), D-CT (the $\infty$-categories used throughout), D-GT (manifolds in low dimensions), D-AG (motivic and Hodge-theoretic analogues).

This ladder takes a reader from qualifying-exam breadth to the point where the stable and chromatic literature and the modern manifold literature can be read with understanding. It follows the "stable and chromatic" branch most closely; equivariant, motivic, rational and applied branches are outside the three field rungs and appear only in F1.

## The ladder
Trunk prerequisites for a reader who skipped part of the trunk: T07.07 to T07.12 (topology, fundamental group, homology, homological algebra, cohomology), T08.01 to T08.03 (manifolds and forms), T05.13 (categories).

1. **S01 Sheaf theory and cohomology** (20 h): local coefficients, Leray, and the sheaf language in which cohomology theories are compared and used in later papers.
2. **S02 Spectral sequences and derived categories** (22 h): every computation in this field runs through a spectral sequence.
3. **S11 Homotopy theory** (24 h): fibrations, Hurewicz and Whitehead, Eilenberg-MacLane spaces, Postnikov towers, spectra at L2.
4. **S06 Characteristic classes and K-theory** (22 h): Thom isomorphism, Chern character, Adams operations, Bott periodicity.
5. **S12 Higher categories** (24 h): the $\infty$-category of spectra and $E_n$-algebras, the language of all recent work.
6. **R-AT-01 Stable homotopy and the Adams spectral sequence** (22 h): Steenrod algebra, Ext computations, Hopf and Kervaire invariants.
7. **R-AT-02 Complex cobordism and chromatic homotopy theory** (24 h): formal group laws, height, nilpotence, telescope conjecture.
8. **R-AT-03 Cobordism, surgery and moduli of manifolds** (24 h): Pontryagin-Thom, exotic spheres, Madsen-Weiss and homological stability.
9. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h).

Optional: S07 (elliptic operators and Hodge theory) for readers drawn to index theory and geometric topology.

## Frontier seed
All arXiv identifiers below were opened on 2026-12-07 and checked for authors, title and year. Journal publication details marked [from memory] have not been checked.

### Landmark results
- **Kervaire invariant one, all dimensions.** Hill, Hopkins and Ravenel proved there are no framed manifolds of Kervaire invariant one in dimensions $2^{j+1}-2$ for $j\ge7$ (arXiv:0908.3724, 2009; Ann. of Math. 2016 [from memory]). Lin, Wang and Xu proved $h_6^2$ is a permanent cycle, so the remaining case, dimension 126, exists: such manifolds exist in and only in dimensions 2, 6, 14, 30, 62, 126 (arXiv:2412.10879, 2024).
- **The telescope conjecture is false.** Burklund, Hahn, Levy and Schlank proved that at every prime and every height at least 2 the telescopic and chromatic localizations differ, using algebraic K-theory of $BP\langle n\rangle^{h\mathbb{Z}}$ (arXiv:2310.17459, 2023).
- **Chromatic Nullstellensatz.** Burklund, Schlank and Yuan: Lubin-Tate theories of algebraically closed fields are exactly the $T(n)$-local $E_\infty$-rings satisfying an analog of Hilbert's Nullstellensatz; consequently every nonzero $T(n)$-local $E_\infty$-ring maps to one (arXiv:2207.09929, 2022).
- **Redshift.** Hahn and Wilson proved that K-theory raises chromatic height by one for truncated Brown-Peterson spectra (arXiv:2012.00864, 2020; pairs with Land-Mathew-Meier-Tamme, arXiv:2001.10425, in D-KT).
- **Stable stems through dimension 90.** Isaksen, Wang and Xu computed the 2-primary stable stems with $\mathbb{C}$-motivic, Adams-Novikov and machine methods (arXiv:2001.04511, 2020); Burklund, Isaksen and Xu refine this with $\mathbb{F}_2$-synthetic methods (arXiv:2408.00987, 2024).
- **Moduli spaces of manifolds.** Galatius and Randal-Williams: group completion for monoids of moduli spaces (arXiv:0905.2855, 2009), and homological stability for moduli of high-dimensional manifolds $\#^g(S^n\times S^n)$ (arXiv:1203.6830, 2012); survey in arXiv:1811.08151, 2018.
- **Boundaries of highly connected manifolds.** Burklund, Hahn and Senger, using synthetic spectra and Galois reconstruction (arXiv:1910.14116, 2019; arXiv:2010.10325, 2020).
- **Descent in equivariant homotopy.** Mathew, Naumann and Noel on nilpotence and descent (arXiv:1507.06869, 2015).

### Active programs and open problems
- Understanding the structure of $K(n)$- and $T(n)$-local categories now that the telescope conjecture fails: what replaces it? (Open; see 2310.17459 and 2207.09929.)
- Hopkins' chromatic splitting conjecture and the Picard and Brauer groups of $K(n)$-local categories [from memory; check at build time].
- Computing stable stems beyond dimension 90 and understanding the vanishing line and periodicity in the synthetic and motivic settings.
- Smooth structures: the smooth four-dimensional Poincare conjecture and the number of smooth structures on $S^4$ are open (a standard open problem).
- Homotopy type of diffeomorphism groups $B\mathrm{Diff}(D^n,\partial)$ and exotic phenomena; stability ranges and the stable cohomology of moduli of manifolds (Galatius-Randal-Williams program).
- Synthetic spectra and categorical methods in chromatic homotopy, and equivariant refinements of the Kervaire method.

### On-ramps
- Ravenel, *Complex Cobordism and Stable Homotopy Groups of Spheres* (2nd ed., AMS Chelsea, 2004).
- Lurie, *Chromatic Homotopy Theory* (lecture notes, online).
- Galatius and Randal-Williams, *Moduli spaces of manifolds: a user's guide*, arXiv:1811.08151.
- Isaksen, Wang and Xu, arXiv:2001.04511, as a tour of the current computational methods.
- Chazal and Michel, *An introduction to topological data analysis*, arXiv:1710.04019, for the applied branch.
- Hatcher, *Algebraic Topology* and *Spectral Sequences* (online), as references for the trunk.

### Where the field talks
arXiv math.AT (and math.KT, math.CT); journals: Annals of Mathematics, Journal of Topology, Geometry and Topology, Algebraic and Geometric Topology, Advances in Mathematics, Homology Homotopy and Applications; recurring meetings [from memory]: the Talbot workshop, the Oberwolfach workshop on algebraic topology, the Bonn and Copenhagen homotopy theory seminars; Kirby's problem list and Ravenel's open-problems lists for open questions.

## F1 Frontier map: instructions for this field
Search arXiv math.AT for the last 24 months and the ICM 2026 proceedings (the Philadelphia congress took place in July 2026; this author could not open its program and lists no ICM results). Cover at least these threads: (1) chromatic homotopy after the telescope counterexample (height, redshift, purity, Nullstellensatz, descent); (2) the stable stems (Adams-Novikov, motivic, synthetic) and the Kervaire problem now closed; (3) moduli of manifolds, diffeomorphism groups of discs and spheres, homological stability; (4) equivariant and motivic homotopy theory; (5) $E_n$-algebras, operads and factorization homology as the language of the unstable world; (6) applied topology and persistent homology (use Chazal-Michel as the entry). Verify each cited result against its arXiv page and check for corrections. Tie each technique to R-AT-01, R-AT-02, R-AT-03 or S11, S12, and say plainly when it is beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (all opened for authorship and abstract; reading difficulty is a judgment):
1. Burklund, Hahn, Levy, Schlank, arXiv:2310.17459: the telescope disproof. Reproduce: the statement at height 2 and the computation strategy of $T(2)_*K$ in the Galois-extension examples at $n=1$, $p\ge7$ named in the abstract. Hard; read with R-KT-01 and R-KT-03 in hand.
2. Burklund, Schlank, Yuan, arXiv:2207.09929: the chromatic Nullstellensatz. Reproduce: the height-1 case and its relation to $KU$ and the $p$-adic numbers.
3. Hill, Hopkins, Ravenel, arXiv:0908.3724: the reduction to equivariant detection and the gap theorem. Reproduce: the proof that $h_j^2$ is detected in the $C_8$-fixed points setup in outline, and the elementary parts of the slice machinery.
4. Galatius and Randal-Williams, arXiv:1203.6830: homological stability for $\#^g(S^n\times S^n)$. Reproduce: the stability statement for $n$ fixed in a low range and the role of the group-completion theorem.
5. Isaksen, Wang, Xu, arXiv:2001.04511 (computational): reproduce the Adams $E_2$ page through stem 20 by machine, and compare with the published charts.

Starter exercises (labeled by likely status; search before claiming novelty):
- Compute the 3-primary Adams-Novikov $E_2$ page through stem 30 by computer and compare with the known table (known; a computation exercise).
- Compute $\pi_*(L_{K(1)}S)$ at the prime 2 by hand from the fixed points of the Adams operations on $KU_2^\wedge$ (known).
- For the cobordism category with tangential structure $\theta$, compute the rational cohomology of $\Omega^\infty MT\theta(2)$ for $\theta=\mathrm{Spin}$ and $\mathrm{SO}$ and compare (probably known).
- Check which classes $h_i h_j$ and $h_i^2$ survive in the Adams $E_2$ page through stem 40 and compare with the literature (known).
- Extend the beat-6 computation of R-AT-03 by determining $|\Theta_{11}|$ and $|\Theta_{15}|$ from Kervaire-Milnor and the stable stems (known).

## Honest notes
- Three field rungs cannot cover the field. Unstable homotopy theory (the EHP sequence, Goodwillie calculus), equivariant and motivic homotopy theory (beyond a mention), rational homotopy and operads, and applied topology are not carried by field rungs. The skeleton listed five topics; I kept the stable and chromatic path (two rungs) and the manifold path (one rung), because these have the clearest on-ramp from S11, S06 and S12. A reader attracted to equivariant or motivic homotopy should add S12-based reading and the Hill-Hopkins-Ravenel and Isaksen-Wang-Xu papers early; a fourth rung on equivariant and motivic homotopy would be the first addition.
- The ladder reaches the statements and abstracts of the nilpotence theorem, the telescope disproof and the Kervaire invariant theorem; their proofs need weeks to months beyond it. The F2 candidates are ranked by what is reproducible from the ladder; paper 1 and paper 3 are partial reproductions only.
- The 2025 and 2026 literature was not swept: the arXiv listing API rate-limited the searches and the ICM 2026 program page could not be opened. Everything dated 2025 or 2026 must be found in F1.
- Journal references not marked as opened are from memory. Open problems listed without a source are standard but unverified in this pass.

---

---
id: R-AT-01
title: 'Stable homotopy and the Adams spectral sequence'
kind: field
hours: 22
requires: [S11, S02, S06, S12]
destinations: [D-AT]
moves_used: [LINEARIZE, OBSTRUCT, COMPUTE, DUALIZE, LOCALIZE]
cast: [sphere, three-sphere, circle]
sources: ['Adams, Stable Homotopy and Generalized Homology (Chicago, 1974), part III', 'Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (2nd ed., AMS Chelsea, 2004), ch. 2 and 3', 'Mosher and Tangora, Cohomology Operations and Applications in Homotopy Theory (1968)', 'Adams, On the non-existence of elements of Hopf invariant one, Ann. of Math. 72 (1960)', 'Isaksen, Wang and Xu, Stable homotopy groups of spheres: from dimension 0 to 90, arXiv:2001.04511']
---
# R-AT-01 Stable homotopy and the Adams spectral sequence

## Purpose
The reader can compute low-dimensional stable homotopy groups of spheres by the Adams spectral sequence, and can read the statement and proof architecture of the Hopf invariant one and Kervaire invariant problems. This is the machine behind most modern computations in stable homotopy; the papers on the Kervaire invariant and on stable stems through dimension 90 are written in its language.

## Reader arrives knowing
- Spectra, the stable homotopy category, generalized (co)homology, Eilenberg-MacLane spectra and Steenrod operations at level L2 (S11).
- The $\infty$-category of spectra and the smash product, so that ring spectra and module spectra make sense (S12).
- Spectral sequences of filtered and double complexes, convergence, and the derived category (S02).
- Vector bundles, Thom spaces, K-theory with Adams operations $\psi^k$ (S06).
- Ext over a ring as derived functors of Hom (T07.11).

## Narrative arc
- Hook: the first stable stems are $\mathbb{Z}$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/24$, $0$, $0$, $\mathbb{Z}/2$, $\mathbb{Z}/240$. Why those numbers, and why does the pattern turn chaotic?
- Turn: cohomology of a spectrum is a module over the Steenrod algebra $\mathcal{A}$. Resolve by free $\mathcal{A}$-modules and the Ext groups become the first approximation to homotopy: LINEARIZE the sphere by $\mathbb{F}_2$-cohomology.
- Payoff: the classes $h_i$ in Ext detect Hopf invariant one and Kervaire invariant one problems, and a hand computation through stem 7 recovers the table above, two-primary.

## Beats
1. [NEW] Recall of the stable category (L2 in S11) and the stable stems $\pi_n^s=\operatorname{colim}\pi_{n+k}(S^k)$; Freudenthal; the $J$-homomorphism and the image of $J$ as a first source of elements (L2). Kernel: a map $S^{n+k}\to S^k$ gives, by suspension, a class in a stable group; the image of $J$ comes from $\pi_n SO(k)$.
2. [NEW] The Steenrod algebra $\mathcal{A}$ at the prime 2: generators $Sq^i$, Adem relations, admissible basis (L3 statement, L2 proof), $H^*(H\mathbb{F}_2)=\mathcal{A}$; the dual Steenrod algebra $\mathbb{F}_2[\xi_1,\xi_2,\dots]$ with its coproduct (L2); odd primes stated (L1).
3. [MOVE:OBSTRUCT] Hopf invariant one. A map $S^{2n-1}\to S^n$ with Hopf invariant one forces $Sq^n$ to be nonzero on the bottom class of its cone, so $n$ is a power of 2 by the Adem relations. Adams' theorem that only $n=1,2,4,8$ occur, with the short proof through Adams operations in K-theory (Adams and Atiyah), recalled from S06. Kernel: $Sq^n x=x^2$ in the cone makes $Sq^n$ indecomposable, and the Adem relations decompose $Sq^m$ unless $m$ is a power of 2.
4. [MOVE:LINEARIZE] The Adams spectral sequence: an Adams resolution of $S$ by Eilenberg-MacLane spectra gives $E_2^{s,t}=\operatorname{Ext}_{\mathcal{A}}^{s,t}(\mathbb{F}_2,\mathbb{F}_2)\Rightarrow(\pi_{t-s}S)^\wedge_2$. Convergence, $h_0$-towers detecting $\mathbb{Z}$, filtration as a measure of divisibility. Kernel: each stage kills the part of homotopy visible in mod 2 cohomology, and the Ext group records the failure.
5. [MOVE:COMPUTE] Computing Ext: minimal resolutions by hand through $t-s\le 7$, the Cartan-Eilenberg or May spectral sequence as an organizing tool (L2), the classes $h_0,h_1,h_2,h_3$ and the relations $h_ih_{i+1}=0$. Use the first differentials to land on $\mathbb{Z}/8$ in stem 3 and $\mathbb{Z}/16$ in stem 7.
6. [NEW] Differentials and hidden extensions: $d_2(h_4)=h_0h_3^2$; the vanishing line and Adams periodicity (L2); the image of $J$ seen as a periodic family; the $\mathbb{C}$-motivic and synthetic refinements (L1), with Isaksen-Wang-Xu through stem 90 as the current state.
7. [RETURN:sphere] Kervaire invariant one. The elements $h_j^2$ live in stems $2^{j+1}-2$: stems 2, 6, 14, 30, 62, 126. Which $h_j^2$ survive: statement of the Browder reduction, the Hill-Hopkins-Ravenel theorem (no survivors for $j\ge7$), and the 2024 result that $h_6^2$ survives. The proofs use equivariant methods and computer-assisted Adams computations; they are L1.

## Problems
**P1** [wield · prove · tags: OBSTRUCT] @beat-3 — Using the Adem relations, show that if $n$ is not a power of 2 then $Sq^n$ is a sum of composites $Sq^aSq^b$ with $a,b>0$, and conclude that a Hopf invariant one map $S^{2n-1}\to S^n$ forces $n$ to be a power of 2. *Why:* the reader runs the first half of Adams' theorem by hand.
**P2** [forge · compute · tags: COMPUTE, TOP-T-031] @beat-1 — Use the fibration $SO(k)\to SO(k+1)\to S^k$ and known $\pi_nSO$ for small $n$ to see $\pi_3^s\supseteq\mathbb{Z}/24$ as the image of $J$ and say what the quaternions have to do with it. *Why:* ties the image of $J$ to a space the reader owns, $S^3$.
**P3** [wield · compute · tags: COMPUTE, LINEARIZE] @beat-5 — Compute $\operatorname{Ext}_{\mathcal{A}}^{s,t}(\mathbb{F}_2,\mathbb{F}_2)$ for $t-s\le 3$ by a minimal resolution, and verify $h_1^3=h_0^2h_2$. *Why:* the first honest Ext computation, and the source of $\mathbb{Z}/8$.
**P4** [wield · compute · tags: COMPUTE] @beat-5 — Assuming no differentials in stems $\le3$, read off the 2-primary parts of $\pi_0^s,\dots,\pi_3^s$ and compare with the table in the hook. Which hidden extension turns three $h_0$-multiplications into $\mathbb{Z}/8$? *Why:* separates the $E_\infty$ page from the group.
**P5** [probe · explain · tags: OBSTRUCT] @beat-6 — The class $h_4$ supports a nonzero $d_2$. Explain why this shows that there is no element of Hopf invariant one in dimension 16, and where Adams' $n=1,2,4,8$ list sits in Ext. *Why:* the Hopf invariant one problem as a statement about which $h_i$ are permanent cycles.
**P6** [connect · explain · tags: DUALIZE] @beat-2 — Describe the dual Steenrod algebra as the cohomology operations of $H\mathbb{F}_2\wedge H\mathbb{F}_2$ and say what the coproduct on $\mathbb{F}_2[\xi_i]$ encodes. *Why:* prepares the Hopf algebroid language of R-AT-02.

## Leaves the reader with
- Terms: Steenrod algebra; Adem relations; Adams resolution; Adams spectral sequence; $h_i$; vanishing line; image of $J$; Hopf invariant; Kervaire invariant.
- Results: Hopf invariant one occurs only in dimensions 1, 2, 4, 8 (kernel: $Sq^n$ indecomposable unless $n$ is a power of 2, then Adams operations). The Adams spectral sequence converges to the 2-completed stable stems with $E_2=\operatorname{Ext}_{\mathcal{A}}$. Low stems computed by hand.
- Moves: LINEARIZE reused for cohomology of spectra.

## Removal test
Without it, D-AT loses all computational stable homotopy; D-GT loses the algebraic side of exotic spheres; R-AT-02 loses its first example of a Hopf algebroid.

## Builder notes
Follow Adams' Chicago blue book part III for beats 1 to 4 and Ravenel ch. 2 and 3 for beats 5 to 6; Mosher-Tangora for the Steenrod algebra. For beat 7 cite the arXiv abstracts (0908.3724 and 2412.10879) and say honestly which parts the ladder does not reach. Check known differentials against Isaksen-Wang-Xu's charts. Pitfall: keep the 2-primary and integral tables separate (stem 3 is $\mathbb{Z}/8$ at 2, $\mathbb{Z}/24$ integrally).

---

---
id: R-AT-02
title: 'Complex cobordism and chromatic homotopy theory'
kind: field
hours: 24
requires: [R-AT-01, S06, S12]
destinations: [D-AT]
moves_used: [LOCALIZE, SPLIT, CHARACTERIZE, TRANSLATE, OBSTRUCT]
cast: [circle, finite-fields, padics]
sources: ['Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (2nd ed., AMS Chelsea, 2004)', 'Lurie, Chromatic Homotopy Theory (Harvard course 252x, lecture notes, online)', 'Quillen, On the formal group laws of unoriented and complex cobordism theory, Bull. AMS 75 (1969)', 'Devinatz, Hopkins and Smith, Nilpotence and stable homotopy theory I, Ann. of Math. 128 (1988)', 'Hopkins and Smith, Nilpotence and stable homotopy theory II, Ann. of Math. 148 (1998)', 'Hovey and Strickland, Morava K-theories and localization, Mem. AMS 139 (1999)', 'Burklund, Hahn, Levy and Schlank, K-theoretic counterexamples to Ravenel telescope conjecture, arXiv:2310.17459']
---
# R-AT-02 Complex cobordism and chromatic homotopy theory

## Purpose
The reader learns the organizing principle of stable homotopy: formal group laws stratify spectra into layers by height. Afterwards they can read the statements and abstracts of chromatic papers (nilpotence, telescope conjecture, redshift, chromatic Nullstellensatz) and place each in the picture.

## Reader arrives knowing
- The Adams spectral sequence and the Steenrod algebra as a Hopf algebra (R-AT-01).
- Thom spectra, Thom isomorphism, complex orientation of K-theory and Chern classes (S06).
- $E_\infty$-rings and the $\infty$-category of spectra; Bousfield localization at L2 (S12, S11).
- Formal power series, $p$-adic numbers (T10.02), and $\mathbb{F}_p$ and its extensions (cast `finite-fields`).

## Narrative arc
- Hook: the sphere spectrum is hard, but the complex cobordism spectrum $MU$ has homotopy $\mathbb{Z}[x_1,x_2,\dots]$, a polynomial ring. How much of the sphere can be recovered from it?
- Turn: $MU$ carries the universal formal group law. Orientations of a ring spectrum are formal group laws, so questions about spectra become questions about one-dimensional commutative groups, and these have an invariant, height.
- Payoff: the chromatic filtration of the stable category, the nilpotence theorem, and the news that the telescope conjecture is false.

## Beats
1. [NEW] Complex orientations: a ring spectrum $E$ is complex oriented if $E^*(\mathbb{CP}^\infty)=E^*[[x]]$. Then $E^*(\mathbb{CP}^\infty\times\mathbb{CP}^\infty)$ gives a formal group law $F(x,y)=x+y+\cdots$. Examples: $H\mathbb{Z}$ (additive), $KU$ (multiplicative, with the Bott element). Kernel: the tensor product of line bundles gives $\mathbb{CP}^\infty\times\mathbb{CP}^\infty\to\mathbb{CP}^\infty$.
2. [MOVE:CHARACTERIZE] $MU$ is the universal complex-oriented theory, and Quillen's theorem: $\pi_*MU$ is the Lazard ring $L$, the ring classifying formal group laws, and $L\cong\mathbb{Z}[x_1,x_2,\dots]$ with $|x_i|=2i$. Proof architecture at L2 (Lazard's theorem from the cohomology of the formal group, Quillen's computation). Kernel: the universal property of $MU$ and of $L$ match because both classify the same data.
3. [NEW] $MU_*MU=MU_*[b_1,b_2,\dots]$ as a Hopf algebroid: pairs of formal group laws with a strict isomorphism. The Adams-Novikov spectral sequence $\operatorname{Ext}_{MU_*MU}(MU_*,MU_*)\Rightarrow\pi_*S$ as the cobordism-based analog of R-AT-01; $p$-typical formal group laws and $BP$ (L2).
4. [MOVE:LOCALIZE] Height: over a field of characteristic $p$, $[p](x)=ux^{p^n}+\cdots$ defines the height $n$ of a formal group law (the multiplicative law over $\mathbb{F}_p$ has height 1). Lubin-Tate theory and the classification of height-$n$ laws over a separably closed field (Lazard, stated), Morava $E$-theory $E_n$ and Morava K-theory $K(n)$ (L2); Landweber exactness (statement and use).
5. [NEW] The chromatic filtration and the ladder $L_nS$: Bousfield localization at $E(n)$ and at $K(n)$; chromatic fracture squares (L2); chromatic convergence of Hopkins and Ravenel (statement). Examples: height 0 is rational homotopy; height 1 is the $J$-spectrum seen in R-AT-01.
6. [MOVE:OBSTRUCT] The nilpotence theorem (Devinatz, Hopkins and Smith): a self-map of a finite spectrum is nilpotent exactly when it is nilpotent in $MU$-homology; a ring spectrum element killed by $MU$ is nilpotent. Corollaries: Nishida's theorem, the thick subcategory theorem and the periodicity theorem, with $v_n$ self-maps (L1 for proofs).
7. [RETURN:circle] The frontier picture: the telescope conjecture, true at heights 0 and 1 and shown in 2023 to fail at every height at least 2 (Burklund, Hahn, Levy, Schlank), the chromatic Nullstellensatz (Burklund, Schlank, Yuan), and redshift (Hahn-Wilson, Land-Mathew-Meier-Tamme, seen again in D-KT). Statement level only; the reader leaves able to say what each result changes.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-1 — Show that the multiplicative formal group law of $KU$ is $x+y+\beta xy$ (up to sign convention for the Bott class $\beta$) and compute $[2](x)$. *Why:* the first nontrivial formal group law, which also appears in D-KT.
**P2** [wield · compute · tags: LOCALIZE] @beat-4 — Show that $F(x,y)=x+y+xy$ over $\mathbb{F}_p$ has $[p](x)=x^p$, hence height 1, and that the additive law over $\mathbb{F}_p$ has $[p](x)=0$ (height $\infty$). *Why:* the first two heights by direct computation.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that $L_1\cong\mathbb{Z}$, generated by the coefficient of $xy$ in the universal law, and that this coefficient is the class of $\mathbb{CP}^1$ in $\pi_2MU$ up to sign. *Why:* the reader sees degree 2 of Quillen's theorem by hand.
**P4** [connect · prove · tags: OBSTRUCT] @beat-6 — Assume the nilpotence theorem. Show that every element of positive degree in $\pi_*S$ is nilpotent (Nishida's theorem), using that $MU_*$ is concentrated in even degrees and torsion-free, and that $\pi_*S$ is torsion in positive degrees. *Why:* a theorem the reader met in R-AT-01 gets a conceptual proof.
**P5** [wield · explain · tags: LOCALIZE, SPLIT] @beat-5 — State the chromatic fracture square for $L_nX$ in terms of $L_{n-1}X$, $L_{K(n)}X$ and $L_{n-1}L_{K(n)}X$, and explain in words why it reduces computing $L_nS$ to a $K(n)$-local part and gluing data. *Why:* SPLIT and LOCALIZE together, in the setting where they do the most work.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — Say what the telescope conjecture asserts, what is true at height 1, and what the 2023 result changes about the relation between $T(n)$-local and $K(n)$-local theories. *Why:* separates the proved from the refuted.

## Leaves the reader with
- Terms: complex orientation; formal group law; Lazard ring; $MU$, $BP$; Hopf algebroid; height; Lubin-Tate theory; Morava $K$- and $E$-theory; chromatic localization; $v_n$-self map; telescope conjecture.
- Results: $\pi_*MU\cong L\cong\mathbb{Z}[x_1,x_2,\dots]$ (kernel: universality on both sides). The nilpotence theorem (statement and corollaries, L1 for proof). The chromatic tower and chromatic convergence (statements).
- Moves: LOCALIZE as chromatic localization; SPLIT as the fracture square.

## Removal test
Without it, D-AT cannot read any modern work on $K(n)$-local homotopy, redshift or purity; D-KT loses the language of height and the telescope conjecture used in its trace-methods papers.

## Builder notes
Ravenel is the full reference; Lurie's lecture notes are shorter and in the $\infty$-categorical style used by recent papers, and should guide the narrative. Prove nothing from the nilpotence theorem beyond its corollaries. At build time check the current status of the telescope conjecture and of the redshift theorem (Hahn-Wilson and Land-Mathew-Meier-Tamme) against the live literature. Pitfall: grading conventions for formal group laws; fix one.

---

---
id: R-AT-03
title: 'Cobordism, surgery and moduli of manifolds'
kind: field
hours: 24
requires: [R-AT-01, S06, S11]
destinations: [D-AT]
moves_used: [TRANSLATE, DEFORM, OBSTRUCT, COMPUTE, GLUE]
cast: [sphere, torus, three-sphere]
sources: ['Milnor and Stasheff, Characteristic Classes (Princeton, 1974)', 'Kervaire and Milnor, Groups of homotopy spheres I, Ann. of Math. 77 (1963)', 'Lueck, A basic introduction to surgery theory (ICTP lecture notes, 2002)', 'Wall, Surgery on Compact Manifolds (2nd ed., AMS, 1999)', 'Galatius and Randal-Williams, Moduli spaces of manifolds: a user guide, arXiv:1811.08151', 'Galatius and Randal-Williams, Monoids of moduli spaces of manifolds, arXiv:0905.2855', 'Galatius and Randal-Williams, Homological stability for moduli spaces of high dimensional manifolds, arXiv:1203.6830']
---
# R-AT-03 Cobordism, surgery and moduli of manifolds

## Purpose
The reader sees how the homotopy theory of R-AT-01 and R-AT-02 classifies manifolds: Thom's cobordism rings, Kervaire and Milnor's exotic spheres, surgery theory in outline, and the modern theory that identifies classifying spaces of diffeomorphism groups with infinite loop spaces of Thom spectra. Afterwards the reader can read the abstracts and introductions of papers on moduli spaces of manifolds and homological stability.

## Reader arrives knowing
- Smooth manifolds, transversality, Sard (T08.01, T08.02) and the degree.
- Characteristic classes, Thom spaces, Thom isomorphism and the Pontryagin and Stiefel-Whitney classes (S06).
- Stable homotopy groups, the Adams spectral sequence and the $J$-homomorphism (R-AT-01).
- Representability and the stable category at level L2 (S11).

## Narrative arc
- Hook: there are exactly 28 smooth structures on $S^7$ up to orientation-preserving diffeomorphism. Why that number?
- Turn: Pontryagin and Thom turn a geometric question (which manifolds bound) into a homotopy question (maps into a Thom spectrum). TRANSLATE once and the machinery of stable homotopy applies.
- Payoff: the classification of homotopy spheres through surgery and stable stems, and Madsen-Weiss and its descendants, where $B\mathrm{Diff}$ becomes a loop space of a Thom spectrum.

## Beats
1. [MOVE:TRANSLATE] The Pontryagin-Thom construction: framed cobordism classes of $n$-manifolds in $\mathbb{R}^{n+k}$ equal $\pi_{n+k}(S^k)$, and so framed cobordism is $\pi_n^s$. Generalization: $\Omega_n^\xi\cong\pi_n(M\xi)$ for a stable normal structure $\xi$ (L3 for the framed case, L2 in general). Kernel: collapse the complement of a tubular neighborhood to the Thom space, and transversality inverts the construction.
2. [MOVE:COMPUTE] Thom's computation: $\Omega_*^O$ is a polynomial ring over $\mathbb{F}_2$ (statement, L2); $\Omega_*^{SO}\otimes\mathbb{Q}=\mathbb{Q}[\mathbb{CP}^2,\mathbb{CP}^4,\dots]$ via Pontryagin numbers; the signature as a cobordism invariant (L2). Tie to $MU$ of R-AT-02.
3. [NEW] Exotic spheres: the group $\Theta_n$ of homotopy $n$-spheres under connected sum; Kervaire and Milnor's exact sequence $0\to bP_{n+1}\to\Theta_n\to\pi_n^s/\operatorname{im}J$ (statement, L2), with $bP_{4k}$ cyclic and of order given by a Bernoulli-number formula; $|\Theta_7|=28$. Kernel: a homotopy sphere bounds a parallelizable manifold up to the stable obstruction in coker $J$.
4. [MOVE:DEFORM] Surgery: modify a manifold by cutting out $S^p\times D^{q}$ and gluing in $D^{p+1}\times S^{q-1}$; the Wall surgery exact sequence in outline (L2); the h-cobordism theorem and the Poincare conjecture in dimension at least 5 as consequences (statements); the Kervaire invariant as the obstruction in dimension $4k+2$, which connects back to the elements $h_j^2$ of R-AT-01.
5. [NEW] The cobordism category and Galatius-Madsen-Tillmann-Weiss: $B\mathrm{Cob}_d\simeq\Omega^{\infty-1}MTO(d)$, where $MTO(d)$ is the Thom spectrum of the negative of the tautological bundle; Madsen-Weiss as the corollary that the stable cohomology of the mapping class groups is that of $\Omega^\infty MTSO(2)$ (statement; proof architecture L1).
6. [MOVE:GLUE] Homological stability and the group completion of moduli of manifolds: the monoid of moduli spaces under boundary connected sum, $\Omega B M\simeq\mathbb{Z}\times M_\infty^+$ (Galatius and Randal-Williams, statement), and the modern high-dimensional version for $W_g=\#^g(S^n\times S^n)$. This is the passage from Madsen-Weiss to the research literature of D-AT and D-GT.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-1 — Show that framed cobordism classes of 1-manifolds in $\mathbb{R}^{2+k}$, with the Lie group framing of the circle, give a generator of $\pi_1^s\cong\mathbb{Z}/2$, and explain why the other framing is null-cobordant. *Why:* the reader sees $\eta$ geometrically.
**P2** [wield · prove · tags: COMPUTE] @beat-2 — Prove that the signature is a cobordism invariant of closed oriented $4k$-manifolds and that $\sigma(\mathbb{CP}^2)=1$, so $\Omega_4^{SO}$ has an element of infinite order. *Why:* first computation in an oriented cobordism ring.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Using $|bP_{4k}|=2^{2k-2}(2^{2k-1}-1)\cdot\operatorname{num}(4B_{2k}/k)$, where $B_j$ is the $j$th Bernoulli number and num denotes the numerator in lowest terms, compute $|bP_8|=28$ and $|bP_{12}|=992$. *Why:* the 28 of the hook, from a formula.
**P4** [forge · construct · tags: DEFORM] @beat-4 — Carry out surgery on an embedded $S^1\subseteq T^2$ that is not null-homotopic and say what manifold results; do the same for a null-homotopic circle. *Why:* the smallest example of DEFORM and of the effect of surgery on topology.
**P5** [wield · explain · tags: TRANSLATE] @beat-5 — Show that the Thom spectrum $MTSO(2)$ has rational cohomology of rank one in each even degree starting from $-2$, and deduce that the rational cohomology of $\Omega^\infty_0MTSO(2)$ is a polynomial ring on classes of degrees $2,4,6,\dots$ (the Mumford classes $\kappa_i$). *Why:* the rational shadow of Madsen-Weiss, computable from Thom iso and rational stable homotopy equals homology.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A student claims that $B\mathrm{Diff}(\Sigma_g)$ stabilizes as $g\to\infty$ for the same reason $\pi_n^s$ stabilizes. Say what is true (homology stabilizes, homotopy does not) and where the group completion enters. *Why:* distinguishes homological stability from Freudenthal.

## Leaves the reader with
- Terms: framed and oriented cobordism; Pontryagin-Thom construction; $M\xi$ and $MTO(d)$; homotopy sphere; $bP_{n+1}$; surgery; the cobordism category; homological stability.
- Results: $\Omega_n^{fr}\cong\pi_n^s$ (collapse onto the Thom space); Kervaire-Milnor sequence; $B\mathrm{Cob}_d\simeq\Omega^{\infty-1}MTO(d)$ (statement); rational Madsen-Weiss.
- Moves: TRANSLATE, from geometry to stable homotopy.

## Removal test
Without it, D-AT loses the manifold-facing half of the field and D-GT loses the homotopy-theoretic route to exotic spheres and moduli spaces. D-DG loses nothing essential.

## Builder notes
Milnor-Stasheff for beats 1 and 2; Kervaire-Milnor and Lueck for 3 and 4; the user guide for 5 and 6 (it is a survey, so use it as a guide to the original papers). Check the $bP$ formula against Kervaire-Milnor and Brumfiel at build time. State clearly which parts are only outlined. The 2023 to 2026 literature on diffeomorphism groups of discs and spheres moves quickly; leave it to F1.

---

---
id: D-KT
title: 'K-theory and homology'
arxiv: math.KT
msc: ['19', '16E40', '46L80']
ladder: [S02, S11, S06, S12, R-KT-01, R-KT-02, R-KT-03, F1, F2]
optional: [S13, S25]
hours: 220
as_of: '2026-12'
---
# D-KT K-theory and homology

## Scope
K-theory assigns to a ring, a scheme, a category or a $C^*$-algebra a sequence of abelian groups or a spectrum that measures its modules, vector bundles or projections in a way that is stable and additive. Subfields: algebraic K-theory (Quillen, Waldhausen, and the modern stable-$\infty$-category definition), motivic cohomology and the Bloch-Kato theorem, trace methods (topological Hochschild and cyclic homology), hermitian K-theory and L-theory, topological K-theory and index theory, operator K-theory and the Baum-Connes conjecture, and cyclic homology in noncommutative geometry. Neighbors: D-AT (K-theory as a cohomology theory; chromatic redshift), D-AG (Chow groups, motives), D-NTA (K-groups of rings of integers and the Quillen-Lichtenbaum conjecture), D-OA (operator K-theory), D-CT.

This ladder follows the algebraic path (K-theory, motivic, trace methods) because it has the clearest on-ramp from S11 and S12. Operator K-theory and index theory are reached through optional S25 and the topology of S06, with F1 supplying the thread.

## The ladder
Trunk prerequisites for a reader who skipped part of the trunk: T05.07 (modules), T05.13, T07.11 (homological algebra), T10.06 and T10.08 (arithmetic and varieties, for R-KT-02).

1. **S02 Spectral sequences and derived categories** (22 h): the language for localization sequences and motivic spectral sequences.
2. **S11 Homotopy theory** (24 h): spectra, Eilenberg-MacLane spaces and representability.
3. **S06 Characteristic classes and K-theory** (22 h): topological K-theory, Bott periodicity, Chern character; the template for the algebraic version.
4. **S12 Higher categories** (24 h): the stable $\infty$-categories on which modern K-theory is defined.
5. **R-KT-01 Algebraic K-theory** (22 h): $K_0,K_1,K_2$, Quillen, Waldhausen, universal characterization, localization.
6. **R-KT-02 Motivic cohomology and the Bloch-Kato theorem** (22 h): norm residue isomorphism, Beilinson-Lichtenbaum.
7. **R-KT-03 Trace methods** (24 h): $THH$, $TC$, Nikolaus-Scholze, DGM and CMM, computations of $K(\mathbb{Z}/p^n)$.
8. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h).

Optional: S13 (Galois cohomology and class field theory; strongly helpful before R-KT-02) and S25 (operator algebras; carries the operator-K-theory branch). A reader aiming at redshift or chromatic purity should read the chromatic part of R-AT-02 beforehand; it is not on this ladder because it requires R-AT-01.

## Frontier seed
All arXiv identifiers below were opened on 2026-12-07 for authors, title and year. Journal details marked [from memory] were not checked.

### Landmark results
- **Bloch-Kato conjecture and the Milnor conjecture.** Voevodsky (with Rost and with contributions of Weibel) proved that the norm residue map $K_n^M(F)/\ell\to H^n_{\mathrm{et}}(F,\mu_\ell^{\otimes n})$ is an isomorphism for all fields and all $n$ (Voevodsky, arXiv:0805.4430; Ann. of Math. 2011 [from memory]). Book-length account: Haesemeyer-Weibel (Annals of Math. Studies 200, 2019 [from memory]).
- **Topological cyclic homology reformulated.** Nikolaus and Scholze gave a new definition of $TC$ avoiding the older limit over $TR$ and simplified the theory (arXiv:1707.01799, 2017).
- **Integral $p$-adic Hodge theory.** Bhatt, Morrow and Scholze connected $TC$ and crystalline-type cohomology theories through the new "$A_{\mathrm{inf}}$" cohomology (arXiv:1602.03148, 2016).
- **K-theory and $TC$ of henselian pairs.** Clausen, Mathew and Morrow: the fiber of $K\to TC$ is rigid for henselian pairs after $p$-completion (arXiv:1803.10897, 2018).
- **Universal characterization.** Blumberg, Gepner and Tabuada: K-theory is the universal additive invariant of stable $\infty$-categories (arXiv:1001.2282, 2010).
- **K-theory of pullbacks and purity.** Land and Tamme gave a formula for K-theory of pullbacks of rings and ring spectra (arXiv:1808.05559, 2018); Land, Mathew, Meier and Tamme proved purity in chromatically localized algebraic K-theory (arXiv:2001.10425, 2020).
- **K-theory of $\mathbb{Z}/p^n$.** Antieau, Krause and Nikolaus described the K-groups of $\mathcal{O}_K/I$ via prismatic cohomology, with an algorithm, and the vanishing of even K-groups in high degrees (arXiv:2405.04329, 2024; announcement arXiv:2204.03420).
- **Regular coconnective rings.** Burklund and Levy: for a coconnective ring spectrum with regularity and flatness assumptions, K-theory equals that of $\pi_0$ (arXiv:2112.14723, 2021).
- **Motivic cohomology beyond smooth schemes.** Elmanto and Morrow built motivic cohomology of equicharacteristic schemes using cyclic homology, related to non-connective K-theory by an Atiyah-Hirzebruch spectral sequence (arXiv:2309.08463, 2023).
- **K-theory of large categories.** Efimov defined continuous K-theory for dualizable presentable categories and computed it for sheaf categories on locally compact Hausdorff spaces (arXiv:2405.12169, 2024).
- **Failure of telescope.** Burklund, Hahn, Levy and Schlank, $K$-theoretic counterexamples to Ravenel's telescope conjecture (arXiv:2310.17459, 2023).

### Active programs and open problems
- Beilinson-Soulé vanishing conjecture and the structure of motivic cohomology of fields (open [from memory]).
- Computing $K_*(\mathbb{Z})$ integrally, including the relation of its 2- and odd-primary parts to the Vandiver conjecture (open).
- Motivic cohomology and cyclic-homology-based theories for mixed characteristic and general schemes (Elmanto-Morrow and followers).
- Purity, redshift and the structure of localizing invariants: what does K-theory do to height?
- Prismatic and syntomic methods for $K(\mathcal{O}_K/I)$ and beyond $p$-adic fields.
- Hermitian K-theory and L-theory in the $\infty$-categorical setting [unverified in this pass].
- Operator K-theory: the Baum-Connes and Novikov conjectures, and the Kadison-Kaplansky problem (stand open problems, [unverified in this pass; check at F1]).

### On-ramps
- Weibel, *The K-book* (AMS GSM 145, 2013).
- Hesselholt and Nikolaus, *Topological cyclic homology*, in Handbook of Homotopy Theory (CRC, 2020).
- Krause and Nikolaus, *Lectures on topological Hochschild homology and cyclotomic spectra* (online).
- Mazza, Voevodsky and Weibel, *Lecture Notes on Motivic Cohomology* (Clay, 2006).
- Dundas, Goodwillie and McCarthy, *The Local Structure of Algebraic K-Theory* (Springer, 2013).
- Rosenberg, *Algebraic K-theory and its applications* (GTM 147, 1994) and Blackadar, *K-theory for operator algebras* (2nd ed., MSRI, 1998) for the operator side [from memory].

### Where the field talks
arXiv math.KT (with math.AT, math.AG, math.OA); journals: Journal of K-Theory (now Annals of K-Theory) [from memory], Annals, Inventiones, Acta Mathematica, Publications IHES, Journal of Topology; recurring meetings [from memory]: Oberwolfach workshops on K-theory, the Bonn K-theory seminar, Copenhagen and Regensburg seminars; Weibel's K-theory preprint archive, now an arXiv-adjacent source.

## F1 Frontier map: instructions for this field
Search arXiv math.KT and math.AT for the last 24 months; ICM 2026 proceedings (not opened here); Bourbaki seminars on TC, prismatic cohomology and the Bloch-Kato theorem. Cover at least: (1) prismatic and syntomic methods for K-theory of $p$-adic rings; (2) motivic cohomology of singular and mixed-characteristic schemes (Elmanto-Morrow and later); (3) localizing invariants, purity and redshift (Land-Mathew-Meier-Tamme, Hahn-Wilson, Burklund-Hahn-Levy-Schlank); (4) K-theory of large categories and condensed methods (Efimov); (5) hermitian K-theory and L-theory; (6) operator K-theory, the Baum-Connes conjecture and index theory (use S25, S06 and S07). Open every paper; record corrections. State the date prominently.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Nikolaus and Scholze, arXiv:1707.01799: the new definition of $TC$. Reproduce: the equalizer formula in the case of the sphere spectrum or of $\mathbb{F}_p$, and the comparison with the older definition in outline.
2. Land and Tamme, arXiv:1808.05559: the K-theory of pullbacks. Reproduce: the pullback square formula and one computation for a square-zero extension.
3. Clausen, Mathew, Morrow, arXiv:1803.10897: rigidity for henselian pairs. Reproduce: the deduction of Gabber rigidity from the main theorem.
4. Burklund and Levy, arXiv:2112.14723: a short dévissage paper. Reproduce: the dévissage for stable $\infty$-categories and one application.
5. Antieau-Krause-Nikolaus, arXiv:2204.03420 (announcement): reproduce the computation of $K_1,K_3$ of $\mathbb{Z}/p^2$ for small $p$ from the algorithm.

Starter exercises:
- Compute $K_n(\mathbb{Z}/4)$ for $n\le5$ from the literature and check against the AKN algorithm (known).
- Compute $HH_*$, $HC_*$ and $HP_*$ of $\mathbb{Z}[x]/x^2\otimes\mathbb{Q}$ and compare with $K_*(\mathbb{Q}[x]/x^2)$ via Goodwillie (known).
- Verify the Bloch-Kato statement in degree 2 for a number field via explicit symbols and class field theory (known; Merkurjev-Suslin).
- Compute $\pi_*TC^-(\mathbb{F}_p)$ and $TP$ from the Bokstedt periodicity (known).
- Which of the Elmanto-Morrow motivic cohomology groups of $k[x]/x^2$ differ from the classical groups, and why? (Likely computable from the paper; check novelty.)

## Honest notes
- Operator K-theory, index theory and cyclic homology in noncommutative geometry (three of the skeleton's five topics) are not carried by a field rung. I replaced them by one rung each on algebraic K-theory, motivic cohomology and trace methods, because the modern algebraic path is the one with a single coherent on-ramp. The first addition for a reader with analytic interests is a rung "Operator K-theory and the Baum-Connes conjecture" requiring S25 and S07.
- The ladder gives statements and architecture for Bloch-Kato and Nikolaus-Scholze, not full proofs; the proof of Bloch-Kato is a book.
- Unverified: journal details for Voevodsky and Haesemeyer-Weibel; the list of open problems beyond those tied to an opened paper; ICM 2026 results; the 2025 to 2026 literature (arXiv rate-limited). F1 must cover these.

---

---
id: R-KT-01
title: 'Algebraic K-theory: from K_0 to the Waldhausen and stable-category construction'
kind: field
hours: 22
requires: [S11, S12, S02, T05.07]
destinations: [D-KT]
moves_used: [LINEARIZE, CHARACTERIZE, LOCALIZE, OBSTRUCT, COMPUTE]
cast: [integers, finite-fields, polynomials]
sources: ['Weibel, The K-book: an introduction to algebraic K-theory (AMS, GSM 145, 2013)', 'Milnor, Introduction to Algebraic K-theory (Princeton, 1971)', 'Quillen, Higher algebraic K-theory I, Lecture Notes in Math. 341 (1973)', 'Blumberg, Gepner and Tabuada, A universal characterization of higher algebraic K-theory, arXiv:1001.2282', 'Land and Tamme, On the K-theory of pullbacks, arXiv:1808.05559', 'Burklund and Levy, On the K-theory of regular coconnective rings, arXiv:2112.14723']
---
# R-KT-01 Algebraic K-theory: from K_0 to the Waldhausen and stable-category construction

## Purpose
The reader learns what algebraic K-theory measures, can compute its low-degree groups, and can use K-theory as a functor on stable $\infty$-categories with its localization and additivity properties. This is the language of every later rung and of the trace-methods literature.

## Reader arrives knowing
- Modules, projective modules and the Grothendieck group of a monoid at the level of T05.07 and T05.13.
- Homotopy theory: the plus construction and loop spaces at L2, the stable category (S11).
- Stable $\infty$-categories and the $\infty$-category of spectra (S12).
- Derived categories, spectral sequences and localization sequences (S02).
- Ext, Tor and group homology (T07.11).

## Narrative arc
- Hook: three invariants of a ring $R$ look unrelated: the class group of projective modules, the units modulo elementary matrices, and the tame symbol. They are $K_0$, $K_1$ and $K_2$. What is the space of which they are the homotopy?
- Turn: build the group completion of a symmetric monoidal category and then do it again, LINEARIZE the category of modules into a spectrum. Quillen's plus and $Q$ constructions give the same answer as Waldhausen's $S_\bullet$ and the stable-category formulation.
- Payoff: K-theory as a functor from stable $\infty$-categories to spectra characterized by additivity and localization, so that computations reduce to fiber sequences.

## Beats
1. [NEW] $K_0$ and $K_1$: the Grothendieck group of finitely generated projectives; $K_0$ of a field, of a Dedekind domain ($\mathbb{Z}\oplus\operatorname{Pic}$); $K_1(R)=GL(R)^{\mathrm{ab}}$, Whitehead's lemma and $SK_1$; $K_1$ of a field is the unit group. Kernel: Whitehead's lemma, that the elementary matrices are the commutator subgroup of $GL$.
2. [NEW] $K_2$ and Milnor's symbols: $K_2$ as the central extension of $E(R)$ (Steinberg group); for a field, Matsumoto's theorem presents $K_2(F)$ by symbols $\{a,b\}$ with bilinearity and the Steinberg relation $\{a,1-a\}=1$ (statement, L2). Milnor K-theory $K^M_n(F)$ as the tensor algebra of units modulo Steinberg relations, defined for use in R-KT-02.
3. [MOVE:LINEARIZE] Higher K-theory: Quillen's plus construction $K_n(R)=\pi_n(BGL(R)^+)$ (L2), Quillen's $Q$-construction for exact categories (statement); the theorem $K_{2i-1}(\mathbb{F}_q)=\mathbb{Z}/(q^i-1)$, $K_{2i}(\mathbb{F}_q)=0$ (statement and idea, L2). Kernel: the plus construction kills the perfect commutator subgroup without changing homology.
4. [MOVE:CHARACTERIZE] Waldhausen's $S_\bullet$ and the modern definition: algebraic K-theory as a functor $K\colon\mathrm{Cat}^{\mathrm{perf}}_\infty\to\mathrm{Sp}$ from small stable $\infty$-categories, characterized as the universal additive invariant (additivity theorem; Blumberg-Gepner-Tabuada). The nonconnective version via the Bass construction and the fundamental theorem $K(R[t,t^{-1}])\simeq K(R)\oplus\Sigma K(R)\oplus NK_+(R)\oplus NK_-(R)$ (statement). Kernel: split exact sequences go to direct sums.
5. [MOVE:LOCALIZE] The localization sequence $K(\mathcal{A})\to K(\mathcal{B})\to K(\mathcal{B}/\mathcal{A})$ for Verdier sequences of stable $\infty$-categories, dévissage and the projective bundle formula as consequences; localizing invariants. Examples: $K(R)\to K(R[1/f])$ with fiber $K$ of $f$-torsion modules (proof sketch, L2).
6. [MOVE:OBSTRUCT] What K-theory does not satisfy: $\mathbb{A}^1$-invariance fails for singular rings (the failure is $NK$), excision fails; Land-Tamme's formula for K-theory of pullbacks as the corrected version; Burklund-Levy's regularity statement for coconnective rings; nilpotent extensions and the need for trace methods (R-KT-03). Kernel: an invariant that is not nil-invariant forces nonzero relative terms.
7. [RETURN:integers] Rational and arithmetic computations of $K_*(\mathbb{Z})$: Borel's rank theorem (statement); $K_1(\mathbb{Z})=\mathbb{Z}/2$, $K_2(\mathbb{Z})=\mathbb{Z}/2$, and the pointer from the torsion of $K_*(\mathbb{Z})$ to Bernoulli numbers and the Quillen-Lichtenbaum conjecture (L1; proved from the Bloch-Kato theorem in R-KT-02).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-1 — Compute $K_0(\mathbb{Z}[\sqrt{-5}])$ and $K_0(k[x,y]/(y^2-x^3))$ in terms of the Picard group, and show that for the cusp the Picard group is the additive group of $k$, so $K_0$ is not $\mathbb{Z}$. *Why:* the reader meets the class group as $K_0$ and a singular example.
**P2** [forge · prove · tags: ALG-T-027] @beat-1 — Prove Whitehead's lemma: the elementary matrices $E_n(R)$ equal the commutator subgroup of $GL_n(R)$ for $n\ge3$. *Why:* the kernel of $K_1$, and the first use of the commutator-identity method.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — From the Steinberg relation $\{a,1-a\}=1$ deduce $\{a,-a\}=1$ and $\{a,b\}\{b,a\}=1$ in $K_2^M(F)$. *Why:* the standard symbol manipulations used in R-KT-02.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Use $K_{2i-1}(\mathbb{F}_q)=\mathbb{Z}/(q^i-1)$ to compute $K_1(\mathbb{F}_5)$, $K_3(\mathbb{F}_5)$ and $K_5(\mathbb{F}_5)$, and check $K_1$ against the unit group. *Why:* the first computed higher K-groups.
**P5** [wield · explain · tags: LOCALIZE] @beat-5 — For a Dedekind domain $A$ with fraction field $F$, use the localization sequence and dévissage to produce an exact sequence $K_1(A)\to K_1(F)\to\bigoplus_{\mathfrak p}K_0(A/\mathfrak p)\to K_0(A)\to K_0(F)$ and recognize the tame symbol. *Why:* the localization sequence at work on a ring the reader owns.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Show that $K_0(R)\to K_0(R[t])$ need not be an isomorphism for singular $R$, or say what fails in the standard proof for regular $R$; name the group $NK_0$. *Why:* the point where K-theory is not $\mathbb{A}^1$-invariant.

## Leaves the reader with
- Terms: $K_0$, $K_1$, $K_2$, Steinberg group; Milnor K-theory; plus construction; additivity; localizing invariant; nonconnective K-theory; dévissage; $NK$.
- Results: Whitehead's lemma (elementary matrices are commutators). Quillen's computation for finite fields (statement). K-theory is the universal additive invariant (statement). Localization sequence. Excision and nil-invariance fail (and how).
- Moves: LINEARIZE and LOCALIZE for K-theory.

## Removal test
Without it, all of D-KT's later rungs lose their object; D-AG and D-NTA lose a standard tool for Chow groups and class groups.

## Builder notes
Weibel's K-book for beats 1 to 3; the BGT paper and the lecture notes of the modern school for 4 and 5; keep the ground ring commutative. Check the current formulation of Land-Tamme and Burklund-Levy at build time. Pitfall: sign and indexing conventions for nonconnective K-theory.

---

---
id: R-KT-02
title: 'Motivic cohomology and the Bloch-Kato theorem'
kind: field
hours: 22
requires: [R-KT-01, T10.06, T10.08, T07.11]
destinations: [D-KT]
moves_used: [TRANSLATE, LINEARIZE, OBSTRUCT, CHARACTERIZE, DUALIZE]
cast: [cubics, padics, finite-fields]
sources: ['Mazza, Voevodsky and Weibel, Lecture Notes on Motivic Cohomology (Clay Math. Monographs 2, AMS, 2006)', 'Haesemeyer and Weibel, The Norm Residue Theorem in Motivic Cohomology (Annals of Math. Studies 200, Princeton, 2019)', 'Voevodsky, On motivic cohomology with Z/l-coefficients, arXiv:0805.4430 (Ann. of Math. 174, 2011)', 'Weibel, The K-book, ch. III and V', 'Morel and Voevodsky, A^1-homotopy theory of schemes, Publ. IHES 90 (1999)', 'Elmanto and Morrow, Motivic cohomology of equicharacteristic schemes, arXiv:2309.08463']
---
# R-KT-02 Motivic cohomology and the Bloch-Kato theorem

## Purpose
The reader meets the arithmetic-geometric side of K-theory: Milnor K-theory, Galois cohomology, motivic cohomology and the norm residue isomorphism theorem. Afterwards the reader can read statements and architecture of the proof of the Bloch-Kato conjecture and the modern papers that extend motivic cohomology to singular and mixed-characteristic schemes.

## Reader arrives knowing
- Milnor K-theory and Steinberg symbols, localization and dévissage for K-theory (R-KT-01).
- Galois cohomology of fields: $H^1$ and Kummer theory, Hilbert 90 (T05.08, T10.06), group cohomology (T07.11). Shared rung S13 is recommended but not required.
- Smooth varieties, cycles and Chow groups at the level of T10.08.
- Spectral sequences from a filtration (S02).

## Narrative arc
- Hook: for a field $F$ containing a primitive $\ell$th root of unity, Kummer theory gives $F^\times/\ell\cong H^1(F,\mu_\ell)$. Cup products turn this into a map $K_n^M(F)/\ell\to H^n(F,\mu_\ell^{\otimes n})$. Is it an isomorphism for all $n$?
- Turn: motivic cohomology $H^{p,q}(X,\mathbb{Z})$ refines Chow groups and K-theory by a weight $q$. The conjecture becomes a statement about weight $n$ in degree $n$ and the Beilinson-Lichtenbaum comparison with etale cohomology.
- Payoff: Voevodsky's and Rost's proof, and the consequence for K-groups of fields and of rings of integers.

## Beats
1. [MOVE:TRANSLATE] Milnor K-theory to Galois cohomology: the norm residue map $K_n^M(F)/\ell\to H^n_{\mathrm{et}}(F,\mu_\ell^{\otimes n})$ is well defined because the Steinberg relation holds in Galois cohomology (Kummer and cup products, L3). Kernel: $a\cup(1-a)=0$ in $H^2(F,\mu_\ell^{\otimes2})$ because $x^\ell=a$ and $y^\ell=1-a$ define a norm from a cyclic extension.
2. [NEW] The statement of Bloch-Kato (the norm residue isomorphism theorem) and its special cases: $n=1$ (Hilbert 90), $n=2$ (Merkurjev-Suslin), $\ell=2$ (Milnor conjecture, Voevodsky, Fields Medal 2002). Applications: structure of Galois cohomology of fields is generated in degree 1; $K$-groups of local fields. Quadratic form consequences (Pfister forms and the Milnor conjecture on quadratic forms, statement).
3. [NEW] Motivic cohomology: Bloch's cycle complex $\mathbb{Z}(q)$ and Suslin-Voevodsky's construction via finite correspondences (statements); $H^{p,q}$ of a point recovers $K_q^M$ when $p=q$; Beilinson-Soulé vanishing conjecture (statement, open). Kernel: motivic cohomology of weight $q$ is homotopy invariant and has transfers.
4. [MOVE:LINEARIZE] The motivic spectral sequence from $H^{p,q}$ to $K_{2q-p}$ for smooth varieties (Bloch-Lichtenbaum, Friedlander-Suslin, Levine), the weight filtration of K-theory; $K_1,K_2$ in this language. Chow groups as $H^{2q,q}$.
5. [MOVE:CHARACTERIZE] Beilinson-Lichtenbaum: $\mathbb{Z}/\ell(q)\to R\varepsilon_*\mu_\ell^{\otimes q}$ is a quasi-isomorphism in degrees at most $q$; its equivalence with the Bloch-Kato conjecture (statement, L2), and the structure of the proof by Voevodsky and Rost: Steenrod operations on motivic cohomology, norm varieties, the Rost motive, and the motivic homotopy category (all L1; the architecture only).
6. [MOVE:OBSTRUCT] Consequences for K-theory: the Quillen-Lichtenbaum conjecture and its resolution; values of $K_*(\mathbb{Z})$ at odd primes, with the connection to Bernoulli numbers and the Vandiver conjecture (statements); failure of motivic cohomology for singular schemes with classical definitions and the Elmanto-Morrow cure via cyclic homology.
7. [NEW] The motivic homotopy category (Morel-Voevodsky): $\mathbb{A}^1$-homotopy theory and $\mathbf{SH}(k)$ as a stable $\infty$-category in which motivic cohomology is represented (L1); how $\mathbb{A}^1$-invariance forces the use of trace methods in the next rung.

## Problems
**P1** [forge · prove · tags: TRANSLATE] @beat-1 — Show that cup product of Kummer classes $(a)\cup(1-a)$ vanishes in $H^2(F,\mu_\ell^{\otimes2})$ when $\mu_\ell\subseteq F$ (the Steinberg relation). *Why:* the reader checks that the norm residue map is well defined.
**P2** [wield · compute · tags: COMPUTE] @beat-2 — For $F=\mathbb{Q}_p$ and $\ell\mid p-1$, compute $H^2(F,\mu_\ell^{\otimes2})$ by local duality and check $K_2^M(\mathbb{Q}_p)/\ell\cong\mu_\ell$. *Why:* the norm residue isomorphism in a case the reader owns from local class field theory.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — Show that for a finite field $F$ containing $\mu_\ell$, $K_n^M(F)/\ell=0$ for $n\ge2$ and compare with Galois cohomology $H^n(F,\mu_\ell^{\otimes n})$ for $n\ge 2$. *Why:* the easiest nontrivial agreement.
**P4** [forge · prove · tags: LINEARIZE] @beat-4 — Given the motivic spectral sequence $E_2^{p,q}=H^{p-q,-q}(X,\mathbb{Z})\Rightarrow K_{-p-q}(X)$, show that for a smooth projective curve $X$ over a field, $K_0(X)\otimes\mathbb{Q}$ has graded pieces $CH^0(X)_{\mathbb{Q}}$ and $CH^1(X)_{\mathbb{Q}}$ (rank and determinant). *Why:* the weight filtration made concrete on a curve.
**P5** [probe · explain · tags: OBSTRUCT] @beat-6 — Explain why the naive definition of motivic cohomology by Bloch cycle complexes would give a $\mathbb{A}^1$-invariant theory and so cannot see $NK_0$ of a singular ring; say what the trace-method definition keeps. *Why:* the transition from classical to modern motivic cohomology.
**P6** [connect · explain · tags: DUALIZE] @beat-5 — State Poincare duality in motivic cohomology for smooth projective varieties of dimension $d$ with the shifts $(d)[2d]$, and recover the pairing on $CH^*$. *Why:* ties the new cohomology to the duality the reader has used since T07.12.

## Leaves the reader with
- Terms: norm residue map; Bloch-Kato conjecture; motivic cohomology $H^{p,q}$; cycle complex; weight; Beilinson-Lichtenbaum; motivic spectral sequence; $\mathbb{A}^1$-homotopy.
- Results: the Steinberg relation holds in Galois cohomology (kernel: $a\cup(1-a)=0$ through a norm). Norm residue isomorphism theorem (statement, architecture of proof). Beilinson-Lichtenbaum (statement).
- Moves: TRANSLATE between K-theory and cohomology of the Galois group.

## Removal test
Without it, D-KT loses the Bloch-Kato theorem and the Quillen-Lichtenbaum conclusions; D-NTA loses the arithmetic of $K_2$ and $K_3$; D-AG loses weight filtrations on K-theory.

## Builder notes
Weibel's K-book ch. III and V for symbols; Mazza-Voevodsky-Weibel for beats 3 and 4; Haesemeyer-Weibel for the architecture of beat 5. Check dates and the status of the Vandiver conjecture and of Beilinson-Soulé at build time. The proofs beyond statements are outside this ladder; say so plainly.

---

---
id: R-KT-03
title: 'Trace methods: topological Hochschild and cyclic homology'
kind: field
hours: 24
requires: [R-KT-01, S11, S12]
destinations: [D-KT]
moves_used: [APPROXIMATE, LINEARIZE, FIX, COMPUTE, OBSTRUCT]
cast: [circle, finite-fields, padics]
sources: ['Nikolaus and Scholze, On topological cyclic homology, arXiv:1707.01799', 'Hesselholt and Nikolaus, Topological cyclic homology, in Handbook of Homotopy Theory (CRC, 2020)', 'Krause and Nikolaus, Lectures on topological Hochschild homology and cyclotomic spectra (lecture notes, online)', 'Loday, Cyclic Homology (Springer Grundlehren 301, 1998)', 'Dundas, Goodwillie and McCarthy, The Local Structure of Algebraic K-Theory (Springer, 2013)', 'Clausen, Mathew and Morrow, K-theory and topological cyclic homology of henselian pairs, arXiv:1803.10897', 'Antieau, Krause and Nikolaus, On the K-theory of Z/p^n, arXiv:2405.04329']
---
# R-KT-03 Trace methods: topological Hochschild and cyclic homology

## Purpose
The reader learns the approximation of algebraic K-theory by computable traces: Hochschild and cyclic homology, their topological versions, and topological cyclic homology $TC$. Afterwards they can read papers that compute K-theory of rings such as $\mathbb{Z}/p^n$, and the papers that connect $TC$ to prismatic cohomology and to $p$-adic Hodge theory.

## Reader arrives knowing
- K-theory as a localizing, additive invariant of stable $\infty$-categories (R-KT-01), with the failure of nil-invariance.
- $E_\infty$-ring spectra, module spectra, relative smash products and colimits in $\infty$-categories (S12).
- Spectra with circle action and homotopy fixed points; $S^1=\mathbb{R}/\mathbb{Z}$ (cast `circle`); Tate construction at L2 (S11).
- Hochschild and cyclic homology of algebras as Tor and Ext over $A\otimes A^{\mathrm{op}}$ (T07.11).

## Narrative arc
- Hook: K-theory of a ring does not change much under nilpotent thickening, rationally; integrally it changes a lot. What is the invariant that sees the difference, and can it be computed?
- Turn: replace Hochschild homology $HH$ by its spectrum-level version $THH$, which has an $S^1$-action; its homotopy fixed points and Tate construction give $TC^-$ and $TP$, and a Frobenius map between them. The equalizer is $TC$. APPROXIMATE $K$ by $TC$: the Dundas-Goodwillie-McCarthy theorem says the error is the same as for nilpotent thickenings.
- Payoff: computations of $K_*(\mathbb{Z}/p^n)$ and $K_*(\mathbb{Z}_p)$ with prismatic cohomology doing the algebra.

## Beats
1. [NEW] Hochschild homology as a trace: $HH(A)=A\otimes_{A\otimes A^{\mathrm{op}}}A$, the cyclic bar construction, the circle action, Connes' operator $B$, and cyclic homology $HC$, negative cyclic $HC^-$ and periodic $HP$ (L3 for the definitions, L2 for the Connes sequence). Kernel: the cyclic bar construction is the free loop space on $BG$ for $A=\mathbb{Z}[G]$.
2. [MOVE:LINEARIZE] The Dennis trace $K\to HH$ (statement) and the Goodwillie theorem that rationally relative K-theory of a nilpotent thickening equals relative $HC$ shifted (statement, L2). Why Hochschild homology is a linearization of K-theory (the tangent space at the identity).
3. [NEW] $THH(R)=R\otimes_{R\otimes_S R^{\mathrm{op}}}R$ for $E_\infty$ and $E_1$-rings as an object with $S^1$-action; Bökstedt periodicity $\pi_*THH(\mathbb{F}_p)=\mathbb{F}_p[u]$ with $|u|=2$ (statement, L2); $THH(\mathbb{Z})$ and the role of the sphere spectrum (statement).
4. [MOVE:FIX] Cyclotomic spectra and $TC$: Frobenius $\varphi_p\colon X\to X^{tC_p}$; the Nikolaus-Scholze formula $TC(X)=\operatorname{fib}(X^{hS^1}\xrightarrow{\varphi_p^{hS^1}-\mathrm{can}}(X^{tC_p})^{hS^1})$ (statement, L3 for the formula, L2 for the proof idea that it replaces the older definition by a limit over $\mathrm{TR}$). Kernel: a fixed point of Frobenius is a point at which Frobenius and the canonical map agree, so it is an equalizer.
5. [MOVE:APPROXIMATE] The Dundas-Goodwillie-McCarthy theorem: $K\to TC$ is an equivalence on relative terms for nilpotent extensions (statement), and its generalization by Clausen-Mathew-Morrow to henselian pairs, which makes $K$ and $TC$ agree after profinite completion for many rings. Consequence: the fiber of $K\to TC$ is, after $p$-completion, unchanged by passing from $R$ to $R/I$ for a henselian pair $(R,I)$, so K-theory of $R$ is computed by $TC$ and the K-theory of the quotient.
6. [MOVE:COMPUTE] The Bokstedt-Madsen and Hesselholt-Madsen computations of $K_*(\mathbb{Z}_p;\mathbb{Z}/p)$ and of truncated polynomial algebras $K(k[x]/x^n)$ in outline; the passage from these hand computations to the algorithmic approach of Antieau, Krause and Nikolaus for $K_*(\mathbb{Z}/p^n)$ via prismatic cohomology and syntomic cohomology (statement of the theorem, L1; the computed vanishing of even K-groups in high degrees).
7. [MOVE:OBSTRUCT] Limits of the method: $TC$ is only $p$-adically meaningful, the relation with prismatic cohomology (Bhatt-Morrow-Scholze) explains why, and rationalization uses cyclic homology instead; the open problem of describing $K_*(\mathbb{Z})$ by these methods is left as a frontier note.

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-1 — Compute $HH_*(k[x])$ and $HH_*(k[x]/x^2)$ over a field $k$ of characteristic 0 and compare with Kahler differentials. *Why:* the reader sees HKR in the smooth case and the singular case failing.
**P2** [forge · prove · tags: LINEARIZE] @beat-1 — For $A=\mathbb{Z}[G]$ with $G$ a group, show $HH_*(A)=\bigoplus_{[g]}H_*(C_G(g))$ over conjugacy classes. *Why:* the loop-space interpretation, concretely.
**P3** [wield · explain · tags: COMPUTE] @beat-3 — Given $\pi_*THH(\mathbb{F}_p)=\mathbb{F}_p[u]$, write the $E_2$ page $\mathbb{F}_p[u,t]$ ($|t|=-2$) of the homotopy fixed point spectral sequence for $S^1$ and explain how the answer $\pi_*TC^-(\mathbb{F}_p)=\mathbb{Z}_p[u,v]/(uv-p)$ requires a hidden multiplicative extension. *Why:* the first explicit use of $S^1$-homotopy fixed points on a computable object.
**P4** [wield · compute · tags: COMPUTE] @beat-1 — For a field $k$ of characteristic 0 compute $HC_*(k)$, $HC^-_*(k)$ and $HP_*(k)$ from the circle action on $HH_*(k)=k$, and check that $HP_*(k)=k[u^{\pm1}]$ with $|u|=2$. *Why:* the three flavors of cyclic homology on the simplest ring, where all spectral sequences collapse.
**P5** [connect · explain · tags: APPROXIMATE] @beat-5 — State the Dundas-Goodwillie-McCarthy theorem and the Clausen-Mathew-Morrow rigidity statement, and give a nilpotent extension and a henselian pair for which the second applies but the first does not. *Why:* locates each theorem on the map.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A reader asserts that the equivalence $K\simeq TC$ holds for $\mathbb{Z}$ integrally. Find the error and say what is true. *Why:* separates completion and henselization from integral claims.

## Leaves the reader with
- Terms: Hochschild, cyclic, negative cyclic and periodic homology; Dennis trace; $THH$; cyclotomic spectrum; $TC^-$, $TP$, $TC$; Bokstedt periodicity; syntomic cohomology; DGM theorem.
- Results: Nikolaus-Scholze formula for $TC$ (kernel: equalizer of Frobenius and canonical maps). DGM and CMM rigidity (statements). The structure of $K_*(\mathbb{Z}/p^n)$ (statement).
- Moves: FIX used for Frobenius fixed points; APPROXIMATE for K by $TC$.

## Removal test
Without it, D-KT cannot reach the main current research thread (K-theory of $p$-adic rings by prismatic methods), and D-NTA loses a route to $p$-adic Hodge theory.

## Builder notes
Follow Hesselholt-Nikolaus and Krause-Nikolaus for beats 3 to 5 and Loday for beats 1 and 2. Keep every spectral sequence explicit. Check the status of the $K(\mathbb{Z}/p^n)$ results against the live literature; the announcement and full paper are both listed above. Operator K-theory and index theory are not covered by this ladder's field rungs; the optional rung S25 and the frontier unit F1 supply pointers.

---

---
id: D-CT
title: 'Category theory'
arxiv: math.CT
msc: ['18', '55U35', '03G30']
ladder: [S02, S11, R-CT-01, S12, R-CT-02, R-CT-03, F1, F2]
optional: []
hours: 196
as_of: '2026-12'
---
# D-CT Category theory

## Scope
Category theory studies mathematical structures by their maps and by the universal properties those maps determine. Subfields: classical category theory (limits, adjunctions, monads, Kan extensions, enriched categories, toposes), two-dimensional and monoidal category theory (bicategories, tensor categories, string diagrams), higher category theory ($\infty$-categories, $(\infty,n)$-categories, higher algebra, derived geometry), categorical logic and type theory (including homotopy type theory), and applications to topology, algebra and now analysis (condensed mathematics) and mathematical physics (topological field theory). Neighbors: D-AT (homotopy theory is the origin of $\infty$-categories), D-KT (K-theory as a functor on stable $\infty$-categories), D-AG (derived and stacky geometry), D-QA (tensor categories), D-LO (categorical logic).

The ladder follows the higher-categorical path, with one rung of classical category theory at the base and one on monoidal and 2-categories. Categorical logic and type theory appear in R-CT-03 only at survey level.

## The ladder
Trunk prerequisites for a reader who skipped part of the trunk: T05.13 (categories and exactness), T07.11 (homological algebra), T05.12 (tensor products), T07.07 to T07.10 for topological examples.

1. **S02 Spectral sequences and derived categories** (22 h): derived categories as the first example of localizing a category.
2. **S11 Homotopy theory** (24 h): spaces, Eilenberg-MacLane spaces, spectra and model categories at L2.
3. **R-CT-01 Category theory II** (22 h): Kan extensions, ends and coends, monads, enrichment, presentable categories.
4. **S12 Higher categories** (24 h): quasi-categories and the basic language of $\infty$-categories.
5. **R-CT-02 Monoidal categories, bicategories and string diagrams** (20 h): coherence, duals, the cobordism hypothesis.
6. **R-CT-03 Infinity-topoi, presentable categories and the foundations connection** (24 h): straightening, $\mathrm{Pr}^L$, descent, condensed mathematics, univalent universes.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h).

R-CT-01 may be read before S11 and S12 by a reader who wants the classical material first; S12 and R-CT-03 need S11.

## Frontier seed
All arXiv identifiers below were opened on 2026-12-07 for authors, title and year. Journal and book details marked [from memory] were not checked.

### Landmark results
- **Higher topos theory.** Lurie's *Higher Topos Theory* (arXiv:math/0608040, 2006; Princeton, 2009 [from memory]) developed quasi-categories, presentable $\infty$-categories and $\infty$-topoi, and with *Higher Algebra* (online) is the base of the modern language.
- **The cobordism hypothesis.** Lurie gave the statement and a proof sketch for the classification of fully extended topological field theories by fully dualizable objects (arXiv:0905.0465, 2009); Ayala and Francis gave a proof in the framed case through factorization homology and a stratified setting (arXiv:1705.02240, 2017).
- **Infinity-category theory from scratch.** Riehl and Verity developed the theory of quasi-categories in the model-independent language of $\infty$-cosmoi (arXiv:1608.05314, 2016); their book *Elements of Infinity-Category Theory* (Cambridge, 2022 [from memory]) is the standard modern textbook along with Cisinski.
- **Enriched infinity-categories.** Gepner and Haugseng built enriched $\infty$-categories from non-symmetric $\infty$-operads (arXiv:1312.3178, 2013).
- **Simplicial model of univalent foundations.** Kapulkin and Lumsdaine constructed the Kan-complex model of homotopy type theory after Voevodsky (arXiv:1211.2851, 2012); Cohen, Coquand, Huber and Mortberg gave a constructive cubical model (arXiv:1611.02108, 2016).
- **Strict univalent universes.** Shulman proved that every $(\infty,1)$-topos has strict univalent universes, so homotopy type theory has semantics in all of them (arXiv:1904.07004, 2019).
- **Synthetic infinity-categories.** Riehl and Shulman gave a type theory for synthetic $\infty$-categories (arXiv:1705.07442, 2017).
- **The univalence principle.** Ahrens, North, Shulman and Tsementzis (arXiv:2102.06275, 2021) showed that for a notion of structure defined in univalent foundations, equivalent structures have the same properties.
- **Condensed mathematics.** Clausen and Scholze's lectures give a framework where topological algebra and analysis live in abelian-like categories of sheaves on profinite sets; their lecture notes were reissued in 2026 as citable versions (Scholze, arXiv:2605.03658, "Lectures on Condensed Mathematics"; Clausen-Scholze, arXiv:2605.11731, "Condensed Mathematics and Complex Geometry").
- **K-theory of large categories.** Efimov (arXiv:2405.12169, 2024) extended localizing invariants to dualizable presentable categories, a use of $\mathrm{Pr}^L$ in D-KT.
- **Two-dimensional categories.** Johnson and Yau's book on bicategories and 2-categories (arXiv:2002.06055, 2020; Oxford, 2021 [from memory]) systematizes the coherence theory.

### Active programs and open problems
- Foundations of $(\infty,n)$-categories and agreement of models; proofs of the cobordism hypothesis in the oriented and unframed cases (partially open [from memory]).
- Synthetic $\infty$-category theory in type theory (Riehl-Shulman and followers); the computational content of univalence (cubical type theory).
- Condensed and pyknotic mathematics: extending the framework to more analysis (liquid and solid modules, analytic stacks) and to complex-analytic geometry.
- Higher algebra in $\mathrm{Pr}^L$ and categorified representation theory, in connection with D-RT and D-QA.
- Coherence and strictification questions for $(\infty,n)$-categories and weak higher structures.
- Applied category theory (compositional systems, categorical probability, categorical semantics of programs) [unverified in this pass].

### On-ramps
- Riehl, *Category Theory in Context* (Dover, 2016); Mac Lane, *Categories for the Working Mathematician* (GTM 5).
- Loregian, *Coend calculus*, arXiv:1501.02503.
- Johnson and Yau, *2-Dimensional Categories*, arXiv:2002.06055.
- Riehl and Verity, *Elements of Infinity-Category Theory* (Cambridge, 2022) and arXiv:1608.05314.
- Cisinski, *Higher Categories and Homotopical Algebra* (Cambridge, 2019).
- Lurie, *Higher Topos Theory* and *Higher Algebra*; the Kerodon online project [from memory].
- The univalent foundations program, *Homotopy Type Theory: Univalent Foundations of Mathematics* (2013) [from memory].
- Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.

### Where the field talks
arXiv math.CT (with math.AT, math.LO, cs.LO); journals: Theory and Applications of Categories, Journal of Pure and Applied Algebra, Advances in Mathematics, Higher Structures, Compositionality; meetings [from memory]: the International Category Theory Conference (annual), the Applied Category Theory conference, the HoTT/UF meetings, Oberwolfach workshops; the nLab as a reference wiki (use with care).

## F1 Frontier map: instructions for this field
Search arXiv math.CT for the last 24 months and the neighboring listings math.AT, math.LO, cs.LO; ICM 2026 proceedings (not opened here); recent Bourbaki talks. Cover at least: (1) the state of $(\infty,n)$-categories and the cobordism hypothesis; (2) $\infty$-cosmoi and formal category theory; (3) type theory and homotopy type theory (synthetic $\infty$-categories, cubical and univalence-principle work); (4) condensed, pyknotic and analytic-stack mathematics and what has been formalized; (5) presentable categories and higher algebra in applications (D-KT, D-RT); (6) applied category theory, cautiously. Open every paper, check corrections, and state the search date prominently.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Riehl and Verity, arXiv:1608.05314: reproduce the $\infty$-cosmos definition and the proof that adjunctions and limits behave as in 1-category theory in one example (the homotopy 2-category).
2. Riehl and Shulman, arXiv:1705.07442: reproduce the Segal and Rezk types and a proof in the synthetic language.
3. Gepner and Haugseng, arXiv:1312.3178: reproduce enrichment in one concrete case ($\mathrm{Ab}$-enriched or spectrum-enriched $\infty$-categories).
4. Shulman, arXiv:1904.07004: reproduce the statement for the $\infty$-topos of spaces and understand strict universes there.
5. Efimov, arXiv:2405.12169: reproduce the definition of continuous K-theory and its value for compactly generated categories.

Starter exercises:
- Formalize a monadicity check (R-CT-01 P4) in a proof assistant [reproducible; check Mathlib status first].
- Compute coends for the dimension formula of a tensor product of two finite-dimensional representations (known).
- Determine which classical theorems about adjunctions in a 2-category hold in a bicategory (known; Johnson-Yau).
- Decide whether the straightening statement of R-CT-03 beat 1 specializes to a statement about covering spaces that the reader can verify (known).
- Give the condensed set of a $\sigma$-compact locally compact Hausdorff space and check what is lost for non-compactly-generated spaces (likely known; verify in the lecture notes).

## Honest notes
- Categorical logic, type theory and condensed mathematics, listed by the skeleton as a single field rung, are reduced to beats 5 and 7 of R-CT-03. A reader specializing in type theory or condensed mathematics will need a further rung; I judged that three rungs should carry the shared higher-categorical spine first, and I flag this as the main omission.
- The skeleton's "$\infty$-categories II" was partly absorbed by R-CT-03 and partly left to S12; the boundary between S12 and R-CT-03 should be checked by the builder of S12, which I did not see.
- The ladder gives language and statements; the proofs of straightening, the cobordism hypothesis and Shulman's theorem are outside the ladder.
- Not swept: 2025 to 2026 literature other than the 2026 reissues of the condensed lecture notes, which I opened only at abstract level; ICM 2026; the applied category theory landscape. Journal and book details marked [from memory] were not opened.

---

---
id: R-CT-01
title: 'Category theory II: Kan extensions, monads and enrichment'
kind: field
hours: 22
requires: [T05.13, T07.11, S02]
destinations: [D-CT]
moves_used: [CHARACTERIZE, TRANSLATE, DUALIZE, LOCALIZE, COMPUTE]
cast: [polynomials, small-groups, integers]
sources: ['Mac Lane, Categories for the Working Mathematician (2nd ed., Springer GTM 5, 1998)', 'Riehl, Category Theory in Context (Dover, 2016)', 'Kelly, Basic Concepts of Enriched Category Theory (Cambridge, 1982; reprint TAC 10, 2005)', 'Loregian, Coend calculus, arXiv:1501.02503 (Cambridge, 2021)', 'Adamek and Rosicky, Locally Presentable and Accessible Categories (Cambridge, 1994)', 'Mac Lane and Moerdijk, Sheaves in Geometry and Logic (Springer, 1992)']
---
# R-CT-01 Category theory II: Kan extensions, monads and enrichment

## Purpose
The reader moves from "categories as language" (T05.13) to categories as a working tool: Kan extensions as the master concept, monads and their algebras, ends and coends, enriched categories, and presentable categories. Afterwards any category-theoretic argument in an algebra, topology or geometry paper is readable, and the $\infty$-categorical rungs have their 1-categorical template.

## Reader arrives knowing
- Categories, functors, natural transformations, limits and colimits, adjunctions and the Yoneda lemma (T05.13).
- Chain complexes, derived functors and the derived category as a localization (T07.11, S02).
- Free and forgetful functors for groups, rings and modules (T05.01, T05.04).
- The tensor-Hom adjunction (T05.12).

## Narrative arc
- Hook: limits, colimits, adjoints, ends and Yoneda all look like different notions. One definition covers all of them.
- Turn: the Kan extension of a functor along another functor. Every adjunction, limit and colimit is a Kan extension, and the formula as a coend makes it computable. CHARACTERIZE the concepts by one universal property.
- Payoff: monadicity (when is a category "algebras for a monad?"), enrichment (replace sets of morphisms by objects of another category), and the reflective subcategories and presentable categories on which homotopy theory is built.

## Beats
1. [MOVE:CHARACTERIZE] Kan extensions: left and right Kan extensions as adjoints to precomposition; pointwise formulas as (co)limits over comma categories; limits, colimits and adjoints as special cases. Kernel: the left Kan extension along $K$ is left adjoint to precomposition with $K$, and the pointwise formula is the colimit that the universal property forces.
2. [NEW] Ends and coends: the Hom functor as an end; natural transformations as ends; the coend formula for tensor and for Kan extensions; the co-Yoneda lemma and density, "every presheaf is a colimit of representables". Use as a computational calculus (L3 for definitions and Fubini, L2 for examples).
3. [MOVE:TRANSLATE] Monads and algebras: monads as monoids in endofunctors; Eilenberg-Moore and Kleisli categories; every adjunction gives a monad and the comparison functor; Beck's monadicity theorem (statement, L2, with proof idea). Examples: groups, rings, modules, compact Hausdorff spaces as algebras for the ultrafilter monad (L2). Kernel: split coequalizers make the forgetful functor create all the colimits it needs.
4. [NEW] Lawvere theories (L2): algebraic theories as categories with finite products, models as product-preserving functors, and the equivalence with finitary monads on Set; the difference between "algebraic" and "monadic".
5. [MOVE:DUALIZE] Enriched categories (L2): categories enriched in a monoidal category $\mathcal{V}$; weighted limits; $\mathcal{V}$-functors and the enriched Yoneda lemma; examples: preadditive, simplicially enriched, dg-categories (to be read as the model of derived categories in S02). Kernel: replace Hom-sets by Hom-objects and the composition by a $\mathcal{V}$-morphism.
6. [MOVE:LOCALIZE] Reflective subcategories and localization: adjoint functor theorems (general and special, statements and proof ideas), reflective and coreflective subcategories, localization of a category at a class of maps (the derived category as an example), accessible and locally presentable categories (statement of the adjoint functor theorem for them, L2).
7. [NEW] Grothendieck toposes and elementary toposes as a destination: categories of sheaves on a site, the subobject classifier, geometric morphisms as adjoint pairs (L1 to L2); the connection with logic and with the internal language, to be revisited in R-CT-03.

## Problems
**P1** [forge · prove · tags: CHARACTERIZE, ALG-T-043] @beat-1 — Show that right Kan extension of $F\colon\mathcal{C}\to\mathcal{E}$ along the unique functor $\mathcal{C}\to\mathbf{1}$ is the limit of $F$ and the left Kan extension is the colimit. *Why:* limits and colimits as Kan extensions.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that if $G$ is right adjoint to $F$ then $G$ is the right Kan extension of $\mathrm{id}$ along $F$ and that $F$ preserves it. *Why:* adjunctions as Kan extensions.
**P3** [wield · prove · tags: ALG-P-038] @beat-2 — Using the coend formula, prove the co-Yoneda lemma: for a presheaf $P$, $P\cong\int^{c}P(c)\times\mathcal{C}(-,c)$, and deduce that $P$ is a colimit of representables. *Why:* the calculus applied once to a statement the reader knows.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Identify the monad $T$ on $\mathbf{Set}$ for which $T$-algebras are monoids, and show the free-forgetful adjunction for groups is monadic by verifying Beck's hypotheses. *Why:* a monadicity check in a case where the answer is known.
**P5** [probe · counterexample · tags: CHARACTERIZE] @beat-3 — Show that the forgetful functor $\mathbf{Top}\to\mathbf{Set}$ is not monadic, and say which hypothesis of Beck's theorem fails (hint: conservativity). *Why:* a counterexample shows what monadicity requires.
**P6** [wield · construct · tags: DUALIZE] @beat-5 — Show that a $\mathbf{Ab}$-enriched category with one object is a ring, and that an $\mathbf{Ab}$-functor between such categories is a ring homomorphism; describe the enriched Yoneda lemma for it. *Why:* enrichment recovering a notion the reader owns.
**P7** [connect · explain · tags: LOCALIZE] @beat-6 — Explain how the derived category $D(R)$ arises by localizing the category of chain complexes at the quasi-isomorphisms and why no adjoint functor theorem is needed to prove it exists as a locally small category. *Why:* ties the localization beat to S02.

## Leaves the reader with
- Terms: Kan extension; end; coend; weighted limit; monad; algebra for a monad; monadic functor; Lawvere theory; enriched category; reflective subcategory; locally presentable category; site; topos.
- Results: limits, colimits and adjoints are Kan extensions (kernel: the universal property of precomposition). The co-Yoneda lemma. Beck's monadicity theorem (statement, L2). The adjoint functor theorems (statements).
- Moves: CHARACTERIZE, TRANSLATE and DUALIZE at research level.

## Removal test
Without it, S12 reads as a collection of definitions without the 1-categorical template, and D-AT, D-KT, D-AG lose their working fluency in categorical arguments.

## Builder notes
Riehl for the primary narrative and Mac Lane for beat 3; Loregian for ends and coends; Kelly for enriched categories. Avoid size issues by fixing universes in a remark. Pitfall: the direction of coends and conventions for weighted limits; fix one set throughout.

---

---
id: R-CT-02
title: 'Monoidal categories, bicategories and string diagrams'
kind: field
hours: 20
requires: [R-CT-01, S12]
destinations: [D-CT]
moves_used: [GLUE, SYMMETRIZE, CHARACTERIZE, TRANSLATE, DUALIZE]
cast: [small-groups, polynomials, graphs]
sources: ['Johnson and Yau, 2-Dimensional Categories, arXiv:2002.06055 (Oxford, 2021)', 'Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (AMS, 2015), ch. 1 to 2', 'Leinster, Basic Bicategories, arXiv:math/9810017', 'Selinger, A survey of graphical languages for monoidal categories, arXiv:0908.3347', 'Lurie, On the classification of topological field theories, arXiv:0905.0465', 'Ayala and Francis, The cobordism hypothesis, arXiv:1705.02240']
---
# R-CT-02 Monoidal categories, bicategories and string diagrams

## Purpose
The reader learns the algebra of categories with extra structure: monoidal and symmetric monoidal categories, bicategories and 2-categories, duals, and their pictorial calculus. Afterwards they can read papers on tensor categories, topological field theories and higher-algebra, and can say what the cobordism hypothesis states.

## Reader arrives knowing
- Kan extensions, monads and enriched categories (R-CT-01).
- $\infty$-categories at the level of reading definitions and statements (S12).
- Tensor products of modules and of vector spaces, algebras and bimodules (T05.12), representations (T05.10).
- Cobordisms of manifolds and the cobordism ring at the level of the cast `sphere` (T07.10 and T08.01).

## Narrative arc
- Hook: the category of vector spaces has two structures, composition of linear maps and tensor product. Together they obey laws that do not hold on the nose. How do we say "up to coherent isomorphism" without getting lost?
- Turn: a bicategory is a category in which morphisms have morphisms. Monoidal categories are one-object bicategories. GLUE the data by coherence theorems and draw it with string diagrams.
- Payoff: duals and traces as a purely categorical dimension, 2-dimensional topological field theory as commutative Frobenius algebras, and the statement of the cobordism hypothesis.

## Beats
1. [NEW] Monoidal categories: definition with associator and unitors, pentagon and triangle axioms; strict versus nonstrict; Mac Lane's coherence theorem (statement and idea, L2); examples: $(\mathbf{Set},\times)$, $(\mathrm{Vect}_k,\otimes)$, $(\mathrm{Mod}_R,\otimes_R)$, $(\mathrm{End}(\mathcal{C}),\circ)$. Kernel: a monoidal category is a bicategory with one object.
2. [MOVE:GLUE] Bicategories and 2-categories: 0-cells, 1-cells, 2-cells; lax and pseudo functors; $\mathrm{Cat}$ as a 2-category; adjunctions and monads in a 2-category (the formal theory of monads, L2); the 2-categorical Yoneda lemma (L2). Kernel: composition is a functor on hom-categories and associativity holds up to a coherent 2-isomorphism.
3. [NEW] String diagrams (Penrose, Joyal-Street): a monoidal category as the calculus of diagrams read from bottom to top; the isotopy invariance of diagrams as the coherence theorem (L2); string diagrams for monads and adjunctions. Kernel: the axioms of a monoidal category are the identifications that preserve isotopy.
4. [MOVE:SYMMETRIZE] Braided and symmetric monoidal categories: hexagon axioms, the symmetric group acting, the Drinfeld center (L2). Braidings as the first sign of higher dimensions; Eckmann-Hilton argument for monoids in a monoidal category and its role in $\pi_2$.
5. [MOVE:DUALIZE] Dualizable objects and traces: left and right duals in a monoidal category, evaluation and coevaluation, the zig-zag identities; finite-dimensional vector spaces are exactly the dualizable objects of $\mathrm{Vect}_k$; dimension as a categorical trace, rigid and pivotal categories (L2). Kernel: the zig-zag identities are the triangle identities for an adjunction in a one-object bicategory.
6. [MOVE:TRANSLATE] Morita theory as a bicategory: algebras, bimodules and intertwiners; Morita equivalence as equivalence in this bicategory (L2); Grothendieck construction and fibrations (L2). 2D TQFTs: the symmetric monoidal functors from the 2-dimensional cobordism category to $\mathrm{Vect}_k$ are the commutative Frobenius algebras (L2; statement and idea).
7. [NEW] The cobordism hypothesis (Baez-Dolan, Hopkins-Lurie, Lurie, Ayala-Francis): fully extended framed TQFTs with values in a symmetric monoidal $(\infty,n)$-category are classified by the fully dualizable objects (statement, L1). What can and cannot be asserted: proofs are by Lurie (sketch) and Ayala-Francis.

## Problems
**P1** [wield · prove · tags: CHARACTERIZE] @beat-1 — Show that a monoid in $(\mathbf{Set},\times)$ is a monoid, in $(\mathbf{Ab},\otimes)$ a ring, and in $(\mathrm{End}(\mathcal{C}),\circ)$ a monad. *Why:* one definition, three well-known structures.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-4 — Prove the Eckmann-Hilton argument: if a set has two unital binary operations satisfying the interchange law, the operations coincide and are commutative. *Why:* a key mechanism for higher structures, and it explains $\pi_2$ abelian.
**P3** [forge · construct · tags: GLUE] @beat-2 — Describe the 2-category whose objects are rings, 1-cells bimodules and 2-cells bimodule maps; check associativity up to isomorphism using tensor product of bimodules. *Why:* the first bicategory that is not strict.
**P4** [wield · prove · tags: DUALIZE] @beat-5 — Show that an object $V$ of $\mathrm{Vect}_k$ is dualizable iff it is finite-dimensional, and that the categorical trace of the identity is $\dim V$. *Why:* the classical notion of dimension as a categorical notion.
**P5** [wield · construct · tags: TRANSLATE] @beat-6 — Using only that the circle $S^1$ and the pair of pants generate the 2D cobordism category, extract the structure of a commutative Frobenius algebra on $Z(S^1)$ and say what the Euler characteristic of a closed surface does. *Why:* a worked case of a TQFT.
**P6** [probe · critique · tags: DUALIZE] @beat-7 — A student says that the cobordism hypothesis classifies all topological field theories. State what is classified (fully extended, framed, with a symmetric monoidal target) and give two ways the claim fails otherwise. *Why:* guards against overstating the theorem.

## Leaves the reader with
- Terms: monoidal category; coherence; bicategory; lax and pseudo functor; string diagram; braiding; dualizable object; trace; Morita bicategory; Frobenius algebra; cobordism hypothesis.
- Results: Mac Lane coherence (statement). Eckmann-Hilton (kernel: interchange law forces the two units and operations to agree). Dualizable objects of $\mathrm{Vect}_k$ are the finite-dimensional ones. 2D TQFTs are commutative Frobenius algebras (statement).
- Moves: GLUE with coherence; SYMMETRIZE with braidings.

## Removal test
Without it, D-CT loses the monoidal and 2-categorical half of the field; D-QA and D-RT lose the tensor-category language; D-MP and D-GT lose the TQFT statement.

## Builder notes
Johnson-Yau is the main text for beats 1 to 3; EGNO ch. 1 to 2 for beats 4 and 5; the two arXiv papers for the cobordism hypothesis in beat 7 are cited for the statements only. Pitfall: strict versus weak conventions; use pseudo-functors by default.

---

---
id: R-CT-03
title: 'Infinity-topoi, presentable categories and the foundations connection'
kind: field
hours: 24
requires: [S12, R-CT-01]
destinations: [D-CT]
moves_used: [COMPLETE, LOCALIZE, TRANSLATE, CHARACTERIZE, ENCODE]
cast: [cantor-set, torus, circle]
sources: ['Lurie, Higher Topos Theory, arXiv:math/0608040 (Princeton, 2009), ch. 1 to 6', 'Lurie, Higher Algebra (online), ch. 1 to 4', 'Cisinski, Higher Categories and Homotopical Algebra (Cambridge, 2019)', 'Riehl and Verity, Elements of Infinity-Category Theory (Cambridge, 2022)', 'Shulman, All (infinity,1)-toposes have strict univalent universes, arXiv:1904.07004', 'Scholze, Lectures on Condensed Mathematics, arXiv:2605.03658', 'Efimov, K-theory and localizing invariants of large categories, arXiv:2405.12169']
---
# R-CT-03 Infinity-topoi, presentable categories and the foundations connection

## Purpose
The reader finishes S12 able to use $\infty$-categories and now learns the second layer: straightening, Kan extensions, presentable and stable $\infty$-categories as a symmetric monoidal world $\mathrm{Pr}^L$, $\infty$-topoi, and two applications that mark the frontier: condensed mathematics and the univalent interpretation of type theory. Afterwards the reader can follow the introductions of papers in each.

## Reader arrives knowing
- The definition of quasi-categories, limits, colimits, adjunctions and the $\infty$-category of spectra (S12).
- Kan extensions, monads, ends and presentable 1-categories (R-CT-01).
- Sheaves on a site and sheaf cohomology (S01, with R-CT-01 beat 7).
- The Cantor set as a profinite set and compact Hausdorff spaces (T04.03; cast `cantor-set`).

## Narrative arc
- Hook: a sheaf of sets on a space has a gluing condition with equalities; a sheaf of spaces has it with homotopies. What replaces a category of sheaves, and what logic lives inside it?
- Turn: the Grothendieck construction becomes straightening: functors into $\infty$-categories are the same as fibrations. Presentable $\infty$-categories are the ones with a small generating set, and they assemble into a symmetric monoidal $\infty$-category. $\infty$-topoi are the presentable $\infty$-categories with descent. COMPLETE homotopy theory by sheaves.
- Payoff: condensed mathematics as sheaves of anima on profinite sets, and a univalent universe in every $\infty$-topos: the reason why type theory has models in homotopy theory.

## Beats
1. [NEW] Straightening and unstraightening: cocartesian fibrations over an $\infty$-category correspond to functors into $\mathrm{Cat}_\infty$ (statement, L2; Lurie); the Grothendieck construction as its 1-categorical shadow, from R-CT-01. Use: presheaves and the $\infty$-categorical Yoneda lemma (L3 as a statement, L2 proof idea).
2. [MOVE:CHARACTERIZE] Kan extensions and adjoints in $\infty$-categories: pointwise formulas with $\infty$-categorical colimits; the adjoint functor theorem for presentable $\infty$-categories (L2). Presentable $\infty$-categories as localizations of presheaf categories; $\mathrm{Pr}^L$ and the Lurie tensor product, dualizable objects of $\mathrm{Pr}^L_{\mathrm{st}}$ (statements, L2). Kernel: a presentable $\infty$-category is a left-exact-or-accessible localization of presheaves.
3. [MOVE:LOCALIZE] Localizations and descent: Bousfield localization at a set of maps; sheaves for a Grothendieck topology as a localization of presheaves; hypercompletion and the difference between Cech descent and hyperdescent (L2).
4. [NEW] $\infty$-topoi: Giraud-style definition (presentable, colimits universal, groupoid objects effective, statements L2); the $\infty$-topos of spaces; $\mathrm{Sh}(X)$ of a topological space, and geometric morphisms as adjunctions with left exact left adjoint; the classifying $\infty$-topos of a group; truncated objects and Postnikov towers inside an $\infty$-topos. Tie to S01: sheaf cohomology is mapping into Eilenberg-MacLane objects.
5. [MOVE:ENCODE] Condensed mathematics: condensed sets and anima as sheaves on the site of profinite (extremally disconnected) sets with finite jointly surjective covers; compactly generated spaces embed fully faithfully; condensed abelian groups form an abelian category with exact products, compact projective generators and a closed tensor product (statements, L2); the aim to treat analysis as algebra over a more flexible category. The reader sees where the Cantor set sits and why nonexamples fail.
6. [MOVE:TRANSLATE] Higher algebra in $\mathrm{Pr}^L$: monoidal $\infty$-categories, $E_k$-algebras and their module categories; Morita theory for $E_1$-algebras (L2); dualizable presentable categories and continuous K-theory (Efimov, statements, L1), the setting of localizing invariants in D-KT.
7. [MOVE:TRANSLATE] Type theory and homotopy theory (L1): Martin-Lof identity types are paths, univalence as the statement that equivalent types are equal; Voevodsky's simplicial-set model (Kapulkin-Lumsdaine), cubical models, and Shulman's theorem that every $\infty$-topos has strict univalent universes. What follows: internal language of an $\infty$-topos and synthetic homotopy theory. Frontier level only; the proofs are not in the ladder.

## Problems
**P1** [wield · explain · tags: TRANSLATE] @beat-1 — Explain why functors $BG\to\mathcal{S}$ from the one-object groupoid of a discrete group $G$ to spaces are spaces with $G$-action, with the corresponding fibration over $BG$ having fiber $X$, and that the colimit of the functor is the homotopy orbit space $X_{hG}$. *Why:* the case where straightening reproduces the Borel construction.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that a presentable $\infty$-category with a set of compact projective generators is a category of presheaves on their full subcategory with finite coproducts (sifted-colimit completion), and give an example. *Why:* the algebraic template from which the stable case (modules over a ring spectrum) comes.
**P3** [wield · compute · tags: LOCALIZE] @beat-3 — Cover the circle by two open arcs $U,V$ whose intersection is two disjoint arcs. By descent, show the global sections of the constant sheaf of spaces with value $A$ are $A\times_{A\times A}A\simeq\operatorname{Map}(S^1,A)$, the free loop space. *Why:* descent computing a familiar space.
**P4** [wield · explain · tags: COMPLETE] @beat-4 — Explain why, in the hypercomplete $\infty$-topos $\mathrm{Sh}(X)$ of a reasonable space $X$, the space of global sections of the sheaf $K(A,n)$ has $\pi_0$ equal to $H^n(X;A)$, citing the representability theorem of S11. *Why:* cohomology as mapping spaces in a topos.
**P5** [wield · explain · tags: ENCODE] @beat-5 — Write the condensed set associated to $[0,1]$ and to the Cantor set and describe the underlying sets of $S$-points for $S$ profinite; say why the condensed structure remembers more than the underlying set. *Why:* the reader sees "points of a space tested on profinite sets".
**P6** [probe · critique · tags: TRANSLATE] @beat-7 — A student claims that univalence is incompatible with classical set theory. Say what is true (the models exist in classical set-theoretic mathematics), and what changes about the logic. *Why:* separates a foundational slogan from a theorem.

## Leaves the reader with
- Terms: straightening; presentable $\infty$-category; $\mathrm{Pr}^L$; $\infty$-topos; descent; hypercompletion; condensed set; internal language; univalent universe; dualizable category.
- Results: straightening (statement). Presentable $\infty$-categories as localizations of presheaves. Giraud characterization (statement). Cohomology as maps into Eilenberg-MacLane objects of a topos.
- Moves: ENCODE profinite sets as test objects; COMPLETE as sheafification.

## Removal test
Without it, D-CT lacks the language of current research on $\infty$-topoi, condensed mathematics and univalent foundations; D-AG and D-KT lose their route to derived and condensed methods.

## Builder notes
Lurie's HTT is a reference, not a text; follow Cisinski or Riehl-Verity for the main line and keep the proofs at the level of ideas. Beats 5 and 7 are survey level; cite the lecture notes and the abstracts. Check the live status of the Clausen-Scholze notes and of Lurie's current online versions at build time. Pitfall: sizes and universes for $\mathrm{Pr}^L$; state them once.

---

---
id: D-GT
title: 'Geometric topology'
arxiv: math.GT
msc: ['57', '20F34', '53D10']
ladder: [S19, S18, S06, S07, S17, R-GT-01, R-GT-02, R-GT-03, R-GT-04, F1, F2]
optional: [S11, S35]
hours: 262
as_of: '2026-12'
---
# D-GT Geometric topology

## Scope
Geometric topology studies manifolds, especially in dimensions two, three and four, and the objects drawn in them: knots, links, surfaces, contact structures and the groups of symmetries. Dimension two is classified. Dimension three is organized by Thurston's geometrization, which says every closed 3-manifold is cut into pieces carrying one of eight geometries, hyperbolic being the generic one. Dimension four is the hard case: smooth and topological manifolds part ways, and the main tools come from mathematical physics (gauge theory) and from symplectic geometry (Floer theory). Knots are the bridge: a knot determines a 3-manifold by surgery and a 4-manifold by a handle, and invariants of knots feed invariants of both.

The main subfields are: knot theory and its homologies; 3-manifolds and their groups; four-manifolds; Floer theories; mapping class groups and Teichmuller theory; contact and low-dimensional symplectic topology. Neighboring destinations are D-GR (groups: cube complexes and lattices are the algebraic side of hyperbolic 3-manifolds), D-SG (symplectic and contact geometry in higher dimension), D-AT (algebraic topology and the homotopy theory behind high-dimensional manifold theory, which this ladder does not cover), D-DG (Ricci flow and geometric analysis) and D-MP (topological field theories).

## The ladder
Trunk prerequisites for a reader skipping ahead: T07.08 to T07.12, T08.01 to T08.08.

1. S19 Geometric group theory (20 h): quasi-isometry, hyperbolic groups, trees, the language for fundamental groups of 3-manifolds.
2. S18 Three-manifolds and hyperbolic geometry (22 h): Heegaard splittings, surgery, geometrization, Jones polynomial by skein relations.
3. S06 Characteristic classes and K-theory (22 h): Pontryagin and Euler classes, index theorem statement, needed for Rokhlin and the Seiberg-Witten index.
4. S07 Elliptic operators on manifolds and Hodge theory (22 h): Fredholm theory and Dirac operators, which gauge theory runs on. (The canopy skeleton does not list D-GT as a user of S07; it should.)
5. S17 Symplectic topology: foundations (22 h): Lagrangians and pseudoholomorphic curves, the language of Floer theory.
6. R-GT-01 Surfaces, mapping class groups and Teichmuller theory (22 h): the groups of surface symmetries; open books and fibered manifolds.
7. R-GT-02 Knot and link homologies, concordance and algorithms (22 h): Khovanov and knot Floer homology; slice obstructions.
8. R-GT-03 Four-manifolds and gauge theory (26 h): Kirby calculus, Donaldson, Seiberg-Witten, exotic structures.
9. R-GT-04 Floer homology and contact three-manifolds (24 h): Heegaard Floer, bordered Floer, contact structures.
10. F1 Frontier map (20 h) and F2 Apprenticeship (40 h).

Optional: S11 Homotopy theory (for high-dimensional manifold theory, surgery theory and exotic spheres), S35 Quantum field theory for mathematicians (for Chern-Simons theory and the physics origin of Floer theories).

## Frontier seed
Every item below was checked against an opened arXiv page unless marked.

### Landmark results
- **Virtual Haken conjecture.** Every closed hyperbolic 3-manifold has a finite cover containing an embedded incompressible surface, and in fact a finite cover that fibers over the circle. Agol, with Groves and Manning, 2012, arXiv:1204.2810, built on Wise's work on cube complexes (see D-GR).
- **Surface subgroups.** Every closed hyperbolic 3-manifold contains an immersed essential closed surface with fundamental group injecting. Kahn and Markovic, 2009, arXiv:0910.5501 (title: Immersing almost geodesic surfaces in a closed hyperbolic three manifold).
- **Khovanov homology detects the unknot.** Kronheimer and Mrowka, 2010, arXiv:1005.4346.
- **The triangulation conjecture fails in high dimensions.** Manolescu, 2013, arXiv:1303.2354, using Pin(2)-equivariant Seiberg-Witten Floer homology.
- **The Conway knot is not slice.** Piccirillo, 2018, arXiv:1808.02923; answers a question open since the 1970s.
- **The homology cobordism group has an infinite-rank summand.** Dai, Hom, Stoffregen and Truong, 2018, arXiv:1810.06145.
- **Bordered Floer homology by immersed curves.** Hanselman, Rasmussen and Watson, 2016, arXiv:1604.03466.
- **Exotic diffeomorphisms.** Kronheimer and Mrowka, arXiv:2001.08771: a Dehn twist on the sum of two K3 surfaces is topologically but not smoothly isotopic to the identity.
- **Khovanov homology and exotic four-manifolds.** Ren and Willis, arXiv:2402.10452 (2024), distinguish an exotic pair of knot traces with the skein lasagna module; Nahm, arXiv:2510.10809 (2025), gives a simpler Khovanov argument and shows exotic Mazur manifolds exist without gauge theory.
- **Unknotting number is not additive.** Brittenham and Hermiller, arXiv:2506.24088 (2025), answering question 1.69(B) of Kirby's problem list negatively. (An Annals page for it appeared in search results; publication status not checked.)
- **Ricci flow and diffeomorphism groups.** Bamler and Kleiner, arXiv:1712.06197 (title verified): the generalized Smale conjecture for 3-manifolds; and arXiv:1909.08710 on contractibility of spaces of metrics. [Statements from memory; confirm against the abstracts.]
- **Reidemeister moves.** Lackenby, arXiv:1302.0180: an unknot diagram with $c$ crossings is simplified by at most $(236c)^{11}$ moves.

### Active programs and open problems
Stated as open as of the dates of the sources cited; F1 must recheck. [From the standard Kirby problem list and surveys; not rechecked line by line.]
- Does a second smooth structure on $S^4$ exist (the smooth four-dimensional Poincare conjecture)? The 11/8 conjecture for spin four-manifolds (Furuta proved 10/8).
- The slice-ribbon conjecture; which concordance invariants are complete?
- Does the Jones polynomial detect the unknot? (Khovanov homology does.)
- Understand the homology cobordism group and the topological-versus-smooth gap in dimension four through Floer theory (survey: Savk, arXiv:2209.10735).
- Four-manifold programme of Manolescu: study 4-manifolds through knots on their boundaries, using Heegaard Floer theory and skein lasagna modules (arXiv:2601.05425).
- Moduli space dynamics: orbit closures and counting on moduli spaces (Eskin-Mirzakhani, arXiv:1302.3320; survey by Wright, arXiv:1905.01753).
- Linearity and residual properties of mapping class groups; Gromov's surface subgroup question for hyperbolic groups (D-GR).
- Knot Floer and Khovanov complexity: polynomial-time unknot recognition.

### On-ramps
- Manolescu, From knots to four-manifolds, arXiv:2601.05425 (survey, 2026).
- Savk, A survey of the homology cobordism group, arXiv:2209.10735.
- Ozsvath, Stipsicz and Szabo, Grid Homology for Knots and Links, AMS 2015.
- Gompf and Stipsicz, 4-Manifolds and Kirby Calculus, AMS 1999; Kirby, Problems in low-dimensional topology.
- Farb and Margalit, A Primer on Mapping Class Groups, Princeton 2012.
- Kronheimer and Mrowka, Monopoles and Three-Manifolds, Cambridge 2007.
- Manolescu is a plenary speaker at ICM 2026 (Simons Foundation announcement, July 2025); whether 2601.05425 is his proceedings article was not verified.

### Where the field talks
arXiv math.GT (and math.SG, math.GR for cross-lists); journals Geometry and Topology, Algebraic and Geometric Topology, Journal of Topology, Inventiones, Annals; the Kirby problem list; conferences: Georgia Topology Conference, Gokova Geometry-Topology, Cascade and Floer seminars, the Simons Collaboration on New Structures in Low-Dimensional Topology, ICM 2026 sections.

## F1 Frontier map: instructions for this field
Refresh the 24-month math.GT listing and the cross-lists to math.SG and math.GR. Cover at least these threads: (1) four-manifold exotica via Khovanov homology and lasagna modules; (2) Floer theory and homology cobordism, including involutive and equivariant versions; (3) concordance and slice problems after Piccirillo; (4) knots: unknotting number, complexity, and detection results; (5) 3-manifolds: cubulation, virtual properties, Ricci flow results; (6) mapping class groups, Teichmuller dynamics and big mapping class groups; (7) contact topology and Reeb dynamics. For each, open the newest paper that closes or extends a seed item and state whether the seed still stands. Check ICM 2026 proceedings in the topology section. Check for corrections or retractions on every gauge-theoretic and Floer-theoretic claim.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (to be refreshed):
1. Piccirillo, The Conway knot is not slice (arXiv:1808.02923). Reproduce the trace argument, compute the Rasmussen invariant of the replacement knot by a program.
2. Nahm, Khovanov homology can distinguish exotic Mazur manifolds (arXiv:2510.10809). Reproduce the key distinction on the smallest example.
3. Dai, Hom, Stoffregen and Truong (arXiv:1810.06145). Reproduce the algebraic involutive package on one family.
4. Lackenby, A polynomial upper bound on Reidemeister moves (arXiv:1302.0180); long, for a reader with a strong 3-manifold background.

Starter exercises:
- Find, by computer, knots whose knot traces coincide with those of knots with different Rasmussen invariants (known method; search is original in small crossing ranges). Probably known for small crossing numbers; search tables first.
- For a family of torus knots, compute the first few groups of Khovanov homology and compare with the $\tau$ invariant from knot Floer homology.
- Compute the mapping class group action on $H_1$ for the monodromy of small fibered knots and look for a pattern in the stretch factors.
- Work out which Seiberg-Witten calculations in the K3 case extend to a new family of elliptic surfaces. Probably known.
- State a version of unknotting number additivity for a restricted family and decide it by computation. May be open.

## Honest notes
The ladder reaches the language of papers in knot homologies, four-manifolds and Floer theory but not full proofs of transversality and gluing, which fill books. High-dimensional manifold theory (surgery theory, exotic spheres, h-cobordism) is not covered and needs S11 and more. Dimension three beyond S18 (JSJ in depth, the proof of geometrization by Ricci flow) is not covered; D-DG carries Ricci flow. The field rungs differ from the skeleton's list in one respect: the "hyperbolic three-manifolds after geometrization" topic is placed in D-GR as R-GR-02 and contact topology is joined to Floer theory in R-GT-04 because the two meet in the invariants. S07 was added. Not verified: the Annals publication status of Brittenham-Hermiller, the exact statements in the Bamler-Kleiner abstracts, and whether 2601.05425 is an ICM proceedings paper. Journal references were mostly not listed on arXiv pages and are omitted.

---

---
id: R-GT-01
title: 'Surfaces, mapping class groups and Teichmuller theory'
kind: field
hours: 22
requires: [S19, S18, T07.05, T08.07]
destinations: [D-GT, D-GR]
moves_used: [SYMMETRIZE, DEFORM, LINEARIZE, COMPACTIFY, TRANSLATE, GLUE]
cast: [torus, hyperbolic-plane, matrices-2x2, figure-eight]
sources: ['Farb and Margalit, A Primer on Mapping Class Groups, Princeton University Press, 2012', 'Fathi, Laudenbach and Poenaru, Thurston''s Work on Surfaces, Princeton University Press, 2012', 'Hubbard, Teichmuller Theory and Applications to Geometry, Topology and Dynamics, vol. 1, Matrix Editions, 2006', 'Wright, A tour through Mirzakhani''s work on moduli spaces of Riemann surfaces, arXiv:1905.01753']
---
# R-GT-01 Surfaces, mapping class groups and Teichmuller theory

## Purpose
Every 3-manifold is glued from surfaces and every fibered 3-manifold, open book and Lefschetz fibration is a surface plus a symmetry. The reader learns to work with the group of symmetries of a surface, the space of hyperbolic structures it acts on, and the curve complex that coarsens that action. Afterwards the reader can read papers on fibered knots, Heegaard splittings, big mapping class groups and Teichmuller dynamics.

## Reader arrives knowing
- Hyperbolic structures on closed surfaces, Gauss-Bonnet, the hyperbolic plane and its isometries (T07.05, T08.07, `hyperbolic-plane`).
- Cayley graphs, quasi-isometry, hyperbolic groups, groups acting on trees (S19).
- Heegaard splittings, mapping tori, hyperbolic structures on 3-manifolds, Mostow rigidity (S18).
- The fundamental group of a surface and van Kampen (T07.08).

## Narrative arc
- Hook: the torus has symmetry group $SL_2(\mathbb{Z})$, and a matrix is elliptic, parabolic or hyperbolic according to its trace. Does a genus-2 surface have a trichotomy of its own?
- Turn: Thurston's classification: every symmetry is periodic, reducible or pseudo-Anosov. The torus case is the template; the general case needs a space on which the group acts.
- Payoff: the mapping torus of a pseudo-Anosov map is hyperbolic, so dynamics of a surface map is geometry of a 3-manifold.
- Cliffhanger: the quotient of Teichmuller space by the group is the moduli space of curves; counting closed geodesics on it is a problem about ergodic theory of flows on moduli space.

## Beats
1. [NEW] (L3) Simple closed curves and geometric intersection number; the bigon criterion; the Alexander method (a symmetry is determined by its action on a finite set of curves). Kernel: a bigon between two curves can be removed by an isotopy that lowers intersection.
2. [NEW] (L2) The mapping class group $\operatorname{Mod}(S)$: Dehn twists, braid and lantern relations, the Dehn-Lickorish generation theorem, the Birman exact sequence and point pushing. Kernel: cut along a curve and induct on complexity. The Dehn-Nielsen-Baer theorem, $\operatorname{Mod}(S)\cong\operatorname{Out}(\pi_1 S)$, stated, with the idea via boundary at infinity.
3. [MOVE:LINEARIZE] The torus first: $\operatorname{Mod}(T^2)=SL_2(\mathbb{Z})$ (cast `matrices-2x2`) acts on the line of slopes; the three types of matrices. Then the Nielsen-Thurston classification (L2: statement, idea through the measured-foliation boundary of Teichmuller space). Kernel: a hyperbolic matrix has two invariant foliations stretched and shrunk.
4. [MOVE:DEFORM] Teichmuller space as marked hyperbolic metrics up to isotopy; Fenchel-Nielsen coordinates giving a cell of dimension $6g-6$; the Teichmuller metric through quadratic differentials (L2); the Weil-Petersson metric (L1). Mod acts properly discontinuously.
5. [MOVE:SYMMETRIZE] Mod acts on the curve complex; Masur-Minsky: it is Gromov hyperbolic (L1: statement), pseudo-Anosovs are exactly the loxodromic elements. Contrast with Mod being neither hyperbolic nor a lattice; Harer's virtual cohomological dimension; Ivanov's theorem that Aut of the curve complex is Mod (L1).
6. [MOVE:GLUE] Mapping tori and open books: Thurston's theorem that the mapping torus of $f$ is hyperbolic exactly when $f$ is pseudo-Anosov (statement; proof idea via double limit theorem is L1). Thurston norm and fibered faces (L2). Open book decompositions from a surface and a monodromy (needed in R-GT-04). Dehn twist factorizations and Lefschetz fibrations (L1).
7. [MOVE:COMPACTIFY] The moduli space and its dynamics: Mirzakhani's count of simple closed geodesics, growth like $L^{6g-6}$; the $SL_2(\mathbb{R})$ action on strata of abelian differentials and the Eskin-Mirzakhani-Mohammadi orbit-closure theorem (L1: statements only). Big mapping class groups of infinite-type surfaces (L1).

## Problems
**P1** [discover · compute · tags: SYMMETRIZE, LINEARIZE] @beat-3 — Classify the elements of $SL_2(\mathbb{Z})$ of trace $0$, $\pm1$, $\pm2$ and $>2$ by how they act on the torus; find the invariant foliations of $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and the stretch factor. *Why:* creates the three-way classification before the general theorem.
**P2** [forge · prove · tags: DEFORM] @beat-1 — Prove that two transverse simple closed curves on a surface that form no bigon realize their geometric intersection number. *Why:* the core lemma behind every curve argument in the field.
**P3** [wield · prove · tags: SYMMETRIZE] @beat-2 — Show that the twist about a nonseparating curve has infinite order and that twists about disjoint curves commute; derive the braid relation for twists about curves meeting once. *Why:* the relations are the language of every later factorization.
**P4** [wield · compute · tags: COMPUTE, GLUE] @beat-6 — Write the monodromy of the trefoil's fibration as a product of two twists on a once-punctured torus and compute its action on $H_1$. *Why:* connects `figure-eight` to fibered knots and prepares open books.
**P5** [probe · counterexample · tags: SYMMETRIZE] @beat-5 — Show that $\operatorname{Mod}(S)$ is not hyperbolic for genus at least 2 by finding a copy of $\mathbb{Z}^{3g-3}$ inside it. *Why:* marks where the analogy with the hyperbolic plane fails.
**P6** [connect · explain · tags: TRANSLATE] @beat-4 — Count parameters for Fenchel-Nielsen coordinates on a closed genus-$g$ surface and match with the dimension of the space of quadratic differentials. *Why:* ties hyperbolic structures to complex structures.
**P7** [probe · critique · tags: COMPACTIFY] @beat-7 — A claimed proof of Mirzakhani's count treats Mod-orbits of curves as lattice points in $\mathbb{R}^{6g-6}$ of a fixed norm. Say which structure is missing and what the actual counting measure is. *Why:* separates the geometric statement from its ergodic proof.

## Leaves the reader with
- Terms: geometric intersection number, Dehn twist, Mod, pseudo-Anosov, measured foliation, Teichmuller space, curve complex, moduli space, open book.
- Results: Dehn-Lickorish generation; Dehn-Nielsen-Baer; Nielsen-Thurston classification; the curve complex is hyperbolic (statement); mapping tori are hyperbolic exactly for pseudo-Anosov maps (statement).

## Removal test
Without it D-GT loses mapping-class-group and Teichmuller papers, open books (contact topology) and Lefschetz fibrations, and D-GR loses the main non-linear-group example beside lattices.

## Builder notes
Follow Farb-Margalit for beats 1 to 5, Fathi-Laudenbach-Poenaru for the foliation picture, Wright for beat 7. Pitfall: pseudo-Anosov means two transverse measured foliations with stretch factor, not just infinite order. Check current statements for the Masur-Minsky theorem and for what is known about residual finiteness and linearity of Mod (linearity is open in genus at least 3 at the time of writing; verify).

---

---
id: R-GT-02
title: 'Knot and link homologies, concordance and algorithms'
kind: field
hours: 22
requires: [S18, T07.11]
destinations: [D-GT]
moves_used: [OBSTRUCT, ENCODE, DEFORM, COMPUTE, TRANSLATE, DUALIZE]
cast: [figure-eight, three-sphere, circle]
sources: ['Bar-Natan, On Khovanov''s categorification of the Jones polynomial, Algebraic and Geometric Topology 2 (2002)', 'Rasmussen, Khovanov homology and the slice genus, Inventiones Mathematicae 182 (2010)', 'Ozsvath, Stipsicz and Szabo, Grid Homology for Knots and Links, AMS Mathematical Surveys and Monographs 208, 2015', 'Piccirillo, The Conway knot is not slice, arXiv:1808.02923', 'Kronheimer and Mrowka, Khovanov homology is an unknot-detector, arXiv:1005.4346', 'Manolescu, From knots to four-manifolds, arXiv:2601.05425']
---
# R-GT-02 Knot and link homologies, concordance and algorithms

## Purpose
The reader learns to compute Khovanov homology of small knots by hand, to extract from it the Rasmussen invariant, to read the definition and main properties of knot Floer homology, and to use both as obstructions to a knot bounding a disc or surface in the 4-ball. This opens the knot-theory half of current geometric topology.

## Reader arrives knowing
- Knot diagrams, Reidemeister moves, Seifert surfaces and genus, the Alexander and Jones polynomials by skein relations (S18).
- Chain complexes, homology, long exact sequences, mapping cones (T07.10, T07.11).
- The complement of a knot, Dehn surgery (S18).
- Knot group of the trefoil (T07.08, `figure-eight`).

## Narrative arc
- Hook: the Jones polynomial is a Laurent polynomial; Khovanov showed it is the shadow of a homology theory, and the homology is strictly stronger.
- Turn: a deformation of the differential (Lee, Rasmussen) turns the homology into a bound for the minimal genus of a surface in the 4-ball, and gives a proof of the Milnor conjecture on torus knots without gauge theory.
- Payoff: Piccirillo showed the Conway knot, which had resisted all classical obstructions since 1970, is not slice, by one trick of replacing a knot with another having the same trace and then applying Rasmussen's invariant.
- Cliffhanger: Khovanov homology detects the unknot; does the Jones polynomial?

## Beats
1. [MOVE:ENCODE] The cube of resolutions of a diagram and Bar-Natan's formalism; Khovanov homology as homology of a chain complex of graded vector spaces, with the Jones polynomial as graded Euler characteristic. Kernel: invariance under each Reidemeister move is a chain homotopy equivalence that cancels a contractible summand. Prove invariance under one move (L3), cite the others (L2).
2. [MOVE:COMPUTE] Computation: unknot, Hopf link, trefoil and its mirror, figure-eight knot (cast `figure-eight`); the skein exact triangle (L2); behavior under mirror image through duality (MOVE:DUALIZE). Use a program for 8-crossing knots; understand why programs are needed.
3. [MOVE:DEFORM] Lee's deformation, the spectral sequence, and the Rasmussen invariant $s$. Kernel: a cobordism between knots induces a filtered map that is an isomorphism on the deformed homology, so $|s(K)|\le 2g_4(K)$. The Milnor conjecture for $T_{p,q}$ as an application (L3).
4. [NEW] Concordance: slice and ribbon knots, the concordance group, classical obstructions (Fox-Milnor, signatures), and the knot trace trick. Piccirillo's argument for the Conway knot (L2): find a second knot with the same 0-trace, show it has $s\ne0$.
5. [NEW] Knot Floer homology (L2): Heegaard diagrams for knots as pairs of Lagrangian tori in a symmetric product; the combinatorial version by grid diagrams, built and computed for the trefoil; the Alexander polynomial as Euler characteristic; detection of genus, and of fiberedness; the concordance invariant $\tau$ (statements). Kernel: a grid diagram turns holomorphic discs into empty rectangles.
6. [MOVE:TRANSLATE] Relations between theories (L1): the spectral sequence from reduced Khovanov homology of a link to the Floer homology of the branched double cover; Kronheimer-Mrowka's instanton version giving detection of the unknot; stable-homotopy refinements; the skein lasagna module of Morrison-Walker-Wedrich and its use by Ren and Willis for four-manifolds.
7. [NEW] Algorithms and complexity (L2): unknot recognition is in NP; Lackenby's polynomial bound on Reidemeister moves between an unknot diagram and the trivial one; normal surfaces and Haken's algorithm as background; why knot homologies are exponential in crossings, and Bar-Natan's local algorithm.

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-2 — Compute the Khovanov homology of the right-handed trefoil from the cube of resolutions, and recover its Jones polynomial. *Why:* the first full computation, done once by hand.
**P2** [forge · prove · tags: OBSTRUCT, ENCODE] @beat-1 — Prove invariance of the Khovanov complex under the first Reidemeister move. *Why:* shows the mechanism behind every invariance proof.
**P3** [wield · prove · tags: OBSTRUCT] @beat-3 — Using $|s|\le 2g_4$, show $g_4(T_{2,2k+1})=k$. *Why:* the simplest case of the Milnor conjecture, using no gauge theory.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Using that the Conway knot has Alexander polynomial $1$ and signature $0$, explain why the Fox-Milnor condition and the signature give no obstruction to its being slice. *Why:* explains why a new invariant was needed.
**P5** [forge · compute · tags: COMPUTE, ENCODE] @beat-5 — Write a grid diagram for the trefoil and enumerate empty rectangles to compute the hat version of knot Floer homology. *Why:* makes the Floer package computable.
**P6** [connect · explain · tags: DUALIZE] @beat-6 — Explain why the Euler characteristics of both Khovanov homology and knot Floer homology are polynomials known from S18, and why neither theory is determined by its Euler characteristic. *Why:* the common pattern of categorification.
**P7** [probe · conjecture · tags: DEFORM] @beat-3 — Find a pair of knots that Rasmussen's $s$ does not separate but Khovanov homology does, using a computer. *Why:* calibrates what each layer of the theory sees.

## Leaves the reader with
- Terms: Khovanov homology, Bar-Natan complex, Lee homology, Rasmussen invariant, slice genus, concordance, knot trace, knot Floer homology, grid diagram, $\tau$.
- Results: Khovanov homology categorifies the Jones polynomial; $|s|\le2g_4$; Milnor conjecture for torus knots; the Conway knot is not slice (with proof idea); Khovanov homology detects the unknot (statement).

## Removal test
D-GT loses all knot-homology literature and concordance; the F2 candidates on slice obstructions and exotic phenomena become unreadable.

## Builder notes
Follow Bar-Natan for beats 1 and 2, Rasmussen for 3, Ozsvath-Stipsicz-Szabo for 5. Beat 6 is a map, no proofs. Verify the current state of the unknot-detection question for the Jones polynomial and of the complexity statements in beat 7 at build time.

---

---
id: R-GT-03
title: 'Four-manifolds and gauge theory'
kind: field
hours: 26
requires: [S06, S07, S18, T08.08, T07.12]
destinations: [D-GT]
moves_used: [OBSTRUCT, DEFORM, LINEARIZE, COMPACTIFY, SYMMETRIZE, CHARACTERIZE]
cast: [sphere, projective-plane, three-sphere, torus]
sources: ['Gompf and Stipsicz, 4-Manifolds and Kirby Calculus, AMS Graduate Studies in Mathematics 20, 1999', 'Donaldson and Kronheimer, The Geometry of Four-Manifolds, Oxford University Press, 1990', 'Morgan, The Seiberg-Witten Equations and Applications to the Topology of Smooth Four-Manifolds, Princeton University Press, 1996', 'Freedman and Quinn, Topology of 4-Manifolds, Princeton University Press, 1990', 'Manolescu, From knots to four-manifolds, arXiv:2601.05425']
---
# R-GT-03 Four-manifolds and gauge theory

## Purpose
Dimension four is the dimension where smooth and topological differ, where there are uncountably many smooth structures on $\mathbb{R}^4$, and where the open problem of a second smooth structure on $S^4$ remains. The reader learns to draw 4-manifolds, to state what topology alone decides, and to use the Seiberg-Witten equations as a working tool. This is the ground on which the exotic-manifold papers of 2020 to 2026 stand.

## Reader arrives knowing
- Characteristic classes, spin and spin$^c$ structures, the index theorem as a statement (S06).
- Fredholm operators, elliptic regularity, Dirac operators (S07).
- Poincare duality, intersection forms, signature (T07.12); connections and curvature (T08.08).
- Heegaard splittings and surgery on 3-manifolds (S18).

## Narrative arc
- Hook: the intersection form on $H_2$ of a closed simply connected 4-manifold is a unimodular lattice; Freedman proved that, almost, every such lattice occurs and determines the manifold up to homeomorphism.
- Turn: Donaldson showed smoothness constrains the lattice sharply (definite forms are diagonal), using a moduli space of instantons.
- Payoff: Seiberg and Witten replaced instantons by monopoles, which are compact and linearizable, and the complex surface K3 and many relatives were shown homeomorphic and not diffeomorphic.
- Cliffhanger: no smooth 4-manifold is known homeomorphic but not diffeomorphic to $S^4$, and the 11/8 conjecture on spin manifolds is open.

## Beats
1. [NEW] (L3) Handles and Kirby diagrams: a 4-manifold as 0-, 1-, 2-handles plus a boundary-gluing; framed links in $S^3$; blow-up and slides; diagrams for $\mathbb{CP}^2$, $S^2\times S^2$, knot traces; closed 4-manifolds without 3- and 4-handle details.
2. [MOVE:CHARACTERIZE] Intersection forms (L3): unimodular, even or odd, signature; Whitehead, Milnor: the form classifies simply connected 4-manifolds up to homotopy. Rokhlin's theorem (L2: proof by spin cobordism using S06). Freedman's classification statement (L2): form plus Kirby-Siebenmann invariant; consequences, including exotic $\mathbb{R}^4$ when combined with Donaldson.
3. [MOVE:DEFORM] Donaldson's theorem (L2, proof idea): anti-self-dual connections on an $SU(2)$-bundle over a definite manifold; the moduli space is a manifold of dimension $5$ with a cone on $\mathbb{CP}^2$-type singularities; cobordism between boundaries forces the form to be diagonal. State what compactness (Uhlenbeck) and transversality require.
4. [MOVE:LINEARIZE] The Seiberg-Witten equations (L3 for setup, L2 for analysis): a spin$^c$ structure, a connection $A$ and a spinor $\phi$ satisfying $D_A\phi=0$ and $F_A^+=q(\phi)$. Kernel: the Weitzenbock formula bounds $\phi$ by the scalar curvature, hence compactness (COMPACTIFY). Index of the linearization from S07; the invariant when $b_2^+>1$.
5. [MOVE:OBSTRUCT] Consequences (L2): vanishing for positive scalar curvature; Taubes's nonvanishing for symplectic manifolds; the adjunction inequality and the Thom conjecture; minimal genus; K3 as the basic example; knot surgery (Fintushel-Stern) producing infinite families of smooth structures (L1).
6. [NEW] Beyond numerical invariants (L1 to L2): the Bauer-Furuta stable homotopy refinement, the Pin(2)-equivariant structure, Furuta's 10/8 theorem for spin manifolds and the 11/8 conjecture; Manolescu's Pin(2)-equivariant Floer homology and the disproof of the high-dimensional triangulation conjecture (arXiv:1303.2354), obtained from non-splitting of the Rokhlin homomorphism.
7. [NEW] Diffeomorphisms and surfaces (L1): Ruberman and Kronheimer-Mrowka (arXiv:2001.08771) on diffeomorphisms of 4-manifolds topologically but not smoothly isotopic to the identity; exotic surfaces in the 4-ball; the 2024 to 2026 results of Ren-Willis (arXiv:2402.10452) and Nahm (arXiv:2510.10809) distinguishing exotic pairs with Khovanov homology, without analysis.

## Problems
**P1** [discover · construct · tags: OBSTRUCT] @beat-1 — Draw a Kirby diagram of $\mathbb{CP}^2\#\overline{\mathbb{CP}^2}$ and compute its intersection form; find a slide that shows it is diffeomorphic to the other $S^2$-bundle over $S^2$ with odd form. *Why:* the first handle-calculus calculation, with a surprise.
**P2** [wield · prove · tags: SYMMETRIZE] @beat-2 — Using only algebra, show an even unimodular indefinite form is a sum of copies of $H$ and $E_8$, and deduce the Rokhlin-compatible signatures. *Why:* the algebraic input to Rokhlin and Freedman.
**P3** [forge · prove · tags: COMPACTIFY] @beat-4 — Prove the a priori bound on $|\phi|$ from the Weitzenbock formula. *Why:* the single estimate that makes the theory work.
**P4** [wield · compute · tags: LINEARIZE] @beat-4 — Compute the expected dimension of the Seiberg-Witten moduli space on a complex surface in terms of $c_1^2$ and the signature. *Why:* ties S06 and S07 to the new invariant.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Show that $S^2\times S^2$ has vanishing Seiberg-Witten invariants and say which hypothesis of the adjunction inequality fails. *Why:* shows the invariant needs $b_2^+>1$.
**P6** [connect · explain · tags: DEFORM] @beat-3 — Compare the Donaldson and Seiberg-Witten moduli spaces: compactness, dimension, singularities. *Why:* shows what the replacement bought.
**P7** [probe · critique · tags: OBSTRUCT] @beat-2 — A student claims Freedman plus Donaldson give an exotic $S^4$. Find the error. *Why:* separates open problems from proven ones.

## Leaves the reader with
- Terms: handle decomposition, Kirby diagram, intersection form, Kirby-Siebenmann invariant, instanton, spin$^c$ structure, Seiberg-Witten invariant, adjunction inequality, exotic structure.
- Results: Rokhlin; Freedman classification (statement); Donaldson's diagonalizability; compactness of the SW moduli space; Thom conjecture; 10/8 (statement).

## Removal test
D-GT loses four-manifolds and Floer theory; D-SG and D-DG lose the gauge-theoretic toolkit that the cited rungs lack.

## Builder notes
Follow Gompf-Stipsicz for beat 1, Donaldson-Kronheimer for beats 2 and 3, Morgan for beats 4 and 5. Beat 6 and 7 follow recent surveys and must be refreshed. Check that the Manolescu survey 2601.05425 is still the right entry.

---

---
id: R-GT-04
title: 'Floer homology and contact three-manifolds'
kind: field
hours: 24
requires: [R-GT-03, R-GT-02, S17]
destinations: [D-GT]
moves_used: [DEFORM, COMPACTIFY, OBSTRUCT, TRANSLATE, GLUE, COMPUTE]
cast: [three-sphere, torus, circle]
sources: ['Ozsvath and Szabo, Holomorphic disks and topological invariants for closed three-manifolds, arXiv:math/0101206 (Annals of Mathematics 159, 2004)', 'Kronheimer and Mrowka, Monopoles and Three-Manifolds, Cambridge University Press, 2007', 'Lipshitz, Ozsvath and Thurston, Bordered Heegaard Floer homology: invariance and pairing, arXiv:0810.0687', 'Hanselman, Rasmussen and Watson, Bordered Floer homology for manifolds with torus boundary via immersed curves, arXiv:1604.03466', 'Geiges, An Introduction to Contact Topology, Cambridge University Press, 2008', 'Hutchings, Taubes''s proof of the Weinstein conjecture in dimension three, arXiv:0906.2444']
---
# R-GT-04 Floer homology and contact three-manifolds

## Purpose
The reader learns what a Floer homology is and meets the three that organize three-dimensional topology: Heegaard, monopole and instanton. Then the reader learns bordered methods, which compute them by cutting along surfaces, and contact structures, which link 3-manifold topology to symplectic geometry and dynamics. After it the reader can read the frontier papers on homology cobordism, concordance and tight contact structures.

## Reader arrives knowing
- Seiberg-Witten equations, compactness, the moduli space (R-GT-03).
- Knot Floer homology and grid diagrams (R-GT-02).
- Symplectic manifolds, Lagrangian submanifolds, pseudoholomorphic curves and bubbling (S17).
- Morse homology and gradient flows (T08.02).
- Open books, mapping classes (R-GT-01).

## Narrative arc
- Hook: Morse homology counts flow lines of a function; a Floer homology counts flow lines of a function on an infinite-dimensional space, and the flow lines are solutions of a PDE.
- Turn: Ozsvath-Szabo's Heegaard Floer homology, built from holomorphic discs in a symmetric product, gives invariants of 3-manifolds with a combinatorial flavor, equivalent to monopole Floer homology.
- Payoff: bordered Floer homology and immersed curves reduce a 3-manifold with torus boundary to curves on a torus, and gluing is intersection of curves.
- Cliffhanger: contact structures on 3-manifolds come in two kinds, flexible and rigid; the rigid ones are detected by Floer theory.

## Beats
1. [MOVE:DEFORM] (L3 then L2) Morse homology of a closed manifold recast: critical points, flow lines, compactification by broken lines, $\partial^2=0$ by boundaries of 1-dimensional moduli spaces. Lagrangian intersection Floer homology (L2), with bubbling as the new obstruction. Kernel: $\partial^2$ counts the ends of a 1-manifold.
2. [NEW] Heegaard Floer homology (L2): Heegaard diagrams, tori in the symmetric product, $\widehat{HF}$ and the spin$^c$ decomposition; computations for $S^3$, lens spaces; the surgery exact triangle and the correction term $d$. Kernel: a surgery triangle is the long exact sequence of a cone of cobordism maps.
3. [MOVE:TRANSLATE] Monopole and instanton Floer homology (L1 to L2): equivalence $\widehat{HM}\cong\widehat{HF}$ (Kutluhan-Lee-Taubes; Colin-Ghiggini-Honda; Taubes); Pin(2) equivariance; instanton Floer homology; what each theory does best.
4. [MOVE:GLUE] Bordered Floer homology and immersed curves (L2): a 3-manifold with torus boundary gives a collection of curves in the punctured torus; the pairing theorem: $\widehat{HF}$ of a closed manifold is Lagrangian Floer homology of the two curves. Compute for knot complements and Dehn fillings of the trefoil.
5. [MOVE:OBSTRUCT] Homology cobordism and concordance via Floer theory (L1 to L2): the homology cobordism group, invariants $d$, involutive refinements; Dai-Hom-Stoffregen-Truong (arXiv:1810.06145): an infinite-rank summand; consequences for the Rokhlin homomorphism and Manolescu's disproof of the triangulation conjecture.
6. [NEW] Contact three-manifolds (L2): contact structures, Darboux, Legendrian and transverse knots with the Bennequin inequality; overtwisted structures and Eliashberg's classification as a homotopy statement (flexible); tight structures and convex surface theory (L2); Giroux correspondence between contact structures and open books (R-GT-01).
7. [MOVE:COMPACTIFY] Contact invariants and dynamics (L1): the Ozsvath-Szabo contact class in $\widehat{HF}$ and its vanishing on overtwisted structures; embedded contact homology and Taubes's proof of the Weinstein conjecture in dimension three (every Reeb vector field has a closed orbit); the Floer-theoretic meaning of tightness.

## Problems
**P1** [discover · compute · tags: COMPUTE] @beat-1 — Compute Morse homology of the height function on the torus and show the boundary map vanishes by counting flow lines. *Why:* the baseline for every Floer count.
**P2** [forge · prove · tags: OBSTRUCT] @beat-1 — Prove $\partial^2=0$ for Morse homology by identifying the ends of 1-dimensional moduli spaces. *Why:* the template for $\partial^2=0$ in all Floer theories.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — Compute $\widehat{HF}$ of a lens space from a genus-1 Heegaard diagram. *Why:* the first honest Floer computation.
**P4** [wield · compute · tags: GLUE] @beat-4 — Draw the immersed curve of the trefoil complement, fill along slopes $0$ and $+1$ and read off the rank of $\widehat{HF}$. *Why:* the immersed-curve calculus in a worked case.
**P5** [forge · prove · tags: OBSTRUCT] @beat-6 — Prove the Bennequin inequality for a Legendrian knot in the standard contact $\mathbb{R}^3$ via Thurston-Bennequin and rotation numbers, in the form given in Geiges. *Why:* the simplest constraint on contact topology.
**P6** [connect · explain · tags: TRANSLATE] @beat-3 — Compare three Floer homologies of $S^3$ and of a homology sphere by what they count and what they are known to agree on. *Why:* keeps the three theories separate.
**P7** [probe · conjecture · tags: OBSTRUCT] @beat-7 — State the Weinstein conjecture and explain why the 3-dimensional proof does not extend to higher dimensions. *Why:* a boundary of current knowledge.

## Leaves the reader with
- Terms: Floer homology, Heegaard diagram, correction term, immersed curve, bordered algebra, contact structure, Legendrian knot, overtwisted, tight, open book, Reeb vector field.
- Results: surgery exact triangle; pairing theorem (statement); $d$ and homology cobordism; Eliashberg's overtwisted classification (statement); Giroux correspondence (statement).

## Removal test
D-GT loses Floer theory, contact topology and the entry to the 3-manifold invariants literature; D-SG loses its 3-dimensional contact corner.

## Builder notes
Beats 2 and 4 must be tied to opened sources, not paraphrase. Keep the analysis in beat 1 to compactness and gluing statements; no full transversality. Check the status of Floer theory on higher-dimensional contact manifolds before describing the Weinstein conjecture.

---

---
id: D-DG
title: 'Differential geometry'
arxiv: math.DG
msc: ['53', '58']
ladder: [S07, S20, S06, R-DG-01, R-DG-02, R-DG-03, F1, F2]
optional: [S08, S21, S34, S09, S18]
hours: 200
as_of: '2026-12'
---
# D-DG Differential geometry

## Scope
Differential geometry studies the shape of smooth spaces through curvature and the equations that curvature satisfies. The reader leaves the trunk knowing geodesics, curvature, bundles and connections (T08.06 to T08.08). Research in the field takes four main directions.
- **Metric geometry of Riemannian manifolds**: which curvature bounds control topology, and what limits of manifolds look like.
- **Geometric flows**: Ricci flow and mean curvature flow, which deform a metric or a surface toward a nicer one and must be continued through singularities.
- **Minimal submanifolds and scalar curvature**: area-minimizing and min-max surfaces, and the way positive scalar curvature restricts topology and underlies the positive mass theorem and the study of black holes.
- **Special metrics and gauge theory**: Einstein and Kahler-Einstein metrics, special holonomy ($G_2$, Calabi-Yau), Yang-Mills connections, tied to algebraic geometry through K-stability.

The ladder follows the first three directions in depth. The fourth is reached through the optional Kahler rung S08 and is only met at F1 level; see the Honest notes. Neighbors: D-AP (the partial differential equations behind every flow), D-GT (geometrization, gauge theory in dimension four), D-SG (Kahler and symplectic geometry), D-MG (metric spaces with curvature bounds), D-MP (general relativity, string geometry), D-AG (K-stability).

## The ladder
Trunk units the reader needs if some were skipped: T08.01 to T08.08 (manifolds, forms, Lie groups, Riemannian metrics, curvature, bundles and Hodge theory), T09.05 and T09.07 and T09.08 (Laplace, Sobolev spaces, regularity), T07.12 (cohomology and duality).

1. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Fredholm theory and regularity on compact manifolds; needed by every analytic argument below.
2. **S20 Geometric analysis toolkit** (22 h). Maximum principles, Bishop-Gromov, minimal surfaces, first look at flows. The common toolbox of the three field rungs.
3. **S06 Characteristic classes and K-theory** (22 h). Index theorem and the topological input for scalar curvature obstructions.
4. **R-DG-01 Riemannian geometry II: comparison, convergence and collapse** (22 h). Toponogov, Gromov-Hausdorff, Cheeger-Gromov compactness, Cheeger-Colding. The language of limits.
5. **R-DG-02 Ricci flow and its singularities** (24 h). Hamilton, Perelman, singularity models, and the shape of Bamler's theory.
6. **R-DG-03 Minimal hypersurfaces, min-max and scalar curvature** (22 h). Schoen-Yau descent, positive mass, min-max, Allen-Cahn.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S08 Kahler geometry (for Kahler-Einstein, Calabi-Yau, special holonomy); S21 geometric measure theory (to make the regularity statements in R-DG-03 rigorous); S34 optimal transport and Ricci curvature bounds without smoothness; S09 and S18 for symmetric spaces, three-manifolds and geometrization.

## Frontier seed
All identifiers below were opened on the arXiv API in December 2026 (title, authors and year checked) unless marked.

### Landmark results
1. **Willmore conjecture** (Marques and Neves, 2012, Annals 2014). Among embedded tori in $\mathbb R^3$ the Willmore energy is minimized by the Clifford torus, proved by min-max over a family of surfaces. arXiv:1202.6036.
2. **Many minimal hypersurfaces** (Irie, Marques, Neves, 2017; Song, 2018). For generic metrics on closed manifolds of dimension 3 to 7, minimal hypersurfaces are dense; Song then proved every closed manifold of those dimensions contains infinitely many (Yau's conjecture). arXiv:1710.10752, arXiv:1806.08816.
3. **Kahler-Einstein metrics on Fano manifolds** (Chen, Donaldson, Sun, 2012 to 2013). K-stability implies existence of a Kahler-Einstein metric on a Fano manifold; the proof studies metrics with cone singularities along a divisor. arXiv:1211.4566, arXiv:1212.4714, arXiv:1302.0282. Algebraic completion of the moduli picture: Liu, Xu, Zhuang, arXiv:2102.09405 (this description of its content is from memory; the abstract was not re-read).
4. **Ricci flow and spaces of metrics** (Bamler and Kleiner, 2017 and 2019). The generalized Smale conjecture for three-manifolds of constant positive curvature, and contractibility results for spaces of metrics of positive scalar curvature on three-manifolds. arXiv:1712.06197, arXiv:1909.08710. Bamler's own structure theory of non-collapsed limits, arXiv:2009.03243, and entropy and heat-kernel bounds, arXiv:2008.07093.
5. **Stable minimal hypersurfaces in $\mathbb R^4$** (Chodosh and Li, 2021). A complete two-sided stable minimal hypersurface in $\mathbb R^4$ is flat. arXiv:2108.11462. Related: generalized soap bubbles and the topology of manifolds with positive scalar curvature, arXiv:2008.11888.
6. **Allen-Cahn and minimal surfaces in three-manifolds** (Chodosh and Mantoulidis, 2018). Index, multiplicity and curvature estimates for the limits of phase-transition solutions. arXiv:1803.02716.
7. **Stability of black holes** (Klainerman and Szeftel, 2021; Giorgi, Klainerman, Szeftel, 2022; Dafermos, Holzegel, Rodnianski, Taylor, 2021). Nonlinear stability of slowly rotating Kerr black holes and of the Schwarzschild family. arXiv:2104.11857, arXiv:2205.14808, arXiv:2104.08222.
8. **Multiplicity one for mean curvature flow of surfaces** (Bamler and Kleiner, 2023). arXiv:2312.02106.
9. **Complete $G_2$ manifolds** (Foscolo, Haskins, Nordstrom, 2017 and 2018). New complete noncompact $G_2$ metrics from asymptotically conical Calabi-Yau threefolds, and many cohomogeneity-one families. arXiv:1709.04904, arXiv:1805.02612.

### Active programs and open problems
- Ricci flow through singularities in dimensions above three; classification of ancient solutions; Ricci flow on four-manifolds.
- Existence of minimal hypersurfaces in higher dimension where singularities appear; the Weyl law and structure of the volume spectrum; Morse theory for the area functional.
- Scalar curvature: Gromov's programme (spectral and band-width inequalities, dihedral rigidity), the positive mass theorem and Penrose inequality in all dimensions, and the topology of the space of positive-scalar-curvature metrics.
- Mean curvature flow with surgery and generic singularities (Bamler-Kleiner multiplicity one is a step).
- The Kahler-Einstein and K-stability programme, the Yau-Tian-Donaldson correspondence for constant scalar curvature, and special holonomy: existence of compact $G_2$ and Spin(7) manifolds with new topology.
- Nonlinear stability of Kerr for the full subextremal range, and the cosmic censorship conjectures.
- The Hopf conjecture for $S^2\times S^2$ and the quarter-pinched problems: [unverified; not searched].

### On-ramps
- Petersen, *Riemannian Geometry*, 3rd ed., Springer GTM 171 (2016).
- Topping, *Lectures on the Ricci Flow*, LMS Lecture Note Series 325 (2006); Chow and Knopf, *The Ricci Flow: An Introduction*, AMS (2004); Kleiner and Lott, Notes on Perelman's papers, Geom. Topol. 12 (2008), arXiv:math/0605667.
- Colding and Minicozzi, *A Course in Minimal Surfaces*, AMS GSM 121 (2011); Gromov, Four Lectures on Scalar Curvature, arXiv:1908.10612.
- Lawson and Michelsohn, *Spin Geometry* (Princeton, 1989).

### Where the field talks
arXiv math.DG (with math.AP, math.MG cross-lists); journals: J. Differential Geom., Geom. Topol., Comm. Anal. Geom., Annals, Invent. Math.; the Current Developments in Mathematics and Bourbaki talks on Ricci flow and min-max; the Geometric Analysis and Surveys in Differential Geometry volumes; Gromov's lectures and Yau's problem list (Problem Section, Seminar on Differential Geometry) [not opened].

## F1 Frontier map: instructions for this field
Search the arXiv math.DG listing for the last 24 months and cross-lists from math.AP and math.MG. Threads to cover and verify: (1) Ricci flow beyond singularities and Bamler's theory; (2) mean curvature flow and generic singularities; (3) min-max and the volume spectrum, Allen-Cahn and Yau's conjecture; (4) scalar curvature (Gromov, Schoen-Yau, Chodosh-Li and successors) and positive mass; (5) K-stability, constant scalar curvature Kahler and Calabi-Yau metrics; (6) special holonomy; (7) general relativity (stability, censorship); (8) metric limits and Ricci curvature bounds (RCD). Check ICM 2026 proceedings and Bourbaki seminars. Check that each seed result still stands, and whether any landmark has been extended to higher dimensions.

## F2 Apprenticeship: candidate papers and starter questions
Papers (refresh at build time):
- Chodosh and Li, Stable minimal hypersurfaces in $\mathbb R^4$ (arXiv:2108.11462). Reproduce the key stability and volume-growth argument in one weighted setting.
- Chodosh and Mantoulidis (arXiv:1803.02716): reproduce the multiplicity estimates in the one-dimensional model.
- Bamler, Entropy and heat kernel bounds on a Ricci flow background (arXiv:2008.07093): reproduce the Gaussian bound on the round sphere flow.
- Marques and Neves (arXiv:1202.6036): reproduce the Hopf-fiber family and the width calculation.
Starter exercises:
1. Compute the Gromov-Hausdorff limits of Berger spheres, Heisenberg nilmanifolds and lens spaces with shrinking fibers, and state their local fundamental groups (known).
2. For Ricci flow on warped products $S^1\times_fS^2$, find explicit neckpinch profiles numerically and compare with the asymptotics in the literature (computation; probably known).
3. Classify stable minimal hypersurfaces in a warped product of $\mathbb R$ with a round sphere (possibly known; search first).
4. Test the conformal-Laplacian descent in the presence of boundary and find where the dimension bound enters (variation; status unknown).

## Honest notes
- Special holonomy, Yang-Mills theory in higher dimension and K-stability are not given a rung; the field's analytic core (S08 optional) is only a start. A reader targeting Kahler-Einstein metrics should take S08 and follow D-CV (R-CV-02) for complex Monge-Ampere. General relativity is covered only through the positive mass theorem; mathematical GR is a separate ladder under D-MP.
- Geometric measure theory (S21) is optional; without it the regularity statements are used as black boxes.
- Skeleton topics "minimal surfaces and mean curvature flow" and "scalar curvature and general relativity" were merged into one rung (R-DG-03) because three rungs were assigned; mean curvature flow itself is only at S20 and F1 level.
- The ladder is about 200 hours and reaches the introductions of current papers, not their proofs. Full proofs of Perelman's theorems, Cheeger-Colding theory, Almgren-Pitts theory and CDS are out of reach.
- Not verified: Yau's problem list, the Hopf conjecture status, ICM 2026 talks. Descriptions of papers other than their titles and authors come from memory, except where stated.

---

---
id: R-DG-01
title: 'Riemannian geometry II: comparison, convergence and collapse'
kind: field
hours: 22
requires: [T08.07, S20, S07]
destinations: [D-DG]
moves_used: [BOUND, COMPACTIFY, COMPLETE, APPROXIMATE, OBSTRUCT]
cast: [sphere, three-sphere, torus, hyperbolic-plane]
sources: ['Petersen, Riemannian Geometry (3rd ed., Springer GTM 171, 2016)', 'Burago, Burago and Ivanov, A Course in Metric Geometry (AMS GSM 33, 2001), chapters 7 and 10', 'Cheeger and Colding, On the structure of spaces with Ricci curvature bounded below I, J. Differential Geom. 46 (1997)', 'Cheeger, Finiteness theorems for Riemannian manifolds, Amer. J. Math. 92 (1970)']
---
# R-DG-01 Riemannian geometry II: comparison, convergence and collapse

## Purpose
After this rung the reader can say what it means for a sequence of Riemannian manifolds to converge, can decide which curvature hypotheses give a limit and what kind, and can read the opening sections of papers that blow up, rescale or collapse metrics. It is the language of the Ricci flow rung (R-DG-02) and of every paper that studies the space of all metrics with a curvature bound.

## Reader arrives knowing
- Jacobi fields, conjugate points, first and second variation, and the Bishop-Gromov and splitting theorems (T08.07, S20).
- Elliptic regularity and the Bochner technique on a compact manifold (S07).
- Metric spaces, Arzela-Ascoli and compactness by total boundedness (T04.03, T04.08).
- The cast: the round sphere, the Hopf fibration of the three-sphere, flat tori, the hyperbolic plane.

## Narrative arc
- Hook: shrink the Hopf circles of the three-sphere. Curvature stays bounded, volume goes to zero, and the manifolds converge to a two-sphere. Which hypotheses forbid this, and what exactly is the limit?
- Turn: stop comparing manifolds point by point; give the class of all metric spaces a metric (the Gromov-Hausdorff distance) and ask for precompactness. Curvature supplies the counting needed for COMPLETE and COMPACTIFY.
- Payoff: Cheeger-Gromov compactness and Cheeger's finiteness theorem; then the Cheeger-Colding picture of limits under a lower Ricci bound alone.
- Cliffhanger: limits are singular. How does one run a flow, or a variational argument, through a singularity? (R-DG-02 and R-DG-03.)

## Beats
1. [NEW] Comparison with constant curvature: Hessian and Laplacian comparison, Rauch comparison, Toponogov's triangle theorem (L2, idea through geodesic hinges), Bonnet-Myers revisited and Cheng's maximal-diameter theorem (L2). Kernel: a Riccati inequality for the Hessian of the distance function, integrated along geodesics.
2. [MOVE:BOUND] Injectivity radius: Klingenberg's lemma, Cheeger's lemma lower-bounding it by volume and curvature (L2). The thick-thin picture on hyperbolic surfaces as the model for what a short geodesic does (RETURN:hyperbolic-plane).
3. [MOVE:COMPLETE] The Gromov-Hausdorff distance as a distance between metric spaces; the space of compact metric spaces is complete. Gromov's precompactness: a uniform bound on the number of $\epsilon$-separated points. Bishop-Gromov supplies that bound under a Ricci lower bound and a diameter bound. Kernel: count points in disjoint half-radius balls against volume.
4. [MOVE:COMPACTIFY] Cheeger-Gromov compactness: bounded $|{\rm sec}|$, volume bounded below and diameter bounded above give a subsequence converging in $C^{1,\alpha}$ after diffeomorphisms (L2, harmonic coordinates and elliptic estimates give the charts). Cheeger's finiteness theorem: finitely many diffeomorphism types. Kernel: harmonic coordinates have metric coefficients controlled in $C^{1,\alpha}$.
5. [NEW] Collapse: what fails when the volume bound is dropped. Berger spheres shrinking the Hopf fiber (RETURN:three-sphere), flat tori with one short direction (RETURN:torus). Collapse with bounded curvature fibers over a lower-dimensional limit; the Cheeger-Fukaya-Gromov nilpotent structure theorem as a statement (L1).
6. [NEW] Limits under a lower Ricci bound: Cheeger-Colding almost splitting and volume convergence; tangent cones and the regular and singular sets (L2); non-collapsed limit spaces and the RCD notion (L1, pointing to S34).
7. [MOVE:OBSTRUCT] Sphere theorems as an application: the quarter-pinched sphere theorem of Berger and Klingenberg (L2), the differentiable sphere theorem of Brendle and Schoen proved by Ricci flow (L1, forward reference to R-DG-02).

## Problems
**P1** [discover · compute · tags: GEO-T-027] @beat-5 — Give $S^3\subseteq\mathbb C^2$ the metric that scales the Hopf fibers by $\epsilon$. Show the sectional curvatures stay bounded as $\epsilon\to0$, the volume tends to zero, and the Gromov-Hausdorff limit is a round $S^2$ of radius $1/2$. *Why:* the motivating example, in which bounded curvature does not prevent loss of dimension.
**P2** [forge · prove · tags: BOUND] @beat-1 — If ${\rm Ric}\ge(n-1)k$ then wherever the distance function $r$ from a point is smooth, $\Delta r\le(n-1)\,{\rm sn}_k'(r)/{\rm sn}_k(r)$. Prove it from the Bochner formula and $|{\rm Hess}\,r|^2\ge(\Delta r)^2/(n-1)$. *Why:* the engine of Bishop-Gromov, rebuilt as a Riccati inequality.
**P3** [wield · prove · tags: GEO-T-029] @beat-1 — Prove that a complete manifold with ${\rm Ric}\ge n-1$ has diameter at most $\pi$, by the second variation of length. Say which two inputs fail if one only assumes ${\rm Ric}>0$. *Why:* the standard use of comparison, and a check on what a bound with constants buys.
**P4** [wield · estimate · tags: BOUND] @beat-3 — Show that complete $n$-manifolds with ${\rm Ric}\ge-(n-1)$ and diameter at most $D$ have, for each $\epsilon$, at most $N(n,D,\epsilon)$ points in any $\epsilon$-separated set. *Why:* the counting that makes Gromov's precompactness theorem applicable.
**P5** [probe · counterexample · tags: COMPACTIFY] @beat-4 — Find flat tori with $|{\rm sec}|\le1$ and bounded diameter with no subsequence converging in $C^{1,\alpha}$ to an $n$-manifold, and say which hypothesis of the compactness theorem fails. *Why:* each hypothesis must have a counterexample before it is trusted.
**P6** [probe · explain · tags: BOUND] @beat-2 — Hyperbolic surfaces of genus 2 with a closed geodesic of length $\to0$ have curvature $-1$ and fixed area. Explain why they have no limit surface, and what the Gromov-Hausdorff limit looks like. *Why:* connects the injectivity-radius hypothesis to the thin parts of Riemann surfaces, met again in R-CV-03.
**P7** [connect · explain · tags: COMPLETE] @beat-6 — Using only Gromov precompactness, explain why a Gromov-Hausdorff limit of manifolds with ${\rm Ric}\ge0$ is a length space which can have singular points, and give a limit that is not a manifold. *Why:* sets up the singularities that R-DG-02 and R-DG-03 must handle.

## Leaves the reader with
- Terms: Gromov-Hausdorff distance, pointed convergence, injectivity radius, harmonic coordinates, collapse, tangent cone, non-collapsed limit.
- Results: Rauch and Toponogov comparison; Gromov precompactness (count separated points); Cheeger-Gromov compactness (harmonic coordinates control the metric); Cheeger finiteness; Cheeger-Colding structure of Ricci limits, stated.

## Removal test
Without it, D-DG readers cannot read the singularity analysis of Ricci flow (R-DG-02), the compactness arguments for minimal hypersurfaces, or any paper on spaces with Ricci bounds; D-MG loses its main differential-geometric input.

## Builder notes
Follow Petersen for beats 1 to 4 and Burago-Burago-Ivanov for beat 3. Beat 6 follows Cheeger-Colding's first paper, as stated, with no proofs. Check the precise hypotheses of Cheeger-Gromov compactness against Petersen's chapter on convergence. Pitfall: pointed versus unpointed convergence, and the loss of a limit manifold when the injectivity radius is not bounded.

---

---
id: R-DG-02
title: 'Ricci flow and its singularities'
kind: field
hours: 24
requires: [S20, S07, R-DG-01]
destinations: [D-DG]
moves_used: [DEFORM, EXTREMIZE, COMPACTIFY, LINEARIZE, FIX]
cast: [sphere, torus, gaussian-bell, exponential]
sources: ['Chow and Knopf, The Ricci Flow: An Introduction (AMS, 2004)', 'Topping, Lectures on the Ricci Flow (LMS Lecture Note Series 325, 2006)', 'Kleiner and Lott, Notes on Perelman''s papers, Geom. Topol. 12 (2008), arXiv:math/0605667', 'Perelman, The entropy formula for the Ricci flow and its geometric applications, arXiv:math/0211159', 'Bamler, Entropy and heat kernel bounds on a Ricci flow background, arXiv:2008.07093']
---
# R-DG-02 Ricci flow and its singularities

## Purpose
After this rung the reader can run the Ricci flow by hand on symmetric examples, can follow Hamilton's maximum-principle arguments and Perelman's entropy monotonicity, knows what the singularity models are, and can read the introduction of a current paper on Ricci flow, including Bamler's structure theory and the Bamler-Kleiner work on spaces of metrics.

## Reader arrives knowing
- The Ricci tensor, Bochner formula, maximum principle on manifolds, and short-time existence for parabolic equations (S20, S07).
- Gromov-Hausdorff and Cheeger-Gromov convergence (R-DG-01).
- The heat equation and its heat kernel (T09.05); the Gaussian bell as heat kernel.
- The Poincare conjecture and geometrization as statements (S18, if taken).

## Narrative arc
- Hook: the heat equation smooths a temperature function. Run the same idea on the metric itself, $\partial_t g=-2\,{\rm Ric}(g)$. The round sphere shrinks to a point; a surface relaxes to constant curvature.
- Turn: Hamilton shows positive Ricci curvature in dimension three flows to a round metric. In general the flow develops singularities, and Perelman's entropy gives the compactness needed to classify them.
- Payoff: the structure of singularity formation, and how surgery handles it in dimension three.
- Cliffhanger: what is the flow's behavior beyond a singularity, and what can be said in higher dimensions?

## Beats
1. [NEW] The equation. It is not parabolic, because of diffeomorphism invariance; the DeTurck trick restores parabolicity; short-time existence and uniqueness (L2, recalled from S20). Explicit solutions: shrinking spheres, cylinders, the neckpinch (RETURN:sphere). Kernel: ${\rm Ric}=-\tfrac12\Delta g+$ lower order in harmonic coordinates.
2. [MOVE:DEFORM] Evolution equations for curvature; $\partial_tR=\Delta R+2|{\rm Ric}|^2$; the maximum principle for tensors (L3 for scalar curvature, L2 for the tensor version); Hamilton's theorem for positive Ricci curvature in dimension three (L2, proof outline); surfaces (RETURN:torus).
3. [MOVE:EXTREMIZE] Perelman's $\mathcal F$ functional as a gradient flow up to diffeomorphism; monotonicity (L3); the $\mathcal W$ entropy and its shrinking-soliton equality case (L2); no local collapsing at bounded scale (L2). Kernel: $\frac{d}{dt}\mathcal F=2\int|{\rm Ric}+\nabla^2f|^2e^{-f}$.
4. [MOVE:COMPACTIFY] Hamilton's compactness for flows; blow-up limits; ancient solutions; shrinking solitons; in dimension three the classification of $\kappa$-solutions by Perelman and the pinching estimate of Hamilton and Ivey (L2).
5. [NEW] Ricci flow with surgery in dimension three: canonical neighborhoods, surgery on necks, finite extinction; the route to the Poincare conjecture and geometrization (L1; follow Kleiner-Lott for the architecture).
6. [MOVE:FIX] Fixed points: solitons (gradient shrinking, steady, expanding), Einstein metrics, stability of fixed points under the flow (L1; the idea of LINEARIZE at a soliton).
7. [NEW] The research frontier in outline (all L1): Bamler's heat-kernel and entropy bounds and the compactness and structure theory of non-collapsed limits of flows; uniqueness of the flow through singularities in three dimensions and the contractibility of the space of positive-scalar-curvature metrics in dimension three, both by Bamler and Kleiner; Brendle-Schoen and Brendle for higher-dimensional curvature conditions.

## Problems
**P1** [discover · compute · tags: DEFORM] @beat-1 — Solve the Ricci flow starting from a round $S^n$ of radius $r_0$ and from $S^{n-1}\times\mathbb R$ with sphere factor of radius $r_0$. Find the extinction time of the sphere factor in each case. *Why:* the first examples, and the neckpinch model.
**P2** [forge · prove · tags: DEFORM] @beat-1 — In harmonic coordinates show ${\rm Ric}_{ij}=-\tfrac12\,g^{kl}\partial_k\partial_lg_{ij}+$ terms in $g,\partial g$. Explain why the extra term $\mathcal L_Wg$ with $W^k=g^{ij}(\Gamma^k_{ij}-\tilde\Gamma^k_{ij})$ makes the system parabolic. *Why:* the DeTurck trick, the step that makes the flow solvable at all.
**P3** [forge · prove · tags: DEFORM, EXTREMIZE] @beat-2 — Show $\partial_tR=\Delta R+2|{\rm Ric}|^2$ and deduce that $\min R$ is non-decreasing. Use $|{\rm Ric}|^2\ge R^2/n$ to prove that if $\min R(0)>0$ the flow exists no longer than $n/(2\min R(0))$. *Why:* the simplest maximum-principle argument and the origin of finite-time singularities.
**P4** [wield · prove · tags: DEFORM] @beat-2 — On a closed surface write $g=e^{2u}g_0$ and show the Ricci flow becomes $u_t=e^{-2u}(\Delta_0u-R_0/2)$. For the torus, use the maximum principle to show $\max u$ falls and $\min u$ rises. *Why:* the flow in a case that can be solved completely; it meets uniformization (T07.05).
**P5** [forge · prove · tags: EXTREMIZE] @beat-3 — Show that along $\partial_tg=-2({\rm Ric}+\nabla^2f)$, $\partial_tf=-\Delta f-R$, the functional $\mathcal F(g,f)=\int(R+|\nabla f|^2)e^{-f}$ is non-decreasing, with equality exactly on steady gradient solitons. *Why:* Perelman's first idea, and the template for all later entropy monotonicity.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Hamilton's theorem needs three dimensions. Show that the product metric on $S^2\times S^2$ has positive Ricci curvature, yet the flow does not converge to a constant-curvature metric after rescaling. *Why:* the hypothesis cannot be moved to dimension four unchanged.
**P7** [connect · explain · tags: COMPACTIFY] @beat-4 — Explain why a bound on curvature and a lower bound on volume ratios at all small scales (no local collapsing) are exactly what Cheeger-Gromov compactness of R-DG-01 needs, and why Perelman's entropy supplies the second bound. *Why:* shows how R-DG-01 is used.

## Leaves the reader with
- Terms: Ricci flow, DeTurck gauge, soliton, $\kappa$-noncollapsed, ancient solution, entropy, surgery, singularity model.
- Results: short-time existence and uniqueness; evolution of $R$; Hamilton's three-dimensional theorem; monotonicity of $\mathcal F$ (kernel: the coupled system is a gradient flow up to diffeomorphism); finite extinction of positive scalar curvature; the surgery programme as architecture.

## Removal test
Without it D-DG loses its largest analytic subfield; D-GT readers lose the proof of geometrization beyond its statement; D-MG loses the entropy method for non-smooth spaces.

## Builder notes
Beats 1 to 3: Topping and Chow-Knopf. Beat 5: Kleiner-Lott only for structure. Beat 7 must be refreshed from the arXiv listing at build time; the references in `D-DG` are the seed. Pitfall: two sign conventions for $\mathcal F$ and for time in shrinking solitons.

---

---
id: R-DG-03
title: 'Minimal hypersurfaces, min-max and scalar curvature'
kind: field
hours: 22
requires: [S20, S06, S07]
destinations: [D-DG]
moves_used: [EXTREMIZE, OBSTRUCT, APPROXIMATE, LINEARIZE, BOUND]
cast: [sphere, torus, three-sphere]
sources: ['Colding and Minicozzi, A Course in Minimal Surfaces (AMS GSM 121, 2011)', 'Lawson and Michelsohn, Spin Geometry (Princeton, 1989), chapter II', 'Schoen and Yau, Lectures on Differential Geometry (International Press, 1994)', 'Gromov, Four Lectures on Scalar Curvature, arXiv:1908.10612', 'Marques and Neves, Min-max theory and the Willmore conjecture, arXiv:1202.6036']
---
# R-DG-03 Minimal hypersurfaces, min-max and scalar curvature

## Purpose
After this rung the reader can use a stable minimal hypersurface as a tool for topology (the Schoen-Yau descent), can state and sketch both proofs of the positive mass theorem, knows what min-max and phase-transition methods do, and can read the introductions of current papers on scalar curvature and on the existence of many minimal hypersurfaces.

## Reader arrives knowing
- First and second variation of area, monotonicity, minimal surfaces as a field of study (S20).
- Dirac operators and the idea of the index, Chern and Pontryagin classes (S06, S07).
- The existence and regularity of area minimizers as a statement (S21 is optional; the statement is recalled here).
- Gauss-Bonnet and the Euler characteristic keystone (T07.07, T08.07).

## Narrative arc
- Hook: a torus cannot carry a metric of positive scalar curvature. The reason is a surface: minimize area in a homology class, and the second variation sees the curvature.
- Turn: the same argument, run with spinors instead of surfaces, gives Witten's proof of the positive mass theorem; run with min-max instead of minimization, it produces minimal surfaces in every closed manifold.
- Payoff: Marques-Neves's proof of the Willmore conjecture and the density and infinitude of minimal hypersurfaces.
- Cliffhanger: the descent breaks above dimension seven (singularities), and recent work repairs and extends it.

## Beats
1. [NEW] Stable minimal hypersurfaces: the stability inequality, Simons' identity, curvature estimates of Schoen-Simon-Yau (L2), the Bernstein theorem in low dimensions, the Simons cone as the first singular area minimizer in $\mathbb R^8$ (L2).
2. [MOVE:OBSTRUCT] Schoen-Yau descent in dimension three: minimize area in a nonzero class of $H_2(T^3)$; stability plus Gauss' equation gives $4\pi\chi(\Sigma)\ge\int R_M$; so a torus-like class forbids positive scalar curvature (L3). The conformal Laplacian trick for induction in higher dimension (L2). Kernel: second variation with test function 1, plus Gauss' equation.
3. [NEW] Lichnerowicz and Gromov-Lawson: $D^2=\nabla^*\nabla+R/4$; positive scalar curvature kills harmonic spinors, hence the $\hat A$-genus (L3); the index theorem from S06 as the source of obstructions.
4. [NEW] The positive mass theorem: asymptotically flat manifolds, ADM mass, nonnegativity under nonnegative scalar curvature; the Schoen-Yau proof by minimal surfaces and Witten's proof by spinors (L2 for each, outlines); the Schwarzschild solution as the equality case (L2).
5. [MOVE:EXTREMIZE] Min-max: the Almgren-Pitts idea of sweepouts and the width (L1, statement); the Marques-Neves proof of the Willmore conjecture through the family of Hopf-fiber spheres (L2) (RETURN:three-sphere); the Yau conjecture, density of minimal hypersurfaces for generic metrics, and Song's infinitude result (L1).
6. [MOVE:APPROXIMATE] Phase transitions: the Allen-Cahn energy as an approximation to area by $\Gamma$-convergence (Modica-Mortola, L2); index, multiplicity and curvature estimates for limit surfaces (L1).
7. [NEW] The frontier (all L1): $\mu$-bubbles (Gromov) and their use for non-existence of positive scalar curvature; stable minimal hypersurfaces in $\mathbb R^4$ and the soap-bubble results of Chodosh and Li; dihedral rigidity; multiplicity one for mean curvature flow of surfaces (Bamler-Kleiner).

## Problems
**P1** [forge · prove · tags: GEO-T-029, OBSTRUCT] @beat-2 — Let $\Sigma$ be a closed, two-sided, stable minimal surface in a three-manifold $M$ with scalar curvature $R_M>0$. Use test function $1$ in the stability inequality and Gauss' equation $R_\Sigma=R_M-2{\rm Ric}(\nu,\nu)-|A|^2$ to show $\int_\Sigma R_\Sigma\ge\int_\Sigma R_M>0$, and so $\chi(\Sigma)>0$. *Why:* the central computation of the descent.
**P2** [connect · prove · tags: OBSTRUCT] @beat-2 — Deduce that $T^3$ has no metric of positive scalar curvature, supplying the argument that a minimizer in a nonzero class of $H_2(T^3)$ has a component of positive genus. *Why:* the first application, joined to the topology of the torus.
**P3** [forge · prove · tags: LINEARIZE] @beat-3 — From the Clifford relations, prove $D^2=\nabla^*\nabla+R/4$ on spinors, and conclude that a closed spin manifold with $R>0$ has $\hat A=0$. *Why:* the spinor counterpart of P1, from the same curvature identity.
**P4** [wield · compute · tags: GEO-T-027] @beat-4 — On $\mathbb R^3\setminus\{0\}$ take $g=(1+\tfrac{m}{2r})^4\delta$. Show it is scalar flat and compute its ADM mass. *Why:* the equality case of the positive mass theorem, done by hand.
**P5** [wield · compute · tags: EXTREMIZE] @beat-5 — Compute the area of the Clifford torus in $S^3$ and check that it equals $2\pi^2$, the value in the Willmore conjecture. *Why:* identifies the minimizer that min-max must reach.
**P6** [wield · compute · tags: APPROXIMATE] @beat-6 — For the energy $\int(\tfrac12u'^2+\tfrac14(1-u^2)^2)$ show $u=\tanh(x/\sqrt2)$ is a critical point with equal gradient and potential parts, and compute its energy $2\sqrt2/3$. *Why:* the one-dimensional profile that fixes the constant relating phase transitions to area.
**P7** [probe · explain · tags: BOUND] @beat-1 — Explain why the descent of P1 stops at dimension seven, and what the Simons cone shows about regularity in $\mathbb R^8$. *Why:* the barrier that the recent work of Schoen-Yau, Lohkamp and Chodosh-Li addresses.

## Leaves the reader with
- Terms: stable minimal hypersurface, stability operator, ADM mass, sweepout, width, $\mu$-bubble, Allen-Cahn energy.
- Results: Schoen-Yau descent (kernel: stability with test function 1 and Gauss' equation); Lichnerowicz formula; positive mass theorem, stated with both proofs sketched; Marques-Neves Willmore theorem, idea.

## Removal test
Without it, D-DG loses scalar curvature and the geometry behind mathematical relativity; D-MP and D-AP lose minimal surfaces and Allen-Cahn as a used tool.

## Builder notes
Beat 2: Schoen-Yau's lectures. Beat 5: Marques-Neves for the idea only; refresh the min-max literature at build time. Pitfall: orientability and two-sidedness hypotheses, and the dimension bound on regularity.

---

---
id: D-SG
title: 'Symplectic geometry'
arxiv: math.SG
msc: ['53D', '37J']
ladder: [S01, S07, S06, S08, S17, S02, R-SG-01, R-SG-02, R-SG-03, F1, F2]
optional: [S35, S12, S18]
hours: 280
as_of: '2026-12'
---
# D-SG Symplectic geometry

## Scope
Symplectic geometry is the geometry of phase space. A symplectic manifold carries a closed nondegenerate two-form, the data of classical mechanics (T08.09), and, unlike Riemannian geometry, has no local invariants: every symplectic manifold looks locally like $\mathbb R^{2n}$ (Darboux). All of the subject is therefore global, and its main tool is the study of holomorphic curves for a compatible almost complex structure. The field has these parts.
- **Rigidity and flexibility.** Gromov's non-squeezing, capacities, and the dichotomy between $h$-principle (flexible) phenomena and rigid ones.
- **Floer theory.** Morse theory for the action functional: Hamiltonian Floer homology, Lagrangian Floer homology, symplectic cohomology, spectral invariants.
- **Categorical and mirror symmetry.** Fukaya categories and Kontsevich's homological mirror symmetry; wrapped categories of Liouville manifolds.
- **Contact geometry and dynamics.** Reeb flows, embedded contact homology, area-preserving surface maps.
- **Curve counting.** Gromov-Witten invariants and their relation to algebraic geometry.

Neighbors: D-AG (mirror symmetry, Gromov-Witten theory, Kahler geometry), D-GT (contact topology, gauge theory and Floer theories in dimension three and four), D-MP (string theory, A-model), D-DS (Hamiltonian dynamics, KAM theory), D-DG (Kahler and special geometry), D-QA (deformation quantization), D-CT and D-AT (higher categories and spectra enter foundations).

## The ladder
Trunk units the reader needs if some were skipped: T08.01 to T08.09 (manifolds, forms, bundles, Hodge theory and symplectic geometry), T07.01 to T07.06 (Riemann surfaces), T07.11 and T07.12 (homological algebra, cohomology), T09.05 to T09.08 (elliptic regularity).

1. **S01 Sheaf theory and cohomology** (20 h). Needed because S08 (Dolbeault theory) is built on it, and for the coherent-sheaf side of mirror symmetry.
2. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Fredholm theory: the analytic basis of every moduli-space argument in the field rungs.
3. **S06 Characteristic classes and K-theory** (22 h). Chern classes and Maslov-index input for the index theory used in every moduli-space dimension count.
4. **S08 Complex manifolds and Kahler geometry** (22 h). Almost complex and Kahler structures; Kodaira embedding; the algebraic side of mirror symmetry.
5. **S17 Symplectic topology: foundations** (22 h). Moser, Darboux, Lagrangians, moment maps, toric manifolds, non-squeezing and the idea of Floer theory.
6. **S02 Spectral sequences and derived categories** (22 h). The language of Floer complexes, filtered complexes and derived categories needed for Fukaya categories.
7. **R-SG-01 Pseudoholomorphic curves and Gromov-Witten theory** (22 h). Moduli spaces, transversality, compactness and counting.
8. **R-SG-02 Floer theory, symplectic cohomology and spectral invariants** (24 h). Hamiltonian and Lagrangian Floer homology, symplectic cohomology, capacities, the Arnold conjecture and its foundations.
9. **R-SG-03 Fukaya categories and homological mirror symmetry** (24 h). $A_\infty$-categories, wrapped categories, Liouville sectors, mirror symmetry.
10. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S35 (quantum field theory for mathematicians, motivation for the A-model and Floer theories); S12 (higher categories, for readers who want the foundations of Fukaya categories in $\infty$-language); S18 (three-manifolds, for contact topology).

## Frontier seed
Every arXiv identifier was opened in December 2026 and its abstract or title and author line read; statements are summaries of the abstracts.

### Landmark results
1. **Arnold conjecture over fields of positive characteristic** (Abouzaid and Blumberg, 2021). For a closed symplectic manifold, the rank of cohomology with coefficients in a field of characteristic $p$ is bounded by the number of periodic orbits of any nondegenerate Hamiltonian flow, using Floer homology with coefficients in Morava $K$-theories. arXiv:2103.01507.
2. **Arnold conjecture over the integers** (Bai and Xu, 2022; Rezchikov, 2022). Lower bound by a total Betti number over $\mathbb Z$ taking account of torsion, via global Kuranishi charts and Hamiltonian Floer theory over the integral Novikov ring; Rezchikov adapts the Abouzaid-McLean-Smith methods. arXiv:2209.08599, arXiv:2209.11165.
3. **Virtual fundamental cycles and curve counts** (Pardon, 2013, 2023). An algebraic approach to virtual cycles on moduli of pseudoholomorphic curves, arXiv:1309.2370; and universally counting curves in Calabi-Yau threefolds, proving the MNOP conjecture for threefolds with nef anticanonical bundle, arXiv:2308.02948. Pardon received the 2026 Fields Medal for new approaches to virtual fundamental cycles, Fukaya categories of Liouville manifolds and counting holomorphic curves (Stanford Mathematics news page and Simons Foundation announcement, July 2026).
4. **Wrapped Fukaya categories** (Ganatra, Pardon, Shende, 2017 and 2018). Covariantly functorial wrapped Floer theory on Liouville sectors, and sectorial descent, a local-to-global principle for wrapped categories. arXiv:1706.03152, arXiv:1809.03427.
5. **Homological mirror symmetry for Calabi-Yau hypersurfaces** (Sheridan, 2011). Kontsevich's conjecture for Calabi-Yau hypersurfaces in projective space, in all dimensions. arXiv:1111.0632. Earlier: Seidel's quartic surface, arXiv:math/0310414.
6. **Intrinsic mirror symmetry and the Gamma conjecture** (Gross and Siebert, 2019; Abouzaid, Ganatra, Iritani, 2018). arXiv:1909.07649 (Gross-Siebert) and arXiv:1809.02177 (The Gamma and Strominger-Yau-Zaslow conjectures: a tropical approach to periods; Abouzaid, Ganatra, Iritani).
7. **Simplicity conjecture** (Cristofaro-Gardiner, Humiliere, Seyfaddini, 2020). The group of compactly supported area-preserving homeomorphisms of the disc is not simple. arXiv:2001.01792.
8. **Generic density of periodic orbits** (Irie, 2015; Cristofaro-Gardiner, Prasad, Zhang, 2021). Density of periodic Reeb orbits for generic contact forms on three-manifolds, and the smooth closing lemma for area-preserving surface diffeomorphisms (Smale's tenth problem in that case). arXiv:1508.07542, arXiv:2110.02925.
9. **Counterexample to Viterbo's conjecture** (Haim-Kislev and Ostrover, 2024). Symplectic capacities do not coincide on convex domains in $\mathbb R^4$. arXiv:2405.16513.
10. **Cieliebak-Mohnke** (2014). Punctured holomorphic curves and Lagrangian embeddings; applied to the Audin conjecture for Lagrangian tori. arXiv:1411.1870.

### Active programs and open problems
- Foundations: a unified, fully rigorous virtual-class and Floer-theoretic framework (polyfolds of Hofer, Wysocki, Zehnder, arXiv:1707.08941; Kuranishi structures; Pardon). Arnold-type bounds in the strongest form.
- Homological mirror symmetry beyond hypersurfaces; mirror symmetry for non-compact and general-type varieties; relationship between the Fukaya category and microlocal sheaves.
- Contact topology: the Weinstein conjecture in higher dimension; the classification of tight contact structures; Reeb dynamics and the generic density of periodic orbits in all dimensions.
- Quantitative symplectic geometry: the structure of symplectic capacities after the Viterbo counterexample; Hofer geometry, barcodes and $C^0$ symplectic rigidity.
- Lagrangians: the nearby Lagrangian conjecture, Audin's conjecture, existence of exotic Lagrangians.
- Symplectic mapping class groups, and the topology of the group of symplectomorphisms (Gromov's pseudoholomorphic proof for $S^2\times S^2$ and extensions).
- Status of the nearby Lagrangian conjecture and of flexibility results: [unverified; not searched].

### On-ramps
- McDuff and Salamon, *Introduction to Symplectic Topology*, 3rd ed. (Oxford, 2017); *J-holomorphic Curves and Symplectic Topology*, 2nd ed. (AMS, 2012).
- Audin and Damian, *Morse Theory and Floer Homology* (Springer Universitext, 2014).
- Seidel, *Fukaya Categories and Picard-Lefschetz Theory* (EMS, 2008); Auroux, A beginner's introduction to Fukaya categories, arXiv:1301.7056.
- Cieliebak and Eliashberg, *From Stein to Weinstein and Back* (AMS Colloquium Publications 59, 2012).
- Polterovich and Rosen, *Function Theory on Symplectic Manifolds* (AMS, 2014).

### Where the field talks
arXiv math.SG (cross-listed with math.AG, math.DS, math.GT); journals: J. Symplectic Geom., Geom. Topol., Invent. Math., Duke, JAMS; the Symplectic Zoominar; conferences at IAS, MSRI/SLMath, the Kyoto-Gokova symplectic meetings; Current Developments in Mathematics and Bourbaki talks on Floer theory and mirror symmetry [not opened].

## F1 Frontier map: instructions for this field
Search arXiv math.SG for the last 24 months plus math.AG and math.GT cross-lists. Threads to cover: (1) foundations and Arnold-type theorems in all coefficients; (2) Fukaya categories, wrapped and partially wrapped categories, and sectorial methods; (3) homological mirror symmetry and intrinsic mirror symmetry; (4) Gromov-Witten and Donaldson-Thomas correspondences; (5) contact dynamics, ECH and periodic Floer homology; (6) capacities and the aftermath of the Viterbo counterexample; (7) Lagrangian rigidity and flexibility; (8) symplectic aspects of low-dimensional topology. Verify the Fields Medal citation and the ICM 2026 sectional talks.

## F2 Apprenticeship: candidate papers and starter questions
Papers (refresh at build time):
- Haim-Kislev and Ostrover (arXiv:2405.16513): short, geometric, with a finite combinatorial core; reproduce the capacity computation for their polytope and verify it numerically (the billiard characterization of capacity used there is from memory; check the paper).
- Cristofaro-Gardiner, Humiliere, Seyfaddini (arXiv:2001.01792): reproduce the use of spectral invariants to detect the Calabi invariant on twist maps.
- Cieliebak and Mohnke (arXiv:1411.1870): reproduce the counting argument for a Lagrangian torus in the complex projective plane.
- The elliptic-curve case of homological mirror symmetry, as expounded in Auroux's survey (arXiv:1301.7056): reproduce the match of Lagrangian circles with line bundles.
Starter exercises:
1. Compute the Floer homology and action spectrum of $H=\lambda\pi|z|^2$ and perturbations on $\mathbb C^n$, and the associated symplectic cohomology of a ball (known).
2. Compute the ECH capacities of polydiscs and compare with ellipsoids (known; search first).
3. Count holomorphic discs on a toric moment-polytope fiber to find the superpotential of $\mathbb{CP}^2$ (known).
4. Test the capacity computation on convex polytopes in $\mathbb R^4$ and look for new violations of volume-capacity inequalities (the aftermath of the counterexample; possibly open).

## Honest notes
- The ladder is about 220 hours and reaches introductions of current papers. Polyfold and Kuranishi foundations, Lagrangian Floer theory with curvature in full generality, and the machinery of Fukaya-Oh-Ohta-Ono are out of reach; they are described only at the level of statements.
- Contact topology (Eliashberg-Murphy $h$-principle, Weinstein manifolds, ECH) appears only at L1 in R-SG-02 beat 7 and in F1. A reader aimed at contact topology should add S18 and the Cieliebak-Eliashberg book; a rung on contact topology and ECH would be a fourth field rung. The skeleton's four field-rung topics were compressed to three because three rungs were assigned.
- The skeleton lists S17, S06, S08, S02 and S35 (light) for this field, but S08 itself requires S01 and S07, so the honest ladder is longer (about 280 hours) than the 200 to 300 hour norm only at its upper end.
- Not verified: the full text of Pardon's Fields Medal citation (only the one-sentence citation on the Stanford news page was read); Sheridan's statement beyond the abstract title; the status of the nearby Lagrangian conjecture.

---

---
id: R-SG-01
title: 'Pseudoholomorphic curves and Gromov-Witten theory'
kind: field
hours: 22
requires: [S17, S08, S07]
destinations: [D-SG]
moves_used: [LINEARIZE, COMPACTIFY, OBSTRUCT, DOUBLE-COUNT, DEFORM]
cast: [sphere, projective-plane, torus]
sources: ['McDuff and Salamon, J-holomorphic Curves and Symplectic Topology (2nd ed., AMS Colloquium Publications 52, 2012)', 'Gromov, Pseudo holomorphic curves in symplectic manifolds, Invent. Math. 82 (1985)', 'Fulton and Pandharipande, Notes on stable maps and quantum cohomology (1997), arXiv:alg-geom/9608011', 'Pardon, An algebraic approach to virtual fundamental cycles on moduli spaces of pseudo-holomorphic curves, Geom. Topol. 20 (2016), arXiv:1309.2370']
---
# R-SG-01 Pseudoholomorphic curves and Gromov-Witten theory

## Purpose
After this rung the reader can set up the moduli space of $J$-holomorphic curves, say when it is a manifold and when it is compact, and use it two ways: to prove rigidity theorems (non-squeezing, classification in dimension four) and to define counts (Gromov-Witten invariants, quantum cohomology). It opens the literature on Floer theory, Fukaya categories and curve counting.

## Reader arrives knowing
- Symplectic manifolds, Darboux, almost complex structures compatible with $\omega$, and non-squeezing stated (S17, T08.09).
- Fredholm operators, elliptic regularity and the Hodge theorem on compact manifolds (S07).
- Riemann surfaces, holomorphic line bundles, Riemann-Roch on a curve (T07.06, S08).
- Chern classes (S06) and the Gromov-Hausdorff-style compactness idea (COMPACTIFY).

## Narrative arc
- Hook: in $\mathbb{CP}^2$, two points determine one line. Replace the standard complex structure by any nearby almost complex structure $J$ and the same statement stays true, with "line" meaning $J$-holomorphic sphere in the line class. The count is stable under deformation.
- Turn: a count that does not change when $J$ changes is an invariant of the symplectic form. Two points of difficulty: when is the moduli space smooth (transversality), and when is it compact (bubbling)?
- Payoff: Gromov's theorems on $\mathbb{CP}^2$ and non-squeezing by curves; the Gromov-Witten invariants of $\mathbb{CP}^2$ and Kontsevich's recursion for rational curves.
- Cliffhanger: for general $M$ the count cannot be defined by perturbing $J$ alone. Virtual cycles are needed, and the 2026 Fields Medal went in part for making them algebraic.

## Beats
1. [NEW] $J$-holomorphic curves: the equation $\bar\partial_Ju=0$, energy equal to symplectic area for tame $J$, contractibility of the space of tame $J$, monotonicity and energy quantization (L2). Kernel: for tame $J$, $\omega(v,Jv)>0$, so area is nonnegative and vanishes only for constants.
2. [MOVE:LINEARIZE] The linearized operator is a real Cauchy-Riemann operator, Fredholm of index $n\chi(\Sigma)+2c_1(A)$ on a $2n$-manifold (Riemann-Roch from S07 and S08, L3); Sard-Smale gives a manifold for generic $J$ for simple curves (L2). Dimension count for lines in $\mathbb{CP}^2$ (RETURN:projective-plane).
3. [MOVE:COMPACTIFY] Gromov compactness: an energy bound gives a convergent subsequence after bubbling; limits are trees of curves, i.e. stable maps (L2, statement and the bubble-off idea). Minimal classes admit no bubbling.
4. [NEW] Rigidity applications: non-squeezing proved by a family of curves in $B^{2n}(r)\times$ a closed manifold (L2); Gromov's characterization of $\mathbb{CP}^2$ by a sphere of self-intersection $+1$ (L2); the classification of ruled surfaces by McDuff (L1).
5. [MOVE:DOUBLE-COUNT] Counting: Gromov-Witten invariants in the semipositive case, quantum cohomology as a deformation of the cup product (L2; RETURN:sphere); associativity from the WDVV equation, giving Kontsevich's recursion for rational plane curves through $3d-1$ points (L2). Kernel: two ways to degenerate a four-pointed moduli space of spheres give the same boundary.
6. [MOVE:OBSTRUCT] Where transversality fails: multiple covers of exceptional curves; Kuranishi structures and polyfolds (L1); Pardon's algebraic virtual cycles; the unified answer in the language of derived or virtual classes (L1).
7. [NEW] The research edge (L1): the Gromov-Witten and Donaldson-Thomas correspondence of Maulik, Nekrasov, Okounkov and Pandharipande, and its proof for nef anti-canonical threefolds by Pardon through a generic transversality result for holomorphic curves in complex manifolds (arXiv:2308.02948).

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Show that for an $\omega$-tame $J$ and a $J$-holomorphic $u\colon\Sigma\to M$ one has $\int u^*\omega\ge0$ with equality only for constant $u$. *Why:* energy equals area, the fact that makes compactness possible.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Compute the index of the linearized operator for a line in $\mathbb{CP}^2$ (using $c_1=3$ for the line class), subtract the dimension of the group of reparametrizations of the sphere, and match the answer to the dimension of the space of lines. *Why:* the dimension formula in the one example the reader knows.
**P3** [forge · explain · tags: COMPACTIFY] @beat-3 — Show that the moduli space of $J$-holomorphic spheres in the line class of $\mathbb{CP}^2$ cannot bubble, because the class cannot be split into two classes of positive area. Conclude that the moduli space is compact for every tame $J$. *Why:* the simplest case of compactness without virtual techniques.
**P4** [wield · prove · tags: COMPACTIFY, LINEARIZE] @beat-4 — Fill in the proof of non-squeezing: if $B^4(r)$ embeds symplectically in $S^2(a)\times T^2$ then $\pi r^2\le a$, using the evaluation map on spheres through a point. *Why:* the signature theorem of symplectic rigidity, proved from the machinery.
**P5** [wield · compute · tags: DOUBLE-COUNT] @beat-5 — From Kontsevich's recursion, with $N_1=1$, compute $N_2$ (conics through 5 points) and $N_3$ (nodal rational cubics through 8 points), and check against enumerative geometry. *Why:* the payoff of associativity: a count that is hard directly is easy recursively.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Let $E$ be an embedded sphere of self-intersection $-1$. Show that the $d$-fold branched covers of $E$ form a moduli space of larger dimension than the index predicts when $d\ge2$. *Why:* transversality fails by a dimension count, so virtual classes are needed.
**P7** [connect · compute · tags: DOUBLE-COUNT] @beat-5 — In the quantum cohomology of $\mathbb{CP}^1$ show $[{\rm pt}]*[{\rm pt}]=q\cdot1$ by counting spheres through two points, and compare with the formula for $\mathbb{CP}^n$ (hyperplane class to the $(n+1)$st power equals $q$). *Why:* the deformation of the cup product, computed from the line count that began the rung.

## Leaves the reader with
- Terms: tame and compatible almost complex structure, $J$-holomorphic curve, energy, bubbling, stable map, moduli space, evaluation map, Gromov-Witten invariant, quantum product, virtual fundamental class.
- Results: index formula and generic transversality for simple curves; Gromov compactness; non-squeezing by curves; quantum cohomology of projective space (kernel: lines through two points); Kontsevich's recursion.

## Removal test
Without it D-SG has no entry to Floer or Fukaya theory; D-AG loses the symplectic definition of Gromov-Witten theory; D-MP loses the A-model.

## Builder notes
Follow McDuff-Salamon for beats 1 to 5 and Fulton-Pandharipande for the algebraic parallel. Pitfall: simple versus multiply covered curves; sign and orientation conventions. At build time, refresh beat 7 from the literature on Pardon's results.

---

---
id: R-SG-02
title: 'Floer theory, symplectic cohomology and spectral invariants'
kind: field
hours: 24
requires: [R-SG-01, S02, S06]
destinations: [D-SG]
moves_used: [FIX, DEFORM, EXTREMIZE, OBSTRUCT, COMPACTIFY]
cast: [circle, oscillator, sphere, torus]
sources: ['Audin and Damian, Morse Theory and Floer Homology (Springer Universitext, 2014)', 'Salamon, Lectures on Floer homology, in Symplectic Geometry and Topology (IAS/Park City Math. Ser. 7, AMS, 1999)', 'Oancea, A survey of Floer homology for manifolds with contact type boundary or symplectic homology (2004)', 'Polterovich and Rosen, Function Theory on Symplectic Manifolds (CRM Monograph Series 34, AMS, 2014)']
---
# R-SG-02 Floer theory, symplectic cohomology and spectral invariants

## Purpose
After this rung the reader can set up Hamiltonian and Lagrangian Floer homology, explain why $\partial^2=0$, and use them to prove existence of periodic orbits and intersection points. The reader also knows symplectic cohomology of Liouville domains, symplectic capacities and the persistence-module picture of Hamiltonian dynamics, and has seen the recent foundational results on the Arnold conjecture over the integers.

## Reader arrives knowing
- $J$-holomorphic cylinders, Gromov compactness, transversality, and quantum cohomology (R-SG-01).
- Morse homology as the homology of gradient flow lines; spectral sequences and derived functors (S02, T08.02).
- Chern classes and Maslov index prerequisites (S06).
- Hamiltonian flows, symplectic action and the oscillator (T08.09).

## Narrative arc
- Hook: a symplectomorphism of the sphere that is a time-one Hamiltonian map has at least two fixed points. Brouwer-Lefschetz explains only some of this. Arnold conjectured the sum of Betti numbers as the bound.
- Turn: Floer replaces Morse theory on a finite-dimensional space with Morse theory for the action functional on loops, whose gradient lines are holomorphic cylinders. FIX becomes: fixed points are critical points, and their number is bounded below by homology.
- Payoff: the Arnold conjecture; nondisplaceability of Lagrangians; spectral invariants and the metric geometry of Hamiltonian diffeomorphisms.
- Cliffhanger: the proof needs transversality that fails in general. Over the integers it was settled only recently.

## Beats
1. [MOVE:FIX] The action functional on contractible loops, whose critical points are 1-periodic orbits; the Conley-Zehnder index (computed for a rotation); Floer's equation as a perturbed Cauchy-Riemann equation. The Floer complex counts cylinders of index one (L2). Kernel: ends of the compactified one-dimensional moduli space cancel in pairs, so $\partial^2=0$.
2. [MOVE:DEFORM] Invariance under change of $H$ and $J$ by continuation maps; the Piunikhin-Salamon-Schwarz isomorphism between Floer homology and quantum cohomology; the Arnold conjecture for nondegenerate Hamiltonians as a corollary, with the semipositive case at L2 (RETURN:sphere).
3. [NEW] Lagrangian Floer homology $HF(L_0,L_1)$, Maslov index, monotone Lagrangians, obstruction by disc bubbling (L2); Floer's theorem for $\pi_2(M,L)=0$; area-bisection and nondisplaceability for the equator of the sphere.
4. [NEW] Liouville domains and symplectic cohomology: Hamiltonians quadratic at infinity, Reeb orbits as generators, Viterbo's transfer maps (L2); symplectic cohomology of a cotangent bundle as the homology of the free loop space (L1) (RETURN:torus).
5. [MOVE:EXTREMIZE] Spectral invariants: the min-max over action of a fundamental class, giving a norm and a capacity; Hofer's metric; persistence modules and barcodes for Floer homology (L2); symplectic capacities of ellipsoids (L2); Viterbo's volume-capacity conjecture and its recent counterexample for convex domains (L1).
6. [MOVE:OBSTRUCT] Foundations: why $\partial^2=0$ and the PSS map need virtual methods for general $M$; coefficient fields of positive characteristic and the integers: Abouzaid-Blumberg (Morava $K$-theory), Bai-Xu and Rezchikov (Kuranishi charts and smoothing theory) (L1).
7. [NEW] Contact dynamics and area-preserving maps in dimension two (all L1): embedded contact homology and Irie's density of Reeb orbits; the smooth closing lemma and Weyl laws for periodic Floer homology; the simplicity conjecture for area-preserving homeomorphisms of the disc.

## Problems
**P1** [discover · explain · tags: FIX] @beat-1 — For a $C^2$-small time-independent $H$ on a closed symplectic manifold show that 1-periodic orbits are critical points of $H$ and that the Floer complex becomes the Morse complex. Which counts of orbits does this reproduce for $S^2$ and $T^2$? *Why:* the sanity check that Floer theory contains Morse theory.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — For $H=\lambda\pi|z|^2$ on $\mathbb C$ with $\lambda\notin\mathbb Z$, show the only 1-periodic orbit is the origin and that the Conley-Zehnder index of the path $e^{2\pi i\lambda t}$ is $2\lfloor\lambda\rfloor+1$. *Why:* the computation behind index shifts and the standard model near a degenerate orbit.
**P3** [forge · explain · tags: COMPACTIFY, FIX] @beat-1 — Explain why the number of ends of a compact one-dimensional manifold is even, and use this to prove $\partial^2=0$ over $\mathbb Z/2$ given compactness and gluing. *Why:* the proof of the key lemma from its kernel.
**P4** [wield · prove · tags: EXTREMIZE] @beat-3 — Prove that the equator of $S^2$ is not displaceable by Hamiltonian diffeomorphisms (an area argument using zero flux), while a small circle is displaceable. State what $HF(L,L)\cong H_*(L;\mathbb Z/2)$ would give for transverse images. *Why:* a clean case where an area argument and Floer theory agree.
**P5** [wield · compute · tags: EXTREMIZE] @beat-5 — The ECH capacities of an ellipsoid $E(a,b)$ are the $k$th smallest elements of $\{ma+nb : m,n\ge0\}$, counted with multiplicity, starting from $c_0=0$. Use $c_1$ and $c_2$ to show that the ball $B(r)$ embeds in $E(1,2)$ only if $r\le1$, and that $E(1,2)$ embeds in $B(r)$ only if $r\ge2$. *Why:* capacities as embedding obstructions in an example.
**P6** [connect · explain · tags: FIX, OBSTRUCT] @beat-2 — The Lefschetz fixed point theorem gives $\chi(M)$ as a signed count. Explain why the Arnold bound $\sum b_i$ is stronger for Hamiltonian maps, using the rotation of $S^2$ and an irrational translation of $T^2$ (which is symplectic and has no fixed point but is not Hamiltonian). *Why:* places the Arnold conjecture against the topological fixed point theory the reader knows.

## Leaves the reader with
- Terms: action functional, Conley-Zehnder index, Floer complex, continuation map, Lagrangian Floer homology, Liouville domain, symplectic cohomology, spectral invariant, barcode, capacity.
- Results: Hamiltonian Floer homology equals the homology of $M$ (idea; kernel: compactness of one-dimensional moduli spaces); the Arnold conjecture for nondegenerate Hamiltonians (semipositive case proved, general case cited); Hofer metric and capacities as obstructions.

## Removal test
Without it D-SG loses Floer theory entirely; D-GT loses the Floer-theoretic invariants it shares; D-DS loses the symplectic route to periodic orbits.

## Builder notes
Follow Audin-Damian for beats 1 to 3, Oancea for beat 4, Polterovich-Rosen for beat 5. Beat 6 must be refreshed at build time: it is the most active part of the field. Pitfall: Conley-Zehnder index conventions differ by sign and shift; fix one and state it. Check the ECH-capacity formula against Hutchings, "Quantitative embedded contact homology" (J. Differential Geom. 88, 2011).

---

---
id: R-SG-03
title: 'Fukaya categories and homological mirror symmetry'
kind: field
hours: 24
requires: [R-SG-02, S02, S08]
destinations: [D-SG]
moves_used: [ENCODE, TRANSLATE, LOCALIZE, DUALIZE, GLUE]
cast: [torus, cubics, circle, matrices-2x2]
sources: ['Seidel, Fukaya Categories and Picard-Lefschetz Theory (EMS Zurich Lectures in Advanced Mathematics, 2008)', 'Auroux, A beginner''s introduction to Fukaya categories, in Contact and Symplectic Topology (Bolyai Soc. Math. Stud. 26, 2014), arXiv:1301.7056', 'Ganatra, Pardon and Shende, Covariantly functorial wrapped Floer theory on Liouville sectors, arXiv:1706.03152', 'Ganatra, Pardon and Shende, Sectorial descent for wrapped Fukaya categories, arXiv:1809.03427', 'Sheridan, Homological mirror symmetry for Calabi-Yau hypersurfaces in projective space, arXiv:1111.0632']
---
# R-SG-03 Fukaya categories and homological mirror symmetry

## Purpose
After this rung the reader can describe the Fukaya category of a symplectic manifold as an $A_\infty$-category, compute it in the simplest examples, state Kontsevich's homological mirror symmetry conjecture and its known cases, and read current papers on wrapped Fukaya categories, Liouville sectors and mirror symmetry.

## Reader arrives knowing
- Floer homology of Lagrangians, bubbling and obstruction, and symplectic cohomology (R-SG-02).
- Derived categories, dg-categories and triangulated structure (S02).
- Complex manifolds, line bundles and coherent sheaves in outline; Kahler geometry (S08).
- The torus, elliptic curves and the action of $SL_2(\mathbb Z)$ (T07.06, T10.10).

## Narrative arc
- Hook: Floer groups $HF(L_0,L_1)$ are vector spaces for pairs of Lagrangians. Composition of three Lagrangians counts holomorphic triangles, and associativity holds only up to homotopy; the homotopy is itself a count.
- Turn: collect all the higher counts into an $A_\infty$-category. Its derived category is an invariant of the symplectic manifold. Kontsevich conjectured that for a Calabi-Yau manifold it equals the derived category of coherent sheaves on a mirror manifold.
- Payoff: the elliptic curve, the quartic surface, and Calabi-Yau hypersurfaces in projective space; the cotangent bundle and the loop space; local-to-global principles for wrapped categories.
- Cliffhanger: how to compute the category of a general manifold by gluing pieces, and how mirror pairs relate to torus fibrations.

## Beats
1. [NEW] $A_\infty$-categories: operations $\mu^k$, the $A_\infty$ relations, twisted complexes, and the passage to a derived category (L2). Kernel: a degree-one square-zero operator on the bar construction encodes all relations.
2. [MOVE:ENCODE] The Fukaya category: objects are Lagrangians with extra data; morphisms are Floer complexes; $\mu^k$ counts discs with $k+1$ boundary punctures; the $A_\infty$ relations come from boundaries of one-dimensional moduli spaces, as $\partial^2=0$ did (L2). The exact case (Seidel's book) and the general case (Fukaya-Oh-Ohta-Ono) as statements (L1).
3. [NEW] Examples: Lagrangian circles of slope $d$ in the torus have $d$ intersection points, matching $\dim{\rm Hom}(\mathcal O,L)=d$ for a line bundle of degree $d$ on an elliptic curve (L2, Polishchuk-Zaslow); Dehn twists and Picard-Lefschetz theory for a Lefschetz fibration (L2) (RETURN:matrices-2x2).
4. [MOVE:TRANSLATE] Homological mirror symmetry: $D^b{\rm Coh}(X^\vee)\simeq D^\pi{\rm Fuk}(X)$, with the elliptic curve as the first complete example, Seidel's quartic surface, and Sheridan's theorem for Calabi-Yau hypersurfaces in projective space (L2 for the statements; L1 for proofs). Landau-Ginzburg mirrors and Fukaya-Seidel categories (L1).
5. [MOVE:LOCALIZE] Wrapped Fukaya categories of Liouville manifolds, with Hamiltonians growing at infinity; the wrapped category of a cotangent bundle is generated by a fiber with endomorphisms the chains on based loops (L1-L2, RETURN:circle). Liouville sectors, covariant functoriality and sectorial descent: the category of a whole is a colimit of pieces (L1, Ganatra-Pardon-Shende).
6. [MOVE:DUALIZE] SYZ and tropical mirror symmetry: mirror manifolds as dual torus fibrations; the Gross-Siebert programme and the Gamma conjecture (L1); intrinsic mirror symmetry.
7. [NEW] Foundations and the edge: Pardon's virtual techniques that make Fukaya categories rigorous in general; what was awarded in 2026 (L1).

## Problems
**P1** [forge · compute · tags: LOCALIZE] @beat-5 — Show by counting Reeb chords that the wrapped Floer homology of a cotangent fiber in $T^*S^1$ is the group ring $\mathbb Z[t,t^{-1}]$, the chains on the based loop space. *Why:* the simplest wrapped example and the case $Q=S^1$ of the generation theorem.
**P2** [forge · explain · tags: ENCODE] @beat-2 — List the broken configurations at the ends of the one-dimensional moduli space of triangles with fixed Lagrangian boundary and deduce the Leibniz rule for $\mu^2$ with respect to $\mu^1$. *Why:* the first $A_\infty$ relation, derived from the same kernel as $\partial^2=0$.
**P3** [wield · compute · tags: TRANSLATE] @beat-3 — Take $L_0$ the horizontal circle in $T^2=\mathbb R^2/\mathbb Z^2$ and $L_1$ the circle of class $(1,d)$. Show they meet in $d$ points, and match this with $\dim{\rm Hom}(\mathcal O,\mathcal L)=d$ for a line bundle $\mathcal L$ of degree $d>0$ on an elliptic curve (Riemann-Roch). *Why:* the first check of Kontsevich's conjecture.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — On the torus with Dehn twists $T_a,T_b$ about circles meeting once, compute their action on $H_1$ as the matrices $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ and $\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ (up to convention) and verify the braid relation $T_aT_bT_a=T_bT_aT_b$. *Why:* the Picard-Lefschetz monodromy that underlies Lefschetz fibrations.
**P5** [connect · explain · tags: CHARACTERIZE] @beat-5 — Explain why generation of the wrapped category by one object implies the category is equivalent to modules over its endomorphism algebra, citing the Yoneda lemma (T05.13). *Why:* ties generation theorems to a result from the trunk.
**P6** [discover · conjecture · tags: TRANSLATE, DUALIZE] @beat-6 — For a rectangular torus of area $A$ with B-field $b$ propose the elliptic curve it should be mirror to, by matching the area and B-field with the complex structure parameter of the dual. State the expected answer $\tau=b+iA$ up to convention. *Why:* the dictionary of mirror symmetry in the one case where everything is explicit.

## Leaves the reader with
- Terms: $A_\infty$-category, Fukaya category, wrapped category, Liouville sector, Lefschetz fibration, vanishing cycle, mirror pair.
- Results: $A_\infty$ relations from moduli boundaries; Floer groups on the torus match line bundle Homs; homological mirror symmetry stated with its known cases; generation by cotangent fibers; sectorial descent as a local-to-global principle.

## Removal test
Without it D-SG loses the categorical and mirror-symmetric side, where most active research sits; D-AG loses the symplectic side of derived categories; D-QA and D-MP lose the A-model.

## Builder notes
Beats 1 to 3: Seidel for the exact case, Auroux for orientation. Beat 4: Sheridan's introduction. Beat 5: the introductions to the Ganatra-Pardon-Shende papers. Pitfall: sign conventions and grading; the distinction between exact and general (curved) settings. Refresh beat 7 after Pardon's Fields Medal citation is available in full.

---

---
id: D-MG
title: 'Metric geometry'
arxiv: math.MG
msc: ['52', '51', '53C23']
ladder: [S34, S21, R-MG-01, R-MG-02, R-MG-03, R-MG-04, F1, F2]
optional: [S19]
hours: 170
as_of: '2026-12'
---
# D-MG Metric geometry

## Scope
Metric geometry studies shape through distance, volume and convexity, with as little else as possible. It has two faces. The discrete and convex face asks about balls, polytopes and lattices: how densely can spheres be packed, which shapes tile the plane and how, how large is a slice of a convex body, how many distinct distances must $n$ points determine. The synthetic face asks how much of Riemannian geometry survives when only a distance (and perhaps a measure) is left: curvature bounds by comparison, limits of manifolds, calculus on metric spaces, spaces built from bracket-generating directions, and the embedding of finite metric spaces in Hilbert space.

Neighbors: D-DG (Riemannian geometry and Ricci limits), D-FA (Banach space geometry, the source of asymptotic geometric analysis), D-CO (discrete geometry and extremal problems), D-GR (geometric group theory), D-CA (Kakeya and fractal geometry), D-CS (embeddings and approximation algorithms), D-ML and D-PR (concentration).

## The ladder
Trunk units a reader must have, if the trunk was skipped: T09.13 (convexity), T11.05 (Brunn-Minkowski, polytopes, incidences), T08.07 (curvature), T06.08 (Hausdorff measure), T06.09 (limit laws), T09.01 (Banach spaces), T06.07 (Fourier transform) and T10.11 (modular forms), the last two for the sphere-packing part of R-MG-02.

- S34 Optimal transport and metric measure spaces (20 h): Wasserstein spaces, functional inequalities, Gromov-Hausdorff convergence; the base of both faces.
- S21 Geometric measure theory (20 h): Hausdorff measure, rectifiability, perimeter, the isoperimetric inequality in full.
- R-MG-01 Convex geometry and asymptotic geometric analysis (22 h): mixed volumes, concentration, Dvoretzky, log-concave measures, slicing and KLS.
- R-MG-02 Discrete geometry (22 h): packing and the LP bound, tilings, incidences and the polynomial method, rigidity.
- R-MG-03 Metric spaces with curvature bounds and analysis on metric spaces (22 h): CAT and Alexandrov spaces, CD and RCD, Sobolev calculus.
- R-MG-04 Sub-Riemannian geometry and metric embeddings (20 h): Heisenberg and Carnot groups, Bourgain, expanders, non-embedding.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S19 (geometric group theory: quasi-isometry, hyperbolic groups, CAT(0) cube complexes), recommended before R-MG-04 beat 7 and for the group-theoretic side of curvature.

## Frontier seed
All identifiers below were opened on arXiv in December 2026 unless marked.

### Landmark results
- Sphere packing in dimensions 8 and 24: Viazovska, 2016, arXiv:1603.04246; Cohn, Kumar, Miller, Radchenko, Viazovska, arXiv:1603.06518. Later work on upper bounds: Cohn, de Laat, Salmon, Three-point bounds for sphere packing, 2022, arXiv:2206.15373 [only title opened].
- New lower bounds for packing density in high dimension: Campos, Jenssen, Michelen, Sahasrabudhe, 2023, arXiv:2312.10026; Klartag, lattice packing of density at least $c\,n^2 2^{-n}$ by a stochastically evolving ellipsoid, 2025, arXiv:2504.05042.
- Bourgain's slicing problem resolved: every volume-one convex body in $\mathbb R^n$ has a hyperplane section of area at least a universal constant. Guan, 2024, arXiv:2412.09075 (a bound at the heart of the proof); Klartag and Lehec, 2024, arXiv:2412.15044. Preceding: Chen, almost constant KLS lower bound, 2020, arXiv:2011.13661; Klartag, logarithmic bounds for isoperimetry and slices, 2023, arXiv:2303.14938.
- The aperiodic monotile ("hat" tile): Smith, Myers, Kaplan, Goodman-Strauss, 2023, arXiv:2303.10798.
- Formal proof of the Kepler conjecture: Hales and 21 coauthors, 2015, arXiv:1501.02155.
- Erdos distinct distances: at least $\Omega(n/\log n)$ distances for $n$ points in the plane. Guth and Katz, 2010, arXiv:1011.4105.
- Kakeya sets in $\mathbb R^3$ have Hausdorff and Minkowski dimension 3. Wang and Zahl, 2025, arXiv:2502.17655; Hong Wang received a 2026 Fields Medal for her work on the Kakeya conjecture (Simons Foundation report on ICM 2026).
- Structure of nonsmooth spaces with lower Ricci bounds: Mondino and Naber, arXiv:1405.2222 (rectifiability and structure of $\mathrm{RCD}(K,N)$ spaces); Bruè and Semola, constancy of dimension, arXiv:1804.07128; Bruè, Pasqualetto, Semola, rectifiability via delta-splitting maps, 2020, arXiv:2001.07911.
- Equality cases of the Alexandrov-Fenchel inequality for polytopes: Shenfeld and van Handel, arXiv:2011.04059. Gaussian multi-bubble conjecture: Milman and Neeman, arXiv:1805.10961.
- Non-embedding of the Heisenberg group and sparsest cut: Cheeger, Kleiner, Naor, arXiv:0910.2026; Naor and Young, vertical versus horizontal perimeter, arXiv:1701.00620.

### Active programs and open problems
- The KLS (Kannan-Lovasz-Simonovits) conjecture: a dimension-free isoperimetric constant for log-concave measures; known up to a polylogarithmic factor. [state not re-checked after the arXiv papers above]
- Sphere packing density is known in dimensions 1, 2, 3, 8 and 24 only; kissing numbers are known in dimensions 1 to 4, 8 and 24 [from memory].
- The Hadwiger-Nelson problem (the chromatic number of the plane is at least 5 and at most 7) and the Erdos unit-distance conjecture [from memory].
- Equality in Alexandrov-Fenchel for general convex bodies; the Mahler conjecture on volume product.
- Structure of boundaries and singular sets of $\mathrm{RCD}(K,N)$ spaces; nonsmooth Ricci flow.
- Distortion of embeddings of Carnot groups into $L^1$ and $\ell^2$; Lipschitz extension problems.
- Higher-dimensional Kakeya and restriction problems, in the harmonic analysis destination.

### On-ramps
- Matousek, Lectures on Discrete Geometry (Springer GTM 212); Pach and Agarwal, Combinatorial Geometry (Wiley 1995).
- Schneider, Convex Bodies: The Brunn-Minkowski Theory (Cambridge, 2nd ed.); Artstein-Avidan, Giannopoulos, Milman, Asymptotic Geometric Analysis I (AMS 2015).
- Cohn, A conceptual breakthrough in sphere packing, Notices of the AMS 64 (2017).
- Burago, Burago, Ivanov, A Course in Metric Geometry (AMS 2001); Bridson and Haefliger; Gigli and Pasqualetto, Lectures on Nonsmooth Differential Geometry (Springer 2020).
- Agrachev, Barilari, Boscain, A Comprehensive Introduction to Sub-Riemannian Geometry (Cambridge 2020); Naor, An introduction to the Ribe program, Jpn. J. Math. 7 (2012).
- Guth, Polynomial Methods in Combinatorics (AMS 2016).

### Where the field talks
arXiv math.MG (cross-lists math.FA, math.DG, math.CO, math.CA). Journals: Discrete and Computational Geometry, Geometric and Functional Analysis, Inventiones, Annals, Journal of Functional Analysis, Advances in Mathematics, Israel Journal of Mathematics. Meetings: the Symposium on Computational Geometry, the Oberwolfach workshops on convex geometry and on metric geometry, the seminar series "Geometric Aspects of Functional Analysis" (Springer Lecture Notes). Problem lists: Brass, Moser and Pach, Research Problems in Discrete Geometry [from memory].

## F1 Frontier map: instructions for this field
Search the arXiv math.MG listing for the last 24 months, with cross-lists in math.FA, math.DG and math.CO; the ICM 2026 sections on geometry and on combinatorics; Bourbaki talks on sphere packing, slicing, RCD spaces. Select six to ten threads from: sphere packing and kissing (including computer-assisted search); slicing, KLS and stochastic localization; Alexandrov-Fenchel and mixed volumes; aperiodic tilings; incidence and distance problems; RCD and Alexandrov spaces; analysis on metric spaces; Carnot groups and embeddings. For each: question, best known results, defining papers, technique, what is open. Re-verify all of the seed, especially the status of KLS and the dimensions in which packing problems are solved; check for corrections to computer-assisted results.

## F2 Apprenticeship: candidate papers and starter questions
Papers:
- Viazovska, arXiv:1603.04246: reproduce the Cohn-Elkies reduction and the construction of the magic function's eigenfunctions, checking numerically in dimension 8.
- Klartag, arXiv:2504.05042: reproduce the main lemma on a random lattice and the ellipsoid evolution in a toy setting.
- Klartag and Lehec, arXiv:2412.15044, reading Guan's bound as a black box: reproduce the reduction to a statement about covariance.
- Bourgain, On Lipschitz embedding of finite metric spaces in Hilbert space, Israel J. Math. 52 (1985): reproduce and test the construction on small graphs.
- Cohn and Elkies, New upper bounds on sphere packings I, Annals of Mathematics 157 (2003): reproduce the numerics.

Starter exercises (status unchecked unless stated; search before claiming novelty):
1. Compute the slicing constant for explicit bodies (simplex, cross-polytope, $\ell^p$ balls) and compare with the bound (probably known).
2. Find the best Cohn-Elkies function in dimension 2 by a linear program and compare with the hexagonal packing (known to be sharp in principle).
3. Compute the Gromov-Hausdorff distance between small finite metric spaces by computer; characterize when it is attained (probably known in part).
4. Compute the distortion of embedding small graphs into $\ell^1$ by linear programming and compare with $\ell^2$.
5. Test whether specific cube complexes or tree-graded spaces are CAT(0) or satisfy RCD conditions.

## Honest notes
- Not reached in 170 hours: the proofs of Viazovska's theorem (in full), the slicing resolution, the structure theory of RCD spaces, Guth-Katz in full, the hat tile's proof (computer assisted), and the Hales proof. The reader reaches statements, architectures and the key lemmas.
- The skeleton lists convex geometry, discrete geometry, curvature-bounded spaces and sub-Riemannian geometry with embeddings; this ladder keeps those four, lets R-MG-03 revisit Gromov-Hausdorff convergence with proofs (S34 introduces it, so the builder should keep that beat short if S34 is thorough), and adds Fourier analysis and modular forms as prerequisites to the discrete geometry rung.
- Not verified: dates and statuses of the open problems marked from memory; the Cohn-de Laat-Salmon abstract; whether the slicing papers have been refereed or revised; the status of KLS.
- Metric geometry is wide; this ladder is weakest on metric geometry of groups (see S19 and D-GR), on computational geometry, and on Lipschitz analysis in Banach spaces (see D-FA).

---

---
id: R-MG-01
title: 'Convex geometry and asymptotic geometric analysis'
kind: field
hours: 22
requires: [T09.13, T11.05, T06.09, S34]
destinations: [D-MG]
moves_used: [BOUND, COMPACTIFY, DUALIZE, RANDOMIZE, EXTREMIZE]
cast: [sphere, gaussian-bell, circle]
sources: ['Schneider, Convex Bodies: The Brunn-Minkowski Theory, 2nd ed., Cambridge University Press 2014', 'Artstein-Avidan, Giannopoulos and Milman, Asymptotic Geometric Analysis, Part I, AMS 2015', 'Brazitikos, Giannopoulos, Valettas and Vritsiou, Geometry of Isotropic Convex Bodies, AMS 2014', 'Ball, An elementary introduction to modern convex geometry, in Flavors of Geometry, MSRI Publications 31, 1997', 'Klartag and Lehec, Affirmative resolution of Bourgain slicing problem using Guan bound, arXiv:2412.15044', 'Shenfeld and van Handel, The extremals of the Alexandrov-Fenchel inequality for convex polytopes, arXiv:2011.04059']
---
# R-MG-01 Convex geometry and asymptotic geometric analysis

## Purpose
The reader learns the theory of convex bodies in $\mathbb R^n$ and what happens to it as $n\to\infty$, where volume concentrates and universal constants replace dimension-specific formulas. It opens the literature around the slicing problem, the Kannan-Lovasz-Simonovits (KLS) conjecture, Dvoretzky-type theorems and the Alexandrov-Fenchel inequality.

## Reader arrives knowing
- Convex sets, separation, extreme points, polarity at the level of duality (T09.13).
- Brunn-Minkowski and the isoperimetric inequality (T11.05); concentration and log-Sobolev inequalities (S34).
- The central limit theorem and the Gaussian (T06.09).

## Narrative arc
- Hook: in dimension 1000 the unit ball has almost all of its volume within $1/1000$ of the boundary and within about $0.1$ of every equator, yet a convex body of volume one, however lopsided, has a central hyperplane section of area bounded below by one absolute constant. That the bound is independent of dimension was a question of Bourgain from 1986, answered in 2024.
- Turn: convex bodies are controlled by measure concentration and by log-concavity, and the unit ball is the model for both.
- Payoff: the reader can state the slicing problem, the KLS conjecture and the thin-shell conjecture, say how they imply each other, and read how stochastic localization was used.

## Beats
1. [NEW] The Hausdorff metric and Blaschke selection (L3), support functions, mixed volumes and Steiner's formula; Minkowski's theorem on surface-area measures (L1). The isoperimetric inequality returns (the third proof, from Brunn-Minkowski by DUALIZE to support functions).
2. [NEW] The Alexandrov-Fenchel inequality (L2): statement, the case of $n=2$, the idea of the proof via Hodge-Riemann or via elliptic operators. The equality-case problem, and the result of Shenfeld and van Handel for polytopes (L1).
3. [MOVE:BOUND] Concentration of measure on the sphere and in Gauss space (L2): Levy's isoperimetric inequality, concentration of Lipschitz functions, Gaussian isoperimetry. Dvoretzky-Milman: every high-dimensional body has a nearly Euclidean section of dimension $c\log n$, and the Milman proof by concentration plus a net (L2).
4. [NEW] John's ellipsoid and Lowner ellipsoid; isotropic position; volume ratio; Santalo and the reverse Santalo (Bourgain-Milman) inequality (L1).
5. [NEW] Log-concave measures: Prekopa-Leindler (L3 in one dimension, L2 in general), Borell's characterization, isotropic constant $L_K$. The slicing problem is the question whether $L_K\le C$. The chain KLS conjecture $\Rightarrow$ thin shell $\Rightarrow$ slicing (L2 statements, L1 proofs).
6. [MOVE:RANDOMIZE] Stochastic localization (L1-L2): Eldan's idea of continuously tilting a log-concave measure by a random linear function to reach a point mass. Chen's near-resolution of KLS, Klartag's improvement to a polylogarithmic constant, and the resolution of slicing by Guan and Klartag-Lehec. What is still open: KLS itself.
7. [NEW] Algorithms: volume computation in high dimension and the connection of KLS to the mixing time of hit-and-run (L1).

## Problems
**P1** [forge · prove · tags: COMPACTIFY] @beat-1 — Prove Blaschke's selection theorem and the existence of a minimal-width body in a class by compactness. *Why:* the reader owns the compactness step used in every existence proof for bodies.
**P2** [forge · prove · tags: BOUND, EXTREMIZE] @beat-1 — Show that Brunn-Minkowski gives the Euclidean isoperimetric inequality via the Minkowski sum with a ball. *Why:* the third proof of the keystone.
**P3** [wield · compute · tags: BOUND] @beat-3 — Show that for a random point on $S^{n-1}$, the first coordinate is of order $1/\sqrt n$ with probability bounded away from zero and larger than $t/\sqrt n$ with probability at most $e^{-t^2/2}$. *Why:* the first quantitative picture of concentration.
**P4** [forge · prove · tags: BOUND, RANDOMIZE] @beat-3 — Prove that a Lipschitz function on the sphere is within $\varepsilon$ of its median except on a set of measure $2e^{-cn\varepsilon^2}$, assuming Levy's inequality, and deduce the existence of nearly constant sections. *Why:* the engine of Dvoretzky's theorem.
**P5** [forge · prove · tags: BOUND] @beat-5 — Prove Prekopa-Leindler in dimension one and deduce Brunn-Minkowski for sets. *Why:* log-concavity and Brunn-Minkowski are the same inequality.
**P6** [probe · compute · tags: EXTREMIZE] @beat-5 — Compute the volume of the central hyperplane sections of the cube $[-1/2,1/2]^n$ in the direction $(1,\dots,1)/\sqrt n$ and of the section orthogonal to a coordinate, and note that the second is the minimum over all directions (Vaaler). *Why:* the slicing constant at its simplest, with a visible gap in the other direction.
**P7** [connect · explain · tags: DUALIZE] @beat-5 — Explain why the isotropic constant is invariant under invertible linear maps, then compute it for the cube and find its limit for the ball as $n\to\infty$ ($1/\sqrt{12}$ and $1/\sqrt{2\pi e}$). *Why:* the reader sees the constant at the two classical bodies.

## Leaves the reader with
- Terms: Hausdorff metric, mixed volume, support function, isotropic position, log-concave measure, isotropic constant, thin shell, stochastic localization.
- Results: Blaschke selection; Brunn-Minkowski from Prekopa-Leindler; concentration on the sphere; Dvoretzky-Milman (L2); the slicing problem is solved (statement and architecture).

## Removal test
Without this rung D-MG loses its high-dimensional core and its link to D-FA and D-ML (concentration, random sections).

## Builder notes
Follow Artstein-Avidan-Giannopoulos-Milman for beats 3 to 5 and Schneider for beats 1 and 2. For beat 6 present the Klartag-Lehec paper's abstract and structure, not its proofs. Check at build time: the exact state of KLS, the best slicing and thin-shell constants, and whether the slicing result has been published.

---

---
id: R-MG-02
title: 'Discrete geometry: packing, tiling, incidences and rigidity'
kind: field
hours: 22
requires: [T11.05, T11.04, T10.11, T06.07]
destinations: [D-MG, D-CO]
moves_used: [BOUND, TRANSLATE, EXTREMIZE, DUALIZE, DOUBLE-COUNT]
cast: [solids, roots-of-unity, torus]
sources: ['Matousek, Lectures on Discrete Geometry, GTM 212, Springer 2002', 'Conway and Sloane, Sphere Packings, Lattices and Groups, 3rd ed., Springer 1999', 'Cohn, A conceptual breakthrough in sphere packing, Notices of the AMS 64 (2017)', 'Viazovska, The sphere packing problem in dimension 8, arXiv:1603.04246', 'Cohn, Kumar, Miller, Radchenko and Viazovska, The sphere packing problem in dimension 24, arXiv:1603.06518', 'Guth, Polynomial Methods in Combinatorics, AMS University Lecture Series 64, 2016', 'Guth and Katz, On the Erdos distinct distance problem in the plane, arXiv:1011.4105', 'Smith, Myers, Kaplan and Goodman-Strauss, An aperiodic monotile, arXiv:2303.10798']
---
# R-MG-02 Discrete geometry: packing, tiling, incidences and rigidity

## Purpose
The reader learns the main problems of discrete geometry and the three kinds of tool that settled recent ones: Fourier analysis with modular forms, the polynomial method, and computer-assisted proof. It opens the literature on sphere packing and kissing numbers, aperiodic tilings, incidence bounds, and rigidity of frameworks. It is also an optional rung for D-CO.

## Reader arrives knowing
- Convexity, lattice points, Pick and Ehrhart, Szemeredi-Trotter (T11.05).
- Polynomial method: finite-field Kakeya and cap sets (T11.04).
- Fourier transform on $\mathbb R^n$, Poisson summation, the Gaussian as its own transform (T06.07).
- Modular forms and theta functions (T10.11).

## Narrative arc
- Hook: oranges stacked in a pyramid were conjectured by Kepler in 1611 to be the densest packing of balls; a proof appeared in 1998 and a fully computer-verified one in 2014. Yet the densest packings in dimensions 8 and 24 were found by a different route, in 2016, by a short Fourier argument built from modular forms.
- Turn: a packing problem is an extremal problem whose dual is a function with sign conditions; when the dual optimum is exhibited and the primal matches it, one has a proof.
- Payoff: the reader can follow the Cohn-Elkies linear programming bound, the shape of Viazovska's magic function, and the polynomial partitioning argument for distinct distances.

## Beats
1. [NEW] Lattices and packings: density, Minkowski's theorem, Minkowski-Hlawka (L2), lattices $E_8$ and Leech as cast members of discrete geometry. Lower bounds by random lattices, the recent improvements (Campos, Jenssen, Michelen and Sahasrabudhe; Klartag) at a statement level (L1); upper bounds of Kabatiansky-Levenshtein (L1).
2. [MOVE:DUALIZE] The Cohn-Elkies linear programming bound (L2 with proof): a function $f$ on $\mathbb R^n$ with $f\le0$ outside radius $r$, $\hat f\ge0$ and $f(0)=\hat f(0)>0$ bounds the density by $\operatorname{vol}(B_{r/2})$. Kernel: Poisson summation over the lattice turns the sign conditions into an inequality on the number of points.
3. [MOVE:TRANSLATE] Viazovska's solution in dimension 8 and its extension to dimension 24 (L1-L2): the magic function is built from quasi-modular forms as an eigenfunction of the Fourier transform; the kernel is to ask that $f$ vanish at all $\sqrt{2k}$ lengths of $E_8$ and that Fourier transform be $\pm$ itself.
4. [NEW] Kepler's conjecture: Fejes Toth, Hales's proof and the formal verification Flyspeck (L1). The role of computers and what formal verification certifies.
5. [NEW] Tilings: the periodic tilings of the plane (wallpaper groups); Wang tiles and Berger's undecidability (L1); Penrose tilings and cut-and-project (L2); the aperiodic monotile of Smith, Myers, Kaplan and Goodman-Strauss (L1).
6. [MOVE:DOUBLE-COUNT] Incidences and the polynomial method: crossing lemma and Szemeredi-Trotter recalled, polynomial partitioning (L2), Guth-Katz's $\Omega(n/\log n)$ bound on distinct distances (statement and architecture, L1-L2); the connection to Kakeya sets (L1).
7. [NEW] Rigidity: Cauchy's theorem for convex polyhedra (L2 with proof), infinitesimal rigidity, the rigidity matrix, Maxwell counting and Laman's theorem in the plane (L2).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove Minkowski's convex body theorem and use it to show every lattice in $\mathbb R^n$ has a nonzero vector of length at most $2(\det/\omega_n)^{1/n}$. *Why:* the first dimension-free bound on a packing problem.
**P2** [forge · prove · tags: DUALIZE, BOUND] @beat-2 — Prove the Cohn-Elkies bound for lattice packings using Poisson summation. *Why:* the dualization step is reproduced by the reader.
**P3** [wield · compute · tags: COMPUTE, BOUND] @beat-2 — Check that $f(x)=\max(1-|x|,0)$ satisfies the Cohn-Elkies conditions with $r=1$ in dimension 1 (its Fourier transform is $\operatorname{sinc}^2\ge0$) and read off the density bound 1. *Why:* the smallest case where the LP bound is exact, so the reader sees what a magic function does.
**P4** [wield · prove · tags: EXTREMIZE] @beat-5 — Prove by compactness that a finite set of Wang tiles tiles the plane if and only if it tiles every $n\times n$ square, and explain why Berger's undecidability theorem needs aperiodic tile sets to exist. *Why:* the logic of aperiodicity.
**P5** [forge · prove · tags: BOUND, DOUBLE-COUNT] @beat-6 — Prove the Szemeredi-Trotter bound $I(P,L)=O(|P|^{2/3}|L|^{2/3}+|P|+|L|)$ from the crossing lemma. *Why:* the base case that polynomial partitioning generalizes.
**P6** [wield · prove · tags: INDUCT] @beat-7 — Prove Laman's necessary condition $|E|\le2|V|-3$ for subgraphs and rigidity of a triangle-chain framework. *Why:* the counting condition and its inductive construction (Henneberg moves).
**P7** [connect · explain · tags: TRANSLATE] @beat-3 — Count the vectors of $E_8$ of squared length 2, 4 and 6 (240, 2160, 6720) and explain why these theta-series coefficients are the data that the interpolation formula for the magic function must reproduce. *Why:* shows how the magic function is overdetermined.

## Leaves the reader with
- Terms: lattice, packing density, kissing number, linear programming bound, Wang tile, aperiodic tile, polynomial partitioning, rigid framework.
- Results: Minkowski's theorem; Cohn-Elkies bound; Szemeredi-Trotter; Cauchy and Laman (statements); the 8 and 24 dimensional packings (statement and architecture).

## Removal test
Without it D-MG loses packing, tiling and incidence theory, and D-CO's geometry thread.

## Builder notes
Follow Cohn's Notices article for the narrative and Viazovska's paper for the construction. Do not rebuild the full modular form calculus; point to T10.11. Check at build time: new sphere packing lower bounds, kissing number records, and any further aperiodic tile results.

---

---
id: R-MG-03
title: 'Metric spaces with curvature bounds and analysis on metric spaces'
kind: field
hours: 22
requires: [S34, S21, T08.07]
destinations: [D-MG]
moves_used: [COMPACTIFY, APPROXIMATE, EXTEND, TRANSLATE, BOUND]
cast: [hyperbolic-plane, sphere, cantor-set]
sources: ['Burago, Burago and Ivanov, A Course in Metric Geometry, GSM 33, AMS 2001', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Springer 1999', 'Heinonen, Koskela, Shanmugalingam and Tyson, Sobolev Spaces on Metric Measure Spaces, Cambridge University Press 2015', 'Villani, Optimal Transport: Old and New, Springer 2009', 'Gigli and Pasqualetto, Lectures on Nonsmooth Differential Geometry, SISSA Springer Series 2, 2020', 'Mondino and Naber, Structure theory of metric-measure spaces with lower Ricci curvature bounds, arXiv:1405.2222', 'Bruè and Semola, Constancy of the dimension for RCD(K,N) spaces via regularity of Lagrangian flows, arXiv:1804.07128']
---
# R-MG-03 Metric spaces with curvature bounds and analysis on metric spaces

## Purpose
The reader learns to do geometry with no coordinates and no smoothness: only distances, and sometimes a measure. The unit builds Gromov-Hausdorff convergence, the two synthetic notions of curvature (by triangle comparison and by optimal transport), and the calculus of Sobolev functions on metric measure spaces. It opens the literature on Alexandrov spaces, CAT($\kappa$) spaces, $\mathrm{RCD}(K,N)$ spaces and their structure theory.

## Reader arrives knowing
- Wasserstein spaces, displacement convexity, entropy, and the idea of Ricci curvature bounds without smoothness (S34).
- Hausdorff measure, rectifiable sets, BV and the coarea formula (S21).
- Riemannian curvature, sectional and Ricci, Jacobi fields (T08.07).

## Narrative arc
- Hook: a sequence of smooth Riemannian manifolds with Ricci curvature bounded below can converge, in a sense Gromov made precise, to a space with cone points and no tangent plane there. What can be said about the limit?
- Turn: curvature has two definitions that survive the loss of smoothness: comparison of triangles with a model space, and convexity of entropy along optimal transport. Both are closed under Gromov-Hausdorff limits.
- Payoff: the reader can say what $\mathrm{RCD}(K,N)$ means, why it is stable, and what the structure theory says about tangent cones, rectifiability and dimension.

## Beats
1. [MOVE:COMPACTIFY] Length and geodesic spaces, the Hopf-Rinow theorem for them (L3), the Gromov-Hausdorff distance, Gromov's precompactness theorem for doubling spaces (L3), and measured Gromov-Hausdorff convergence. Kernel: a doubling space is covered by boundedly many small balls, so a diagonal sequence of finite nets converges.
2. [NEW] Curvature bounded above: CAT($\kappa$) spaces by comparison triangles (L3 on definition), convexity of distance, uniqueness of geodesics, Cartan-Hadamard for metric spaces (L2). The cast hyperbolic plane and trees as CAT($0$) and CAT($-1$) spaces.
3. [NEW] Curvature bounded below: Alexandrov spaces, Toponogov and Bishop-Gromov in the synthetic setting, Hausdorff dimension, tangent cones (L2); Burago-Gromov-Perelman and collapse (L1).
4. [MOVE:TRANSLATE] Lott-Sturm-Villani: the curvature-dimension condition $\mathrm{CD}(K,N)$ as convexity of entropy along Wasserstein geodesics; stability under measured Gromov-Hausdorff limits (L2 proof idea); Riemannian curvature-dimension $\mathrm{RCD}(K,N)$ by adding linearity of the heat flow (infinitesimally Hilbertian spaces); Bakry-Emery and the Bochner inequality as an equivalent formulation (L2).
5. [MOVE:EXTEND] Analysis on metric measure spaces: upper gradients, Newtonian and Cheeger Sobolev spaces, Cheeger's differentiation theorem for doubling spaces with a Poincare inequality (L2), Cheeger energy as the $L^2$ gradient flow of the heat equation (L2). Kernel: a Lipschitz function on such a space has an almost-everywhere gradient in each chart of a countable atlas.
6. [NEW] Structure theory (L1-L2): Cheeger-Colding for Ricci limits; tangent cones of $\mathrm{RCD}(K,N)$ spaces; Mondino-Naber's rectifiability; the constancy of dimension of Bruè and Semola; rectifiability by delta-splitting maps of Bruè, Pasqualetto and Semola. State the open questions: structure of singular sets and boundaries.

## Problems
**P1** [forge · prove · tags: COMPACTIFY] @beat-1 — Prove that a complete locally compact length space is geodesic (Hopf-Rinow-Cohn-Vossen) by an Arzela-Ascoli argument. *Why:* compactness gives existence of shortest paths in every later unit.
**P2** [wield · prove · tags: COMPACTIFY, BOUND] @beat-1 — Show that the flat tori $\mathbb R^2/(\mathbb Z\times\varepsilon\mathbb Z)$ converge in the Gromov-Hausdorff sense to the circle $\mathbb R/\mathbb Z$ as $\varepsilon\to0$. *Why:* the basic collapsing example, with a limit of smaller dimension.
**P3** [forge · prove · tags: BOUND] @beat-2 — Prove that in a CAT(0) space geodesics are unique and the distance function between geodesics is convex. *Why:* the main consequence of the definition.
**P4** [wield · construct · tags: TRANSLATE] @beat-2 — Show that a metric tree is CAT($\kappa$) for every $\kappa$ and that the sphere of radius 1 is not CAT(0). *Why:* shows the two sides of the comparison.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Show $\ell^\infty$ on $\mathbb R^2$ with Lebesgue measure satisfies $\mathrm{CD}(0,N)$ but not $\mathrm{RCD}(0,N)$, and say which axiom fails. *Why:* the point of the added Hilbertian condition.
**P6** [wield · prove · tags: APPROXIMATE] @beat-5 — Prove that on $\mathbb R^n$ the Newtonian space $N^{1,p}$ equals the usual $W^{1,p}$, and that the minimal upper gradient is $|\nabla f|$. *Why:* the new definitions reduce to the old ones.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Say how a collapsed limit of surfaces with Gauss curvature at least $-1$ (a flat torus shrinking to a circle) can still be an $\mathrm{RCD}$ space of lower dimension, and what the constancy of dimension theorem does and does not say about it. *Why:* the structure theorems apply to non-collapsed and collapsed limits differently.

## Leaves the reader with
- Terms: length space, Gromov-Hausdorff distance, comparison triangle, CAT($\kappa$), Alexandrov space, $\mathrm{CD}(K,N)$, $\mathrm{RCD}(K,N)$, upper gradient, Cheeger energy.
- Results: Hopf-Rinow for length spaces; Gromov precompactness; stability of $\mathrm{CD}$ (idea); Cheeger's differentiation theorem (statement); structure theorems (statements).

## Removal test
Without this rung D-MG loses the synthetic-curvature thread and its bridge to D-DG and D-AP.

## Builder notes
Use Burago-Burago-Ivanov for beats 1-3, Villani for the CD condition, and Gigli-Pasqualetto for nonsmooth calculus. Follow the Mondino-Naber paper only for its statements. Check at build time: whether the structure theory of boundaries and of non-collapsed spaces has been revised, and the current best form of stability under convergence.

---

---
id: R-MG-04
title: 'Sub-Riemannian geometry and metric embeddings'
kind: field
hours: 20
requires: [S21, S34, T08.07, T09.01]
destinations: [D-MG]
moves_used: [LINEARIZE, BOUND, APPROXIMATE, OBSTRUCT, EXTEND]
cast: [torus, graphs, function-spaces]
sources: ['Montgomery, A Tour of Subriemannian Geometries, Their Geodesics and Applications, AMS 2002', 'Agrachev, Barilari and Boscain, A Comprehensive Introduction to Sub-Riemannian Geometry, Cambridge University Press 2020', 'Capogna, Danielli, Pauls and Tyson, An Introduction to the Heisenberg Group and the Sub-Riemannian Isoperimetric Problem, Birkhauser 2007', 'Pansu, Metriques de Carnot-Caratheodory et quasiisometries des espaces symetriques de rang un, Annals of Math. 129 (1989)', 'Matousek, Lectures on Discrete Geometry, GTM 212, Springer 2002, ch. 15', 'Naor, An introduction to the Ribe program, Japanese Journal of Mathematics 7 (2012)', 'Cheeger, Kleiner and Naor, Compression bounds for Lipschitz maps from the Heisenberg group to L_1, arXiv:0910.2026', 'Naor and Young, Vertical versus horizontal perimeter, arXiv:1701.00620']
---
# R-MG-04 Sub-Riemannian geometry and metric embeddings

## Purpose
The reader meets two ways in which a metric space can be unlike a Riemannian manifold: it can be built from a bracket-generating distribution of allowed directions (sub-Riemannian geometry), or it can be a finite space whose geometry is studied through its maps into Hilbert space and $\ell^1$ (metric embeddings). The link between them is the Heisenberg group, the space where the two questions meet and where a basic question about computer-science algorithms found a geometric answer. The unit opens the literature on Carnot groups, Pansu differentiation, distortion of embeddings and the sparsest cut problem.

## Reader arrives knowing
- Hausdorff dimension, rectifiable sets, and the coarea formula (S21).
- Wasserstein distance and transport-entropy inequalities (S34).
- Riemannian metrics, geodesics, vector fields and Lie brackets (T08.07, T08.04).
- Banach spaces, $\ell^p$ and $L^p$ (T09.01).

## Narrative arc
- Hook: in the Heisenberg group you may move only east-west and north-south in the horizontal plane, yet a closed horizontal loop lifts to a vertical displacement equal to its area. Every pair of points is joined, and the resulting metric has Hausdorff dimension 4 inside a 3-dimensional space.
- Turn: the metric is not bi-Lipschitz to any Euclidean space, and, with more work, not to any subset of $L^1$. A finite combinatorial question (the sparsest cut of a graph) is tied to that geometric fact.
- Payoff: the reader can follow how bi-Lipschitz non-embedding of the Heisenberg group is used to bound the performance of an approximation algorithm.

## Beats
1. [NEW] Sub-Riemannian structures: distributions, horizontal curves, the Carnot-Caratheodory distance, the Chow-Rashevskii theorem (L2 with proof idea by flows of vector fields), the Heisenberg group $\mathbb H^1$ as the model (L3), dilations, the Hausdorff dimension $4$.
2. [MOVE:LINEARIZE] Carnot groups and their Lie algebras (stratified), Pansu's theorem: Lipschitz maps between Carnot groups are differentiable almost everywhere, with the derivative a graded homomorphism (L2, idea via Rademacher and blow-up); tangent cones (L1); Pansu's quasi-isometric rigidity (L1). Kernel: dilate to blow up, and the limit map commutes with dilations.
3. [MOVE:APPROXIMATE] Finite metric spaces and distortion: bi-Lipschitz embedding, Frechet embedding, Bourgain's theorem (embedding into $\ell^2$ with distortion $O(\log n)$, L3 proof), Johnson-Lindenstrauss lemma (L3), and Assouad's theorem for snowflakes of doubling spaces (L2).
4. [MOVE:EXTEND] Lipschitz extension: Kirszbraun's theorem for Hilbert space (L2), the Lee-Naor and Johnson-Lindenstrauss-Schechtman theorems (L1), the concept of Lipschitz extendability, and the Ribe program: translate local Banach space properties into purely metric ones (L1).
5. [MOVE:OBSTRUCT] Non-embedding: expanders do not embed into $\ell^2$ with bounded distortion (L3, via Poincare inequality); Enflo's type obstruction; the Heisenberg group does not embed bi-Lipschitzly into $L^1$ (Cheeger-Kleiner, statement and idea via differentiation and the perimeter calculus); compression bounds of Cheeger-Kleiner-Naor, and the sharp vertical versus horizontal perimeter inequality of Naor and Young (L1).
6. [NEW] Sparsest cut and the Goemans-Linial conjecture: what it said, how $\ell^1$-embeddings give approximation, and how the Heisenberg group, through a snowflaked metric of negative type that does not embed in $L^1$, gives a counterexample (attributed from memory to Lee and Naor, using Cheeger and Kleiner; Khot and Vishnoi gave another; the builder must verify before writing; L1).
7. [NEW] Coarse geometry: quasi-isometry and coarse embeddings, property A and asymptotic dimension (L1), with S19 as an optional companion.

## Problems
**P1** [forge · prove · tags: APPROXIMATE] @beat-1 — With the normalization $dz=\tfrac12(x\,dy-y\,dx)$ on horizontal curves, show that the shortest horizontal path from $(0,0,0)$ to $(0,0,t)$ projects to a circle enclosing area $t$, so has length $\sqrt{4\pi t}$. *Why:* the isoperimetric problem of Dido hidden inside the metric.
**P2** [forge · prove · tags: LINEARIZE] @beat-1 — Prove the ball-box estimate $d((0,0,0),(x,y,z))\simeq |x|+|y|+|z|^{1/2}$ and deduce the Hausdorff dimension is 4. *Why:* the dimension count that makes the space non-Euclidean.
**P3** [forge · prove · tags: APPROXIMATE, BOUND] @beat-3 — Prove Bourgain's embedding theorem for $n$-point metric spaces into $\ell^2$ with distortion $O(\log n)$, by Frechet embeddings with random subsets. *Why:* the reader owns the template for all upper bounds.
**P4** [wield · prove · tags: APPROXIMATE, BOUND] @beat-3 — Prove the Johnson-Lindenstrauss lemma, with target dimension $O(\varepsilon^{-2}\log n)$, by a Gaussian random projection and concentration. *Why:* the dimension-reduction template.
**P5** [forge · prove · tags: OBSTRUCT] @beat-5 — Show an $n$-vertex $d$-regular expander embeds into $\ell^2$ only with distortion $\Omega(\log n)$. *Why:* the first non-embedding by a Poincare inequality.
**P6** [probe · counterexample · tags: OBSTRUCT, BOUND] @beat-1 — Show that the identity from $\mathbb R^3$ with the Euclidean metric to $\mathbb H^1$ with its sub-Riemannian metric is not Lipschitz, and that no bi-Lipschitz map between them exists. *Why:* the first obstruction, by dimension 3 versus 4.
**P7** [connect · explain · tags: EXTEND] @beat-4 — Say why Kirszbraun's theorem fails for maps between general Banach spaces, with an example, and what replaces it. *Why:* extension requires Hilbert structure, which is what the Ribe program tracks.

## Leaves the reader with
- Terms: horizontal curve, Carnot-Caratheodory distance, Carnot group, Pansu derivative, distortion, Lipschitz extension, doubling, snowflake, sparsest cut.
- Results: Chow-Rashevskii (idea); Bourgain; Johnson-Lindenstrauss; non-embedding of expanders into $\ell^2$; non-embedding of $\mathbb H^1$ into $L^1$ (statement and idea).

## Removal test
Without this rung D-MG loses the analysis-on-groups and embedding thread, and D-CS and D-GR lose a bridge to geometry.

## Builder notes
Use Agrachev-Barilari-Boscain for beat 1 and Matousek ch. 15 for beat 3. For beat 5 and 6 read the Cheeger-Kleiner-Naor and Naor-Young introductions and state attributions exactly as they do. Check at build time: any improvements in the Goemans-Linial story and in distortion bounds for the Heisenberg group.

---

---
id: D-CV
title: 'Complex variables'
arxiv: math.CV
msc: ['30', '31', '32', '37F']
ladder: [S01, S07, S08, R-CV-01, R-CV-02, R-CV-03, F1, F2]
optional: [S22, S06, S05]
hours: 200
as_of: '2026-12'
---
# D-CV Complex variables

## Scope
Complex analysis in the trunk (T07.01 to T07.06) is the theory of one holomorphic variable. Research in math.CV is much wider. It has three centers of gravity.
- **Several complex variables.** Holomorphic functions of $z_1,\dots,z_n$ behave very differently: they extend across holes (Hartogs), domains have their own natural functions (domains of holomorphy), and the key analytic tool is the $\bar\partial$-equation with weighted $L^2$ estimates. Related: extension theorems, multiplier ideals, Bergman kernels, and CR geometry.
- **Pluripotential theory and complex geometry.** Plurisubharmonic functions, the complex Monge-Ampere operator, Kahler potentials, singular Kahler-Einstein metrics, K-stability, and Kobayashi hyperbolicity.
- **One-variable geometry and dynamics.** Riemann surfaces, quasiconformal maps, Teichmuller theory, Kleinian groups, and iteration of rational maps (the Mandelbrot set).

Neighbors: D-AG (the algebraic side: multiplier ideals, vanishing theorems, hyperbolicity), D-DG (Kahler geometry and canonical metrics), D-DS (holomorphic dynamics, Teichmuller dynamics), D-CA and D-AP (harmonic analysis, elliptic equations), D-NTA (complex tori, modular forms), D-GT (Teichmuller space, mapping class groups).

## The ladder
Trunk units the reader needs if some were skipped: T07.01 to T07.06 (one-variable complex analysis), T08.01 to T08.03 and T08.08 (manifolds, forms, Hodge theory), T09.05 to T09.08 (Sobolev and elliptic theory), T09.10 (chaotic dynamics), T10.09 (curves and Riemann surfaces).

1. **S01 Sheaf theory and cohomology** (20 h). Dolbeault theory is sheaf cohomology; coherent analytic sheaves appear in multiplier ideals.
2. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Fredholm and regularity theory on compact manifolds, which the $\bar\partial$-method uses.
3. **S08 Complex manifolds and Kahler geometry** (22 h). Almost complex structures, Dolbeault and Hodge decomposition, Kodaira vanishing.
4. **R-CV-01 Several complex variables and the d-bar problem** (24 h). Hartogs, pseudoconvexity, Hormander's $L^2$ method, extension theorems, multiplier ideals, Kobayashi metric.
5. **R-CV-02 Pluripotential theory, complex Monge-Ampere equations and positivity** (22 h). Currents, Bedford-Taylor, Yau's theorem, Kahler potentials, hyperbolicity.
6. **R-CV-03 Quasiconformal maps, Teichmuller theory and holomorphic dynamics** (22 h). Beltrami equation, Teichmuller space, Julia and Mandelbrot sets, Sullivan's theorem. This rung is independent of R-CV-01 and R-CV-02 and may be taken first by a reader aimed at one-variable geometry and dynamics.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S22 harmonic analysis (singular integrals behind the Beurling transform and Bergman projections; the skeleton lists it "light"); S06 for Chern classes in positivity; S05 for the algebraic-geometry side of vanishing theorems.

## Frontier seed
Every arXiv identifier below was opened in December 2026 and its abstract or title and author line read; summaries follow the abstracts unless marked.

### Landmark results
1. **Strong openness conjecture** (Guan and Zhou, 2013). For a plurisubharmonic function $\varphi$, the set of $c>0$ with $e^{-c\varphi}$ locally integrable is open; proved in the strong form of Demailly's conjecture. arXiv:1311.3781.
2. **Optimal $L^2$ extension and the Suita conjecture** (Blocki, 2013; Guan and Zhou, 2013; Berndtsson and Lempert, 2014). Ohsawa-Takegoshi extension with the optimal constant; consequences include Suita's conjecture on Bergman kernels and logarithmic capacity and its equality case. Blocki: Invent. Math. 193 (2013), doi:10.1007/s00222-012-0423-2; Guan-Zhou: arXiv:1310.7169; Berndtsson-Lempert: arXiv:1407.4946.
3. **Kobayashi's hyperbolicity conjecture** (Siu, 2012; Brotbek, 2016). Brotbek proves that a general sufficiently ample hypersurface in a smooth projective variety is Kobayashi hyperbolic; Deng gives effective degree bounds for the Debarre and Kobayashi conjectures. Siu: arXiv:1209.2723; Brotbek: arXiv:1604.00311; Deng: arXiv:1703.07560; Demailly's survey: arXiv:1801.04765 (survey title read, content not re-read).
4. **Canonical Kahler metrics and properness** (Chen and Cheng, 2018; Darvas and Rubinstein, 2015). For discrete automorphism group, existence of constant scalar curvature Kahler metrics and properness of the $K$-energy are tied to the non-existence of destabilizing geodesic rays; Darvas-Rubinstein give counterexamples to Tian's original properness conjecture with continuous automorphisms, and replace it by a corrected form. arXiv:1801.00656, arXiv:1506.07129. Background: Berman-Boucksom-Guedj-Zeriahi, arXiv:0907.4490; Darvas's survey, arXiv:1902.01982.
5. **Mandelbrot set and Julia sets** (Dudko and Lyubich, 2018; Avila and Lyubich, 2015). The Mandelbrot set is locally connected at certain infinitely renormalizable satellite parameters, and the Julia sets there have positive area; Feigenbaum quadratic polynomials with Julia sets of positive Lebesgue measure. arXiv:1808.10425, arXiv:1504.02986.
6. **Orbit closures in moduli spaces** (Eskin and Mirzakhani, 2013; Eskin, Mirzakhani, Mohammadi, 2013). Invariant measures and orbit closures for the $SL_2(\mathbb R)$ action on moduli spaces of abelian differentials, with unipotent-flow-style rigidity. arXiv:1302.3320, arXiv:1305.3015.

### Active programs and open problems
- The MLC conjecture (local connectivity of the Mandelbrot set) and the density of hyperbolicity in the quadratic family; renormalization of polynomial-like and pacman maps.
- Green-Griffiths-Lang conjectures: that varieties of general type have a proper subvariety containing all entire curves; Kobayashi hyperbolicity of complements of curves in projective surfaces and of generic hypersurfaces with effective bounds.
- Extension theorems and multiplier ideals: effective versions, the openness conjectures in all settings, optimal constants for non-reduced and singular centers.
- Canonical Kahler metrics: the Yau-Tian-Donaldson conjecture for cscK metrics in general, singular Kahler-Einstein metrics, and the geometry of the space of Kahler potentials.
- Bergman kernels and CR geometry: asymptotics, Szego projections, sub-Riemannian geometry of boundaries [no verified source opened].
- Teichmuller dynamics: classification of orbit closures in strata in all genus, and the geometry of the Weil-Petersson metric.
- Quasiconformal analysis and conformal dimension [no verified source opened].

### On-ramps
- Hormander, *An Introduction to Complex Analysis in Several Variables*, 3rd ed. (North-Holland, 1990).
- Demailly, *Complex Analytic and Differential Geometry* (online book, Institut Fourier).
- Krantz, *Function Theory of Several Complex Variables*, 2nd ed. (AMS Chelsea, 2001).
- Milnor, *Dynamics in One Complex Variable*, 3rd ed. (Princeton, 2006); Carleson and Gamelin, *Complex Dynamics* (Springer, 1993).
- Ahlfors, *Lectures on Quasiconformal Mappings*, 2nd ed. (AMS, 2006); Hubbard, *Teichmuller Theory*, vol. 1 (Matrix Editions, 2006).
- Darvas, Geometric pluripotential theory on Kahler manifolds, arXiv:1902.01982.

### Where the field talks
arXiv math.CV (with math.AG, math.DS, math.DG cross-lists); journals: Annals, Invent. Math., Acta Math., J. Geom. Anal., Math. Ann., Ann. Inst. Fourier, Ergodic Theory Dynam. Systems; the Several Complex Variables seminars at Michigan and Princeton and the Madrid and Wuppertal meetings [not opened]; Current Developments in Mathematics talks on dynamics and canonical metrics.

## F1 Frontier map: instructions for this field
Search arXiv math.CV for the last 24 months and cross-lists in math.AG and math.DS. Threads to cover: (1) $L^2$ methods, extension and openness; (2) pluripotential theory and Monge-Ampere equations on singular spaces; (3) cscK, Kahler-Einstein and K-stability; (4) Kobayashi hyperbolicity and the Green-Griffiths-Lang conjectures, including recent work on surfaces (an arXiv title on Kobayashi hyperbolicity of general surfaces via the Poincare problem appeared in a search; it was not opened and is an unverified lead); (5) holomorphic dynamics, renormalization and MLC; (6) Teichmuller theory and dynamics; (7) Bergman kernels and CR geometry. Verify each seed result still stands and look for follow-ups, especially on the Mandelbrot set and on hyperbolicity bounds.

## F2 Apprenticeship: candidate papers and starter questions
Papers (refresh at build time):
- Berndtsson and Lempert (arXiv:1407.4946): a short proof of Ohsawa-Takegoshi with sharp estimates; reproduce the one-dimensional case and the use of a twisted $\bar\partial$ equation.
- Guan and Zhou on strong openness (arXiv:1311.3781): reproduce the one-variable case of strong openness and the use of the multiplier ideal.
- Avila and Lyubich (arXiv:1504.02986): reproduce the geometric lemma on thin Julia sets in the quadratic family at a hyperbolic example.
- Darvas and Rubinstein (arXiv:1506.07129): reproduce the counterexample structure on a toric or homogeneous model.
Starter exercises:
1. Compute the Bergman kernel of the unit disc, the ball and the bidisc, and check the Suita inequality for the disc (known).
2. Compute multiplier ideals and jumping numbers of monomial and quasi-homogeneous weights (known; compare with the log canonical threshold literature).
3. Compute the Kobayashi pseudometric of annuli and of the punctured disc (known).
4. Plot the Mandelbrot set near a satellite parameter of bounded type and count periods of hyperbolic components (computation).
5. Find the extremal quasiconformal map on a torus with a slit (possibly known; search first).

## Honest notes
- The skeleton's five field-rung topics were compressed to three because three rungs were assigned. Geometric function theory and hyperbolicity are folded into R-CV-01 (Kobayashi metric) and R-CV-02 (positivity); Kleinian groups, CR geometry and conformal dimension are not covered at all. Complex dynamics beyond the quadratic family and holomorphic dynamics in several variables (Bedford-Smillie, Dinh-Sibony) are not covered.
- S22 harmonic analysis is listed optional; R-CV-03 quotes the $L^p$ bounds for the Beurling transform instead of proving them.
- The ladder reaches the introductions of current papers; the full proofs of Ohsawa-Takegoshi in sharp form, strong openness, Yau's theorem, Teichmuller's theorem, and Brotbek's theorem are out of reach in about 200 hours.
- Descriptions of Siu's theorem, Demailly's survey, Blocki's paper and the Eskin-Mirzakhani theorem come from the abstracts read for Guan-Zhou, Brotbek, Deng, Chen-Cheng, Darvas-Rubinstein, Dudko-Lyubich, Avila-Lyubich and EMM; for Siu, Demailly, Blocki and Eskin-Mirzakhani (arXiv:1302.3320) only titles and authors were read.

---

---
id: R-CV-01
title: 'Several complex variables and the d-bar problem'
kind: field
hours: 24
requires: [S08, S07, S01]
destinations: [D-CV]
moves_used: [EXTEND, DUALIZE, BOUND, LOCALIZE, EXTREMIZE]
cast: [hyperbolic-plane, sphere, projective-plane]
sources: ['Hormander, An Introduction to Complex Analysis in Several Variables (3rd ed., North-Holland, 1990)', 'Demailly, Complex Analytic and Differential Geometry (online book, Institut Fourier)', 'Krantz, Function Theory of Several Complex Variables (2nd ed., AMS Chelsea, 2001)', 'Berndtsson and Lempert, A proof of the Ohsawa-Takegoshi theorem with sharp estimates, arXiv:1407.4946', 'Guan and Zhou, A solution of an L2 extension problem with optimal estimate and applications, arXiv:1310.7169']
---
# R-CV-01 Several complex variables and the d-bar problem

## Purpose
After this rung the reader can explain why several complex variables is not one variable repeated, can solve $\bar\partial u=f$ with weighted $L^2$ estimates, and can use the resulting extension theorems and multiplier ideals. It opens the research literature on $L^2$ methods, the Ohsawa-Takegoshi theorem and its sharp forms, and Kobayashi hyperbolicity.

## Reader arrives knowing
- Holomorphic functions, Cauchy's theorem and the Riemann mapping theorem in one variable (T07.01 to T07.05).
- Dolbeault cohomology, Hermitian and Kahler metrics, the Kahler identities (S08).
- Elliptic regularity and Hilbert-space methods on manifolds (S07, T09.04).
- Sheaves and coherent sheaves in outline (S01).

## Narrative arc
- Hook: in one variable any domain can be the natural domain of a holomorphic function. In two variables, a function holomorphic on a shell around a ball extends to the whole ball. The domain "knows" which functions it carries.
- Turn: the right domains are pseudoconvex. To prove that a pseudoconvex domain is a domain of holomorphy one must solve $\bar\partial u=f$ with control, and Hormander's weighted $L^2$ estimate solves it by duality.
- Payoff: the Levi problem, Ohsawa-Takegoshi extension, multiplier ideals and Nadel vanishing, and the sharp constants of the Suita conjecture.
- Cliffhanger: openness of the multiplier ideals themselves.

## Beats
1. [MOVE:EXTEND] Hartogs phenomenon; domains of holomorphy; holomorphic convexity; the Cartan-Thullen theorem (L2). Ball and bidisc are not biholomorphic, by Cartan's uniqueness theorem for circular domains (L2). Kernel: a Cauchy integral in one variable, depending holomorphically on the other variable, supplies the extension.
2. [NEW] Plurisubharmonic functions; the Levi form; pseudoconvexity; equivalence of the definitions for smooth domains (L2); the Levi problem stated.
3. [MOVE:DUALIZE] The $\bar\partial$-problem in one variable by the Cauchy transform; in several variables the compatibility $\bar\partial f=0$; Hormander's $L^2$ estimate for $\bar\partial$ on a pseudoconvex domain with weight $e^{-\varphi}$ and $\varphi$ strictly psh (L3). The proof: the Morrey-Kohn-Hormander identity bounds $\|\bar\partial^*_\varphi\alpha\|^2+\|\bar\partial\alpha\|^2$ below by $\int i\partial\bar\partial\varphi(\alpha,\alpha)e^{-\varphi}$; then Riesz representation gives the solution. Solves the Levi problem (L2).
4. [MOVE:BOUND] The Ohsawa-Takegoshi extension theorem: a holomorphic function on a hypersurface with finite weighted $L^2$ norm extends with a controlled norm (L2, idea through the twisted $\bar\partial$ equation); sharp constants (Blocki, Guan-Zhou, Berndtsson-Lempert) and the Suita conjecture relating the Bergman kernel to the logarithmic capacity (L1).
5. [MOVE:LOCALIZE] Multiplier ideal sheaves $\mathcal J(\varphi)$: the germs $f$ with $|f|^2e^{-\varphi}$ locally integrable; coherence by Hormander and Noetherianity of the local ring (L2); Nadel vanishing and Kodaira vanishing as consequences (L2). Demailly's openness conjecture, proved in the strong form by Guan and Zhou (L1).
6. [NEW] Kobayashi pseudometric and hyperbolicity: Schwarz-Pick as the one-variable case (RETURN:hyperbolic-plane); Brody's theorem (L2); the Green-Griffiths-Lang conjectures stated (L1).

## Problems
**P1** [forge · prove · tags: EXTEND] @beat-1 — Let $f$ be holomorphic on the bidisc $\mathbb D^2$ minus the closed smaller bidisc of radius $1/2$. Show by a Cauchy integral in the second variable that $f$ extends to $\mathbb D^2$. *Why:* the first genuine difference between one and several variables.
**P2** [probe · prove · tags: CPX-T-017] @beat-1 — Show that the ball and the bidisc in $\mathbb C^2$ are not biholomorphic. (Hint: both have transitive automorphism groups, so a biholomorphism may be normalized to fix $0$; by Cartan's theorem it is then linear.) *Why:* the Riemann mapping theorem fails in two variables; Poincare's argument.
**P3** [wield · compute · tags: EXTEND] @beat-2 — Compute the Levi form of $\{{\rm Im}\,w>|z|^2\}$ and of $\{\tfrac12<|z|<1\}\subseteq\mathbb C^2$ along each boundary component, and say which is pseudoconvex. *Why:* the criterion used on examples.
**P4** [forge · prove · tags: DUALIZE] @beat-3 — In one variable, for compactly supported smooth $a$ and smooth $\varphi$, show $\int|a_z-\varphi_za|^2e^{-\varphi}=\int|a_{\bar z}|^2e^{-\varphi}+\int\varphi_{z\bar z}|a|^2e^{-\varphi}$, and deduce the Hormander inequality for $\bar\partial$ on $\mathbb C$. *Why:* the kernel of the whole method, in the simplest case.
**P5** [wield · compute · tags: DUALIZE] @beat-3 — With $\varphi=|z|^2$ on $\mathbb C$, solve $\bar\partial u=1$ by $u=\bar z$ and check how close it comes to the bound $\int|u|^2e^{-\varphi}\le\int|f|^2e^{-\varphi}$. *Why:* a worked estimate, showing the constant is attained.
**P6** [wield · compute · tags: LOCALIZE] @beat-5 — Show the multiplier ideal of $\varphi=c\log|z|^2$ in $\mathbb C^n$ at the origin is the power $\mathfrak m^{\lfloor c-n\rfloor+1}$ of the maximal ideal. *Why:* the simplest multiplier ideals, and a model for the jumping numbers met in D-AG.
**P7** [connect · prove · tags: CPX-T-017] @beat-6 — From the Schwarz-Pick lemma show that the Kobayashi pseudometric of the disc is the Poincare metric, and that of $\mathbb C$ vanishes. *Why:* the one-variable origin of hyperbolicity.

## Leaves the reader with
- Terms: domain of holomorphy, pseudoconvex, plurisubharmonic, Levi form, weighted $L^2$ space, multiplier ideal, Kobayashi pseudometric.
- Results: Hartogs extension; Hormander's $L^2$ estimate (kernel: the Morrey-Kohn-Hormander identity plus Riesz representation); the solution of the Levi problem; Ohsawa-Takegoshi extension (statement and idea); Nadel vanishing; strong openness (statement).

## Removal test
Without it D-CV has no entry to its main modern subject; D-AG loses the analytic route to vanishing theorems and multiplier ideals; D-DG loses the analytic base of Kahler geometry.

## Builder notes
Hormander for beats 1 to 4; Demailly for beats 4 to 6. Pitfall: normalizations of $dd^c$ and of the weight ($e^{-\varphi}$ versus $e^{-2\varphi}$). Check the exact hypotheses of Ohsawa-Takegoshi in the sharp form against Berndtsson-Lempert.

---

---
id: R-CV-02
title: 'Pluripotential theory, complex Monge-Ampere equations and positivity'
kind: field
hours: 22
requires: [R-CV-01, S08, S07]
destinations: [D-CV]
moves_used: [EXTREMIZE, APPROXIMATE, COMPACTIFY, DEFORM, LINEARIZE, OBSTRUCT]
cast: [sphere, projective-plane, hyperbolic-plane]
sources: ['Demailly, Complex Analytic and Differential Geometry (online book), chapters III and VI', 'Kolodziej, The complex Monge-Ampere equation and pluripotential theory (Mem. Amer. Math. Soc. 178, 2005)', 'Darvas, Geometric pluripotential theory on Kahler manifolds, arXiv:1902.01982', 'Berman, Boucksom, Guedj and Zeriahi, A variational approach to complex Monge-Ampere equations, arXiv:0907.4490', 'Blocki, The complex Monge-Ampere operator in pluripotential theory (lecture notes, Jagiellonian University)']
---
# R-CV-02 Pluripotential theory, complex Monge-Ampere equations and positivity

## Purpose
After this rung the reader can define the complex Monge-Ampere operator on bounded plurisubharmonic functions, state and sketch Yau's solution of the Calabi conjecture, and use the pluripotential and variational approach to singular Kahler metrics. The reader can place recent work on constant-scalar-curvature Kahler metrics and on hyperbolicity on the map.

## Reader arrives knowing
- Plurisubharmonic functions, the $\bar\partial$-method, multiplier ideals (R-CV-01).
- Kahler metrics, the Ricci form, the $\partial\bar\partial$-lemma and Hodge theory (S08, S07).
- Elliptic regularity and Schauder estimates (T09.08, S07).
- The Poincare-Lelong idea from one variable (T07.04) and distributions (T06.07).

## Narrative arc
- Hook: in one variable a subharmonic function has a Laplacian that is a positive measure. In several variables the analog is the Monge-Ampere operator $(dd^cu)^n$, nonlinear in $u$, and it is a measure for bounded psh functions only because of integration by parts (Bedford-Taylor).
- Turn: solving $(\omega+dd^c\varphi)^n=e^f\omega^n$ prescribes the Ricci form of a Kahler metric. Yau's theorem solves it; pluripotential methods make it work for singular right-hand sides.
- Payoff: the Calabi-Yau theorem in outline; Kahler potentials as an infinite-dimensional space with geodesics solving a degenerate Monge-Ampere equation; the route to K-stability.
- Cliffhanger: existence of constant scalar curvature Kahler metrics and the properness conjectures.

## Beats
1. [NEW] Currents and positivity: positive $(1,1)$-currents; Poincare-Lelong formula $dd^c\log|f|=[Z_f]$ (L3 in one variable, L2 in general); Lelong numbers; Siu's analyticity of upper level sets (L1). Convention: $dd^c=\tfrac i\pi\partial\bar\partial$ so that $dd^c\log|z|=\delta_0$ on $\mathbb C$.
2. [MOVE:APPROXIMATE] The Bedford-Taylor definition of $(dd^cu)^n$ for locally bounded psh $u$ by approximation and integration by parts; continuity under monotone limits; the comparison principle (L2). Kernel: $dd^cu\wedge T$ is well defined as a current for bounded $u$ and closed positive $T$.
3. [MOVE:EXTREMIZE] Extremal functions and envelopes: the pluricomplex Green function, the Siciak-Zaharjuta function, Perron-Bremermann envelopes solve a homogeneous Monge-Ampere equation off the contact set (L2). Kernel: the upper regularization of a supremum of psh functions is psh.
4. [NEW] Yau's theorem: on a compact Kahler manifold the equation $(\omega+dd^c\varphi)^n=e^f\omega^n$ has a solution by the continuity method with $C^0$, $C^2$ and $C^{2,\alpha}$ estimates (L2 outline); Kolodziej's pluripotential $C^0$ estimate for $L^p$ data (L1). Consequence: every Kahler class on a manifold with $c_1=0$ contains a Ricci-flat metric.
5. [MOVE:COMPACTIFY] The variational approach: finite-energy classes, weak solutions and singular Kahler-Einstein metrics (L1); the space of Kahler potentials as an infinite-dimensional symmetric space with the Mabuchi metric, geodesics as solutions of a homogeneous Monge-Ampere equation on a strip (Semmes, Donaldson) (L2 statement); Darvas's metric completion (L1).
6. [MOVE:OBSTRUCT] Positivity and algebraic geometry: nef and big classes, Demailly's regularization (L1); Tian's properness conjectures and constant scalar curvature Kahler metrics (Darvas-Rubinstein, Chen-Cheng) (L1); jet differentials and the hyperbolicity of general hypersurfaces of high degree (Siu, Brotbek, Deng, Demailly) (L1).

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-3 — Show that for a family $u_\alpha$ of psh functions locally bounded above, the upper semicontinuous regularization of $\sup_\alpha u_\alpha$ is psh. *Why:* the foundation of every envelope construction.
**P2** [forge · prove · tags: LINEARIZE] @beat-2 — Show that $u=\log|z|$ on $\mathbb C^n\setminus\{0\}$ is psh with $dd^cu$ the pullback of the Fubini-Study form of $\mathbb P^{n-1}$, so $(dd^cu)^n=0$ off the origin. *Why:* the standard example of a degenerate solution of the Monge-Ampere equation.
**P3** [wield · compute · tags: LINEARIZE] @beat-1 — Check $dd^c\log|z|=\delta_0$ with $dd^c=\tfrac i\pi\partial\bar\partial$ by a Green's formula computation, and compute the Lelong number at $0$ of $\log|z_1^2+z_2^3|$. *Why:* fixes normalizations and a first Lelong number.
**P4** [wield · prove · tags: LINEARIZE] @beat-4 — If $\omega'=\omega+dd^c\varphi$ is Kahler, show ${\rm Ric}(\omega')={\rm Ric}(\omega)-dd^c\log(\omega'^n/\omega^n)$ and deduce that solving $(\omega+dd^c\varphi)^n=e^f\omega^n$ prescribes the Ricci form. *Why:* why the Monge-Ampere equation is a geometric equation.
**P5** [wield · compute · tags: DEFORM] @beat-5 — On $\mathbb C^n$ compute $(i\partial\bar\partial|z|^2)^n=n!\,2^n$ times Lebesgue measure, and find the solution of $\det(u_{j\bar k})=1$ on the unit ball vanishing on the boundary. *Why:* a worked Dirichlet problem for the operator.
**P6** [probe · explain · tags: OBSTRUCT] @beat-6 — Explain why a compact Kobayashi hyperbolic manifold contains no entire curve, and why every smooth quartic surface in $\mathbb P^3$ (a K3 surface) fails to be hyperbolic, given that every projective K3 surface contains a rational curve (Bogomolov-Mumford). *Why:* tests what hyperbolicity conjectures can and cannot say.

## Leaves the reader with
- Terms: positive current, Lelong number, Monge-Ampere operator, envelope, Kahler potential, energy class, Mabuchi geodesic, K-stability (name).
- Results: Poincare-Lelong; Bedford-Taylor operator and comparison principle; Yau's theorem (outline: the continuity method with a priori estimates); the Mabuchi geodesic equation; statements of the properness and Yau-Tian-Donaldson conjectures.

## Removal test
Without it D-CV cannot reach the active research in pluripotential theory; D-DG loses the analytic proof of the Calabi conjecture; D-AG loses the analytic side of K-stability.

## Builder notes
Demailly for beats 1 to 3, Kolodziej and Blocki for the pluripotential approach, Darvas's survey for beats 5 and 6. Pitfall: $dd^c$ normalizations and the difference between locally bounded and general psh functions. Beat 6 must be refreshed from the literature at build time.

---

---
id: R-CV-03
title: 'Quasiconformal maps, Teichmuller theory and holomorphic dynamics'
kind: field
hours: 22
requires: [T10.09, T09.07, T09.10]
destinations: [D-CV]
moves_used: [DEFORM, EXTREMIZE, COMPACTIFY, SYMMETRIZE, GLUE]
cast: [sphere, torus, hyperbolic-plane, maps-of-circle]
sources: ['Ahlfors, Lectures on Quasiconformal Mappings (2nd ed., AMS University Lecture Series 38, 2006)', 'Hubbard, Teichmuller Theory and Applications to Geometry, Topology, and Dynamics, vol. 1 (Matrix Editions, 2006)', 'Milnor, Dynamics in One Complex Variable (3rd ed., Princeton, 2006)', 'Carleson and Gamelin, Complex Dynamics (Springer, 1993)', 'Dudko and Lyubich, Local connectivity of the Mandelbrot set at some satellite parameters of bounded type, arXiv:1808.10425']
---
# R-CV-03 Quasiconformal maps, Teichmuller theory and holomorphic dynamics

## Purpose
After this rung the reader can solve the Beltrami equation, describe Teichmuller space and its metric, iterate rational maps and describe their Julia sets, and see how quasiconformal deformation unifies these. It opens the literature on the Mandelbrot set, renormalization, and Teichmuller dynamics.

## Reader arrives knowing
- Riemann surfaces, the Riemann-Hurwitz formula and the Riemann-Roch theorem; the canonical divisor (T10.09).
- Montel's theorem, the Schwarz lemma and automorphisms of the disc (T07.05).
- Sobolev spaces and weak derivatives; the Plancherel theorem (T09.07, T04.10).
- Chaotic dynamics: symbolic dynamics, hyperbolic sets, the doubling map (T09.10).

## Narrative arc
- Hook: a conformal map preserves circles at infinitesimal scale. Relax this to ellipses of bounded eccentricity. The class of such maps is much larger and compact, and a family of them can be steered by a measurable function $\mu$.
- Turn: the Beltrami equation $f_{\bar z}=\mu f_z$ has a solution for every measurable $\mu$ with $\|\mu\|_\infty<1$. The space of such $\mu$ modulo trivial ones is Teichmuller space. The same device deforms rational maps.
- Payoff: Teichmuller's theorem on extremal maps; Sullivan's no-wandering-domains theorem; the structure of the Mandelbrot set.
- Cliffhanger: whether the Mandelbrot set is locally connected, and what orbit closures in moduli space look like.

## Beats
1. [NEW] Quasiconformal maps: the geometric and analytic definitions, the dilatation $K$ and Beltrami coefficient $\mu$ with $K=\frac{1+\|\mu\|_\infty}{1-\|\mu\|_\infty}$ (L2); the Grotzsch problem on rectangles and extremal length (L2). Kernel: Cauchy-Schwarz over a rectangle shows a $K$-quasiconformal map of rectangles changes the aspect ratio by at most $K$.
2. [MOVE:DEFORM] The measurable Riemann mapping theorem: for $\|\mu\|_\infty<1$ there is a quasiconformal solution of $f_{\bar z}=\mu f_z$, unique up to Mobius maps (L2). Proof idea: the Beurling transform $S$ is a Fourier multiplier of modulus one, so $(I-\mu S)^{-1}$ is a Neumann series on $L^2$ for small $\|\mu\|_\infty$; the $L^p$ bounds that reach the whole range are quoted (L1). Holomorphic dependence on parameters (Ahlfors-Bers).
3. [MOVE:SYMMETRIZE] Teichmuller space as classes of Beltrami differentials or of marked complex structures; complex dimension $3g-3$ from Riemann-Roch applied to quadratic differentials (L2); Teichmuller's theorem on extremal maps given by quadratic differentials (L2 statement); the Teichmuller metric; the mapping class group and moduli space. The torus: ${\rm Teich}(T^2)=\mathbb H$ and the group is $SL_2(\mathbb Z)$ (L3, RETURN:torus).
4. [MOVE:COMPACTIFY] Holomorphic dynamics: iteration of a rational map on the Riemann sphere; the Fatou set defined by normality, the Julia set as its complement; Julia set is perfect and repelling cycles are dense in it, from Montel (L2); classification of periodic points and Koenigs linearization (L2); Julia sets of $z^2+c$ (RETURN:sphere).
5. [MOVE:GLUE] The Mandelbrot set as the connectedness locus; hyperbolic components and cycle multipliers (L2); the Douady-Hubbard theorem that it is connected and the MLC conjecture (L1); polynomial-like maps and straightening, a use of the measurable Riemann mapping theorem (L1).
6. [MOVE:DEFORM] Sullivan's theorem: a rational map has no wandering Fatou domains (L2 idea). A wandering domain gives an infinite-dimensional space of invariant Beltrami coefficients; a map of degree $d$ has only finite-dimensional deformations (at most $2d-2$ critical points). Kernel: invariant Beltrami coefficients on the grand orbit of a wandering domain.
7. [NEW] The edge (L1): Dudko-Lyubich on local connectivity at satellite parameters; Avila-Lyubich on Lebesgue measure of Feigenbaum Julia sets; Teichmuller dynamics: the $SL_2(\mathbb R)$ action on moduli of abelian differentials and the Eskin-Mirzakhani-Mohammadi orbit-closure theorem.

## Problems
**P1** [wield · compute · tags: DEFORM] @beat-1 — For the affine map $f(x,y)=(ax,y)$, $a>1$, compute $f_z$, $f_{\bar z}$, $\mu$, and $K$. *Why:* the dictionary between the two definitions.
**P2** [forge · prove · tags: EXTREMIZE, BOUND] @beat-1 — Let $f$ be $K$-quasiconformal from the rectangle $[0,a]\times[0,1]$ onto $[0,a']\times[0,1]$ sending horizontal sides to horizontal sides. Prove $a'\le Ka$ using Cauchy-Schwarz along horizontal lines and $|f_x|^2\le KJ_f$. *Why:* the Grotzsch argument, the first extremal theorem.
**P3** [forge · prove · tags: DEFORM] @beat-2 — Show that the Beurling transform is a Fourier multiplier of modulus one (up to the convention for $\hat f$), so $\|S\|_{L^2\to L^2}=1$. Deduce that $f_{\bar z}=\mu(1+f_z)$ has a solution in a suitable space when $\|\mu\|_\infty<1$, by a Neumann series. *Why:* the existence theorem, in the case that uses only Plancherel.
**P4** [wield · compute · tags: DEFORM] @beat-3 — The affine stretch $(x,y)\mapsto(x,ty)$ sends the torus $\mathbb C/(\mathbb Z+i\mathbb Z)$ to $\mathbb C/(\mathbb Z+it\mathbb Z)$. Compute its dilatation and the resulting bound on the Teichmuller distance between $\tau=i$ and $\tau=it$, and say why Teichmuller's theorem makes it an equality. *Why:* the simplest Teichmuller geodesic.
**P5** [wield · prove · tags: DYN-T-027] @beat-4 — For $f(z)=z^2+c$ with $|c|>2$ show the Julia set is a Cantor set on which $f$ is conjugate to the shift on two symbols. *Why:* ties the Julia set to the symbolic dynamics of T09.10.
**P6** [wield · compute · tags: COMPUTE] @beat-5 — For $f_c(z)=z^2+c$ find the 2-cycle and its multiplier $4(c+1)$, and show the set of $c$ with an attracting 2-cycle is the disc $|c+1|<1/4$. *Why:* the first hyperbolic component other than the main cardioid.
**P7** [probe · explain · tags: DEFORM] @beat-6 — A rational map of degree $d$ has $2d-2$ critical points. Explain why this bounds the dimension of the space of $f$-invariant Beltrami coefficients supported on the Julia set and on periodic Fatou components, and what a wandering domain would add. *Why:* the structure of Sullivan's proof.

## Leaves the reader with
- Terms: quasiconformal, dilatation, Beltrami coefficient, extremal length, Teichmuller space, quadratic differential, Fatou and Julia sets, hyperbolic component, wandering domain.
- Results: measurable Riemann mapping theorem (kernel: Beurling transform of norm one); Teichmuller's theorem, stated; Montel gives perfect Julia sets with dense repelling cycles; Sullivan's theorem, idea.

## Removal test
Without it D-CV loses its one-variable geometric and dynamical wing; D-DS loses holomorphic dynamics; D-GT and D-GR lose the analytic side of Teichmuller theory.

## Builder notes
Ahlfors for beats 1 and 2, Hubbard for beat 3, Milnor for beats 4 to 6. Pitfall: the definition of $K$ and the factor of 2 in the Teichmuller metric ($\frac12\log K$). Refresh beat 7 at build time.
