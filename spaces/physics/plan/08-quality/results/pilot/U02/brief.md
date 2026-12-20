# Build brief — U02 *Change*, beats 1–4 (pilot, first half)

Scope: Arc beats 1–4 with U02-P1, U02-P2, U02-P3. Target ≈ 6,000 words of narrative (half of the pack's 13,200 ± 30 %, rounded to the beats' weight). Sign convention throughout beats 1–3: *x* is distance fallen, measured **downward** from the release point, so a dropped ball has positive velocity and acceleration. Beat 4 introduces the choice of direction explicitly (up positive for the thrown ball).

Running example data (invented, realistic, recomputed in Python): a phone filming at 240 frames per second, every 12th frame read, so Δt = 0.05 s; ten readings 0.0, 1.0, 5.0, 11.0, 19.5, 30.5, 44.5, 60.0, 78.5, 99.0 cm (ideal ½·9.8·t² values lie within 0.3 cm of each). First differences 1.0 … 20.5 cm; second differences 1.5–3.0 cm, mean 2.44 cm → 9.75 m/s².

---

## Beat 1 — Scene (≈ 1,250 words)

- **Opening question:** If I film a falling ball, what pattern is in where it is, frame after frame?
- **Closing sentence:** "The gaps between successive positions grow, and they grow by roughly the same amount every frame."
- **Pass:** estimate (measurement).
- **Steps:** set up the film (tape measure, 240 fps slow motion, how to read the bottom edge, how to step frames; take every 12th frame so Δt = 1/20 s); read positions; form gaps (first differences); form gaps of gaps (second differences); notice they are nearly constant while the first differences grow steadily; note the start-time does not matter for second differences.
- **Step most likely to lose a reader:** the idea of a "difference of differences" — make it concrete by writing the three rows in prose with worked first entries.
- **Carrier:** the reader's own film (X1); the example readings.
- **Problem:** U02-P1 part (a) here: film, read ≥ 8 frames, form first and second differences. Part (b), turning the mean second difference into *g* with an uncertainty, is posed at the end of beat 2 once "acceleration" exists (see build log: departure D1). After P1(a) the text may assume the reader has a column of second differences scattering about ≈ 2.4 cm.

## Beat 2 — Estimate (≈ 1,450 words)

