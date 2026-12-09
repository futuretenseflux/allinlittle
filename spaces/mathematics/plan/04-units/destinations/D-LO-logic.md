---
id: D-LO
title: 'Logic'
arxiv: math.LO
msc: ['03']
ladder: [R-LO-01, R-LO-02, R-LO-03, R-LO-04, R-LO-05, F1, F2]
optional: [S12, S33]
hours: 180
as_of: '2026-12'
---
# D-LO Logic

## Scope
Mathematical logic studies mathematics from outside: what can be defined, what can be computed, what can be proved, and from which axioms. Its branches are model theory (the geometry of definable sets), set theory (infinity, forcing, large cardinals, definability of the reals), computability and descriptive set theory (what is algorithmically or definably classifiable), and proof theory with type theory (proofs as objects and programs). Close neighbors are category theory (D-CT, for categorical logic and homotopy type theory), theoretical computer science (D-CS, proof complexity), number theory and algebraic geometry (D-NTA and D-AG, where o-minimality and model theory prove theorems), combinatorics (D-CO, Ramsey theory and descriptive combinatorics) and general topology (D-GN, which borrows forcing).

The ladder uses no shared rungs: the trunk's Book 12 (T12.01 to T12.04) is already the foundation. A reader who skipped parts of the trunk needs T12.01 to T12.04 in full, plus T07.07 (topological spaces), T05.13 (categories) and T04.03 (compactness).

## The ladder
1. **R-LO-01 Model theory II: stability, NIP and o-minimality** (24 h). Why: the three dividing lines, Pila-Wilkie, and the route from definability to Andre-Oort. Needs T12.04.
2. **R-LO-02 Forcing and independence** (24 h). Why: forcing as a tool, Martin's Axiom and the strong forcing axioms. Needs T12.03. Shared with D-GN.
3. **R-LO-03 Large cardinals, determinacy and descriptive set theory** (24 h). Why: consistency strength, games, definable classification, descriptive combinatorics. Needs R-LO-02.
4. **R-LO-04 Computability, randomness and reverse mathematics** (22 h). Why: degrees, Martin-Lof randomness, calibration of Ramsey's theorem, undecidability in Diophantine problems. Needs T12.02, T12.03.
5. **R-LO-05 Proof theory, type theory and formalization** (22 h). Why: cut elimination, ordinal analysis, dependent types, Lean, and machine proof. Needs T12.02, T12.04.
6. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

The rungs after R-LO-02 are independent branches: R-LO-01, R-LO-04 and R-LO-05 can be read in any order, and a reader aiming at one subfield can read R-LO-02 and R-LO-03 only (set theory) or R-LO-01 only (model theory) and then go to F1. Optional: S12 (higher categories) for homotopy type theory, S33 (proof complexity and pseudorandomness) for the interface with complexity.

## Frontier seed
Everything below was opened on 2026-12; items marked [unverified] were not.

