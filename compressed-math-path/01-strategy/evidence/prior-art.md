# Prior art survey: compressed paths through mathematics

Method: each item was checked against a page I opened (URL given), read via a summarizing fetch tool. Statements marked [from memory] were not verified. Items I could not open or verify are listed at the end.

## A. Single-volume compressions

**A1. Evan Chen, An Infinitely Large Napkin (v1.6).** A free book of about 1000 pages in 22 numbered parts, taking a reader with proof experience from the undergraduate syllabus to first-year graduate topics (algebra, topology, complex and measure analysis, differential geometry, algebraic number theory and topology, category theory, algebraic geometry, set theory). It prioritizes precise definitions and statements plus intuition over full proofs, and has a chapter-level dependency flowchart.
- Right: closest living analog to our trunk; precise statements plus honest intuition; community Lean 4 solutions.
- Short of goal: assumes proof experience (no arithmetic-to-proof ramp); no analysis-heavy or probability coverage (probability is marked TO DO); no named cross-field "moves," no pruning, no research ladders.
- URL: https://web.evanchen.cc/napkin.html

**A2. Garrity, All the Math You Missed (2nd ed., CUP).** A 416-page, 20-chapter survey of the main undergraduate topics (linear algebra, analysis, topology, forms, geometry, algebra, number theory, probability, category theory, and others), stressing intuition, examples, exercises and further reading. Aimed at advanced undergraduates and new graduate students.
- Right: honest about being a gap-filler; short chapters; reading pointers.
- URL: https://www.cambridge.org/core/books/all-the-math-you-missed/02DEDEA470A50F689C9686D835108456

**A3. Aleksandrov, Kolmogorov, Lavrentiev, Mathematics: Its Content, Methods and Meaning.** Late-1950s Soviet work; three volumes in one (about 1,081 pages), 20 chapters each written by a different specialist, each independently readable and ending with further reading. A reviewer calls it suited to a strong senior undergraduate and an "autodidact's dream" for its reading lists.
- Short: dated (1950s content), uneven voices, no common vocabulary of moves, no exercises-driven path.
- URL: https://maa.org/press/maa-reviews/mathematics-its-content-methods-and-meaning

**A4. The Princeton Companion to Mathematics (Gowers, Barrow-Green, Leader eds.).** 1,034 pages, 133 contributors: concept articles (99), branch surveys (26), problems and theorems (38), history, biographies, essays on applications and advice. Aims to convey the ideas of research mathematics in a reflective style.
- Right: has a dedicated section of "concepts" separate from "branches," a prototype of cross-cutting themes.
- Short: a reference, not a path.
- URL: https://en.wikipedia.org/wiki/The_Princeton_Companion_to_Mathematics

**A5. Mac Lane, Mathematics: Form and Function (1986).** A survey of mathematics tying it to human activities (collecting, counting, measuring, arguing) and to ideas such as set, successor, distance, proof. The page notes that Mac Lane's category-theoretic unification moved away from this cognitive grounding.
- Right: argues that mathematical structure has human sources; tries to cover the whole subject from one viewpoint.
- Short: philosophical survey, not teachable sequence; no exercises.
- URL: https://en.wikipedia.org/wiki/Mathematics,_Form_and_Function

**A6. Stillwell, Elements of Mathematics: From Euclid to Goedel.** Revisits elementary topics (arithmetic, algebra, geometry, calculus, combinatorics, probability, logic) from an advanced standpoint, in the spirit of Klein's Elementary Mathematics from an Advanced Standpoint. A reviewer praises its historical placement and finds it too sophisticated for high schoolers.
- Right: shows that school topics already contain the later ideas (infinity, structure); cheap spiral design.
- Short: stops at the elementary-to-undergraduate bridge; mostly history-led, no research frontier.
- URL: https://old.maa.org/press/periodicals/convergence/review-of-elements-of-mathematics-from-euclid-to-g-del

**A7. Arnold, A Mathematical Trivium (1991).** One hundred problems offered as "a mathematical minimum for a physics student" (calculus, ODEs, dynamical systems, complex analysis, geometry, topology, PDEs, linear algebra, representations, probability). Arnold's stated aim is measurable standards: written exams on model problems rather than syllabi.
- Right: defines the minimum as problems one can solve; short and checkable. Direct model for our "minimal tagged problem set."
- Short: aimed at physicists, hence thin on algebra, number theory, logic; no teaching material.
- URL: https://www.maths.tcd.ie/pub/Maths/ProblemCorner/Arnold-Trivium-1991.pdf

