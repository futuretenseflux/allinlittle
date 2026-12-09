# The compression strategy

Plan dated 9 December 2026.

This file says what is being optimised, what was invented to do it, why each invention should work, and what evidence there is that it does. The tests themselves, with their numbers, are in `08-quality/checks.md`; the places where the plan is thin are in `08-quality/weaknesses.md`.

## 1. The idea

AI looks large because it is taught as a list of methods. It is small when taught as a few questions and a few recurring answers.

Every method, from a 1960s search program to this year's agent, answers the same **Five Questions**: what is it given, what shape does its answer take, what counts as good, how is a good one found, and why believe it. A small number of answers recur across hundreds of methods; the plan calls these the **Keys** and there are seventeen. A method is a choice of answers, and a new method is usually an old one with one answer changed.

So the path teaches each Key once, properly, by building something. After that, most of the field is met as **recognition**: this is the Key from unit so-and-so, with this one thing moved. Recognition is cheap to read and cheap to remember, and that is where the compression comes from. The rest of the design exists to make recognition possible: one notation, one set of small worlds to try everything on, one codebase that grows, an order in which nothing appears before its low-resolution version has been seen, and mathematics introduced at the moment a problem needs it.

## 2. What is optimised

**Objective.** Minimise the expected hours for a reader to reach both finish lines: (a) the broad working knowledge of a typical AI researcher, and (b) a route into depth in any one subfield, up to its current research.

**Constraints, fixed by the brief.** Start from school arithmetic. Practice is woven in and runs on a laptop or a free cloud notebook. The built content reads as continuous prose. Each unit is specified so that it can be built alone. Dated material is separable from durable material.

**How the objective is pursued, in order of priority:**

1. *Nothing is taught twice.* If an idea has been built once, every later appearance is a recognition.
2. *Depth is rationed.* Every item is assigned one of four depths (derive, build, use, meet), and exercises are spent mainly on the first two. The assignment follows one rule: an item is derived or built if later units are built on it or if doing it by hand is the only way to understand it; it is used if the reader needs to have seen it behave; it is met if the reader needs to know it exists, what it is for and where to go.
3. *Set-up cost is paid once.* Four small worlds and one codebase serve all 185 exercises.
4. *Breadth in the trunk, depth by one protocol.* The trunk stops at working knowledge; depth in any subfield is reached by the same five-step Ascent, so depth does not have to be written sixteen times in sixteen ways.

**Trade-offs made, so they can be challenged:**

| Chosen | Over | Cost of the choice |
|---|---|---|
| Building each core method from scratch once | Fluency with production libraries | The reader finishes able to implement and understand, but with less practice in large codebases; Ascent A13 partly repairs this |
| Modern learning systems (Books IV–VII are 57% of trunk hours) | Classical AI in depth (Book II is 11%) | Planning, knowledge representation and constraint solving are at working level only; Ascent A11 carries them further |
| One voice and one framing | Several perspectives on each topic | A reader who does not get on with the framing has no second route inside the path |
| Ideas that have lasted | What is newest | The trunk is deliberately a little behind the frontier; cards and Ascents carry the present |
| Tiny experiments that finish in minutes | Realistic scale | Phenomena that appear only at scale are described and shown in miniature, never experienced at size |
| A reader who does every exercise | A reader who only reads | Half the hours are practice; the path has no reading-only version |

**The estimate.** The trunk is 358 hours by the unit estimates. The conventional route to the same breadth is about thirteen university courses (five of mathematics and programming, eight of AI and machine learning) at a nominal 120 to 150 hours each, roughly 1,600 to 2,000 hours, and it starts from school algebra, not arithmetic. On those figures the trunk is about a fifth of the conventional route. Both sides of that comparison are nominal: the unit hours have not been measured on readers, and course hours vary widely. Treat the ratio as a design target that reader logs will confirm or correct.

## 3. The inventions

Each is described the same way: what it is, why it should work, the evidence, and its limit.

### 3.1 The Five Questions and the card

**What.** Every method is described by five answers (Given, Shape, Goal, Finder, Evidence) and a sixth line, Moved: which answer changed from its nearest ancestor. The Finder is split into *before use* and *at use*. Definitions are in `06-builders-guide/conventions.md`. The trunk's specs contain about 230 cards.

