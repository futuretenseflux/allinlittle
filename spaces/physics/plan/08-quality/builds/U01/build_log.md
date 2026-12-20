# Build log: U01, How big, how many, how sure

Built from the pack `data/briefs/U01.md` under `AUTHORING.md`. `node engine/build.mjs` prints no ERROR. Narrative word counts below exclude the gate, `:::try` blocks, solutions, ledger and fig code (math tokens count as words, so true prose is a little shorter). Total about 4,480.

## Pages
| Page | Title | Words |
|---|---|---|
| 01 | A thumb and a key (gate, scene, both measurements) | 353 |
| 02 | Too big, too small (sci. notation, prefixes, log, log scale, D1) | 463 |
| 03 | The angle of a thumb (radians, small angle, rearranging; P2) | 393 |
| 04 | Relations, rearranged (d = vt, density, roots, proportion, L² and L³) | 434 |
| 05 | The square and the cube (sphere formulas, strength/weight; P3) | 333 |
| 06 | What a time is made of (SI, dimensions, g, fall time; P4) | 470 |
| 07 | How many? (Fermi, mole, air in a bottle; P5) | 404 |
| 08 | How sure? (mean, SD, spread of the mean, sig. figs, disagreement; P1) | 429 |
| 09 | A line on log paper (slope, log-log, Kepler; P6) | 451 |
| 10 | Light into water (joule, watt, specific heat, flux; P7) | 452 |
| 11 | A Sun of coal (L, coal; P8; hand-off; ledger) | 385 |

## Must-contain placement
- Scientific notation, prefixes n to G, log as factors of ten, log(ab)=log a + log b: page 02 (prefixes in the aside; log(a/b) and log(a^n) also given, needed by P2 and page 09).
- Rearranging, squares and roots: introduced on page 03 (needed by P2), consolidated on 04 with d = vt, density, roots.
- Proportion/ratio, L² and L³, sphere 4πr² and (4/3)πr³, strength/weight ∝ 1/L: pages 04 and 05.
- Radians, 2π rad = 360°, 1 rad ≈ 57°, angle ≈ size/distance, failure in degrees by 57: page 03.
- SI base units, [M] [L] [T], g in L/T², fall time √(h/g), pendulum √(ℓ/g), what dimensions cannot give: page 06 (fall worked in text, pendulum is P4), page 07 opens on the 2π.
- Fermi with factor-of-three bounds, 24 L and 6×10²³: page 07.
- Mean, SD, 1/√N (stated, checked in a runnable block and in P1), significant figures, when two results disagree: page 08.
- Linear and log-log graphs, slope as exponent, power law keeping its shape (shown, unnamed): page 09.
- Joule, watt, kettle, 4,200 J/(kg K), flux 1.4 and ≈1 kW/m², L = 4πd² × flux ≈ 4×10²⁶ W, coal 3×10⁷ J/kg, mass 2×10³⁰ kg, ≈5,000 years: pages 10 and 11.

## Problems
P2 ends 03. P3 ends 05 (gate). P4 ends 06 (gate). P5 ends 07 (gate). P1 ends 08. P6 ends 09. P7 ends 10. P8 on 11. Ids are stable (P1..P8). Hand-offs to Change, What is conserved and The orbit are named by title on page 11.

## Departures from the spec, and why
1. **P8 and its answer share a page** (the last). The page cap of 11 left no page to hold P8 apart from the hand-off and ledger. Mitigation: page 11 computes the Sun's power but not the coal lifetime; the lifetime appears only in P8's solution, and the ledger carries the Drill as a task, not an answer. The hand-off says only "some thousands of years".
2. **Rearranging is taught on page 03, before the spec's relations beat**, because P2 (beat 2) asks the reader to rearrange. Page 04 consolidates.
3. **Page 04's "k² and k³" statement precedes P3.** The spec makes P3 the first application; the text states the rule and P3 applies it (strength vs. weight is not in the text before P3 beyond the fly, a different case).
4. **The gate's answers on page 01 repeat P3 to P5** by design of a gate; the problems later are the same questions with the working shown.
5. **Fall time worked in text, pendulum left to P4** (spec Arc names pendulum in the text and the fall as "likewise"). Reversed so that P4 is not worked before it is asked.
6. The Cast (the Spring, the Box of gas) and F18 are never named; the pendulum and a bottle of air carry them.
7. No widgets; five figures (D1 on 02, thumb angle on 03, cubes on 05, log-log slope on 09, bottle on 10). X1 is carried by the scene instructions, the key timings and the bottle figure.

## Pack gaps and ambiguities
- Part A says P6's six planetary values are "printed in the unit (canonical copy, NASA Planetary Fact Sheet)", but the pack contains no table. I used standard values (a in AU, T in years: Mercury 0.387/0.241, Venus 0.723/0.615, Earth 1.000/1.000, Mars 1.524/1.881, Jupiter 5.203/11.86, Saturn 9.537/29.46). **Not fetched from the source; access date not recorded.** Slope from all six fits to 1.50.
- The spec's "1 to 2 %" accuracy for the period (P1) holds for the reader's mean only with the spread of the mean (≈1%); a single reaction-time-limited timing is about 2%.
- P7: with 0.5 kg in a half-liter bottle the rise in ten minutes is only about 2 K, so a thermometer reading 0.5 K would give 25% error. The text asks for tenths of a kelvin. Suggest the spec allow 15 minutes or a smaller water mass.
- "Every number recomputed": all numbers were rechecked in Python (mean/SD/spread 14.2, 0.29, 0.13; 2π√(0.5/9.8)=1.419; 46,000 Moons; 4×10²⁶ W; 4.7×10³ yr; Kepler slope 1.50; bottle 590 W/m²). The `:::python` block on page 08 was run and prints 14.2 0.29 0.13 / 1.42 0.013.