**A8. Landau's Course of Theoretical Physics (analog).** Ten volumes (mechanics through physical kinetics) by Landau and Lifshitz, about a million copies sold by 2005. I could not verify the "theoretical minimum" exam from any opened source; [from memory] it was an oral exam sequence taken by a small number of students. Susskind's Theoretical Minimum series was not opened.
- Right: a fixed canon plus an exam defines what "knowing the field" means.
- Short: physics, not mathematics; again a canon, not a dependency-aware compression.
- URL: https://en.wikipedia.org/wiki/Course_of_Theoretical_Physics

**A9.** The Chicago Undergraduate Mathematics Bibliography (142 annotated books in elementary/intermediate/advanced tiers, 1999) is a booklist, not a path: https://www.ocf.berkeley.edu/~abhishek/chicmath.htm

## B. Unifying-theme frameworks

**B1. Bourbaki, Elements of Mathematics.** Dieudonne named three "mother structures" (algebraic composition, neighborhood/topology, order) in 1952. The Elements has six ordered fundamental books and later unnumbered research books. Critics (Cartier, Chevalley) called it useless to beginners and noted omissions (PDE, probability, combinatorics, logic); its rigid sequence could not absorb new fields, and Grothendieck's category-based rebuild was rejected.
- Right: structure-first organization is a real compression.
- Short: abstract-first without examples fails learners; a fixed sequence ossifies; structures chosen then were too few.
- URL: https://en.wikipedia.org/wiki/Nicolas_Bourbaki

**B2. Gowers's Tricki.** A wiki (launched 2009 with Sisask and Frolkin, contributors included Tao and Green) cataloguing problem-solving methods organized by the situation faced rather than by subject. What became of it is not stated in what I read. [from memory] it stalled for lack of contributions and as a result stopped being updated; unverified.
- Right: indexing techniques by "what are you stuck on" is the right access path for a moves ledger.
- Short: no learning path; apparently failed to reach critical mass.
- URL: https://en.wikipedia.org/wiki/Tricki

**B3. Polya, How to Solve It (1945).** Four steps (understand, plan, carry out, look back) and a dictionary of heuristics (analogy, generalization, specialization, working backward, simpler related problem). In print since 1945, over a million sold.
- Right: heuristics are named and reusable; fits our moves ledger at the problem level.
- Short: heuristics are generic, not mathematical moves such as quotient or completion; teaching them separately has mixed evidence ([from memory]; the page I opened does not discuss effectiveness).
- URL: https://en.wikipedia.org/wiki/How_to_Solve_It

**B4. Tao's advice (career page).** Short numbered tips: ask dumb questions, be skeptical of your own work, learn the limitations of your tools, learn the power of others' tools, find the simplest case where an unfamiliar tool does something non-trivial. The page is marked obsolete; the newer blog version was not opened. Specific problem-solving blog posts were not found.
- Right: "know what each tool cannot do" suggests each move needs a limits note.
- URL: https://www.math.ucla.edu/~tao/advice.html

**B5. Thurston, On proof and progress in mathematics (1994).** Mathematicians compress ideas into a mental infrastructure of familiar patterns and idioms; outsiders find shorthand opaque; good names ("group", "manifold") are compact handles. Understanding spreads fast within a subfield (shared background) and slowly across fields. The derivative can be held in many distinct ways (rates, tangent slopes, best linear approximation, microscope) that merge once made formal. Knowledge lives in people and community, with papers a lossy encoding.
- Right: direct support for our premise that compression is real but depends on shared names and multiple viewpoints per concept.
- Short: descriptive essay; no curriculum.
- URL: https://arxiv.org/pdf/math/9404236

**B6. Aluffi, Algebra: Chapter 0 (2009).** 713-page graduate algebra text whose distinguishing feature is introducing categories early and keeping them throughout, with extra emphasis on homological algebra; widely adopted for first graduate algebra. Lawvere was not opened.

- URL: https://en.wikipedia.org/wiki/Algebra:_Chapter_0

