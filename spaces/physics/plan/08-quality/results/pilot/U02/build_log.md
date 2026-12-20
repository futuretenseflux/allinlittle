# Build log — U02 *Change*, pilot build of beats 1–4

Builder: one model instance (Claude Opus 5.5) did steps 1–4. Inputs read: only `data/briefs/U02.md`. Date 2026-12-20.

## Word count and reading time

- `unit_part.md`: **6,051 words**, including headings and problem prompts.
- By beat: (1) 940, (2) 1,310, (3) 1,870, (4) 1,930. Brief budgets were 1,250 / 1,450 / 1,900 / 1,500. Beat 1 came in under budget. Beat 4 went over, because it has to carry the integral, the fundamental theorem, all three uniform-acceleration equations, free fall and the thrown-ball trap.
- At the pack's rate of 600 words per hour this is about 10 h of the 22 planned. Silent reading time is about 35–40 min, before the experiment and the problems.
- `solutions.md`: about 1,150 words. Not counted.

## Self-checks (step 4)

- **Ledger lint.** I went through the draft term by term against the ledger in `brief.md`.
  - Two uses came before their definitions, and both are fixed. "Rate of change" appeared in beat 1, but it is defined in beat 2; I reworded beat 1. The text said "in beat 4", which is the builder's word, not the reader's; I replaced it.
  - Remaining risk: "limit" (the lim of beat 3) and "limits of integration" (beat 4) use the same word for different things. This is standard usage, but a cold reader may flag it as A.
  - Every other term in the ledger is defined at or before first use.
- **Contract (beats 1–4 share only).** All of these are present:
  - functions and graphs;
  - average and instantaneous rate;
  - the derivative as a limit, motivated by the frame-by-frame speed;
  - the power, product and chain rules, each from a physical picture: the falling *t*², a growing rectangle, the balloon;
  - a numerical check of each rule (power at *t* = 0.3 s and for √*t*, product at *t* = 2, chain through P2);
  - the integral as a limit of strip sums;
  - the fundamental theorem, made plausible;
  - the three uniform-acceleration equations;
  - free fall with *g* ≈ 9.8 m/s²;
  - the trap "*dx/dt* vs *x/t*", worked on a ball thrown upward;
  - the trap "derivative as a ratio", flagged forward to beat 7.

  Small extras I taught that are not on the Teaches list: the pairing sum 1 + … + (*N* − 1), the meaning of exponent ½, and a worst-case way to combine reading errors. Each takes one or two sentences.
- **Hand-offs.** U03 gets free fall and uniform acceleration as stated. The air question is deferred to *Force and motion in space* by title.
- **Conventions.**
  - SI units throughout, and two significant figures unless a check needs more.
  - "≈" and "∼" are used as defined.
  - Italic *x*, *v*, *a* for one-dimensional quantities; see the ambiguity A5 below.