**Why it should work.** It gives the reader one schema to hang every method on, so a new method costs the reader a few lines, not a new chapter. It spans symbolic and learned methods, which standard decompositions of machine learning do not: a search program and a neural network differ in what they are Given (rules or examples) and in when the Finder runs (at use or before it). That is what lets Book II and Book IV be one subject. And it turns reading a paper into filling in a form and asking what Moved.

**Evidence.** Tested on a random sample, not a chosen one: 60 standard methods drawn at random from the independent inventory and 60 papers from 2025–2026 drawn at random from the research ladders, carded independently by two models of different size. Then, after two revisions prompted by the failures, re-tested on 40 fresh papers. Full tables are in `08-quality/checks.md` (T1). In short:

- Standard methods: both annotators judged 49 of 60 a clean fit; one or other judged 55.
- Recent papers that are methods: both judged 23 of 29 clean in round one; 16 of 24 in round two, with single annotators at 21 and 18.
- Recent work that is not a method (benchmarks, analyses, position papers, platforms) fits unevenly. Benchmarks and analyses can usually be carded as "the method this is about, and the answer it puts in question"; surveys, standards and platform releases cannot, and the scheme now says they get no card.
- The two annotators agreed on the *first* answer that Moved for 55% of items in round one and 65% in round two; their answers overlapped for 84% and 85%.

**What the test changed.** Round one showed two recurring strains. Contributions whose point is cost (cheaper training, cheaper inference) had no home, so a Cost line was added to the card. Work that is about a method, not itself a method, had no rule, so one was written. Round two showed a third: guarantees of a kind other than "works on unseen cases" (privacy, for example), so the definition of Evidence was widened. That last change has not been re-tested.

**Limit.** The scheme describes one method at a time. It does not capture properties of systems composed of several methods, trends across generations of models, or engineering lessons. And "what Moved" is a prompt for thinking, not a reliable classification: two careful readers disagree on the leading answer about four times in ten.

### 3.2 The Keys

**What.** Seventeen recurring answers, each with a fixed name, a fixed sentence and a fixed picture, each taught in one named unit and recognised thereafter. The table is in `conventions.md`.

**Why it should work.** Most methods that look different are one Key in a new setting. Viterbi, value iteration, variable elimination and backpropagation are one recursion (K-FOLD). Kernel regression, attention and retrieval are one lookup (K-LOOKUP). Expectation–maximisation, the variational autoencoder and diffusion training are one bound (K-HIDDEN with K-SURPRISE). If the reader holds the Key, the method is a paragraph.

**Evidence.** A Key is kept only if the specs recognise it in at least four units across at least two Books; `scripts/check.py` computes this from the specs. All seventeen pass, with 132 recognitions in 45 units. On the first run three failed (K-EXACT, K-CACHE, K-SCALE). In each case the idea did recur in later units but the specs had not staged it as a recognition; seven recognition scenes were added to seven specs. This is recorded because the alternative reading is also available: those three are the Keys with the weakest claim, and a stricter editor could demote K-CACHE and K-SCALE to themes.

**Limit.** Seventeen is more than "a few". The Keys are grouped under the Five Questions to make them holdable, and the fixed sentences are there to be repeated, but no test here shows that a human reader retains seventeen. The stronger claim, that a reader who holds the Keys can *regenerate* methods unaided, cannot be tested with a model that already knows the methods, and has not been tested on people.

### 3.3 Zoom, not march

**What.** The order is a sequence of passes at rising resolution. The prologue shows a machine that searches and a machine that learns, side by side, to a reader who cannot yet program. Book I builds one complete learner. Each later Book changes one of the Five Questions' answers. Nothing is introduced whose low-resolution version the reader has not already met: units plant **seeds**, concrete things shown without their later name, and later units harvest them.

**Why it should work.** New material attaches to something already held. The reader always knows where they are in the whole, because they saw the whole on the first day.

**Evidence.** Mechanical: the specs plant 55 seeds, and the check confirms each is harvested in a later unit and that every harvesting unit has a planting unit among its prerequisites. Drafters and that check between them exposed eight missing prerequisite links, which were added.