**B7. Weil's "Rosetta stone" letter (1940).** Three columns: Riemann-surface function theory, function fields over finite fields, number fields. Finite fields act as the bridge; the analogy is partial and was repaired when valuations and local fields supplied the missing point at infinity. Weil also says that once two theories derive from one, the analogy stops being productive.
- Right: a dictionary is most productive while sides stay distinct, and its gaps are the interesting part. Design rule for our dictionaries: record untranslatable entries.
- URL: https://www.ams.org/notices/200503/fea-weil.pdf

## C. Dependency maps

**C1. Lean mathlib.** About 142,881 definitions, 298,167 theorems and 772 contributors (as of the stats page, retrieved Dec 2026). Its "undergraduate mathematics" page lists covered topics in 13 sections drawn from the French agregation curriculum, maintained by pull requests to a YAML file, with a separate to-do page for missing items. The import graph was not examined.
- Right: machine-readable, checked, and a public coverage checklist; gives an objective test that a statement is right.
- Short: formalization order follows library convenience, not pedagogy; no levels, no motivation.
- URLs: https://mathlib.org/mathlib_stats.html and https://mathlib.org/undergrad.html

**C2. Stacks Project.** 21,446 tags: 116 chapters, 3,298 sections, 12,587 lemmas, 214 theorems. De Jong's 2012 post computes a "height" (depth of proof dependencies) per result, maximum 78 then.
- Right: tags are stable identifiers; the dependency graph is real and computed; it shows deep results sit under long chains, which tells a pruning story.
- Short: one subject (algebraic geometry); the author concedes lemma/proposition/theorem labels are not meaningful.
- URLs: https://stacks.math.columbia.edu/statistics and https://www.math.columbia.edu/~dejong/wordpress/?p=2281

**C3. Metacademy.** An open-source "dependency graph of knowledge": each concept lists prerequisites and resources. Content centered on machine learning at the time of the post I read; an editor was in private beta.
- Right: the concept-with-prerequisites schema.
- Short: coverage narrow; I found no evidence of mathematics-wide coverage or of sustained maintenance.
- URL: https://foldl.me/2014/metacademy

**C4. Knowledge space theory / ALEKS.** Doignon and Falmagne (1985): a subject is a set of items; feasible knowledge states form a family closed under chosen axioms; the "outer fringe" of a state is what a learner is ready to learn. ALEKS is a named application. I found no outcome data in the page I opened.
- Right: formal basis for "what to learn next" given a prerequisite structure; shows prerequisites may be state-dependent (an OR of routes), not a fixed DAG.
- Short: elementary skills, not research mathematics.
- URL: https://en.wikipedia.org/wiki/Knowledge_space

**C5. Khan Academy knowledge map.** Removed after the Mission and Course Mastery systems arrived; staff said users found a linear course progression worked better, and the map was no longer maintained. (From a community forum reply, not an official statement.)
- Lesson: learners may prefer a linear route even when a graph exists; ship the path, keep the graph behind it.
- URL: https://support.khanacademy.org/hc/de/community/posts/360027982751/comments/360002975971

**C6. MSC2020** (63 areas, subject classification not dependency; useful only as a tagging vocabulary): https://en.wikipedia.org/wiki/Mathematics_Subject_Classification

## D. Curricular experiments

**D1. New Math (1950s-70s).** Abstract topics (sets, logic, abstract algebra, geometry via linear algebra) replaced traditional content, with discovery learning; in France for all pupils. Teachers struggled, parents could not help, Feynman, Thom and Kline objected, the French commission was disbanded in 1973, and it was largely abandoned by the late 1970s. The page gives little measured outcome data.
- Warning: abstraction-first for a general audience with untrained teachers failed. Our audience and builders differ, but the warning on teacher/reader support applies.
- URL: https://en.wikipedia.org/wiki/New_Math

**D2. Kolmogorov reform of Soviet school mathematics (1968-1980).** Set-theoretic language, transformation geometry and early analysis; rolled out nationally from 1970 with about two years of trials where the author argues about seven were needed. Textbooks were repeatedly simplified, the Academy voted against it in 1978, and mathematics education did not return to pre-reform level.
- Warning: test curriculum changes empirically before scaling; do not rewrite foundations in one go.
- URL: https://arxiv.org/pdf/1911.06108

**D3. Moore method.** Students get definitions and theorems to prove and present, with no reading. Advocates claim deeper understanding; the page cites no empirical studies, and notes limited coverage and a "sink or swim" criticism.
- URL: https://en.wikipedia.org/wiki/Moore_method