- **Arithmetic.** Every number in the text and the solutions was recomputed in Python. The script and its output are in `solutions.md`. Three errors in my own draft were caught and fixed: 48.8 → about 49 cm/s, "out by 40 %" → "fell short by about 30 %", and two sphere volumes in the last decimal place.
- **Volatile facts.** There are none, and none are cited.
- **Solvability.** I solved P1–P3 again using only the preceding text. All are solvable. P3 is solvable *too easily*; see S2.
- **Not done (outside the pilot's scope).**
  - Step 3's diagrams D1 and D2 are referenced in the text but not drawn.
  - X1 (the film) was not made.
  - Step 5, the readability test, was not run.

## Departures from the spec

- **D1. P1 is split across beats 1 and 2.**
  - The spec puts P1 at beat 1, but P1 asks for *g*, and acceleration is only defined in beat 2.
  - So beat 1 stops for filming, reading and forming differences. Beat 2 stops for converting to *g* with an uncertainty.
  - The alternative, defining acceleration in beat 1, would break the spec's beat 1/beat 2 order.
- **D2. The chain rule is derived from the balloon's skin area, *A* = 4π*r*², not its volume.**
  - The spec derives the chain rule from the balloon *and* sets P2 on the same balloon's volume.
  - Deriving it from the volume would print P2's answer before P2 is asked. Using the skin area keeps the picture the spec asked for and leaves P2 as real work.
- **D3. The product-rule picture is a patch of frost on a window**, a rectangle growing on two sides, as the spec asked. The functions are named *f* and *g* to match the seed card.
  - This makes *g* mean two things in one beat. The text marks the clash in a parenthesis, which itself breaks conventions §3 ("one symbol, one meaning"). See C4.
- **D4. The beat 4 "model" pass is not a Cast member.**
  - The voice guide says the model pass is "almost always a member of the Cast". U02's only Cast member, the Spring, arrives in beat 6. Free fall carries the model pass in beat 4.
  - I treat this as allowed by "almost", but it is worth confirming.
- **D5. The worked example data in beats 1 and 2 are invented**, though realistic: each reading is within 0.3 cm of ½ · 9.8 · *t*². The text presents them as "what one such film gave".
  - If the plan requires real data, X1 must be filmed and the numbers replaced. Every downstream number (2.44 cm, 975 cm/s², and so on) would then change.

## What the pack lacked or left ambiguous

- **A1. Undefined technique tags.** T01, T03, T05, T12, T13 and T14 are not defined in the pack. The pack says I need nothing else, but I cannot check that each problem exercises its tagged technique.
- **A2. Missing files and colliding section numbers.**
  - The procedure refers to `voice-and-sample.md`, `conventions.md`, `data/framework.yaml` and `data/units.yaml`. They are inlined (or not) without being named.
  - Inlining has made the section numbers collide. The pack has sections 1–9, and the conventions inside pack §6 have their own §1–§9. So conventions §1's "frontier register (section 8)" can be read as the pack's §8 (Voice).
- **A3. How uncertainties combine.** U01 lists "measurement, mean, spread and significant figures". It does not say whether the reader knows how uncertainties combine, or the standard error of a mean. P1 demands "g with an uncertainty".
  - I used worst-case addition of four reading errors, which works because the sum of second differences telescopes. This is pure arithmetic, but the pack should state what U01 delivered.
- **A4. Whether slope is known.** "Reading and making graphs" (U01) does not say whether slope or gradient is known. I gave it a one-clause reminder.
- **A5. How to write one-dimensional quantities.** The conventions' symbol table gives bold **r**, **v** for vectors, and says nothing about one-dimensional quantities before vectors exist in U03. I used italic *x*, *v*, *a*.
- **A6. No rule for referring to Arc beats or problems in reader text.** The Arc beats have no titles for reader-facing headings, and nothing says how a problem's id should appear in the text. I wrote "**Before reading on (U02-P1, Frame by frame).**"
  - Nor does anything say how a half-built unit should mark figure placements. I wrote "(Figure D1)".
- **A7. The procedure was not followed as specified.** It says no step is done by the instance that did the previous one (Opus for steps 1–2, Sonnet for step 3). This pilot had one instance do steps 1–4. Self-checks by the drafting instance are weaker than the plan intends, so treat this log's step 4 as provisional.

## Proposed corrections to the spec

- **S1. Make P1 achievable as specified.** The P1 task should state the frame spacing and drop height. I checked the claim "9.8 m/s² within about 10 %":
  - With consecutive frames at 240 fps, the second difference is *g*Δ*t*² ≈ 0.017 cm. That is invisible under a 0.3 cm reading error.
  - The claim holds only for spacings of about 0.05 s over a drop of about 1 m. Ten readings with ±0.3 cm error then give ±6 %, and ±0.5 cm gives ±10 %.
  - Also add the slow-motion playback pitfall: a file saved for playback at 30 fps gives times wrong by a factor of 8.
  - Move P1's "find g" to beat 2, or state explicitly that P1 spans beats 1–2.
- **S2. P3 is a gate, but beat 4 solves it before asking it.** Beat 4 must contain "uniform acceleration and free fall solved completely". The gate P3 then asks the reader to derive exactly that. As drafted, the text derives *v* = *v*₀ + *at* and *x* = *x*₀ + *v*₀*t* + ½*at*², and reduces them to ½*gt*², before P3. The gate becomes a reread.
  - Proposal: the text solves uniform acceleration with a ball thrown upward, as an example of the general case. P3 keeps the dropped ball, the 20 m drop and the √2. Alternatively, move P3 before the general equations, as the first use of the fundamental theorem, and let the text generalise afterwards.
  - I did not make this restructure, in order to honour "Must contain" literally. A cold reader's gate attempt will not test much.
- **S3. Stop the balloon's derivation from giving away P2.** Change beat 3's chain-rule picture to "the balloon's skin area", or move P2 to a different system, such as a spreading ripple. As written, the spec makes P2's derivation and its picture the same thing (see D2).
- **S4. Product rule symbols.** In the seed card and Must-contain, write the product rule with letters that do not clash with gravity's *g*, for example (*uw*)′ = *u*′*w* + *uw*′ and *f*(*u*(*t*))′. U02 is the unit that introduces *g*, and the seed card is supposed to be the reader's permanent memory.
- **S5. Budget.** Beats 1–4 used about 6,000 words for 4 of the 9 problems and roughly 40 % of the Teaches list. Beats 5–8 must teach exponential and log, differential equations, Euler's method, first Python *from zero* (variables, loops, lists, plotting), trapezoid and Simpson, bisection and Newton, floating point, sine and cosine with their derivatives, and Taylor series, in the remaining ~7,000 words.
  - That is very tight, and teaching Python from nothing is the likeliest casualty.
  - Proposal: raise U02 to about 26–28 h, or move numerical integration, root finding and floating point to a short follow-on unit before U03.
- **S6. Long stretches with nothing to do (L findings).** Beats 3 and 4 each have about 1,500–1,900 words with one problem, so the readability test's L rule ("more than about a page with nothing for the reader to do") is likely to fire.
  - Either allow unnumbered "check this yourself" stops (I used inline numerical checks, but they are not stops), or add a small problem in each of beats 2–4 to the spec.
- **S7. Artifact D1** says "secant lines". The draft uses "chord", a plain word defined in beat 2. Rename the artifact, or accept "chord" as the unit's term.
- **S8. The claim that all bodies fall with the same *g*** (if air is negligible) is needed for "free fall with *g* ≈ 9.8". It is asserted in beat 4 with a one-line marble-and-cricket-ball test, and no problem supports it.
  - Consider adding "drop two balls of different mass together" to P1 or X1. Otherwise the cold reader may raise a W finding.

## Readability test, round 1

Inputs: `cold_read_report.md` (22 findings) and the U02 section of `../expert_read_report.md` (5 findings).

Result: 26 accepted, 1 rejected. Word count 6,051 → **6,460**. The additions are mostly the algebra and justifications the cold reader asked for. The total is 7 % over the ~6,000 target.

Gate check from the cold reader: all of P1 to P3 were solved correctly from the text. The reader's three closing answers match the Purpose, the seed card (items 1–3), and the hand-offs that beats 1–4 can carry.

| # | Finding | Code | Decision | Change made |
|---|---|---|---|---|
| C1 | "Less than a millimetre between frames" cannot be checked yet | J | Accepted | Replaced the claim with an observation the reader can make by stepping through neighbouring frames. Changed "about the time it takes to blink" to "a fraction of a blink" (see also E2). |
| C2 | Time-shift invariance of second differences asserted before the quadratic is found | J | Accepted | Moved the paragraph to beat 2, after *ct*². It is now shown algebraically: ½*a*(*t*+*s*)² = ½*at*² + *ast* + ½*as*². |
| C3 | "Simplest thing" offered as a hypothesis with no reason | W | Accepted | Reworded as what the readings show ("the readings say that the ball does…"). |
| C4 | ~600 words with nothing to do in beat 1 | L | Accepted | Fixed by C2's move. Beat 1 now goes from the surprise paragraph straight to the P1 stop. |
| C5 | Telescoping sum not shown | J | Accepted | Wrote the sum out term by term in the P1 second-part prompt. Named the four readings it uses. |
| C6 | *x* = ½*gt*² stated without the starting conditions | J | Accepted | New paragraph: equal second differences allow ½*at*² + *bt* + constant. Release at *x* = 0, from rest, fixes *b* = 0 and the constant = 0. |
| C7 | No reason to try powers of *t* | W | Accepted | Added a reason: the readings grow ever faster; *ct* gives steady motion, so try the next power. |
| C8 | "Distance fallen upward" is ambiguous | A | Accepted | Changed to "distance fallen up the vertical axis". |
| C9 | Figure D1 referred to but not supplied | U | Accepted | Added a ruler-on-your-own-plot instruction, so the paragraph stands without the figure. D1 itself is still to be drawn in step 3. |
| C10 | *g* reused as a function in the product rule | A | Accepted | Renamed the product-rule functions to *u* and *w*, and the chain-rule notation to *f*(*u*(*t*)). The seed card in the spec still says (*fg*)′ and *f*(*g*(*t*))′. See proposal S4, now a required fix. |
| C11 | Fractional and negative powers not known | U | Accepted | Added one clause on each, tied to powers of ten from U01. |
| C12 | Δ*r* cancellation clashes with the "not a ratio" warning | A | Accepted | Added a sentence: the cancellation is between actual small changes, before any limit is taken. |
| C13 | Continuity not stated in the FTC step | J | Accepted | Added "a ball's velocity cannot jump in an instant, so hardly changes across a thin strip". |
| C14 | "The rules… find one" overstates what the rules do | J | Accepted | Restricted the claim to velocities built from powers of *t*, using the power rule run backwards. |
| C15 | *t* used as both the upper limit and the integration variable | A | Accepted | Introduced *D*(*t*) = ∫₀ᵗ *v*(*s*) d*s*, with a sentence on the dummy variable *s*. This is a new notation, which I added to the ledger. |
| C16 | *a* used both as a limit of integration and as acceleration | A | Accepted | The limits are now *t*₁ and *t*₂. |
| C17 | "Zero derivative ⇒ constant" argued only by analogy | J | **Rejected** | Answered by the line "picture two cars whose speedometers show identical records all the way; they stay exactly the same distance apart". The pack's mathematics convention (§6) says results are "stated, made plausible and checked" when a proof is not short. That line is the intended plausibility argument. A proof needs the mean value theorem, which is outside the unit. |
| C18 | Algebra for *v*² = *v*₀² + 2*a*(*x* − *x*₀) skipped | J | Accepted | Showed the substitution and the common-denominator step in one sentence. |
| C19 | A page with nothing to do before the product-rule check | L | Accepted | Turned the *t*³ = *t* × *t*² check into a "before reading on" step for the reader. |
| C20 | "Dense enough and slow enough" vague; "whatever its weight" overgeneralised | A | Accepted | Reworded: the condition is that the air's push is small compared with the body's weight, as for a stone or ball over a few metres; then heavy or light fall alike. |
| C21 | "New kind of function" announced with no reason | W | Accepted | Added the reason: no power of *t* has a rate proportional to itself, since (*t*ⁿ)′ is a different power. The pointer to beat 5 is kept, as the build instruction required. |
| C22 | No fallback for a reader without a slow-motion phone | P | Accepted | The P1 prompt now says to use the ten readings in the text if the reader cannot film. |
| C-note | Postcard comparison wrong | — | Accepted | See E4. |
| E1 | Solutions: "within 0.3 cm of ideal" is false (the reading at 0.30 s is 0.4 cm off) | Expert | Accepted | Now reads "within 0.4 cm (within 0.25 cm except at 0.30 s)". Added that the four readings used in the uncertainty step are within 0.25 cm, so ±0.3 cm stands. |
| E2 | 0.05 s is not "about a blink" | Expert | Accepted | Changed to "a fraction of a blink". |
| E3 | The corner piece is a rectangle, not a square | Expert | Accepted | Changed to "a small corner rectangle". |
| E4 | 250 cm² is not a postcard (about 155 cm²) | Expert | Accepted | Changed to "about one and a half postcards". |
| E5 | 1,000 strips bracket 19.6 m but do not give it | Expert | Accepted | Changed to "the value the strip sums closed in on". |

### Counts by code

- U: 2 of 2 accepted.
- J: 7 of 8 accepted, 1 rejected (C17).
- P: 1 of 1 accepted.
- W: 3 of 3 accepted.
- A: 6 of 6 accepted.
- L: 2 of 2 accepted.
- Expert: 5 of 5 accepted.

### Lessons for the spec, the pack and the procedure

1. **S4 is now a required fix.** The seed card's (*fg*)′ and *f*(*g*(*t*))′ must use letters other than *g*, or the unit and its own seed card will disagree.
2. **The cold reader confirmed S2.** It solved P3 by quoting the text's general solution, so the gate did not test anything.
3. **Both C1 and E2 came from my own decorative comparisons** ("a blink", "a postcard"). The voice guide asks that "numbers come with a feel for their size". The arithmetic self-check should be told to cover these comparisons, not only computed numbers. I propose adding "every size comparison" to the step 4 *Arithmetic* item.
4. **The cold reader read the beat-4 lead-out as an unkept promise (C21).** For half-unit pilots, the readability brief should tell the reader that the text stops mid-unit.
5. **The ledger gained one term:** the dummy variable *s* in ∫₀ᵗ *v*(*s*) d*s* (beat 4).

Changed beats to rerun in the cold read: all four. Every beat was edited, though each edit is local.
