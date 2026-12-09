---
id: R-MP-05
title: 'Geometry from string theory: mirror symmetry and gauge theory'
kind: field
hours: 22
requires: [S35, S06, S08, S17]
destinations: [D-MP]
moves_used: [TRANSLATE, DUALIZE, COMPUTE, DEFORM, ENCODE]
cast: [torus, projective-plane, cubics]
sources: ['Cox and Katz, Mirror Symmetry and Algebraic Geometry, American Mathematical Society, 1999', 'Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry, Clay Mathematics Monographs 1, 2003', 'Candelas, de la Ossa, Green and Parkes, A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory, Nuclear Physics B 359 (1991), 21-74', 'Nakajima, Toward a mathematical definition of Coulomb branches of 3-dimensional N=4 gauge theories, I, arXiv:1503.03676', 'Guo, Janda and Ruan, Structure of higher genus Gromov-Witten invariants of quintic 3-folds, arXiv:1812.11908']
---
# R-MP-05 Geometry from string theory: mirror symmetry and gauge theory

## Purpose
The reader can say what a physical prediction about a Calabi-Yau manifold is, carry out the classical genus-zero mirror computation for the quintic, and read the statements of the main theorems and conjectures linking quantum field theory to enumerative geometry and gauge theory. It is the on-ramp to the geometry-and-strings thread of mathematical physics.

## Reader arrives knowing
- Characteristic classes, Chern classes and the splitting principle (S06).
- Kahler manifolds, Hodge theory, the statement of Yau's theorem on Calabi-Yau metrics (S08).
- Symplectic manifolds, Lagrangian submanifolds, pseudoholomorphic curves at the level of S17.
- Canonical quantization, path integrals and topological field theories by Atiyah's axioms (S35).

## Narrative arc
- Hook: A quintic threefold contains 2875 lines, which Schubert calculus gives. In 1991 physicists predicted the number of conics (609250) and of twisted cubics (317206375), by solving a differential equation on a different manifold.
- Stakes: If two unrelated-looking spaces yield one physical theory, geometry on one is computation on the other. The count of curves becomes the Taylor coefficient of a period.
- Turn: Mirror symmetry is a dictionary, the A-model of $X$ against the B-model of $Y$, and the dictionary is checked by explicit hypergeometric series.
- Payoff: The reader performs the genus-zero computation, understands the higher-genus holomorphic anomaly equation as a conjecture now proved for the quintic, and sees gauge theory (Seiberg-Witten, Coulomb branches) as the other half of the same story.
- Cliffhanger: Kontsevich's homological mirror symmetry says the dictionary is an equivalence of categories. That is the doorway to D-SG.

## Beats
1. [NEW] Two-dimensional sigma models with supersymmetry on a Kahler target; the topological A- and B-twists and what survives: correlation functions depend only on symplectic or complex structure (L2). Kernel: twisting turns a supercharge into a scalar, so its cohomology carries the observables.
2. [NEW] Gromov-Witten invariants: moduli of stable maps, virtual class, quantum cohomology, the WDVV equations (L2). Lines on a cubic surface (27) and on the quintic threefold (2875) by Schubert calculus on the Grassmannian.
3. [MOVE:TRANSLATE] The mirror quintic: Picard-Fuchs equation of the mirror family from $\sum_n\frac{(5n)!}{(n!)^5}z^n$, the mirror map, Yukawa coupling, instanton numbers; the multiple-cover formula $N_d=\sum_{k\mid d}n_{d/k}k^{-3}$ (L3 for the series computation, L2 for the rest).
4. [NEW] The mirror theorem in genus zero (Givental; Lian-Liu-Yau) as statement and idea (L1).
5. [MOVE:DUALIZE] The torus as the model case: complex modulus against complexified Kahler modulus, T-duality of fibers and the Strominger-Yau-Zaslow picture of mirror symmetry as dualizing Lagrangian torus fibers (L2).
6. [NEW] Higher genus: the holomorphic anomaly equation of Bershadsky-Cecotti-Ooguri-Vafa, finite generation (Yamaguchi-Yau), and the conifold gap; which parts are proved for the quintic (L1).
7. [NEW] Gauge theory: instantons, Donaldson and Seiberg-Witten invariants of four-manifolds (statement); Coulomb branches and Seiberg-Witten curves; the mathematical definition of Coulomb branches (L1). Homological mirror symmetry as the categorical form (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-3 — With $a_n=(5n)!/(n!)^5$ show $(n+1)^4a_{n+1}=5(5n+1)(5n+2)(5n+3)(5n+4)a_n$ and translate it into $\theta^4\varpi=5z(5\theta+1)(5\theta+2)(5\theta+3)(5\theta+4)\varpi$ with $\theta=z\,d/dz$. *Why:* the mirror quintic's Picard-Fuchs equation, derived from a recursion.
**P2** [wield · compute · tags: COMPUTE, DEFORM] @beat-2 — Compute $\int_{G(2,4)}c_4(\operatorname{Sym}^3S^*)$ with $S$ the tautological bundle and recover 27. Set up the analogous integral on $G(2,5)$ for 2875 and evaluate it by computer. *Why:* a count of lines as a characteristic-class integral.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Given $n_1=2875$ and $n_2=609250$, find $N_2=n_2+n_1/8$ and explain why $N_2$ is not an integer. *Why:* a Gromov-Witten invariant is not a naive count of curves.
**P4** [forge · explain · tags: TRANSLATE] @beat-5 — For $T^2=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ with area $A$ and $B$-field $b$, write the complex modulus $\tau$ and the complexified Kahler modulus $\rho=b+iA$. State the mirror exchange $\tau\leftrightarrow\rho$ and the symmetry groups acting on each. *Why:* mirror symmetry in the one example that can be written in full.
**P5** [connect · explain · tags: DUALIZE] @beat-5 — Dualize the circle fibers of $T^2\to S^1$: explain why points of the dual circle are flat line bundles on the fiber, and where a Lagrangian section goes. *Why:* the SYZ idea in the smallest case.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A reader says "the holomorphic anomaly equation determines every genus from genus 0 and 1, so the quintic is solved." Find what is missing, using the holomorphic ambiguity and the conifold gap. *Why:* fixes what the structure theorem proves.

## Leaves the reader with
- Terms: Calabi-Yau, A-model, B-model, Gromov-Witten invariant, quantum cohomology, mirror map, Picard-Fuchs equation, Yukawa coupling, holomorphic anomaly, SYZ fibration, Seiberg-Witten curve, Coulomb branch.
- Results: Genus-zero mirror computation for the quintic. Multiple-cover formula. Mirror symmetry for the torus. Statements of the genus-zero mirror theorem, BCOV conjectures and their proof for the quintic.

## Removal test
Without this rung, the "geometry and string theory" frontier of D-MP, and the mirror-symmetry thread of D-SG and D-AG, has no entry through physics.

## Builder notes
Follow Cox-Katz chs. 1 to 9 for beats 2 to 4 and the Clay monograph for beat 1. Verify every instanton number by computer from the Picard-Fuchs equation before printing it. For beats 6 and 7 treat the status of each conjecture as dated; check the arXiv listing. Only L1 for higher genus: the proofs use log GLSM moduli spaces beyond the ladder.
