---
id: R-QA-01
title: 'Quantum groups, crystals and canonical bases'
kind: field
hours: 22
requires: [S36, S09, T05.13]
destinations: [D-QA, D-RT]
moves_used: [DEFORM, TRANSLATE, LINEARIZE, SYMMETRIZE, CHARACTERIZE, ENCODE]
cast: [roots-of-unity, matrices-2x2, three-sphere]
sources: ['Jantzen, Lectures on Quantum Groups, AMS Graduate Studies in Mathematics 6 (1996)', 'Lusztig, Introduction to Quantum Groups, Birkhauser (1993)', 'Chari and Pressley, A Guide to Quantum Groups, Cambridge University Press (1994)', 'Hong and Kang, Introduction to Quantum Groups and Crystal Bases, AMS Graduate Studies in Mathematics 42 (2002)', 'Gross, Hacking, Keel and Kontsevich, Canonical bases for cluster algebras, J. Amer. Math. Soc. 31 (2018), arXiv:1411.1394']
---
# R-QA-01 Quantum groups, crystals and canonical bases

## Purpose
S36 introduced $U_q(\mathfrak{sl}_2)$ and the idea of a crystal. This rung does the general case: the reader can write down $U_q(\mathfrak g)$ for any semisimple $\mathfrak g$, compute with its representations, braid group actions and $R$-matrix, build crystals and canonical bases, and see where the roots-of-unity case leads. It prepares R-QA-02 (fusion and modular categories) and the categorification literature of D-RT.

## Reader arrives knowing
- Hopf algebras, $U_q(\mathfrak{sl}_2)$, $R$-matrices and braid group representations (S36).
- Root systems, Weyl groups, the universal enveloping algebra and highest-weight modules (S09).
- Categories, functors and adjoints (T05.13); Lie algebra $\mathfrak{sl}_2$ weights from T08.04.

## Narrative arc
- Hook: the representation theory of $\mathfrak{sl}_3$ is controlled by a Lie bracket. Replace it by a $q$-bracket and every representation survives, with the same dimensions, while the group algebra stops being cocommutative.
- Turn: letting $q\to0$ breaks each representation into a combinatorial skeleton, the crystal, on which tensor products become a simple rule.
- Payoff: a basis of $U_q^-(\mathfrak g)$ with positive structure constants, the same object seen by quiver geometry and by cluster algebras.
- Cliffhanger: at a root of unity the category stops being semisimple, and its semisimple quotient is the fusion category of R-QA-02.

## Beats
1. [NEW] $U_q(\mathfrak g)$ by Drinfeld-Jimbo generators $E_i,F_i,K_i^{\pm1}$ and the quantum Serre relations, $q$-numbers and $q$-binomials, the Hopf structure; the limit $q\to1$ recovers $U(\mathfrak g)$ (L3 for $\mathfrak{sl}_2$ and $\mathfrak{sl}_3$ relations, L2 general). Kernel: the relations are the Serre relations with each commutator replaced by a $q$-commutator.
2. [MOVE:DEFORM] Finite-dimensional type-1 modules for generic $q$ are classified by dominant weights and have the classical characters (L2); proof idea: a deformation argument and rigidity of a semisimple category. Delta from S36: all root systems, not only $A_1$.
3. [MOVE:TRANSLATE] The quantum Weyl group (Lusztig's braid group action), PBW bases of $U_q^-$, and the $R$-matrix as the image of the canonical element of the Drinfeld double (statements; L2). Yang-Baxter equation as a theorem, and the braid group acting on $V^{\otimes n}$ for $V$ the vector representation of $U_q(\mathfrak{sl}_n)$ (L3 for $n=2$).
4. [NEW] Kashiwara crystal bases at $q=0$ and the crystal graph; tensor product rule; the crystal of the vector representation of $\mathfrak{sl}_n$ and its tensor powers as tableaux, with the RSK correspondence recovered (L2). Lusztig's canonical basis of $U_q^-(\mathfrak g)$: existence by the bar involution and triangularity, and positivity (L2 statement; geometric proof by perverse sheaves on quiver moduli, L1).
5. [MOVE:ENCODE] The quantum coordinate ring $\mathbb C_q[G]$, the quantized algebra of functions, and its dual canonical basis; the cluster algebra structure and the positivity of canonical bases in cluster algebras via scattering diagrams (Gross-Hacking-Keel-Kontsevich; L1).
6. [RETURN:roots-of-unity] $q$ a root of unity: Lusztig's divided powers, big and small quantum groups, quantum Frobenius; tilting modules and the failure of semisimplicity; the semisimple quotient by negligible modules (L2), previewing the fusion rules of R-QA-02.

## Problems
**P1** [forge · prove · tags: DEFORM] @beat-1 — Check that the $\mathfrak{sl}_3$ quantum Serre relation $E_1^2E_2-(q+q^{-1})E_1E_2E_1+E_2E_1^2=0$ specializes to the classical Serre relation at $q=1$ and that $\Delta$ respects it. *Why:* the first real use of the deformation viewpoint in rank 2.
**P2** [wield · compute · tags: TRANSLATE] @beat-3 — Compute the $R$-matrix on $V\otimes V$ for $U_q(\mathfrak{sl}_2)$ and verify the Yang-Baxter equation and the Hecke relation $(\check R-q^{1/2})(\check R+q^{-3/2})=0$ up to normalization. *Why:* ties the quantum group to the Hecke algebra of R-RT-01 through Schur-Weyl duality.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-4 — Draw the crystal graph of the vector representation $B(\varpi_1)$ of $\mathfrak{sl}_3$, tensor it with itself and decompose it into connected components; compare with $3\otimes3=6\oplus\bar3$. *Why:* the tensor product rule in the smallest case with a nontrivial decomposition.
**P4** [forge · compute · tags: DEFORM] @beat-4 — Compute the canonical basis of $U_q^-(\mathfrak{sl}_3)$ in the weight $\alpha_1+\alpha_2$ and check bar-invariance and positivity. *Why:* the first canonical basis computed by hand, to make bar-invariance and triangularity concrete.
**P5** [probe · counterexample · tags: DEFORM] @beat-6 — Let $q=i$ and let $M(\mu)$ be the Verma module of $U_q(\mathfrak{sl}_2)$ on a vector $v$ with $Kv=\mu v$. Show $F^2v$ is killed by $E$ for every $\mu$, so $M(\mu)$ is reducible, though for generic $q$ and generic $\mu$ it is simple. *Why:* the first thing that changes at a root of unity, leading to the negligible modules and divided powers.

## Leaves the reader with
- Terms: quantum Serre relations, quantum Weyl group, universal $R$-matrix, crystal, canonical basis, quantum coordinate ring, divided powers, quantum Frobenius, negligible morphism.
- Results: finite-dimensional $U_q(\mathfrak g)$-modules at generic $q$ behave as classical ones; Kashiwara's crystal tensor rule; Lusztig's canonical basis has positive structure constants; Gross-Hacking-Keel-Kontsevich proved positivity for cluster algebras.

## Removal test
Without it D-QA has no general-$\mathfrak g$ quantum group, so the Kazhdan-Lusztig equivalence, modular categories from $U_q(\mathfrak g)$ and the categorification of canonical bases in D-RT cannot be read.

## Builder notes
Jantzen for beats 1 to 3, Hong-Kang for beat 4, Lusztig's book for canonical bases and roots of unity, and the introduction of GHKK for beat 5. Sign and normalization conventions ($K_i$ versus $q^{h_i}$, the choice of coproduct) differ among books; fix Jantzen's and say so.