- **Opening question:** What do the gaps, and the gaps of the gaps, mean?
- **Closing sentence:** "Position is a function of time, its graph is a curve, and the steepness of that curve is the velocity; for a falling ball the velocity grows by about 10 m/s every second."
- **Pass:** estimate.
- **Steps:** (1) gap ÷ Δt = average speed over that interval (0.2 m/s up to 4.1 m/s); (2) define *velocity* (speed with a direction sign) and *rate of change*; (3) second difference ÷ Δt is the change in average speed per interval; ÷ Δt again gives change of speed per second: *acceleration*, ≈ 975 cm/s² ≈ 10 m/s²; units m/s²; (4) define *function* as a rule giving one output per input, notation *x*(*t*); (5) guess the rule: constant second difference ⇒ *x* = *ct*²: algebra (*t*+*h*)² − *t*² = 2*th* + *h*², second difference 2*h*² — **the step most likely to lose a reader** (two layers of algebraic differencing) — so 2*c h*² = *a h*², *c* = *a*/2; *x* = ½*at*²; check 4.9 × 0.45² = 0.99 m against 99.0 cm; (6) graph: parabola; *chord* slope = average speed; steepness of curve = velocity; (7) average speed over an interval belongs, for this curve, exactly to the midpoint — sets up the question "speed at an instant".
- **Carrier:** graph of the readings (could be the reader's own plot, U01 "reading and making graphs").
- **Problem:** U02-P1 part (b): find *g* with an uncertainty from the readings. After it, the text assumes *g* ≈ 9.8 m/s², known to about 6–10 %.

## Beat 3 — The derivative (≈ 1,900 words)

- **Opening question:** What is the speed at one instant, when speed is distance over a time interval and an instant has none?
- **Closing sentence:** "The derivative is the limit of the average rate as the interval shrinks, and three rules (power, product, chain) let me find it without taking limits every time."
- **Pass:** machinery (general method), each rule first seen in a physical case.
- **Steps:** (1) average speed over [0.3, 0.3 + *h*] for *x* = 4.9*t*²: 3.43, 2.989, 2.9449, 2.94049 m/s for *h* = 0.1 … 0.0001; algebra gives 2.94 + 4.9*h*; (2) define *limit* (lim notation), *instantaneous velocity*, *derivative*, notations d*x*/d*t* and *x*′; *tangent* as the line the chords settle to (D1); warning that d*x*/d*t* is a limit, not a ratio of two small numbers (trap, to be cashed in beat 7); (3) power rule: *t*² → 2*t*, *t*³ → 3*t*² by expansion; constant multiple, sum, constant and *t* rules; pattern *nt*ⁿ⁻¹; (4) product rule from a rectangle growing on two sides, the corner piece dropped — **the step most likely to lose a reader** is why the corner piece vanishes in the limit; check *t*·*t*² gives 3*t*² and numeric check at *t* = 2 (12.06, 12.006); product rule ⇒ power rule for every whole *n*; stated for any power, checked for √*t* at *t* = 4 (0.2498 vs 0.25); (5) chain rule from the balloon: radius grows steadily, skin area *A* = 4π*r*²; Δ*A*/Δ*t* = (Δ*A*/Δ*r*)(Δ*r*/Δ*t*); limit gives d*A*/d*t* = 8π*r* d*r*/d*t*; *composition* ("function of a function") and the general rule; at *r* = 10 cm and 1 cm/s, 251 cm²/s.
- **Carrier:** D1 (chords closing on a tangent); the rectangle picture; the balloon.
- **Problem:** U02-P2 (balloon volume). After it the text assumes the reader checks a derivative by a difference without prompting.

## Beat 4 — The integral (≈ 1,500 words)

- **Opening question:** Given only a speedometer record, how far did I go?
- **Closing sentence:** "Integrating a rate gives the accumulated change, differentiating undoes it, and with these a constant acceleration is solved completely."
- **Pass:** model (uniform acceleration, free fall, solved completely) built on new machinery (integral, fundamental theorem).
- **Steps:** (1) constant speed: distance = rectangle area under the speed graph; (2) changing speed: thin strips; strips under *v* = 9.8*t* from 0 to 2 s, left and right sums 17.64/21.56 (N = 10), 19.404/19.796 (100), → 19.6 m, the triangle's area; sum 0 + 1 + … + (N − 1) = N(N − 1)/2 by pairing; (3) define *integral* as the limit of strip sums, notation ∫ₐᵇ *v* d*t* (D2); (4) *fundamental theorem*: the accumulated distance *D*(*t*) grows at rate *v*(*t*) because one more strip adds *v*(*t*)·*h* — **step most likely to lose a reader**: *D* as a function of its upper end; (5) *antiderivative*, the undetermined constant (two cars with identical speed records), ∫ₐᵇ *v* d*t* = *F*(*b*) − *F*(*a*); check 4.9·2² = 19.6; (6) uniform acceleration: *v* = *v*₀ + *at*, *x* = *x*₀ + *v*₀*t* + ½*at*², *v*² = *v*₀² + 2*a*(*x* − *x*₀) by eliminating *t*; checks by differentiating; (7) free fall: *g* ≈ 9.8 m/s² for all bodies when air can be neglected; choice of direction; ball thrown up at 10 m/s: top at 1.02 s, 5.1 m; at the top *v* = 0 though *x*/*t* = 5 m/s (trap d*x*/d*t* vs *x*/*t*).
- **Carrier:** D2 (strips under the velocity line).
- **Problem:** U02-P3 (gate). After it the text assumes *t* = √(2*h*/*g*) and the pure number √2 missing from the U01 dimensional estimate.
- **Exit:** one sentence leading to beat 5 (tea/coins: a rate that depends on how much there is).

---

## Term ledger

| Term / symbol / operation | Status | Where |
|---|---|---|
| arithmetic, fractions, squares, square roots, π | known | school |
| powers of ten, scientific notation | known | U01 |
| algebra as rearranging relations; expanding brackets | known | U01 / school |
| proportionality, ∝, ratio | known | U01 |
| area of rectangle and triangle; sphere area 4π*r*², volume (4/3)π*r*³ | known | U01 (areas, volumes) / school |
| SI units, m, s, m/s, m/s², dimensions | known | U01 |
| dimensional analysis; falling time ∼ √(*h*/*g*) | known | U01 |
| measurement, mean, spread, significant figures | known | U01 |
| graphs, axes, plotting points; slope as rise over run | known (slope given a one-clause reminder) | U01 "reading and making graphs" |
| ≈, ∼ | known | U01 / conventions |
| frame, frame rate (frames per second) | new (plain words) | 1 |
| difference, first difference, second difference ("gap of gaps") | new | 1 |
| uncertainty of a combined reading (worst-case addition) | new (one sentence) | 2 (P1b) |
| Δ (change in) | new | 2 |
| average speed | known (school) | reminder in 2 |
| rate of change | new | 2 |
| velocity (signed) | new | 2 |
| acceleration | new | 2 |
| function; *x*(*t*) notation; input, output | new | 2 |
| graph of a function; parabola | new (parabola named) | 2 |
| chord | new | 2 |
| *g* | new | 2 |
| limit, lim | new | 3 |
| instantaneous velocity | new | 3 |
| derivative, differentiate | new | 3 |
| d*x*/d*t*, *x*′(*t*) | new | 3 |
| tangent (line) | new | 3 |
| power rule; constant-multiple, sum and constant rules | new | 3 |
| exponent ½ meaning √ | new (one clause) | 3 |
| product rule | new | 3 |
| composition (function of a function), f(g(t)) | new | 3 |
| chain rule | new | 3 |
| strip, sum of strips | new | 4 |
| sum 1 + 2 + … + n by pairing | new (one sentence) | 4 |
| integral, integrate, ∫ₐᵇ … d*t*, limits of integration | new | 4 |
| accumulation / accumulated change | new | 4 |
| fundamental theorem (of calculus) | new | 4 |
| antiderivative; undetermined constant | new | 4 |
| uniform (constant) acceleration; *v*₀, *x*₀ | new | 4 |
| free fall | new | 4 |
| air resistance (plain words only, not a model) | new (plain words) | 4 |