## Additions to the ledger (small tools taught in place)
Standard deviation with N−1 (reason in one clause), the combination of two spreads in quadrature (stated), the formula log(a^n)=n log a and log(a/b), the mole as a count, kelvin as a step the size of a degree Celsius, specific heat, flux, and slope on a linear graph.

## Proposed corrections
- Add the six planetary values to the spec so the data are canonical, with date of access.
- Allow longer exposure or less water in P7 (above).
- Let a chapter of this size use 12 pages, or move P8 into the hand-off page's ledger explicitly.

## Not done
No cold read or expert read was run (the brief for this build did not ask for them). Figures were checked as screenshots on the wide layout only; phone and night layouts were not checked.

## Readability test, round 1

Chapter is now 12 pages (a new page 12, "What the coal says", holds the hand-off, ledger and the lifetime discussion, so P8 sits apart from its answer; this supersedes departure 1 above). Narrative count about 4,700 by the crude counter, which counts math tokens as words. Build: no ERROR. Cold-read finding numbers below; "E" numbers are the expert read.

| Finding | Verdict | Change |
|---|---|---|
| C1, C3 | Accepted | Gate left as is (C1 minor, a self-test). C3: "The scatter is what we want to study." |
| C2 (B), E1 | Accepted | Opening rewritten: a thumb gives an angle; the Moon's distance is taken as known from other means; the thumb covers more sky than the Moon. Page 3 opens with the thumb covering more sky. |
| C4, C5 | Accepted | Negative powers explained ("take factors away", 10⁴×10⁻³=10¹); fractional log explained (11.18 = eleven factors plus 0.18 of another); 3×2 stated. |
| C6 | Accepted | Prefix aside example changed to 3 Gm. |
| C7 (B), E2 | Accepted | Page 3 and its figure: thumb covers a wider angle; the Moon's bar lies inside the lines. |
| C8 (B) | Accepted | π defined (circumference over width, about 3.14), 2π ≈ 6.3 rad. |
| C9, C10 | Accepted | Small-angle sentence names the circle and its radius; ≈ explained. |
| C11 | Accepted | Same figure fix. |
| C12 | Accepted | P2 now says why (the Sun's distance in Moon widths). |
| C13 | Accepted | Density paragraph removed; "a liter of water has mass 1 kg" moved to page 10. |
| C14, E4 | Accepted | √10⁶=10³ now from 10³×10³=10⁶; roots as powers of one half. |
| C15 | Accepted | Cubes with edges L and 2L. |
| C16, C17 | Accepted | Cross-section defined; elephant sentence reworded. |
| C18 (B) | Accepted | Page 4 teaches x^(1/2), x^(-1), x^(-2); page 6 restates exponents add, negative divides, half is a root. |
| C19, C20 | Rejected for C19, partly for C20 | Which quantities matter is the assumption of the method and the page says "Which quantities could matter?"; g's unit is deferred to Change, stated on the page. |
| C21, C23 | Accepted | "Pure number" defined; "here m is the mass, not meters". |
| C22, C24, E7, C33 (B) | Accepted | 2π given as ≈6.28; 6.3 is "consistent with 2π, which *The oscillator* derives"; no "prediction" and no circular test; P1 asks whether the ratio is consistent with 2π. |
| C25 | Accepted | "Order one" removed. |
| C26, E3 | Accepted | Salt grain is a third of a millimeter on pages 2 and 7; figure mark moved to 10^-3.5. |
| C27, C28 | Accepted | Molecule, gas and the mole introduced in plain words; 1 L = 1,000 cm³ stated. |
| C29 | Partly accepted | Block described as a Python program that runs on the page; hand sums give the same numbers. |
| C30, C31, C32 | Accepted for C30, C31; C32 rejected | N defined; root returns to seconds; ± explained. C32: the quadrature rule is stated and the 2× criterion is the usual convention; reasons left to a later chapter. |
| C34 | Rejected | The text says the slope is n for the line y=C x^n and "slope of 2 for y=2x"; it states the general case at the line after. |
| C35 | Accepted | "Power law" defined; the shape property is used on the next lines. |
| C36 | Accepted | Caption names the grey line. |
| C37, C38, C39, C40, C42 | Accepted | "New words" fix; ΔT explained; 20 °C to 100 °C stated; start water at air temperature. C39 (T for period, dimension, temperature) left, since context separates them. |
| C41, E9, E10 | Accepted | Bottle on its side, axis across the rays; cross-section is length × diameter; figure redrawn with parallel rays from above. |
| C43, C44, C45, C46 | Accepted | Sentence fixed; the Sun's power is now P (L is a length); "datum" replaced; P8 points to the ledger's numbers. |
| C47, C48 | Partly accepted | Page 12 adds a robustness bound (3,000 to 7,000 years) and the burn rate; forward references remain as promises, named by title. |
| E5 | Accepted | "a number used as a factor n times, aⁿ". |
| E6 | Accepted | Room bounds "2 to 2.5". |
| E8 | Accepted | P1 solution now says the rule assumes a constant SD and is tested by comparing means of groups. |
| E11 | Accepted | "with all the oxygen it needs". |
| Own proposals | Done | Planet table now labelled "standard values"; P7 changed to fifteen minutes with a 3.3 K example rise (reading error 6 percent). |

Not rerun: a second cold read and expert read. Phone and night layouts not checked.
