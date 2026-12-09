# Honest weaknesses

Plan dated 9 December 2026.

Where the plan is thin, uncertain, or rests on a judgment call. Ordered by how much each could change the outcome for a reader. Each entry says what the weakness is, why it matters, and what would settle it.

## 1. No human has read any of it

Every test in `checks.md` was run by models on specifications, or on one pilot chapter. Nothing here shows that a person learns from the built content, enjoys it, or finishes it. The readability test audits a chapter against a list of taught terms; it cannot feel confusion. **Settles it:** one reader at gate A and one at gate C working through Books 0 and I, with logs of time and stuck points.

## 2. The hours are estimates, and Book I's are the least safe

The trunk's 358 hours are a sum of per-unit guesses made by the plan's author and not adjusted by the drafters. Book I asks a reader starting from arithmetic to reach logistic regression, with derivatives, vectors, matrices, the chain rule, probability and logarithms, in 79 hours. For a reader with no algebra that could be low by a factor of two. The one-to-five compression ratio in the strategy inherits this uncertainty, and its other side (course hours) is nominal too. **Settles it:** the reader log; the guide asks for re-estimation after ten units.

## 3. The mathematics is narrower than the conventional route's

On-demand teaching gives the reader the mathematics the field uses and no more. Integrals are sums of rectangles; eigenvectors arrive through one application; there is no real analysis, measure theory or formal treatment of stochastic processes. A reader will follow most papers, and will find theory-heavy ones harder than a graduate of the long route would. Ascent A09 names what to add but does not teach all of it. **Judgment call:** accepted as the price of starting from arithmetic in a few hundred hours.

## 4. The coverage audit added 18 items and almost no time

The trace found 18 gaps; all were fixed by adding Must-teach items, mostly at *meet* depth. Only one unit's hours were raised, by one hour. The true cost is perhaps three to five hours, unpriced. A further 148 trunk items carry a tracer's note that part of the item is missing. **Settles it:** a second, stricter trace of those 148, and repricing after reader logs.

## 5. The specs are longer than "compact" and uneven

Specs average about 2,600 words against a target of 1,100 to 1,600; Book VII's run to 4,700. Nine drafters wrote them in parallel from one brief, so their styles differ and their ledgers do not always use the same word for the same thing. Their lists of programming constructs are incomplete; the pilot build found a dozen Python features its unit needed that no earlier spec listed. **Mitigation in place:** builders add to the ledger at release, and the builder's guide tells them constructs count as terms. **Not done:** an editorial pass over all 45 specs by one hand.

## 6. One pilot unit, built once, not taken to a pass

The pilot showed that a spec yields a full chapter with working code and that the two reads find real faults. It did not show that revision converges on a passing chapter, how many rounds that takes, or that later, harder units (Book VII with frontier slots) can be built at all. Its findings improved the guide and one spec; the other 44 specs very likely contain the same kinds of gap. **Settles it:** building P0 to U03 for a real reader, which is the natural next step in any case.

## 7. The Five Questions fit methods better than they fit the field

About one recent method in five strained the scheme for at least one annotator; non-method work fits unevenly; composed systems, trends and infrastructure are outside it. Two annotators agreed on the leading "Moved" answer 55 to 65 per cent of the time. The scheme is a good reading aid and a poor taxonomy. A reader taught to see everything through it may undervalue engineering and systems work, which it describes badly. **Judgment call:** kept, with the Cost line and the no-card rule added; U37 and Ascent A13 carry the systems view.

## 8. Seventeen Keys is a lot, and three are marginal

K-EXACT, K-CACHE and K-SCALE failed the recurrence rule on the first run and passed after recognition scenes were added to seven specs. K-SHARE passes at the minimum. No test shows a reader can hold seventeen. The claim that Keys let a reader regenerate methods is untested and cannot be tested with a model. **Decision for the owner:** keep seventeen, or demote K-CACHE and K-SCALE to themes.

## 9. Untested exercises

