# Honest weaknesses

Where the plan is thin, uncertain, or rests on a judgment call. Ordered roughly by how much each could matter.

## Untested on people

1. **No person has read any of it.** Every check in this plan was run by a model. The claims that matter most (that a reader will understand, how long it will take, what they will retain) are untested.
2. **The hours are estimates.** They assume about 600 words of narrative per hour of study including problems. The only evidence is one pilot: the first half of U02 used 6,000 words to cover about 40% of its list, which is why U02 was raised from 22 to 26 hours. Book 0, for a reader starting from arithmetic, is the least safe; a real beginner may need two or three times the planned 108 hours. The comparison with a conventional education (roughly a quarter of the coursework hours of a physics degree plus a first graduate year) is arithmetic on estimates, not a measurement.
3. **"Able to pass qualifying exams" is supported only indirectly.** Every exam topic in an independent inventory is taught, and a model judged 63 of 72 real exam problems solvable from what the plan taught at the time (the other nine named tools that were then added). Nobody has sat an exam after reading this. Exam speed needs more practice than a minimal problem set gives; the "fluency reserve" that supplies it on request is described but untried.

## The compression itself

4. **Forms carry less than the strategy's rhetoric suggests.** Two independent annotators, on a random sample of 160 benchmark topics, agreed that a Form carries 71% of topics at least in part, but that only 22% are essentially a Form applied to a new system. About a fifth are not carried at all: basic mathematics, numerical methods, instruments, protocols and plain facts of nature. Forms shorten most of physics; they replace about a quarter of it.
5. **Seed cards do not hold a whole unit.** An audit judged 63% of "must contain" items rebuildable from the unit's seed card and prior knowledge. The rest need something remembered or looked up. "Physics in 433 lines" would be an overstatement; the cards are a memory aid whose reach has been measured, once, by a model.
6. **Some Forms are weak.** In the sample, F25 (fixed points and stability) was the primary carrier once, F03 and F16 three times each. They pass the recurrence rule inside the plan, but the plan's author chose where they recur.
7. **The unconventional orderings are untested in combination.** Each has respected precedent as a single choice (counting before thermodynamics; relativity before magnetism; two-state systems before wave mechanics). All of them together, with mathematics taught in-line, has not been tried.

## The structure

8. **The prerequisite graph was wrong in about twenty places and was found out only because spec writers reported it.** Units used Forms forged in units that were not their ancestors, or needed knowledge that only the canonical order, not the graph, supplied. The Form case is now checked mechanically. The knowledge case is not, and an audit of all specs still found four blocking and 337 minor dependencies on things outside a unit's ancestry before the fix round. More will surface during building.
9. **Two things assume the canonical order, not the graph:** seeds (foreshadowings of a Form) and the Sun question. A reader on a shortest route meets some of them as quoted facts.
10. **Late entrants meet a private vocabulary.** A physicist entering at U46 has not seen the Forms forged or the Cast introduced. The gates test content; a one-page "story so far" supplies the vocabulary. Whether that is enough is unknown.
11. **Several units are heavy for their hours:** U18, U20, U41, U57 and U58 each carry long lists. They are the likeliest to overrun or to need splitting.
12. **The trunk is long.** About 1,084 planned hours, and the cosmology and Standard Model routes need most of it. Many readers will stop early. The shortest-routes table shows what partial paths buy.

## The specs

13. **Specs were drafted by ten instances of one model and audited by others of the same family.** The audit of all 62 found 430 points where a builder might stall or guess, 70 ledger items with no home in their spec, and 25 errors of physics; the writers then revised every spec. A fresh re-audit of a random eight revised units found no fewer problems than the first audit had (one blocking dependency, 63 ambiguities, gate problems that still ask for what the text derives). Part of that is a fresh auditor always finding something; part is real. The specs should be treated as good drafts that each build will correct, not as finished contracts. Shared blind spots between writer, auditor and the plan's author are not detectable this way.
14. **Problems have tasks, not solutions.** A spec states what a problem asks and why it exists. Three were found ill-posed by the physics review; others probably are. Solutions are written, and so problems are truly tested, only at build time.
15. **The problem set is larger than "smallest".** After the removal test it is 477 problems, 7.7 per unit. Fifty-two survive only on their writer's judgment that they give an experience nothing else does.

## The checks

16. **The readability test cannot do what its name suggests.** A model asked to forget physics is a poor stand-in for someone who never knew it. The pilot shows it catches undefined terms, skipped steps and unsolvable problems; it cannot show that an explanation lands. Both pilot units still failed after two rounds.
17. **The coverage benchmark is less independent than it looks.** Its compilers did not see the plan, but they could open only some of the syllabi and tables of contents they searched for and filled the rest from knowledge of standard texts, as each file says. The auditors' grades "named" and "implied" are judgments; 48 items rest on "implied".
18. **Built text contained errors that its builder's own checks missed.** The expert read found five and six in the first drafts and three each after revision. Every build needs the expert read every round.

## The frontier

19. **The research pass ran out of search budget in every field.** Sixteen of 191 register entries are unverified, and reading lists carry items marked `(m)` (from memory). A few sources rest on a single page, and one arXiv number looked wrong to the researcher who recorded it. Nothing citing an unverified entry should be built before it is checked.
20. **The Ladders are specified and untested.** They were drafted from the snapshots by a smaller model, their physics was not separately reviewed, their hours are guesses, and no reproduction listed in them was actually run. One rung (in L11) has no computational or data problem.
21. **December 2026 is a snapshot.** Several entries were days or weeks old when recorded. The update procedure exists; it has never been run.

## By design, and possibly wrong

22. **No laboratory.** Household experiments, simulation and open data teach measurement, inference and how instruments work. They do not teach the craft of making apparatus behave.
23. **One notation.** Metric signature (−,+,+,+) and SI electromagnetism are choices against much of the particle-physics and older literature.
24. **Rigour is rationed.** A reader heading for mathematical physics will need to relearn several things properly.
