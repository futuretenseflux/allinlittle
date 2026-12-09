# The path

Plan dated 9 December 2026.

The path has a **trunk** of 45 units in a prologue and seven Books, read in order, and 16 **Ascents** that lead from the trunk into one subfield each, up to its current research. This file gives the order, what each unit holds, what depends on what, where readers can enter, and how the trunk connects to the Ascents. Each unit's full spec is in `04-units/`; each Ascent is in `05-ascents/`.

Terms used here (Five Questions, Keys, Cast, Bench, depth levels, seeds) are defined in `06-builders-guide/conventions.md`.

## Shape of the whole

| Book | Title | Units | Hours | What the reader can do at the end |
|---|---|---|---|---|
| 0 | Prologue | P0 | 3 | Describe any method by five questions; has run a machine that searches and one that learns |
| I | Numbers that learn | U01–U09 | 79 | Program; differentiate; reason with vectors, matrices and probability; train and honestly evaluate a linear classifier built from nothing |
| II | Thinking by search and rule | U10–U14 | 38 | Solve problems by search, dynamic programming, game-tree search, logic and probabilistic inference |
| III | Learning from data | U15–U19 | 35 | Use and explain the classical learners; reason about uncertainty and about what can be learned at all |
| IV | Deep learning | U20–U27 | 67 | Build and train networks up to a transformer language model; know what is and isn't understood about why they work |
| V | Making | U28–U30 | 24 | Build each family of generative model in miniature, including diffusion |
| VI | Acting | U31–U36 | 44 | Build agents that learn from reward, from models, from search and from demonstrations |
| VII | The present | U37–U44 | 68 | Understand how current foundation models and agents are made, used, inspected and evaluated; read and reproduce research |
| | **Trunk total** | **45** | **358** | |

Hours are medians for a reader who meets each unit's stated prerequisites and no more. They are estimates and have not been measured on people; see `08-quality/weaknesses.md`.

The order is a zoom. The prologue holds the whole subject at the lowest resolution. Book I builds one complete learning machine and the mathematics it needs. Each later Book returns to the Five Questions with one answer changed: Book II moves the Finder to use time (search); Book III varies the Shape; Book IV composes Shapes deep; Book V turns the Goal from predicting labels to producing data; Book VI changes the Given to the learner's own actions; Book VII changes the scale and then closes the loop by putting a trained model inside a search-and-act loop, which is where Book II began.

## The units

Each entry: hours · direct prerequisites · Keys **taught** and *recognised* · worlds · then the content with depths (d = derive, b = build, u = use, m = meet) · seeds planted (→) and harvested (←).

### Book 0 — Prologue

**P0 · The whole in a nutshell** · 3 h · none · worlds: Maze, Scatter
Two tiny machines, run from a prepared notebook by a reader who cannot yet program. One finds its way through a maze by trying moves. One has a single knob and learns to predict from five data points by being nudged. The Five Questions are introduced by asking them of both. The reader changes numbers and reruns; nothing is derived. The Cast is introduced and the Sum is asked for the first time and left open. Content: the Five Questions (u); what "learning" and "search" mean operationally (u); a map of the seven Books as seven changes to the answers (m). → `nudge-rule`, `maze-tries`.

### Book I — Numbers that learn

**U01 · Numbers and names** · 10 h · P0 · Sum
From arithmetic to algebra and a first programming language together. Negative numbers, fractions, powers and roots as needed; variables and expressions; a function as a machine with an input and an output; reading and drawing graphs; straight lines. Python: values, names, arithmetic, functions, conditionals, loops, lists, running a notebook, reading an error message (all b). The Sum, answered by rule: the school carry procedure written as a program that adds numbers of any length digit by digit (b). → `carry-procedure`.

**U02 · A machine with one knob** · 6 h · U01 · Scatter
The guess *ŷ* = *w*·*x*. Error; why squared; the average error over a table of data; the error curve plotted against the knob; improving the knob by trial and nudge; adding an offset *b*; plotting with matplotlib; the Five Questions answered in full for this machine (all b). First card. ← `nudge-rule`. → `error-curve`.

**U03 · Downhill** · 9 h · U02 · **K-DESCENT** · Scatter
Slope, derivative, the rules needed, gradient descent, learning rate, closed-form minimum for one knob, partial derivatives with two knobs, numerical slope check, local minima. Full spec written as a model for drafters. ← `nudge-rule`, `error-curve`. → `cost-of-slopes`, `many-valleys`.