Seventeen keystone experiments were run on a weak CPU. Not run: every exercise that needs a language model (U38 fine-tuning and preference optimisation in miniature; U39's three ways of doing the Sum; all of U40's agent exercises, which need a free cloud GPU); the small vision–language model in U41; induction heads and frequency ablation in U42; the claim in U37 that a compute-optimal split between model size and data is visible at toy scale; every reproduction in every Ascent. U39's Sum scene has a specific risk: a current small model may already add long numbers directly, which would spoil the contrast and require harder arithmetic. **Mitigation in place:** the builder's guide makes builders run code before writing and tells them what to do when a lesson does not appear.

## 10. Tiny worlds can teach the wrong intuitions about scale

Almost everything is experienced at a scale where a run takes minutes. Phenomena that exist only at scale (emergent abilities, the real economics of training, the behaviour of long-running agents) are described and shown in miniature. Several of the feasibility runs showed their lesson only partly or only after tuning. **Judgment call:** fixed by the laptop constraint.

## 11. The frontier snapshot has soft spots

The cards were written from web research on one day. 31 of the 37 cards have no unverified entries; the rest have between one and 4, 11 in all. Some 2026 model names and scores rest on secondary summaries. The research helpers reported that their shared web-search allowance ran out near the end, so the last sections written (evaluation methodology, agent evaluation and security) lean more on fetched pages and paper indexes. Fairness, federated learning and non-US governance are thin. **Mitigation in place:** unverified entries may not fill a slot; every card is due for review within 90 to 365 days.

## 12. Durable is a forecast

Thirty-seven units are declared durable. That is a bet that descent, likelihood, attention, the Bellman recursion and the rest will still be the right foundations in five years. The research already shows pressure at the edges: hybrid layers replacing some attention, a public move by one interpretability group away from the method U42 builds, reinforcement learning on checkable rewards becoming the main post-training method. The tripwires exist to catch this, and they depend on someone reading them.

## 13. Ascents are specified, not tested

Sixteen Ascents have bridge units, a dated ladder with verified links, reproductions and first projects on paper. None has been built or walked. Several reproductions are at the edge of what a free cloud GPU does in an hour. Several drafters added pre-2024 foundational papers to ladders from memory where the research file gave only an identifier. The finish line "begin their own work" rests on first-project prompts whose difficulty nobody has checked. **Settles it:** build one Ascent, preferably A03 or A05, whose reproductions are smallest.

## 14. Classical AI is thin by choice

Book II is 38 hours. Planning, knowledge representation, constraint solving and classical robotics are at working level; the rational-agent framing of the standard textbook is only met. A reader aiming at venues where this tradition is strong will need Ascent A11 and more. Speech, information retrieval, recommender systems and time series are met in passing and live in Ascents A06 and A16.

## 15. The removal tests are weak

The unit test counts map items, so it cannot see that a unit is hard or that it scaffolds a later one; it flagged U02, which was kept on judgment. The exercise test matches techniques by name and found nothing to remove among 185, which more likely shows the test's weakness than the set's minimality. "Smallest set" is therefore argued, exercise by exercise in each spec, and not demonstrated.

## 16. One voice, no characters

The plan reads "like a classic novel" as continuity and preparation, and rules out invented human characters. A reader who wanted story in the ordinary sense will not find it. This was a judgment call and is easy to reverse: it would change `voice-and-sample.md` and nothing else.

## 17. How this plan was made

The plan's author wrote the strategy, conventions, path, two model specs, the checks and every decision. Helpers on Claude Opus drafted the other 43 specs and the 16 Ascents, did the web research, ran the laptop experiments, traced coverage, and built and read the pilot; Claude Haiku served as second annotator and cold reader. The intended helper for bulk work, Claude Sonnet, was unavailable for the session after its weekly limit was reached in the first minutes. The author reviewed helpers' flagged notes and the mechanical checks, and read a sample of specs in full, not all of them.
