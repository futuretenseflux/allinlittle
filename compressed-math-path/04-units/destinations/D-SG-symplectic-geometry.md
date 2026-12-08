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