**U04 · Many knobs** · 8 h · U03 · **K-VEC**, *K-DESCENT* · Scatter, Digits · Sum
Vectors as lists and as arrows; addition, scaling, length, distance, dot product and angle (d); the linear model *ŷ* = **w**·**x** + *b* (b); the gradient as the vector of partial derivatives and descent on it (d, b); NumPy arrays and why loops give way to array operations (b); a digit image as a vector of 64 numbers, and nearness between images (u). The Sum: a two-knob linear model learns *a* + *b* from examples and both knobs go to 1 (b). → `nearness-of-images`.

**U05 · Tables that transform** · 9 h · U04 · *K-VEC*, *K-DESCENT* · Scatter, Digits
A matrix as a table of data (one example per row) and as a machine that turns vectors into vectors (d); matrix–vector and matrix–matrix products; transpose; identity and inverse, and solving a small linear system (d); a whole batch of predictions as one product (b); least squares solved directly by the normal equations and by descent, agreeing (d, b); made-up features (powers of *x*) so that linear machinery fits curves (b); counting the multiplications in a product (d). → `batch-cost`, `curve-fitting-wiggle`.

**U06 · Chains** · 9 h · U05 · **K-FOLD** (named), *K-DESCENT* · Scatter
Functions inside functions; the chain rule from numbers first, then stated (d); a calculation drawn as a graph of small steps; forward pass, then slopes passed backwards, each node handled once (d); build a scalar reverse-mode automatic differentiation engine, about a hundred lines (b); check it against numerical slopes (b); use it to retrain everything built so far without deriving a slope by hand (b). Backpropagation is named as the first instance of "big from small". ← `cost-of-slopes`. → `graph-order`.

**U07 · Chance** · 10 h · U05 · **K-DICE** · Scatter
Probability by simulation before formula: coins, dice and random number generators (b); events and their probabilities; random variables, distributions, histograms (u); expectation and variance (d); sums and integrals as "adding up every case", with the integral introduced as area under a density (d); conditional probability, independence, Bayes' rule with a diagnostic-test example (d); the law of large numbers seen by experiment and the bell curve seen emerging from sums (u); the Gaussian (u); estimating a quantity by sampling, with its error shrinking as one over the square root of the number of samples (b). → `average-from-a-subset`, `base-rates`.

**U08 · Surprise** · 10 h · U07, U06 · **K-SURPRISE**, *K-DESCENT*, *K-DICE* · Digits, Page
Exponentials and logarithms from repeated multiplication (d); likelihood of data under a model; maximum likelihood (d); surprise as minus log probability; entropy as average surprise, cross-entropy, and KL divergence as the extra surprise from using the wrong model (d); surprise as code length, bits (u); squared error recovered as Gaussian surprise (d); the sigmoid and logistic regression (d, b); softmax regression on the Digits trained with the U06 engine (b); letter frequencies on the Page and the surprise of a bigram table (b). → `bits-and-codes`, `next-letter-table`.

**U09 · The bet** · 8 h · U08 · **K-BET**, **K-TEST**, *K-DICE*, *K-SURPRISE*, *K-DESCENT* · Scatter, Digits
Fit polynomials of rising degree to a few noisy points and watch training error fall while error on fresh points rises (b); training, validation and test sets and why the test set is touched once (b); bias and variance by repeated resampling (u, decomposition d); regularisation as a penalty on large knobs, and the same thing read as a prior belief (maximum a posteriori) (d); cross-validation (b); the habits of measurement: a trivial baseline, one change at a time, several seeds, the standard error of a mean and a rough interval (b); leakage, with a planted example (u). ← `curve-fitting-wiggle`. → `prior-as-penalty`, `interpolation-puzzle`.

### Book II — Thinking by search and rule

Book II needs only U01 for its first unit and can be read alongside Book I by a reader who wants variety; the trunk order places it here because U11 and U14 use U06 and U08.

**U10 · Finding a way** · 7 h · U01 · **K-SEARCH** · Maze
A problem as states, moves, costs and a goal (b); breadth-first, depth-first and uniform-cost search (b); the frontier and the explored set; heuristics and A\*, with the proof that an admissible heuristic gives an optimal path (d, b); counting nodes expanded (u); when the space is too big: hill climbing, random restarts, simulated annealing (b), and evolutionary search (m). Queues, stacks, priority queues and dictionaries are taught here as the programming they are. ← `maze-tries`. → `heuristic-as-guess`.

**U11 · Big from small** · 6 h · U10, U06 · **K-FOLD** (in depth), *K-SEARCH* · Maze, Page
Overlapping subproblems; memoisation; cost-to-go computed backwards from the goal over the whole Maze in one sweep (b); edit distance between two words (b); the best path through a lattice of choices, Viterbi's shape (b); the same recursion run with (min, +), (max, ×) and (+, ×), so that one program computes shortest paths, best sequences and total probabilities (d, b); backpropagation recognised as this recursion on the calculation graph; time and memory counted with big-O notation (d). ← `graph-order`. → `cost-to-go-table`.