**Limit.** That seeds are planted and harvested in the specs does not show that a reader feels the continuity; that depends on the builders.

### 3.4 Mathematics on demand, numbers first

**What.** There is no mathematics book inside the path. Each piece of mathematics enters in the unit whose problem needs it, in the order compute, see, name, justify: the reader first calculates the thing with numbers, then sees the pattern, then learns its name, then sees why it holds. Each spec lists the mathematics it introduces.

**Why it should work.** It teaches only the mathematics the field uses, at the moment it has a use, to a reader who already wants it. The usual front-loaded year teaches a superset.

**Evidence.** Coverage: the independent inventory's mathematical items are traced like everything else (`02-map/`, and T4 in `checks.md`): of the inventory's 158 items on mathematical and computing foundations, 122 are taught in the trunk, including all 66 of weight 3; 7 are left to Ascents and 29 are excluded with reasons. Three of the gaps the trace found were mathematical (linear independence, rank, mutual information) and were added. Readability: the pilot build was of the unit that introduces the chain rule and builds automatic differentiation for a reader who met derivatives three units earlier; the cold reader's report is in T7.

**Limit.** This is the plan's largest risk. Book I asks a reader who starts from arithmetic to reach logistic regression in 79 hours. That estimate is unmeasured and may be low by a factor of two for such a reader. A reader who meets integrals only as sums of rectangles and eigenvectors only through one application has thinner mathematics than a graduate of the conventional route, and some theory papers will be harder for them; Ascent A09 says what to add.

### 3.5 The Cast: four worlds and one question

**What.** Every idea is tried on the same four small worlds (the Maze, the Page, the Digits, the Scatter), all of which run offline. One question, the Sum, "can a machine add?", is asked in ten units and answered differently by each paradigm: by rule, by a linear model, by a logic circuit, by a network that memorises, by a transformer that fails beyond the lengths it saw, by a network that suddenly generalises after long training, by a language model with a scratchpad, with a calculator, as an agent, and finally as an object of interpretability.

**Why it should work.** No exercise spends time on a new dataset. Paradigms can be compared on identical problems. And the Sum gives the path a spine a reader can retell in a minute, which is the shortest honest summary of the field they will own.

**Evidence.** The keystone experiments on these worlds were implemented and timed on one core of a two-core machine with no GPU (T3 in `checks.md`): seventeen experiments, all inside the ten-minute budget (the longest takes about six minutes; most take under two). The lesson was fully visible in fourteen and partly in three: a deep Q-network that learns but does not hold a perfect score, a textbook exploration rule that loses at short horizons, and a scaling curve that bends. The delayed generalisation that the Sum depends on appeared in three seeds of three, in under two minutes each.

**Limit.** Tiny worlds can mislead about scale. Each spec says what survives scaling down; what does not survive is only described.

### 3.6 The Bench

**What.** The reader builds one Python package from the first unit to the last. Every exercise is a change to it. The scalar automatic-differentiation engine of U06 remains the reference against which later tensor code is checked.

**Why it should work.** The marginal cost of each new technique is small because its scaffolding already exists and the reader wrote it. By the end the reader has a from-scratch miniature of every standard method, which is finish line (a) in concrete form.

**Evidence.** 174 of the 185 exercises name earlier Bench parts they reuse.

**Limit.** A long-lived personal codebase accumulates the reader's own mistakes. Each gate ships a reference snapshot so a reader can reset.

### 3.7 Exercises chosen by cover

**What.** Thirty-seven kinds of doing (the atoms: derive a gradient, find a planted bug, run an ablation, fill a card from a paper, and so on). Every exercise is tagged with its atoms and techniques. The set is meant to be the smallest that practises every atom at least twice and every build-depth technique once.

**Why it should work.** It replaces "some exercises on each topic" with an explicit list of the skills a researcher needs and a count of how often each is practised.

**Evidence.** `scripts/check.py` computes the atom table and a removal test (T5): every atom is practised at least twice; no exercise is removable by the test.

**Limit.** The removal test matches techniques by name and so cannot see two exercises that practise the same thing under different names. Whether twice is enough practice for an atom is a judgment.

### 3.8 Sealed specs and the ledger

