# Shared conventions

Plan dated 9 December 2026. Every builder reads this file before building any unit. A unit spec plus this file is everything a builder needs; nothing else in the plan has to be open.

This file fixes six things that keep forty-five separately built units reading as one book: the Five Questions, the Keys, the Cast, the Bench, the depth levels, and the notation. The voice is fixed in `voice-and-sample.md`.

---

## 1. The Five Questions

Every method in AI, from a 1960s theorem prover to this year's agent, is described in this path by its answers to the same five questions. The answers form the method's **card**.

| Question | Label | What it asks |
|---|---|---|
| What is it given? | **Given** | The experience or knowledge the method starts from: labelled examples, raw data, a model of the world's rules, its own actions and their results, an expert's rules, another model's outputs. |
| What form does the answer take? | **Shape** | The space of possible answers: a path, a proof, a table of values, a function with adjustable numbers, and what that space assumes before seeing anything. |
| What counts as good? | **Goal** | The score: least cost, logical entailment, low surprise on data, high reward, beating an opponent, satisfying constraints. |
| How is a good one found? | **Finder** | The procedure, split into *before use* (building, training) and *at use* (inference, search, sampling). |
| Why believe it? | **Evidence** | What licenses trust: that it will work on cases not yet seen, or that it keeps a promise it makes (optimality, privacy, safety). A proof, held-out data, an ablation, a guarantee, or nothing yet. |

A card is five lines plus a sixth, **Moved**: which answer changed relative to the method's nearest ancestor. When several changed, they are listed with the most important first. Example:

> **DQN** — Given: its own play in an environment, stored and replayed. Shape: a convolutional network from screen to one value per action. Goal: small Bellman error against a slowly updated copy of itself. Finder: before use, gradient descent on replayed samples; at use, pick the highest-valued action. Evidence: game scores across seeds. **Moved** (from tabular Q-learning): Shape, table → network; the replay store and the slow copy exist to keep that change stable.

Two additions were made after the scheme was tested on a random sample of standard methods and recent papers (`08-quality/checks.md`, test T1), where it strained in two recurring ways:

- **Cost.** A card may carry one more line, **Cost**: what the method spends in compute, memory, data or time. It is written only when cost is the point of the method. When a method reaches the same five answers more cheaply, its Moved line reads "Moved: Cost".
- **Work that is not a method.** A benchmark, an analysis, an attack, a theory: the card describes the method or family of methods the work is *about*, and Moved names the answer the work puts in question. A new benchmark questions Evidence; an attack questions Evidence or Goal; an analysis of what a trained model learned questions Shape or Goal. Standards, platforms and opinion pieces get no card.

Rules for builders:

- Every method a unit teaches at depth *derive*, *build* or *use* ends with its card. Methods taught at depth *meet* get a card and one paragraph.
- A card is written in plain words. No symbol appears in a card that the reader has not met.
- The collected cards are **the Atlas**. Each unit's last page reprints the cards it added.
- The split inside Finder matters and recurs: classical search does its work *at use*; a trained network did its work *before use*; much of the modern frontier is about moving work between the two (see K-CACHE).

## 2. The Keys

A Key is an answer to one of the Five Questions that recurs across many methods. Each Key is **taught once**, in the unit named below, by building something. Every later appearance is a **recognition**: a short scene in which the reader is led to see that the new thing is the old Key in different clothes. A recognition names the earlier unit, uses the Key's fixed sentence, and takes at most a third of the space a from-scratch explanation would.

Builders use each Key's name and sentence verbatim, so the reader hears the same phrase across the whole path.