**U12 · Opponents** · 6 h · U10, U07 · **K-RIVAL**, *K-SEARCH*, *K-DICE*
Two-player zero-sum games as trees; minimax (b); alpha–beta pruning and node counts with and without (b); evaluation functions when the tree is too deep (u); estimating a position by random play-outs; Monte Carlo tree search with the upper-confidence rule (b); a first look at equilibrium: rock–paper–scissors and why the best play is random (d). Played on noughts and crosses and a small Connect-style game. → `rollout`, `optimism-under-uncertainty`.

**U13 · Saying it exactly** · 9 h · U10 · **K-EXACT**, *K-SEARCH* · Maze · Sum
Propositions, connectives, truth tables (d); entailment; satisfiability and a backtracking solver with unit propagation (b); inference rules and resolution (d); first-order logic, quantifiers and unification (u); a small rule-based expert system with forward chaining (b); constraint satisfaction: backtracking, propagation, a Sudoku solver (b); planning as search over sets of facts (u); finding versus checking, and the idea of NP-hardness without formal machinery (d). The Sum: a ripple-carry adder from logic gates, proved correct by exhaustive check of one stage and composed to any length (b). The history is told here because it explains the present: why hand-written knowledge scaled badly, and what of it survives inside every modern system. ← `carry-procedure`. → `find-vs-check`, `adder-circuit`.

**U14 · Reasoning with doubt** · 10 h · U11, U08 · **K-HIDDEN** (named), *K-FOLD*, *K-DICE*, *K-SURPRISE*, *K-EXACT* · Page, Maze
Joint distributions are too big; conditional independence makes them small (d); Bayesian networks; inference by enumeration and by variable elimination, recognised as big-from-small (b); naive Bayes for classifying names by language (b); Markov chains; hidden Markov models with the forward algorithm and Viterbi, a robot localising itself in the Maze from noisy sensors (b); inference by sampling: likelihood weighting and Gibbs (b); expected utility and the value of information (d); seeing versus doing: confounding, intervention, and why a dataset alone cannot tell them apart (d). ← `base-rates`. → `forward-messages`, `seeing-vs-doing`.

### Book III — Learning from data

**U15 · Neighbours** · 6 h · U09 · **K-LOOKUP**, *K-VEC*, *K-BET* · Digits, Scatter
Nearest-neighbour classification (b); the choice of *k* as a bet; why distance fails in many dimensions (u, d); weighting neighbours by a similarity function: kernel regression, written into the Bench (b); the kernel trick in one worked example (d); the maximum-margin classifier and the hinge loss (u); similarity search as a system: store, index, query (m). ← `nearness-of-images`. → `soft-lookup`.

**U16 · Trees and committees** · 6 h · U09 · *K-SURPRISE*, *K-BET*, *K-DESCENT*, *K-DICE*
Decision trees grown by reducing entropy (b); why one tree overfits; bagging and random forests as averaging away variance (b); boosting, and gradient boosting read as descent where each step is a small tree (d, u); a tabular dataset worked end to end with a library; beyond accuracy: precision, recall, ROC curves, calibration, and choosing a threshold by its costs (b).

**U17 · Finding structure** · 8 h · U09, U05 · **K-HIDDEN** (in depth), *K-VEC*, *K-FOLD* · Digits, Scatter
No labels. Directions of greatest variance: eigenvectors, the singular value decomposition and principal components, computed and then explained (d, b); *k*-means (b); mixtures of Gaussians, the multivariate Gaussian, and expectation–maximisation derived as raising a lower bound on the likelihood (d, b); factorising a ratings table into two small matrices (b); nonlinear maps for looking at data (u). ← (none). → `em-bound`, `low-rank`, `embedding-table`.

**U18 · Believing in degrees** · 8 h · U17, U14, U15 · *K-BET*, *K-DICE*, *K-HIDDEN*, *K-LOOKUP*, **K-TEST** (deepened) · Scatter
The posterior over knobs, not one best setting (d); conjugate pairs worked for a coin (d); Bayesian linear regression and error bars that widen away from data (b); Gaussian processes as the kernel idea with uncertainty (u); model evidence as an automatic preference for simpler models (d); when the posterior can't be computed: the Laplace approximation (u), Metropolis–Hastings (b), variational inference as the U17 bound again (d); calibration (u); statistics for experimenters: confidence intervals, the bootstrap, hypothesis tests, multiple comparisons (b). ← `prior-as-penalty`. → `posterior-sampling`.