**What.** Each spec carries its own "Reader on entry" and lists every term it introduces. Collected, those lists form a ledger: for any unit, the complete set of terms its reader has been taught. A builder receives the spec, the conventions and the ledger slice, and nothing else.

**Why it should work.** It makes "self-contained" checkable: any term in a built chapter is either in the ledger slice or introduced there, and a model can audit that mechanically.

**Evidence.** The pilot (T7): one unit was built by a model given only those inputs, then read cold by a fresh model auditing against the ledger slice, then by an expert reader. The build completed with working code. The builder logged 22 places where the spec left it guessing, the cold reader found 14 stuck points and the expert reader 2 errors. The spec and the guide were corrected in response; the chapter itself was not taken through to a pass.

**Limit.** One pilot unit. The ledger was assembled from specs drafted in parallel and contains words that return with new senses; the check lists them for builders.

### 3.9 Frontier as cards and slots

**What.** Durable units state nothing dated. Dated material lives in 37 frontier cards, each with sources, a review date, tripwires and refresh queries. Book VII's units have marked slots filled from cards at build time. Refreshing the path means refreshing cards; the procedure is in `07-frontier/update-procedure.md`.

**Why it should work.** The part of the field that changes monthly is confined to files that can be regenerated without touching a chapter.

**Evidence.** Mechanical: 37 of 45 units are marked durable and the check confirms none of them references a card; every card a Book VII unit references exists. The cards were written from web research on the plan date; the research brief required a URL on every claim about 2025 or later and a mark on anything that could not be confirmed.

**Limit.** The boundary is enforced in the specs; in built content it depends on the builder's rule check. Some card entries could not be confirmed and are marked unverified. Whether the durable core is in fact durable is a forecast.

### 3.10 Ascents

**What.** One protocol for depth in any subfield: two or three bridge units, a ladder of eight to ten papers each read by filling a card and stating what Moved, three small reproductions, one extension, one first project. Sixteen are specified; `A00` is the procedure for making another.

**Why it should work.** Depth in a subfield is mostly its literature, read actively, plus practice at its experiments. The trunk has already supplied the vocabulary and the Bench, so an Ascent can start at the papers.

**Evidence.** Structural only: each Ascent's ladder is drawn from the dated research with verified links, and the check confirms its trunk prerequisites and cards exist. No Ascent has been built or walked.

**Limit.** This is the least tested part of the plan. The reproductions have not been run, and several need a free cloud GPU for close to their full hour.

## 4. Where the compression comes from

An accounting, using the plan's own data. Hours are estimates.

| Source | What the data shows |
|---|---|
| Recognition instead of re-teaching | 132 staged recognitions; on average a unit leans on three Keys the reader already holds |
| Rationed depth | Of about 492 depth tags on teaching items, 329 are derive or build, 118 use, 45 meet; exercises are spent mainly on the first group |
| Map items the trunk does not carry | Of 1,029 map items, 591 are taught at derive, build or use, 53 are met, 136 are left to Ascents and 249 are excluded with a reason. Of the 363 specialist items, 169 are excluded and 100 left to Ascents |
| No set-up | 4 worlds for 185 exercises; 174 exercises reuse earlier code; 174 run on a laptop CPU |
| Mathematics on demand | Mathematics is taught inside the units that need it; there is no separate prerequisite sequence |
| Depth by protocol | 16 Ascents share one five-step form and one unit (U44) that teaches it |

## 5. Considered and dropped

- **A separate mathematics primer.** Dropped: it re-creates the front-loaded year in miniature.
- **Historical order.** Dropped as the organising principle; kept inside U13, where the history explains why hand-written knowledge gave way to learning.
- **Invented human characters** to carry the narrative. Dropped: they add length without adding understanding. The recurring worlds and the Sum do that work.
- **A regeneration test** (give a fresh model only the Keys and see whether it reinvents known methods). Dropped as evidence: the model already knows the methods, so a pass would mean nothing.
- **Two-track trunk** (a fast track and a full track). Dropped in favour of exit checks on every unit, which let any reader skip exactly what they already know.
- **A unit per subfield in the trunk.** Dropped: it is how the conventional route grows long. Subfields are reached as recognitions in Book VII and in depth through Ascents.
