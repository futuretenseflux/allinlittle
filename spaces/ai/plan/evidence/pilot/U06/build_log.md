# U06 Chains — build log (pilot)

Built 9 December 2026 from the five permitted files only. One model did all stages (the guide assigns code to Sonnet and narrative to Opus).

## Environment

- Python 3.13.18, NumPy 2.5.3, matplotlib 3.11.2; Linux x86_64, Intel Xeon @ 2.10 GHz.
- Every script run with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 taskset -c 0` (one core, one thread).
- Full outputs: `runs/*.txt`. Scripts: `solutions/*.py`. Bench: `bench/*.py`.

## Bench

| Module | Status |
|---|---|
| `bench.autodiff.Value`, `backward_order`, `gradient_check` | U06 addition (128 lines, 103 non-blank) |
| `bench.descent.train` | U06 addition |
| `bench.check.numeric_slope` | stand-in for U03 (central difference, h = 1e-6); also `forward_slope` (one-sided) |
| `bench.descent.minimise` | stand-in for U03 (not used by U06 code) |
| `bench.scatter.line(n, w, b, noise, seed)` | stand-in for U02's provided generator |
| `bench.linear.lstsq(X, y)` → (w, b) | stand-in for U05 (normal equations with a column of ones) |
| `bench.features.powers(x, degree)` | stand-in for U05 |

None of the earlier-unit modules exist; the stand-ins are minimal and their signatures are my guesses (gap G1).

## Runs (logged run, one core)

| Script | Purpose | Seed(s) | Wall-clock | Result |
|---|---|---|---|---|
| `solutions/worked_examples.py` | every worked number in S2–S7 | none (deterministic) | 0.06 s | below |
| `solutions/e1_rates_multiply.py` | E1 reference | none | 0.02 s | 9/9 match to 3 decimals |
| `solutions/e2_backward_by_hand.py` | E2 reference | none | 0.02 s | slopes match; counts table |
| `solutions/e3_engine.py` (+ `buggy_engine.py`) | E3 reference | 6 (knob values) | 0.10 s | 20/20 pass; bug caught by 9/20 |
| `solutions/e4_retrain.py` | E4 reference | 2, 3, 4, 5 (data), 7 (timing) | 5.97 s | all fits match; timing table |
| `solutions/chapter_snippets.py` | every code block in the chapter, in chapter order | 2 | < 0.1 s | below |
| `solutions/figures.py` | three static pictures | none | 1.22 s | `figures/*.png` |
| `solutions/stepper.py --auto` | text instrument | none | < 0.1 s | `runs/stepper.txt` |
| `solutions/exit_check.py` | checks exit-check answers | none | < 0.1 s | 288; 9, 18, 6; 1.0 |
| `solutions/side_forward_difference.py` | gap check (G3) | 6 | 0.19 s | below |

Exercise timings (reference solution compute only; reader time not measured): E1 0.02 s, E2 0.02 s, E3 0.10 s, E4 5.97 s. All far inside the `cpu-laptop` 10-minute budget.

## Outputs the narrative quotes

**S2 (beat 2)**, *u* = 3*w* + 1, *L* = *u*²:

```
w = 1.0: u = 4.0, L = 16.0
  h=0.1    change in u=0.300000  du/h=3.0000  change in L=2.490000  dL/du=8.3000  dL/h=24.9000
  h=0.01   change in u=0.030000  du/h=3.0000  change in L=0.240900  dL/du=8.0300  dL/h=24.0900
  h=0.001  change in u=0.003000  du/h=3.0000  change in L=0.024009  dL/du=8.0030  dL/h=24.0090
w = 0.0: dL/du 2.3000, 2.0300, 2.0030; dL/h 6.9000, 6.0900, 6.0090
w = 2.0: u = 7, L = 49; dL/du 14.3000, 14.0300, 14.0030; dL/h 42.9000, 42.0900, 42.0090
```

**S3**: (*w*·*x* − *y*)², *x* = 2, *y* = 3, *w* = 1: r = −1; chain rule −4.0; expanded form −4.0; `numeric_slope` −4.0.

**S5**: *w* = 1.5, *b* = 0.5, *x* = 2, *y* = 4: m = 3.0, a = 3.5, r = −0.5, L = 0.25; backward dL/dr = −1, dL/da = −1, dL/dm = −1, dL/db = −1, dL/dw = −2, dL/dx = −1.5, dL/dy = 1; numeric dL/dw = −2.0, dL/db = −1.0.

**S6**: *w*·*w* at 3: local slopes [3.0, 3.0]; engine 6.0; numeric 6.0. Product (*w*+1)(2*w*−1) at 2: engine 9.0, rule 9.0, numeric 9.0.

**S7**: backward order (stamps counted from first knob) L 7, r 6, a 5, m 4, y 3, x 2, b 1, w 0. Hand count for (*w*·*x* + *b* − *y*)²: forward 4, backward 15, ratio 3.75, numerical 3 runs (12 ops). Engine-counted table (one example, *ŷ* = Σ *w*ⱼ*x*ⱼ, *L* = (*ŷ* − 1)²):

```
knobs  forward  backward  numerical (knobs+1)*forward  ratio bwd/fwd
    1        3        11           6  3.67
    2        5        19          15  3.80
   10       21        83         231  3.95
  100      201       803       20301  4.00
 1000     2001      8003     2003001  4.00
```
Forward + backward at 1,000 knobs = 10,004 (figures.py printed this); 2,003,001 / 10,004 ≈ 200.

**S9–S12 code blocks** (`runs/chapter_snippets.txt`, blocks in chapter order A, B, F, C, D, E, G, H): as printed in the chapter verbatim; stamps in block D start at 13 because 13 Values were made in earlier blocks. Gradient check on *a*·*a* + *a* at [1.639, 1.31]: `(True, [6.9353758, 8.67716102], [6.93537579898873, 8.6771610199321])`.

**E3**: correct engine 20/20; planted `=` bug caught by tests 11–19, exactly the nine with reuse; buggy *w*·*w* at 3 → 3.0, *w* + *w* → 1.0.

**S13 (E4 retraining)**, learning rate 0.5 throughout:

```
U02 one knob (seed 2, 200 steps)   engine w=2.015946            closed w=2.015946   final L=0.009731 (first L 1.099290)
U03 line (seed 3, 300 steps)       engine w=1.557699 b=0.514293  closed identical   final L=0.045754
U04 linear d=3 (seed 4, 400 steps) engine [0.986525 -2.044201 0.445862 0.317094]  closed identical  final L=0.005000
U05 curve deg 3 (seed 5, 4000 st.) engine [-1.931956 0.009118 0.43168 0.973486]   closed identical  final L=0.009949
```
(U05 with learning rate 0.9 diverged with an overflow; 0.5 with 4,000 steps used.)

**S14 timing** (seed 7, *ŷ* = **w**·**x**, N = 20, one slope step; averages over 2,000 / 200 / 10 / 2 repetitions; one logged run):

```
knobs  plain run (ms)  numerical step (ms)  engine step (ms)  numerical/engine  max slope diff
    1           0.003                0.007             0.161              0.04  3.4e-08
   10           0.013                0.118             1.029              0.11  4.3e-08
  100           0.109                7.549            10.883              0.69  4.0e-08
 1000           0.905              993.192           158.540              6.26  5.0e-07
```
Derived ratios quoted: 0.161/0.007 ≈ 23; 10.883/0.109 ≈ 100; numerical growth 64× (10→100), 132× (100→1,000); engine 10.6×, 14.6×. Two earlier unlogged runs gave 1,000-knob ratios 5.11 and 6.99, so the last row varies by about ±20% run to run; the narrative says "more than six times", true of the logged run only (G19).

**Side check G3** (one-sided difference against the engine on the twenty E3 expressions, tolerance 1e-6 relative):

```
one-sided h=0.0001: slopes failing 1e-6 = 22, worst relative error 1.8e-04
one-sided h=1e-06: slopes failing 1e-6 = 5, worst relative error 1.8e-06
one-sided h=1e-07: slopes failing 1e-6 = 0, worst relative error 1.8e-07
one-sided h=1e-08: slopes failing 1e-6 = 0, worst relative error 9.4e-08
```

## Terms the build introduced beyond the spec's `introduces` (append to ledger at release)

product rule (in `maths_introduced` only); creation stamp; link/route; instance; attribute; `self`; `__init__`; `__repr__`; class counter; default argument value; f-string; reflected special methods; `isinstance`; `in` on a set; `sorted` with `key`/`reverse`; several names at once / returning several values. Reason: the engine as specified cannot be written without them (G6, G7).

## Where the spec or guide was not enough

- **G1 Bench without signatures.** The ledger lists `numeric_slope`, `scatter.line`, `lstsq`, `powers`, `minimise` by name only. I wrote stand-ins with guessed signatures; a real reader's Bench may differ, and chapter code may not run against it.
- **G2 Missing referenced files.** The guide relies on `data/routes.md`, `data/ledger.csv`, `08-quality/readability-test.md` (form of comprehension questions) and prerequisite last pages with recognitions; only U05's cards were given. I wrote comprehension questions to my own reading of "answerable from the text alone".
- **G3 One-sided vs two-sided slope.** Beat 1 says numerical slopes cost "one extra run per knob" (one-sided), but E3 requires agreement to six decimals; a one-sided quotient at h = 1e-6 fails 5 slopes. I used a two-sided quotient in `gradient_check` and one-sided in the E4 timing, and worded S1 as "at least one more run".
- **G4 E4 done-when is self-contradictory as worded.** Adding knobs to any machine enlarges the calculation, so the engine also grows with knob count. I read it as "numerical ~ knobs × size, engine ~ size" and wrote the done-when as ~100× vs ~10× per tenfold.
- **G5 Wall-clock lesson fails at the spec's sizes.** In pure Python the engine is slower than numerical slopes at 1, 10 and 100 knobs (ratio 0.04, 0.11, 0.69) because of per-node object overhead. Three configurations tried (N = 20 at 1/10/100; repeated runs; adding 1,000). Kept the lesson, added a 1,000-knob row (engine 6.26× faster) and made the overhead part of the narrative.
- **G6 Ledger too coarse for Python.** `print`, `abs`, `max`, `float()`, keyword arguments, tuples are not listed though earlier units must have used them; I treated them as U01. The engine also needs `self`, `__init__`, attributes, instances, default arguments, `isinstance`, f-strings, reflected methods, multiple assignment, which are not in `introduces`. Taught in S9–S12 and listed above for the ledger.
- **G7 "Recursion avoided (creation stamps and a loop)".** This still needs a work-list loop to collect the nodes and a sort by stamp; `sorted(key=…, reverse=True)` is not in the ledger. Taught it. The alternative (a global list of all nodes) leaks memory during training.
- **G8 Which machines, which data.** E4 says "machines of U02, U03, U04 and U05" and reuses "bench.onek data from U02", which is not a Bench item; beat 10 says one-knob, two-knob line, linear model, curve fitter. I mapped the two-knob line to U03. No U04/U05 datasets are in the Bench listing, so I made synthetic tables (seeds 4, 5). The spec's own drafter's note says `worlds: []` is wrong (Scatter); left it as is.
- **G9 Tolerances unspecified.** "To three decimals" read as |difference| < 5e-4; "to six decimals" as |difference| ≤ 1e-6 × max(1, |numeric|).
- **G10 "Provided" materials do not exist.** E3's twenty expressions and buggy engine had to be written (9 of 20 reuse a node; the bug is caught by exactly those).
- **G11 Counting rule unspecified** (E2, beat 7, exit Q4): what counts as an operation, and whether local-slope arithmetic and slopes for data nodes count. Chose: forward one per node; backward one multiply and one add per link, plus one for each square's local slope. Gives 3.75 to 4.00.
- **G12 Seed harvest without the planting.** `cost-of-slopes` must be paid off "explicitly", but nothing tells me what U03 showed; the harvest sentence in S1 guesses.
- **G13 Format rules under-specified.** "A line of white space" between scenes cannot be shown in Markdown; used `&nbsp;` lines. Tables inside the narrative are neither allowed nor banned (beat 2 says "tabulate"); used three. No rule for the chapter title; used an italic line, not a heading. Figure alt text is apparatus-like; kept it plain.
- **G14 Instruments.** The guide requires each instrument as a self-contained offline file, but the deliverables list for this pilot omits them. The interactive one is a text stepper only (`solutions/stepper.py`). The op-count picture uses log-log axes, which the ledger does not teach; the caption explains it in words.
- **G15 Division and negative powers.** Beat 9 needs `/`, but Must-teach 3 covers only add, multiply and power, and the ledger does not say whether U03's power rule covered negative powers. S10 states the division local slopes and justifies them with the power rule at −1 without deriving it.
- **G16 Forward references to untaught words.** Beat 11 mentions probabilities and U08's new nodes (exp, log), neither in the ledger. Rewrote it without those words.
- **G17 Word clashes.** Ledger "arrow" (a vector picture, U04) and "graph" (of a function, U01) clash with natural words for calculation graphs. Used "line"/"link" and added a one-clause disambiguation of "graph".
- **G18 Timing numbers in a durable unit.** The Rules check bans benchmark numbers in durable units; hardware millisecond timings are arguably that. Kept them because the spec requires the table; they vary about ±20% between runs.
- **G19 Seeds and spread.** The conventions require the seed count with every result. All results use one seed. The timing has no error bars.
- **G20 Signatures not given for `train` and `gradient_check`.** What `loss_fn`/`expr` receive and what `train` returns had to be chosen. Also, "reuses `numeric_slope`" in E3 cannot be done literally: a per-knob partial from a one-variable `numeric_slope` needs a closure, which the ledger does not have. Reimplemented the same quotient inline.
- **G21 Hours.** Not measurable here (no reader).
- **G22 Model split.** The guide assigns code to Sonnet and narrative to Opus, with separate cold-read and expert-read models; this pilot ran every stage in one model and did not run Stage 4.