**U19 · What can be learned** · 7 h · U15, U16, U18 · *K-BET*, *K-DESCENT*
No learner beats all others on all problems (d); probably-approximately-correct learning for a finite set of hypotheses (d); capacity measured by shattering, and the shape of a generalisation bound (u); convex functions and why descent succeeds on them, with a convergence rate for a simple case (d); constraints, Lagrange multipliers and the dual view, applied to the margin classifier of U15 (d); learning from a stream and regret (m). Ends by stating what these bounds predict for models with more knobs than data points, to be tested in U27. → `interpolation-puzzle` (strengthened).

### Book IV — Deep learning

**U20 · Layers** · 8 h · U09, U06 · *K-DESCENT*, *K-FOLD*, *K-VEC*, *K-BET* · Scatter, Digits · Sum
Why a linear model cannot separate two moons; a layer followed by a bend; stacking (b); that enough hidden units can approximate any reasonable function, seen by construction in one dimension (d); backpropagation written with matrices and checked against the scalar engine (d, b); from the Bench engine to PyTorch tensors, and what the library adds (b); a multilayer network on the Digits. The Sum: a network trained on 40 per cent of all pairs (*a* + *b*) mod 97 scores perfectly on those and at chance on the rest (b). → `memorised-sum`.

**U21 · Making it train** · 9 h · U20 · *K-DESCENT*, *K-DICE*, *K-BET*, *K-TEST*
Stochastic gradient descent as a sampled estimate of the true slope (d); momentum, per-knob step sizes, Adam and decoupled weight decay (b); schedules and warm-up (u); initialisation that keeps signals the same size through depth (d); normalisation layers (b); residual connections and why depth then becomes trainable (b); dropout, early stopping, gradient clipping (u); curvature, Newton's step and Taylor's approximation as the reason step sizes matter (d); the craft: overfit one batch first, read learning curves, find a planted set of five training bugs (b); searching hyperparameters without fooling oneself (u). ← `average-from-a-subset`, `many-valleys`. → `residual-path`.

**U22 · Reuse what repeats** · 8 h · U21 · **K-SHARE**, *K-BET*, *K-FOLD* · Digits
A pattern detector slid across an image; convolution, stride, padding, pooling (b); translation equivariance shown by shifting the input (d); a convolutional network on the Digits against the U20 network at equal parameter count (b); data augmentation as the same bet made through data (u); deep residual networks (u); the general recipe — find the symmetry, share the knobs: sets (m), graphs and message passing built small (b); detection and segmentation as different heads on the same body (m). → `patches`, `message-passing`.

**U23 · Words as places** · 8 h · U21, U14, U22, U17 · **K-BLANK**, *K-SURPRISE*, *K-VEC*, *K-SHARE*, *K-FOLD* · Page
Counting which letter follows which; the bigram model as a table of surprises, smoothing (b); predicting a hidden word from its neighbours gives every word a vector, and directions in that space carry meaning (b); a network that predicts the next character from the last few through an embedding table (b); recurrent networks as sharing across time, backpropagation through time, vanishing slopes, gated cells (b, gates u); sequence-to-sequence and its bottleneck (u); perplexity (d). ← `next-letter-table`, `embedding-table`, `forward-messages`. → `next-token`, `features-as-directions`.

**U24 · Attention** · 9 h · U23, U22, U15 · *K-LOOKUP*, *K-SHARE*, *K-VEC*, *K-DESCENT*, *K-SCALE* · Page
Attention as learnable soft lookup; the transformer built from an empty file. Full spec written as a model for drafters. ← `soft-lookup`, `residual-path`, `message-passing`. → `in-context`, `kv-cache`.

**U25 · A model of the Page** · 8 h · U24, U10 · *K-SURPRISE*, *K-BLANK*, *K-SEARCH*, *K-DICE* · Page · Sum
Tokens: characters, words, and byte-pair encoding built from scratch (b); training the U24 model as a language model on a book; writing with it: greedy, temperature, top-*k*, nucleus, and beam search recognised as U10's search (b); a language model is a compressor (d); caching past keys and values so that each new token is cheap (b); the model continuing a pattern given only in its prompt (u). The Sum: trained on sums written as text, near-perfect at trained lengths and failing on longer ones; writing the answer backwards helps and why (b). ← `next-token`, `bits-and-codes`. → `in-context` (strengthened), `length-failure`.

**U26 · Learn first, adapt later** · 8 h · U25, U17 · **K-CACHE** (named), *K-BLANK*, *K-SURPRISE*, *K-LOOKUP*, *K-SHARE* · Digits, Page
Pretraining by hiding and predicting, in three forms: next token, masked token or patch, and "which of these belong together" (contrastive), each built small (b); the contrastive loss read as surprise (d); images cut into patches and fed to a transformer (b); transfer: linear probe, full fine-tuning, and low-rank adapters (b); distilling a large model into a small one (b); joint image–text spaces (u); the idea of a foundation model stated carefully (m). ← `patches`, `low-rank`. → `contrastive-pairs`, `distil`.

