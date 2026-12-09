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