### Landmark results
- **MM++ implies (*).** Asperó and Schindler proved that Martin's Maximum++ implies Woodin's axiom (*), answering a question from the 1990s and linking two axioms each known to give $2^{\aleph_0}=\aleph_2$. arXiv:1906.10213; Annals of Mathematics 193 (2021). Exposition: Viale, arXiv:2305.07784.
- **Two programs for the continuum problem.** Müller and Sargsyan survey the Ultimate-L axiom and the Sealing scenario as candidate answers to Godel's question (arXiv:2412.07325, December 2024). Recent progress in the underlying inner model theory: Goldberg, Sargsyan and Siskind show ultrapowers of HOD are given by iteration trees on HOD, answering a question of Woodin (arXiv:2603.20951, March 2026).
- **Andre-Oort.** Pila, Shankar and Tsimerman, with Esnault and Groechenig, prove the Andre-Oort conjecture in full generality using o-minimality and canonical heights (arXiv:2109.08788, revised December 2024).
- **o-minimal GAGA.** Bakker, Brunebarbe and Tsimerman prove that images of period maps are quasi-projective (Griffiths's conjecture), via a theory of definable analytic spaces (arXiv:1811.12230).
- **Approximate groups.** Hrushovski links stable group theory to finite combinatorics, with the stabilizer theorem as a result about approximate subgroups (arXiv:0909.2190; J. Amer. Math. Soc. 25 (2012)).
- **Keisler's order.** Malliaris and Shelah prove in ZFC that Keisler's order has infinitely many classes (arXiv:1503.08341). Chernikov and Starchenko prove a regularity lemma for distal structures (arXiv:1507.01482).
- **Stable fields.** Conant, Freitag and Terry prove that every infinite stable field of positive characteristic is separably closed (arXiv:2611.31356, November 2026; only the abstract was read).
- **Ramsey for pairs.** Patey and Yokoyama: $\mathsf{RT}^2_2$ is $\Pi^0_3$-conservative over $I\Sigma^0_1$ (arXiv:1601.00050). Monin and Patey: $\mathsf{SRT}^2_2$ does not imply $\mathsf{RT}^2_2$ in $\omega$-models (arXiv:1905.08427).
- **Hilbert's tenth problem.** Koymans and Pagano: no algorithm decides solvability of polynomial equations over any infinite ring finitely generated over $\mathbb Z$ (arXiv:2412.01768; overview arXiv:2602.04468).
- **Descriptive combinatorics.** Marks (arXiv:1304.3830; J. Amer. Math. Soc. 2016) used Borel determinacy to settle Borel chromatic questions; Bernshteyn linked Borel colorings to distributed algorithms (arXiv:2004.04905, Inventiones); Todorcevic and Vidnyanszky showed Borel graphs of infinite Borel chromatic number have no simple basis (arXiv:1710.05079).
- **Formalization.** The Liquid Tensor Experiment was completed on 14 July 2022 (Lean community blog). The polynomial Freiman-Ruzsa conjecture was proved by Gowers, Green, Manners and Tao (arXiv:2311.05762) and then formalized in Lean [unverified: details of the formalization]. AlphaProof reached olympiad level in formal proofs (Hubert et al., Nature 2025). Anthropic reports a complete Lean proof of Fermat's Last Theorem produced by Claude agents in 11 days, checked by Buzzard (anthropic.com, 4 September 2026; a single company source, to be re-checked).

### Active programs and open problems
- Settling the continuum hypothesis: Ultimate-L versus Sealing and their consistency.
- The stable fields conjecture: whether every infinite stable field is separably closed; see Conant-Freitag-Terry for what is known.
- The structure of Keisler's order beyond its infinitude [from memory].
- Hilbert's tenth problem over $\mathbb Q$, still open [from memory].
- Zilber-Pink and uniform versions of o-minimal counting [from memory].
- Open problems in descriptive combinatorics are listed in Bernshteyn's survey (arXiv:2208.02903) and Pikhurko's introduction (arXiv:2009.09113).
- Whether stronger conservation results hold for Ramsey-type principles, and where the first-order strength of $\mathsf{RT}^2_2$ sits [from memory].

### On-ramps
Jech, *Set Theory* (Springer 2003); Kunen, *Set Theory* (College Publications 2011); Kanamori, *The Higher Infinite* (Springer 2003); Tent and Ziegler, *A Course in Model Theory* (Cambridge 2012); Simon, *A Guide to NIP Theories* (Cambridge 2015); Downey and Hirschfeldt, *Algorithmic Randomness and Complexity* (Springer 2010); Simpson, *Subsystems of Second Order Arithmetic* (Cambridge 2009); Troelstra and Schwichtenberg, *Basic Proof Theory* (Cambridge 2000); Avigad, *Mathematics and the formal turn* (arXiv:2311.00007); Kechris and Marks, *Descriptive graph combinatorics* (survey, preliminary version of October 2020, on Marks's webpage).

### Where the field talks
arXiv math.LO; the *Journal of Symbolic Logic*, *Annals of Pure and Applied Logic*, *Journal of Mathematical Logic*, *Fundamenta Mathematicae*; the Association for Symbolic Logic meetings (Logic Colloquium); the Lean Zulip chat and the Lean community blog for formalization.

## F1 Frontier map: instructions for this field
Search arXiv math.LO for the last 24 months and the cross-lists to math.NT, math.AG, math.CO and cs.LO. Check each seed item: Ultimate-L and Sealing (has Woodin's conjecture moved?), the stable fields conjecture, Andre-Oort follow-ups (Zilber-Pink), the status of the Ramsey-for-pairs program, descriptive combinatorics, and formalization (Fermat's Last Theorem, mathlib growth, AI provers). Look at the ASL meeting programs, the Bulletin of Symbolic Logic surveys and recent Bourbaki seminars on logic. Select six to ten threads, balanced across the four branches; open every paper cited. For the AI-and-formalization thread, state precisely who claims what and what has been independently checked.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, refresh at build time:
- Marks, *A determinacy approach to Borel combinatorics* (arXiv:1304.3830): short, uses Borel determinacy from R-LO-03; reproduce the key lemma for one case of the Borel chromatic number of a graph.
- Chernikov and Starchenko, *Regularity lemma for distal structures* (arXiv:1507.01482): reproduce the regularity statement in the o-minimal case from R-LO-01.
- Patey and Yokoyama (arXiv:1601.00050): reproduce the simplest conservation argument; a long paper, so select a section.
- Todorcevic and Vidnyanszky (arXiv:1710.05079): reproduce the reduction behind the complexity result; needs R-LO-03.

Starter questions (search before claiming novelty):
- Formalize in Lean a classical result from R-LO-01 (the Sauer-Shelah lemma) and compare it with what mathlib already has. Known.
- Compute the Borel chromatic number of the shift graph on $[\mathbb N]^{<\mathbb N}$ for small restricted subgraphs. Probably known in the literature.
- Which of the reversal arguments of R-LO-04 survive in $\mathsf{RCA}_0$ with bounded induction only? Possibly open in specific cases.
- For one o-minimal expansion, give an explicit count of rational points up to height $T$ for a transcendental curve and compare with the $T^\epsilon$ bound. Computation.

## Honest notes
- The ladder is 180 hours, shorter than the typical 200 to 300, because the trunk's Book 12 already teaches a large part of the foundation. It stops before inner model theory (mice, the core model, $K$ constructions), pcf theory, Shelah's classification theory in full, Hrushovski constructions and geometric model theory in depth, higher recursion theory, and constructive and categorical logic. A reader aiming at inner models or stability theory needs a further 80 to 120 hours of specialist reading.
- Field rungs changed from the skeleton: set theory II was split into forcing (R-LO-02, shared with D-GN) and large cardinals with descriptive set theory (R-LO-03), because forcing is a prerequisite for D-GN. Descriptive set theory was moved into R-LO-03 and computability separated into R-LO-04.
- Not opened or only partly read: the content of Conant-Freitag-Terry (abstract only); the journal references for several arXiv papers (the Annals and JAMS references were read from search listings, not from the journal pages); the details of the Lean formalization of the polynomial Freiman-Ruzsa conjecture; the Anthropic Fermat report, which is one company's account. Items marked [from memory] are leads, not facts.