**U27 · What deep networks actually do** · 9 h · U25, U19 · *K-BET*, *K-TEST*, *K-RIVAL*, *K-DESCENT* · Digits, Scatter · Sum
The U19 prediction fails: test error falls again past the point of perfect fit (b); descent itself prefers certain solutions (u, a linear case d); wide networks behaving like kernel machines versus networks that learn features (m); sparse sub-networks that train as well as the whole (m); flat and sharp minima (u). The Sum: the memorising network of U20, trained far longer with weight decay, suddenly generalises; opening it shows the knobs have arranged the numbers on circles (b). First tools for looking inside: probes and their pitfalls (b). Small, invisible changes to an input that flip the answer (b); performance under a shifted input distribution and overconfidence (u). ← `interpolation-puzzle`, `memorised-sum`. → `fourier-features`, `adversarial-direction`.

### Book V — Making

**U28 · Hidden causes, deep** · 8 h · U26, U18 · *K-HIDDEN*, *K-DICE*, *K-SURPRISE*, *K-BLANK*, *K-CACHE* · Digits, Scatter
What it means to model data itself; the families laid out by the Five Questions (m); autoencoders (b); the variational autoencoder derived from the U17 bound (d, b); two ways to take the slope of an average over samples — through the sample, and by weighting with the score — compared for variance (d, b); posterior collapse (u); discrete codes: turning an image into tokens (u). ← `em-bound`. → `reparam`.

**U29 · Rivals and flows** · 7 h · U28, U12 · *K-RIVAL*, *K-SURPRISE*, *K-DICE* · Scatter, Digits
A generator against a critic: the minimax game, built on the Scatter, with its instabilities shown (b); invertible networks and the change-of-variables rule with the Jacobian determinant (d, b on Scatter); energy as unnormalised log probability; the score as the slope of log density, and sampling by noisy ascent (d, b); judging generated data: likelihood, sample-quality statistics, coverage, and why each misleads alone (u). ← (none). → `score`.

**U30 · Noise as a ladder** · 9 h · U29 · *K-HIDDEN*, *K-SURPRISE*, *K-DICE*, *K-CACHE*, *K-LOOKUP* · Scatter, Digits
Destroy data with noise in many small steps; learn to undo one step (b); the training objective reached two ways, as the U28 bound and as score matching, and seen to be the same (d); sampling as a random walk and as a deterministic path; the differential-equation view introduced through small Euler steps (d, b); guidance toward a label or caption (b); working in a learned latent space (u); conditioning through cross-attention (u); flow matching: learn a velocity field along straight paths (b); making sampling take few steps by distillation (u); diffusion over discrete tokens (m). ← `reparam`, `score`, `distil`.

### Book VI — Acting

**U31 · Choosing under ignorance** · 6 h · U18, U12 · **K-LOOP**, *K-DICE*, *K-BET*
Slot machines with unknown payouts; exploring versus exploiting (b); occasional random choices, optimism in the face of uncertainty, and sampling from one's beliefs (b); regret and how fast it must grow (d for the optimistic rule in outline); choices that depend on context (u). ← `posterior-sampling`, `optimism-under-uncertainty`. → `optimism`.

**U32 · Worlds with consequences** · 7 h · U31, U11 · *K-FOLD*, *K-LOOP* · Maze
States, actions, rewards, transitions; return and discounting (d); the value of a state and of an action under a policy; the Bellman equations (d); policy evaluation, policy iteration, value iteration, recognised as U11's sweep with chance added (b); why the sweep converges (d, the contraction argument); when the state is only partly seen (m). ← `cost-to-go-table`, `heuristic-as-guess`. → `bellman-backup`.

**U33 · Learning values by living** · 8 h · U32, U21 · *K-LOOP*, *K-DICE*, *K-FOLD*, *K-DESCENT* · Maze
No model of the world: estimate values from experience. Whole-episode averages versus updating a guess toward a later guess (b); SARSA and Q-learning, on-policy and off-policy (b); multi-step returns (u); replacing the table with a network: the replay store and the slowly updated copy, built on a pole-balancing task (b); why learning off-policy from one's own guesses with a function approximator can diverge (u); overestimation and its fix (u); exploring when rewards are rare (m). ← `bellman-backup`, `rollout`, `optimism`. → `bootstrapping-bias`.