| ID | Name | Fixed sentence | Question | Taught in | Fixed picture |
|---|---|---|---|---|---|
| K-DESCENT | Downhill | Nudge every knob a little in the direction that lowers the error. | Finder | U03 | A ball on a curve with an arrow showing the slope |
| K-VEC | Lists of numbers | Turn the thing into a list of numbers; then nearness and direction mean something. | Shape | U04 | Arrows from one origin; the angle between two of them |
| K-FOLD | Big from small | Solve the big problem by combining solved smaller ones, each solved once. | Finder | U06 (named), U11 (in depth) | A grid of cells, each filled from its neighbours |
| K-DICE | Sample it | When you can't add up every case, draw cases at random and average. | Finder | U07 | Dots thrown at a square with a quarter-circle |
| K-SURPRISE | Surprise | Score a guess by how surprised it was by what happened: minus the log of the probability it gave. | Goal | U08 | A bar chart of probabilities with one bar marked "what happened" |
| K-BET | The bet | Every learner bets on which patterns are likely before it looks; no bet, no learning. | Evidence | U09 | Three curves through the same points: too stiff, too loose, right |
| K-TEST | Measure it | Hold something back, compare against a simple rival, change one thing at a time, repeat. | Evidence | U09 (deepened U18, U44) | Two overlapping error bars |
| K-SEARCH | Look ahead | Try moves in imagination, keep the promising ones, drop the rest. | Finder | U10 | A tree with pruned branches |
| K-RIVAL | The rival | Improve by facing an opponent who looks for your weakest point. | Goal | U12 | Two players on alternating levels of a tree |
| K-EXACT | Say it exactly | State knowledge in a form a machine can check step by step; finding may be hard, checking is cheap. | Shape, Evidence | U13 | A proof as a chain of stamped steps |
| K-HIDDEN | Hidden causes | Explain what you see by something you don't; when the unseen can't be computed, bound it. | Shape | U14 (named), U17 (in depth) | Unshaded circles pointing down to shaded ones |
| K-LOOKUP | Find the similar | Answer a question by finding stored cases that resemble it and blending their answers. | Shape | U15 | A query point with weighted lines to its neighbours |
| K-SHARE | Reuse what repeats | If the world repeats itself across places, times or orderings, use the same knobs everywhere it repeats. | Shape | U22 | One small stamp pressed across a grid |
| K-BLANK | Hide and predict | Make the lesson out of the data itself: hide a part, predict it from the rest. | Given | U23 | A sentence with one word covered |
| K-CACHE | Learn the shortcut | Train a fast guesser to do in one step what slow search does in many, or go the other way and spend effort at use time. | Finder | U26 (named), U35 (in depth) | A slow tree feeding a fast arrow, and the arrow steering the tree |
| K-LOOP | Act and see | When your actions decide what you see next, you must choose what to try and work out what earned the reward. | Given, Goal | U31 | A circle: act → world → observe → act |
| K-SCALE | Count the cost | Count numbers, operations and memory before you build; general methods that can use more compute keep winning. | all | U37 (seeded from U05) | A log-log line going down |

Seventeen Keys. A Key earns its place only if it is recognised in at least four units across at least two Books; `scripts/check.py` enforces this from the unit specs.

## 3. The Cast

The path has no invented human characters. Its recurring characters are four small worlds and one question. Using the same few settings throughout removes set-up cost from every new idea and lets the reader compare paradigms on identical problems.

**The four worlds**

| World | What it is | Data source (runs offline) | Used for |
|---|---|---|---|
| **The Maze** | A small grid with walls, costs, a goal, sometimes a pit and a slippery floor | Generated in code; the Bench has one generator with a seed | Search, planning, logic puzzles, MDPs, RL, agents |
| **The Page** | A small body of text: a list of a few thousand names first, a longer public-domain text later | A names list, a few hundred names labelled by language for each of four languages, and one public-domain book, all bundled with the Bench; a syllable-rule generator as fallback | n-grams, embeddings, RNNs, transformers, tokenisation, fine-tuning, interpretability |
| **The Digits** | 1,797 handwritten digits at 8×8 pixels | `sklearn.datasets.load_digits`, bundled with scikit-learn | Classification, neighbours, PCA, CNNs, VAEs, diffusion, adversarial examples |
| **The Scatter** | Clouds of points in the plane: two moons, a spiral, blobs | Generated in code | Anything that benefits from being seen: boundaries, clustering, density, flows, diffusion, GANs |

Two further settings recur and are generated in code: small board games (noughts and crosses and a Connect-style game; U12, U35) and a pole-balancing task whose dynamics the reader writes in about forty lines (U33, U34, U36).

Larger standard datasets (MNIST, CIFAR-10, TinyStories-scale text) appear only in exercises marked `colab-free`, and always after the same idea has been run on a world.

**The one question: the Sum**

