---
id: R-LO-05
title: 'Proof theory, type theory and formalization'
kind: field
hours: 22
requires: [T12.02, T12.04]
destinations: [D-LO]
moves_used: [TRANSLATE, ENCODE, COMPUTE, INDUCT, FIX, TRANSFER]
cast: [machines, integers, circle]
sources: ['Troelstra and Schwichtenberg, Basic Proof Theory, 2nd ed., Cambridge University Press, 2000', 'Girard, Lafont and Taylor, Proofs and Types, Cambridge University Press, 1989', 'The Univalent Foundations Program, Homotopy Type Theory: Univalent Foundations of Mathematics, Institute for Advanced Study, 2013', 'Avigad, Mathematics and the formal turn, arXiv:2311.00007', 'Avigad, de Moura, Kong and Ullrich, Theorem Proving in Lean 4, online at lean-lang.org', 'Avigad and Massot, Mathematics in Lean, online at leanprover-community.github.io', 'Hubert et al., Olympiad-level formal mathematical reasoning with reinforcement learning, Nature, 2025']
---
# R-LO-05 Proof theory, type theory and formalization

## Purpose
A proof is a mathematical object. This rung studies proofs as trees (proof theory), as programs (type theory) and as files checked by a machine (formalization). The reader can then read ordinal analyses, use dependent types, write short Lean proofs, and judge what a verified theorem does and does not establish.

## Reader arrives knowing
- Formal proofs, soundness, completeness and the Godel theorems (T12.01, T12.02).
- Natural deduction, cut elimination at the level of an idea, the Curry-Howard slogan, and a first formalization in Lean (T12.04, L1-L2).
- Ordinals and transfinite induction (T12.03).
- Categories, functors and the language of adjoints (T05.13), used only in the last beats.

## Narrative arc
- Hook: Gentzen proved arithmetic consistent, which Godel said no formal system could do from within, by climbing to a bigger ordinal. How does one measure consistency by an ordinal?
- Turn: normalizing a proof is evaluating a program. Once proofs are programs, a machine can check them, and mathematics acquires a verified kernel.
- Payoff: a class of recent events: large formalizations (Liquid Tensor, the polynomial Freiman-Ruzsa conjecture), and machine-generated formal proofs, with the question of what trust means.

## Beats
1. [NEW] Sequent calculus; cut elimination for classical and intuitionistic logic (L3 for the propositional case, L2 for first order); subformula property; consequences: consistency, decidability of propositional logic, Herbrand's theorem (L2). Kernel: permute each cut upward until it hits an axiom or a principal formula, and induct on rank and degree.
2. [MOVE:INDUCT] Ordinal analysis: Gentzen's consistency proof of Peano arithmetic by transfinite induction to $\varepsilon_0$ (L2). Provably total functions and the fast-growing hierarchy; Goodstein's theorem true but not provable in PA (L2); Paris-Harrington (L1). Proof-theoretic ordinals of the systems of R-LO-04.
3. [NEW] Simply typed lambda calculus, normalization by reducibility candidates (L3), and System F (L2). The Curry-Howard-Lambek correspondence (L2): proofs as programs, propositions as types, implication as function type.
4. [MOVE:TRANSLATE] Dependent type theory: $\Pi$, $\Sigma$, identity types, universes, inductive types; the Calculus of Inductive Constructions as the logic of Lean and Rocq; how its consistency strength is compared with set theory (L2).
5. [NEW] Homotopy type theory: identity types as paths, univalence, the circle as a higher inductive type and $\pi_1(S^1)\simeq\mathbb Z$ proved inside type theory (L1-L2). Cubical type theory (L1). The link with $\infty$-categories belongs to S12.
6. [MOVE:COMPUTE] Practice: a project in Lean 4 with mathlib: structures, tactics, `simp`, `rw`, `omega`, `linarith`, `ring`, blueprint workflows. Case studies: the Liquid Tensor Experiment (completed 14 July 2022, led by Commelin, with Topaz and others), the formalization of the polynomial Freiman-Ruzsa conjecture in 2023, and the Fermat's Last Theorem formalization project (L2).
7. [NEW] Machines and proofs: automated provers, SMT and SAT with certificates; AlphaProof, a reinforcement-learning system producing formal Lean proofs, which with AlphaGeometry 2 reached silver-medal level at the 2024 International Mathematical Olympiad (Hubert et al., Nature 2025) (L1). What "verified" covers: the kernel, the axioms, and fidelity of the statement; the report of a complete Lean proof of Fermat's Last Theorem produced by AI agents in 2026 and its caveats (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-029] @beat-1 — From the subformula property of cut-free derivations, show that the empty sequent has no derivation, so propositional sequent calculus is consistent and decidable. *Why:* the first consequence of cut elimination and its use.
**P2** [wield · construct · tags: LOG-P-022] @beat-1 — Derive $\vdash(A\to B)\to(\neg B\to\neg A)$ in the intuitionistic sequent calculus. Show by the subformula property that $\neg\neg A\to A$, for an atom $A$, has no cut-free derivation. *Why:* proof search as an argument for non-derivability.
**P3** [wield · compute · tags: INDUCT, COMPUTE] @beat-2 — Compute the Goodstein sequence starting at 3 until it reaches 0, writing each term in hereditary base notation, and attach the decreasing sequence of ordinals below $\omega^\omega$. *Why:* seeing the ordinal argument in a case small enough to carry out.
**P4** [forge · prove · tags: FIX] @beat-3 — Show that $\lambda x.xx$ has no simple type, and so the looping term $(\lambda x.xx)(\lambda x.xx)$ is untypable. Prove that every simply typed term normalizes using reducibility predicates defined by induction on types. *Why:* the template of every normalization proof.
**P5** [wield · construct · tags: TRANSLATE] @beat-6 — Prove $\sum_{i=0}^n i=n(n+1)/2$ in Lean 4 by induction (or in type-theoretic notation), then identify which function (the recursor) the proof term denotes. *Why:* the Curry-Howard slogan run on a concrete proof.
**P6** [probe · critique · tags: ENCODE] @beat-7 — A student defines `IsPrime n := forall d, d ∣ n -> d = n` and proves a theorem about primes. Find what this definition actually defines and show the theorem is vacuous. Say what check would have caught it. *Why:* a formal proof is only as good as its statements.

## Leaves the reader with
- Terms: sequent, cut, subformula property, ordinal analysis, proof-theoretic ordinal, lambda term, simple type, normalization, dependent type, inductive type, univalence, kernel, tactic, mathlib.
- Results: cut elimination (induction on rank and degree); Gentzen's consistency proof (idea); Goodstein's theorem and its unprovability in PA (idea); strong normalization for simple types.

## Removal test
D-LO loses proof theory, type theory and the formal-verification frontier. D-CT, if its writer adopts this rung, loses the type-theoretic side of categorical logic.

## Builder notes
Follow Troelstra-Schwichtenberg for beats 1 and 2, Girard for 3, the HoTT book for 5, and the Lean documentation for 6. For beat 7, open the Nature paper and the Anthropic page on Fermat's Last Theorem at build time; the latter is a company report whose figures (13 million lines, 11 days) came from one source, so restate it as reported and state the caveats found there. Check the status of Buzzard's own Fermat project. Pitfall: do not promise the reader Lean fluency in 22 hours; promise a first project.