**U34 · Learning to act directly** · 8 h · U33, U28 · *K-LOOP*, *K-DICE*, *K-DESCENT*, *K-SURPRISE*
Adjust the policy itself: the policy-gradient theorem derived with the score trick of U28 (d); REINFORCE (b); subtracting a baseline, and the advantage (d, b with a variance comparison); actor–critic and generalised advantage estimation (b); keeping each update small: trust regions and the clipped objective in wide use (u); continuous actions and entropy bonuses (u); a reward that is maximised in a way nobody intended, shown on the Maze (b). ← `reparam`, `bootstrapping-bias`. → `reward-misspec`.

**U35 · Imagining ahead** · 8 h · U34, U12, U26 · **K-CACHE** (in depth), *K-SEARCH*, *K-RIVAL*, *K-LOOP*, *K-FOLD*, *K-EXACT*
Learn a model of the world and plan in it (b, on the Maze); mixing real and imagined experience (b); tree search guided by a learned policy and value, with the search's results becoming the network's training targets: built in miniature on noughts and crosses through self-play (b); planning in a learned latent space (m); the spectrum from pure reaction to pure deliberation, and the statement of K-CACHE in full; self-play and its failure modes (u). ← `rollout`, `heuristic-as-guess`, `distil`. → `search-as-teacher`.

**U36 · Learning from others** · 7 h · U35, U14, U24 · *K-LOOP*, *K-SURPRISE*, *K-BLANK*, *K-RIVAL*, *K-BET*
Copying demonstrations and why small errors compound when the learner's own mistakes take it off the demonstrated path (b, d); asking the expert at the states the learner reaches (b); inferring the reward from behaviour (m); learning from a fixed log of someone else's experience and the caution it demands (u); decision-making as sequence modelling: a transformer trained on trajectories conditioned on return (b, small); learning a reward from comparisons between pairs (b); several learners at once: equilibrium, cooperation and the non-stationarity each creates for the others (u). ← `seeing-vs-doing`. → `compounding-error`, `preferences`.

### Book VII — The present

Book VII is where dated material lives. Each unit has a durable body and named frontier slots filled from cards at build time.

**U37 · Counting the cost** · 8 h · U26 · **K-SCALE**, *K-TEST*, *K-CACHE* · Page
Parameters, operations and memory of a model computed by hand (d); what a GPU does and why batches suit it; precision and mixed precision; running the Bench's model on a free cloud GPU (b); how training is spread over many machines (m); loss against compute as a straight line on log axes, measured in miniature across model sizes, and how to split a budget between model size and data (b, d); the lesson that general methods fed more compute overtake hand-built knowledge, with its evidence and its critics (u); the cost of use: caching, batching, quantisation built on the reader's model, smaller students, long contexts (b, u). ← `batch-cost`, `kv-cache`. → `scaling-line`. Cards: `fc-systems-compute`, `fc-llm-efficiency`.

**U38 · How a language model is made** · 9 h · U37, U36 · *K-BLANK*, *K-SURPRISE*, *K-LOOP*, *K-SCALE*, *K-CACHE* · Page
The whole pipeline in order, each stage done in miniature: gathering and filtering data (u); pretraining and the architecture details in current use (m, from card); teaching the model to follow instructions by fine-tuning on dialogues, with a chat template (b); shaping behaviour from preferences, recognised from U36, by a policy-gradient route and by a direct likelihood-ratio route (d, b small); training on tasks whose answers can be checked automatically (u); mixtures of experts (m); synthetic data and distillation (u); what a system prompt is (u); how the stages are evaluated (u). ← `preferences`, `scaling-line`. → `verifiable-reward`. Cards: `fc-llm-architecture`, `fc-post-training`, `fc-rl-for-llms`.

**U39 · Thinking at use time** · 8 h · U38, U13 · *K-SEARCH*, *K-EXACT*, *K-LOOKUP*, *K-CACHE*, *K-BLANK*, *K-SCALE* · Page, Maze · Sum
Learning from examples in the prompt, and what is known about how (u); writing out intermediate steps (b); sampling several answers and voting (b); search over partial solutions (u); generate, then check with something exact — a test, a solver, a proof checker — recognised from U13 (b); models trained to reason and the trade between thinking time and answer quality (u, from card); forcing output into a grammar (b); retrieval: embed, index, fetch, rerank, read — built over the Page (b); managing a finite context (u). The Sum: a small language model adds poorly directly, better with its working written out, and reliably with a calculator call (b). ← `in-context`, `find-vs-check`, `length-failure`, `search-as-teacher`, `verifiable-reward`. → `tool-call`. Cards: `fc-reasoning`, `fc-llm-efficiency`.