*Can a machine add?* The path asks this in every Book, and each paradigm answers differently. The answers are the shortest honest summary of AI that the reader will own.

| Where | The answer that paradigm gives |
|---|---|
| P0 | The question is asked of a machine that searches and a machine that learns, and left open. |
| U01 | By rule: the carry procedure, written as a program. Exact, any length, and it learned nothing. |
| U04 | A linear model learns `a + b` from examples: both knobs go to 1. Learning works when the Shape already fits. |
| U13 | A circuit of logic gates adds exactly and composes to any length. The symbolic answer, with a proof. |
| U20 | A small network memorises `(a + b) mod p` on the pairs it saw and fails on the rest. |
| U25 | A transformer trained on sums written as text is near-perfect at the lengths it saw and collapses on longer ones. |
| U27 | Trained far past memorisation with weight decay, the network suddenly generalises; opened up, it has found an algorithm of its own. |
| U39 | A language model adds reliably when it writes out its working, and more reliably when it calls a calculator. |
| U40 | An agent decides for itself when to reach for the calculator. |
| U42 | How large language models add internally, as far as interpretability can currently say. |

Builders: when a spec has `sum: true`, the Sum scene is mandatory and uses the exact task format the spec gives.

## 4. The Bench

The reader builds one small Python package, `bench/`, from U01 to the end, and every exercise is a change to it. Nothing is thrown away: the scalar autodiff engine from U06 remains the reference against which later tensor code is checked.

- `bench/` grows by named modules; each spec's front matter lists what the unit adds (`bench_adds`) and what its exercises reuse (`reuses`).
- From U20 the reader also uses PyTorch. The rule is *build once, then use the library*: every standard method is implemented from scratch in miniature once, and after that the library version is fair game.
- Every exercise begins with a **written prediction** ("before you run this, write down what you expect and why") and ends with a **done-when** test the reader can check alone.
- Every exercise is tagged `cpu-laptop` (finishes in under ten minutes on one ordinary CPU core) or `colab-free` (needs a free cloud GPU session, under one hour). No exercise needs anything more. Where the real experiment is large, the spec gives the scaled-down version and says what lesson survives the scaling.
- Each gate (entry point) ships a snapshot of the Bench as it stands at that point, so readers who enter later have the same code as readers who built it.

## 5. Depth levels

Every item in a spec's *Must teach* list carries one of four depths. The depth tells the builder how much space and work the item gets.

| Depth | Meaning | Typical cost |
|---|---|---|
| **derive** | The reader works it out by hand, with the narrative walking beside them | A scene plus a derivation exercise |
| **build** | The reader implements it from scratch in the Bench | A scene plus a coding exercise |
| **use** | The reader runs it, varies it and observes, using a library or provided code | Part of a scene plus part of an exercise |
| **meet** | Named, explained in one paragraph, given a card and a pointer to where to go deeper | A paragraph |

## 6. Exercise atoms

Exercises are chosen by set cover: each exercise is tagged with the kinds of doing it practises, and the set is the smallest that covers every atom at least twice and every *build*-depth technique once. The atoms:

| | Atoms |
|---|---|
| **Derive** | D1 gradient by hand · D2 an estimator from a likelihood · D3 an update rule from an objective · D4 a small proof of a guarantee · D5 shape and dimension reasoning · D6 back-of-envelope cost |
| **Implement** | I1 from a description · I2 from an equation · I3 from a paper · I4 vectorise · I5 extend the Bench reusing earlier parts · I6 use a library idiomatically |
| **Experiment** | X1 controlled comparison · X2 ablation · X3 sweep and sensitivity · X4 seeds and error bars · X5 diagnose from learning curves · X6 scaling study · X7 reproduce a published result small |
| **Debug** | G1 find a planted bug · G2 gradient check · G3 rescue a failing run · G4 find a flaw in an evaluation |
| **Read** | R1 fill a card from a paper · R2 critique a claim · R3 trace lineage (what Moved) · R4 predict, then run |
| **Create** | C1 design a method by recombining Keys · C2 design an evaluation · C3 pose a question and run a mini-study · C4 write up a result |
| **Inspect** | V1 visualise internals · V2 intervene to test a mechanism |
| **Systems** | S1 profile and speed up · S2 run on a free cloud GPU · S3 use a pretrained model · S4 build a tool-using loop |