**D4. Harvard Math 55.** Freshman honors two-semester course (abstract algebra, then real and complex analysis; earlier advanced calculus and linear algebra). Reported attrition: 75 started and 20 finished in 1970; 51 dropped to 21 in a 2005 section. Historically 24-60 hours a week of problem sets, later estimated at 20-30. A 2017 report put enrollment under 7% female.
- Warning: acceleration through sheer difficulty selects survivors rather than teaching; load and equity costs.
- URL: https://en.wikipedia.org/wiki/Math_55

**D5. Math circles and Proof School.** Fomin, Genkin and Itenberg describe Soviet circles as groups of students, teachers and mathematicians doing extracurricular mathematics with team-sport enthusiasm. Proof School (San Francisco, 2015) draws on circles and reports regular USAMO qualifiers, but admission is selective, so outcomes cannot be attributed to method. URLs: https://www.cut-the-knot.org/books/circles/back.shtml ; https://en.wikipedia.org/wiki/Proof_School

**D6. Bloom's two-sigma and tutoring.** Bloom (1984) claimed one-to-one tutoring raised achievement by two standard deviations; replications find about 0.33-0.37 SD (a 1982 meta-analysis; a 2020 meta-analysis of 96 randomized studies, none reaching 2). One-third SD is the author's realistic estimate for intense well-designed tutoring.
- Warning: do not plan on a 2-sigma acceleration from AI tutoring.
- URL: https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/

**D7. LLM-generated adaptive textbooks (2023-26).** Google's LearnLM team (arXiv 2509.13348, v4 2025) built "Learn Your Way," transforming textbooks into personalized multi-representation versions and ran an RCT against regular textbook use, reporting advantages. Abstract gives no effect sizes; I did not read the paper, and it is not mathematics-specific that I saw.
- URL: https://arxiv.org/abs/2509.13348v4

## E. Time to research level

Median time to a mathematics and statistics doctorate in 2024 was 7.0 years from the bachelor's degree, 6.1 from starting graduate school and 5.3 from starting the doctoral program (NSF NCSES, Table 1-12). Doctoral time includes thesis research, so qualifier-level breadth is a subset. I found no published measure of accelerated paths, and no estimate of hours to qualifier level.
- URL: https://ncses.nsf.gov/pubs/nsf25349/assets/data-tables/tables/nsf25349-tab001-012.pdf

## Not verified (searched but not opened, or not found)
Susskind; Landau's exam; "how to become a pure mathematician" lists; Lawvere; Gowers's Companion essay; specific Tao problem-solving posts; mathlib import graph; "Map of Mathematics" projects; AoPS outcomes; ALEKS efficacy; linear-algebra-before-calculus proposals.

## Ideas we should adopt (max 10)
1. Define the minimum as solvable problems (Arnold) and keep it short and tagged.
2. Publish a chapter-level dependency graph, but also a single linear route (Napkin, Khan).
3. Give each move a limits note ("when it does not work", Tao) and index moves by the stuck situation (Tricki).
4. Keep several named viewpoints per key concept (Thurston's derivative list) with explicit equivalences.
5. Use stable tags for every definition and result (Stacks) and compute dependency height to guide pruning.
6. Dictionaries should list untranslatable entries and note when two sides merge (Weil).
7. Cross-cutting concept articles separate from field surveys (Princeton Companion).
8. Make each unit independently readable with further reading (Aleksandrov et al.).
9. Introduce category-language early only where it earns its keep, with examples first.
10. Public coverage checklist against a named external curriculum (mathlib undergrad page).

## Failure modes history warns about (max 10)
1. Abstraction before examples (New Math, Bourbaki's "useless for a beginner").
2. A rigid sequence that cannot absorb new topics (Bourbaki).
3. Rewriting foundations at scale with too little testing (Kolmogorov reform: two years of trials versus about seven).
4. Selecting survivors by difficulty and calling it acceleration (Math 55 attrition).
5. Wiki-style crowd catalogues stalling (Tricki; [from memory] unverified).
6. Prerequisite graphs nobody wants to navigate (Khan removal).
7. Narrow-domain graphs (Metacademy ML-only) that never generalize.
8. Assuming two-sigma tutoring effects (Bloom).
9. Omissions in the core canon (Bourbaki missing probability, combinatorics, logic; Napkin probability TO DO).
10. Selective-school results mistaken for method evidence (Proof School).