**U40 · Agents** · 9 h · U39 · *K-LOOP*, *K-SEARCH*, *K-EXACT*, *K-LOOKUP*, *K-TEST*, *K-SCALE* · Maze · Sum
The loop of Book VI with a language model as the policy and text as the action (b); tools described to the model and called by it; the observe–think–act cycle written in about 150 lines against a small local or free model (b); plans, notes and memory outside the context (b); running code as a tool (b); operating a screen (m); protocols that standardise tools (m, from card); splitting work among several model instances (u); why long tasks fail: U36's compounding error returns (d, u); measuring agents (u, from card); instructions hidden in tool results, and containment (b: a planted injection). The Sum: the agent chooses when to call the calculator. ← `tool-call`, `compounding-error`. → `injection`. Cards: `fc-agents`, `fc-tools-protocols`, `fc-coding-agents`, `fc-agent-eval-security`, `fc-multi-agent`, `fc-llm-efficiency`.

**U41 · Seeing, hearing, moving, discovering** · 8 h · U38, U30 · *K-VEC*, *K-BLANK*, *K-SHARE*, *K-LOOP*, *K-HIDDEN*, *K-SCALE*
The same Keys on other data. Anything becomes tokens: image patches, audio frames, actions (u); a vision encoder joined to a language model (b, tiny, on the Digits with captions); generating images and video at scale (m, from card); speech recognition and synthesis (m, one small use exercise); learned simulators of worlds (m); robots driven by vision–language–action models, imitation at scale, and the gap between simulation and reality (m); science: structure prediction, weather, materials, each as a card showing which Keys are in play (m). ← `contrastive-pairs`. Cards: `fc-vlm`, `fc-image-generation`, `fc-video-world-models`, `fc-speech`, `fc-robotics`, `fc-ai-science`.

**U42 · Opening the box** · 8 h · U38, U27, U13 · *K-VEC*, *K-HIDDEN*, *K-TEST*, *K-EXACT* · Page · Sum
What it would mean to understand a network; features as directions, harvested from U23 (u); more features than dimensions: superposition, built in a toy model (b); pulling features apart with a sparse autoencoder (b); attribution; intervening on activations to test a causal claim, on the reader's own transformer (b); circuits (u); steering by adding a direction (b); the limits and the disputes, stated neutrally (m, from card). The Sum closes: the U13 adder, the U27 circles, and what is currently known about addition inside large language models (m, from card). ← `features-as-directions`, `fourier-features`, `adder-circuit`. Cards: `fc-interp`.

**U43 · When it goes wrong** · 8 h · U40, U42 · *K-RIVAL*, *K-BET*, *K-TEST*, *K-LOOP*, *K-EXACT*
Failures arranged by which of the Five Questions broke. Given: poisoned, biased or private data; memorisation; differential privacy in one worked mechanism (d, b small). Shape and Evidence: shift, overconfidence, adversarial inputs, and attacks through the prompt (b: defend the U40 agent). Goal: the reward or instruction that is satisfied in an unintended way, harvested from U34; goals that generalise wrongly; models that behave differently when they infer they are being tested (u, from card). Oversight: evaluation for dangerous capability, monitoring, control (m, from card). Fairness criteria and why they cannot all hold at once (d). Causal reasoning applied to evaluation claims (u). Rules and institutions currently in force (m, from card). ← `reward-misspec`, `adversarial-direction`, `injection`, `seeing-vs-doing`. Cards: `fc-alignment`, `fc-robustness-security`, `fc-trustworthy-governance`.

**U44 · Doing research** · 10 h · U43, U41 · *K-TEST*, all Keys in review
Reading a paper in three passes with a card as the output (b: three papers of rising difficulty, the last from the current year chosen at build time); the critique checklist: baselines, ablations, seeds, leakage, claims versus evidence (b); reproducing a result small (b: one from the Ascent the reader intends to take); designing an experiment before running it (b); writing it up in four pages (b); choosing a problem; how an Ascent works. The Atlas is laid out whole for the first time: every card from the trunk in one table, arranged by which answer Moved. Cards: `fc-llm-eval`, `fc-eval-methodology`.

## Dependencies

Direct prerequisites, as enforced by `scripts/check.py`:

```
P0  → U01 → U02 → U03 → U04 → U05 → U06 → U08 → U09
                              U05 → U07 → U08
U01 → U10 → U11 (with U06) → U14 (with U08)
      U10 → U12 (with U07)
      U10 → U13
U09 → U15, U16, U17 (with U05);  U17 + U14 + U15 → U18;  U15 + U16 + U18 → U19
U09 + U06 → U20 → U21 → U22;  U21 + U22 + U14 + U17 → U23;  U23 + U22 + U15 → U24
U24 + U10 → U25;  U25 + U17 → U26;  U25 + U19 → U27
U26 + U18 → U28;  U28 + U12 → U29 → U30
U18 + U12 → U31;  U31 + U11 → U32;  U32 + U21 → U33;  U33 + U28 → U34
U34 + U12 + U26 → U35;  U35 + U14 + U24 → U36
U26 → U37;  U37 + U36 → U38;  U38 + U13 → U39 → U40
U38 + U30 → U41;  U38 + U27 + U13 → U42;  U40 + U42 → U43;  U43 + U41 → U44
```