## 7. Notation

One notation, start to finish. A symbol is always introduced in words first, in the unit the ledger names, and never changes meaning.

**Objects**

| Thing | Written | Notes |
|---|---|---|
| Number (scalar) | *x*, *y*, *w*, *b* | lower-case italic |
| Vector | **x**, **w** | bold lower-case; a column when it matters |
| Matrix | **W**, **X** | bold upper-case |
| Component | *x*ᵢ, *W*ᵢⱼ | not bold |
| The *i*-th example | **x**⁽ⁱ⁾, *y*⁽ⁱ⁾ | parenthesised superscript; never a power |
| Dataset, its size, input dimension | 𝒟, *N*, *d* | |
| Data table | **X** is *N* × *d*, one example per row | |
| Prediction | *ŷ* | hat means "the model's guess" |
| All adjustable numbers | *θ* | individual weights *w*, biases *b* |
| Loss on one example; average loss | ℓ ; *L*(*θ*) | |
| Learning rate | *η* | |
| Derivative, partial, gradient | d*L*/d*w*, ∂*L*/∂*w*, ∇*L* | |
| Hidden activations at layer *l* | **h**ₗ | layer index is a subscript |
| Latent variable; noise | **z** ; **ε** | |

**Chance**

| Thing | Written |
|---|---|
| Probability or density | *p*(*x*); the model's is *p*_θ; an approximating one is *q* |
| Conditional | *p*(*y* \| *x*) |
| Draw a sample | *x* ~ *p* |
| Expectation, variance | 𝔼[·], Var[·]; 𝔼 with a subscript says what is random |
| Gaussian | 𝒩(*μ*, *σ*²) |
| Entropy, cross-entropy, divergence | *H*(*p*), *H*(*p*, *q*), KL(*p* ‖ *q*) |
| Logarithm | log is the natural log; log₂ is written when bits are meant |

**Acting**

| Thing | Written |
|---|---|
| State, action, reward, next state | *s*, *a*, *r*, *s*′ |
| Time step | subscript *t* |
| Policy | *π*(*a* \| *s*) |
| Discount, return | *γ*, *G*ₜ |
| Value functions | *V*^π(*s*), *Q*^π(*s*, *a*); the best ones *V*\*, *Q*\* |
| Trajectory | *τ* |

**Clashes resolved**

- *σ*(·) with brackets is the sigmoid function; bare *σ* is a standard deviation.
- *L* is always a loss; a number of layers is written "depth".
- In mathematics one example passes through a layer as **h** = **Wx** + **b**. In code a batch passes as `H = X @ W.T + b`. U05 shows once why these are the same, and no later unit re-explains it.
- A subscript *t* is time, or position in a sequence, everywhere except U30, where it is the noise level; U30 says so in its first scene. Layer index and time index can appear together as **h**ₗ and **h**ₜ; U23 shows both once.

**Code**

- Python 3.11 or later, NumPy, and from U20 PyTorch. Plotting with matplotlib. Nothing else without the spec saying so.
- Names in code mirror the mathematics: `w`, `b`, `lr`, `loss`, `logits`, `x`, `y`.
- Tensor shapes are written in a trailing comment using `B` (batch), `T` (time or position), `C` or `D` (channels or width), `V` (vocabulary): `# (B, T, C)`.
- Every random experiment takes a `seed`; every result quoted in the narrative states the seed count behind it.

## 8. Continuity devices

- **Seeds.** A spec may list `seeds_planted`: concrete things the reader meets now and will need later, shown without their later name. A later spec lists the same slug under `seeds_harvested` and must pay it off explicitly ("you have seen this before, in the Maze, when…"). Every seed planted is harvested; `scripts/check.py` enforces it.
- **Exit check.** Every unit ends with three to five questions or tasks. A reader who can do them cold may skip the unit after reading its last page (cards and recognitions). This is how readers who know more start further in.
- **Dated claims.** A durable unit states nothing that could go stale: no "current best", no model names, no benchmark numbers. Anything dated lives in a frontier card in `07-frontier/cards/`, and the spec lists the cards the unit draws on. A builder must check a card's `as_of` date and refresh it by the procedure in `07-frontier/update-procedure.md` if it is past its `review_by` date.
