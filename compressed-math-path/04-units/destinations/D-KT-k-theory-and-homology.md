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