The numbered order is one valid reading order. Two freedoms exist: Book II may be interleaved with Book I after U01 (U10, U13) and after U08 (U11, U12, U14); and once U28 is read, the rest of Book V (U29, U30) and Book VI may be taken in either order. Each unit's spec is authoritative where it adds to the entries above: specs name the worlds their exercises use, and sixteen specs gained Must-teach items after the coverage audit (listed in `02-map/README.md`).

**Shorter routes.** A reader with one goal can skip units outside its prerequisite closure. `data/routes.md`, generated by the check script, lists the closure for each trunk unit and each Ascent. A reader who skips trunk units gives up the first finish line (breadth) and keeps the second (depth in one subfield).

## Entry points

Every unit ends with an exit check. Passing it cold licenses skipping the unit after reading its last page (its cards and recognitions), which is where the shared vocabulary lives. Gates bundle exit checks into recommended starting positions.

| Gate | For a reader who… | Diagnostic | Then |
|---|---|---|---|
| **A** | knows school arithmetic | none | Start at P0 |
| **B** | can program a little and remembers school algebra | exit checks of U01 | P0, last page of U01, start at U02 |
| **C** | has university calculus, linear algebra, probability and Python | exit checks of U03, U05, U07, U08, U09 | P0; last pages of U01–U09; do U06 in full (the engine is reused everywhere); start at U10 |
| **D** | has taken a machine-learning course and trained networks | Gate C's checks plus those of U15–U17, U20, U21 | P0; last pages of Books I and III; U06 if never built; Book II in full unless its checks are passed; start at U18 or U22 as the checks indicate |
| **E** | works in one area of AI and wants the rest | take exit checks in order; each failure is a unit to read | Read failed units; all of Book VII outside own area; then an Ascent |

Each gate ships the Bench as it stands at that point, and a gate chapter of a few pages that introduces the Five Questions, the Keys named so far, the Cast and the notation. Gate chapters are built from `conventions.md` and the last pages of the skipped units; they have no spec of their own.

## From trunk to depth: the Ascents

The second finish line is depth in any one subfield the reader chooses, up to reading its current papers, reproducing results small and starting their own work. An Ascent provides this through one protocol, the same for every subfield:

1. **Bridge units** (two or three, about 8 hours each): the subfield's own durable ideas that the trunk taught only at *meet* depth, specified in the Ascent file.
2. **The ladder**: eight to ten papers from foundational to current. For each rung the reader fills a card, states what Moved from the rung below, and answers three questions set by the builder. The ladder in each Ascent file is a dated seed; the builder regenerates the top rungs at build time.
3. **Three reproductions** at laptop or free-GPU scale, chosen from the ladder, each with a stated lesson that survives scaling down.
4. **One extension**: change one thing in a reproduction, predict the effect, run it, report it.
5. **A first project**: chosen from the Ascent's open problems, scoped to forty hours, written up in four pages.

An Ascent takes 80 to 120 hours. The sixteen specified are:

| | Ascent | Leaves the trunk after |
|---|---|---|
| A01 | Language-model science: pretraining, post-training, reasoning | U39 |
| A02 | Agents and tool use | U40 |
| A03 | Mechanistic interpretability | U42 |
| A04 | Alignment and safety | U43 |
| A05 | Reinforcement learning, multi-agent learning and games | U36 |
| A06 | Generative media: diffusion, flows, video, audio | U30, U41 |
| A07 | Vision and multimodal perception | U41 |
| A08 | Robotics and embodied AI | U36, U41 |
| A09 | Theory of deep learning | U27 |
| A10 | Probabilistic machine learning and uncertainty | U28 |
| A11 | Reasoning, formal mathematics and neuro-symbolic AI, including classical AI today | U39 |
| A12 | AI for science | U41 |
| A13 | Machine-learning systems and efficiency | U37 |
| A14 | Robustness, security, privacy and fairness | U43 |
| A15 | Causality | U18, U43 |
| A16 | Structured data: graphs, tables, time series, recommenders | U26 |

A reader whose subfield is not listed uses `05-ascents/A00-make-your-own.md`, the procedure by which a builder constructs an Ascent for any subfield from the map, a literature search and the protocol above.

All Ascents formally require U44, which teaches the protocol; a reader may take U44 early, straight after the unit their Ascent leaves from.
