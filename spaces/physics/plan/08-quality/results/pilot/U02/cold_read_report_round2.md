# Cold read, U02 "Change" (round 2)

Reader modelled: knows only the "What you know" list (U01: powers of ten, logs, rearranging relations, ratios, radians, scaling of areas and volumes, SI units, dimensional analysis, Fermi estimates, mean and spread, graphs) plus school arithmetic. Physics and calculus from training set aside.

Counts: U 3, J 14, W 3, A 6, P 0 (blocking), L 0. Total 26 findings.
Three most serious: (1) J line 65, the step from "equal second differences" to x = ½at² + bt + const is asserted, not argued; (2) U, Figures D1 and D2 are cited (lines 93, 157) but not in the text, so two key pictures are missing; (3) A line 45, "the velocity grows by 2.44 cm ÷ 0.05 s, about 49 cm/s" gives the change in average velocity per interval, not velocity, and the reader is left confused about the quantity being computed.

## Findings

Lines are numbered as in the input file.

### U (undefined)

- **U1. line 93, opens "The same thing in the picture"**: "(Figure D1)". No figure is in the text. The chord-to-tangent argument depends on it.
- **U2. line 157, opens "The sum of the whole numbers up to N − 1"**: "(Figure D2)". Same problem for the strip sums.
- **U3. line 131, opens "This cancelling is ordinary arithmetic"**: "the rate of 4πr² with respect to r". The phrase is not defined. A reader can infer dA/dr from the notation of line 99, but it is not stated. Low.

### J (jump)

- **J1. line 31, opens "This is worth a moment's surprise"**: "in every equal slice of time it adds the same amount to its speed". The link from equal second differences to equal increments of speed is first made at line 45. Here it is asserted.
- **J2. line 65, opens "The second differences fix only this much"**: "So equal second differences allow x(t) = ½at² + bt + (fixed number)". The text has shown that ct² gives constant second differences (lines 57–61). It has not shown the converse, that constant second differences force this form. Most serious.
- **J3. line 65, same paragraph**: "the ball starts from rest, so it has no steady motion and b is zero too". To say b is the starting velocity, the reader needs the derivative/instantaneous velocity, which is first given at lines 91–101.
- **J4. line 73, opens "Draw a straight line between two points"**: "The steepness of the graph of position is the velocity." Asserted before "steepness" is defined. The text admits this at line 93 ("a vague phrase a page ago").
- **J5. line 93, opens "The same thing in the picture"**: "settle on one straight line that just grazes the curve". The existence of that tangent line is asserted, not argued. Depends on U1.
- **J6. line 109, opens "Do the same for t³"**: "(t + h)³ = t³ + 3t²h + 3th² + h³" is given without derivation. Cube expansion is not in U01. Low.
- **J7. line 125, opens "The power rule is true for powers that are not whole numbers"**: the fractional-power rule is stated, "which we will state rather than prove". One numerical check (t = 4) is given. Low.
- **J8. line 135, opens "When the radius is 10 cm"**: the chain rule is stated in general after one balloon case. Low.
- **J9. line 169, opens "The letter s is used up inside the sum"**: "height very nearly v(t), since a ball's velocity cannot jump in an instant". Continuity of v is justified by physical intuition, not by the condition the argument needs. Low.
- **J10. line 179, opens "An antiderivative is never quite unique"**: "these are the only possibilities". Argued by a picture of two cars, not by a derivation. Low.
- **J11. line 183, "which is the change in F between the two times"**: the fundamental theorem is stated for general v after one check on the ball. The link between D(t) (line 175) and any antiderivative F (line 179) is left for the reader to assemble. Low.
- **J12. line 197, opens "One more relation is often handy"**: "Over the common denominator 2a the top is 2v₀v − 2v₀² + v² − 2vv₀ + v₀²". The expansion of (v − v₀)² is compressed to a single line. Low.
- **J13. line 213, opens "A falling ball is the easy kind of change"**: "no power of t has that property, since the rate of tⁿ is ntⁿ⁻¹, a different power, so it needs a new kind of function". Going from "a different power" to "no power works" is not shown.
- **J14. line 105, opens "It is tempting to read dx/dt"**, and **line 165, opens "Strip sums work for any record"**: promises with no delivery in this text. Line 105 says "late in this unit you will watch a ratio of very small numbers go badly wrong". Line 165 says "later in this unit you will hand them to a computer". Neither appears here. The text ends at line 213 without a computer example.

### W (why)

- **W1. line 31, same paragraph as J1**: the reason to expect the "simplest" pattern (equal second differences) is asserted with the word "simplest". No reason given for why that pattern is the target.
- **W2. line 203, opens "A body dropped near the ground"**: "heavy or light … drop a marble and a cricket ball … they land together". The text gives no reason the mass cancels, and the reader has nothing yet that could supply one. Medium.
- **W3. line 213, same paragraph as J13**: the tea-cooling and coin examples are introduced with no question and no result. The "new kind of function" is named but not introduced. The paragraph ends unfinished.

### A (ambiguous)

- **A1. line 45, opens "Now the second differences"**: "the velocity grows by 2.44 cm ÷ 0.05 s, about 49 cm/s". The quantity is the change in average velocity over one interval, not velocity. Most serious of the A's, because the reader will take the acceleration arithmetic wrongly.
- **A2. line 63, opens "The t has gone"**: "since the second difference is the acceleration times h², … 2ch² = ah²". The symbol a first appears here. Acceleration is named at line 45 with no symbol, and g is used at line 49.
- **A3. line 39 vs line 73**: "average speed" (line 39) becomes "average velocity" (line 73) for the same quantity. Nothing says the two are the same for this ball. Low.
- **A4. line 165, opens "Strip sums work for any record"**, and line 167: s is first a dummy integration variable, "call it s", and s is also the unit symbol for seconds used throughout ("0.05 s"). A reader can misread "v(s) ds" as seconds.
- **A5. line 213, same paragraph as J13**: "a rate proportional to how much there is left to change". "Left to change" has no clear referent for the tea or the coins.
- **A6. line 19, opens "Two hundred and forty frames a second"**: "Starting from the last frame in which the ball has not yet moved". It is not stated whether the 0.0 reading is that frame. Low.

### P (problem blocked)

None blocks the reader. Two notes:
- line 209 asks for a comparison with the falling-time estimate √(h/g) from U01. The text does not restate it. The U01 item "falling time" covers it, so this is recoverable.
- line 51 asks for an uncertainty. For the fallback ten readings, the text supplies the error scale ("two or three millimetres", line 29). Recoverable.

### L (long)

None. The longest stretch with no action is about half a page (lines 165–181). The text gives a check at line 183.

## Problems the reader is asked to attempt (lines 33, 51, 141, 209)

**P1a. Line 33, "Before reading on (U02-P1, Frame by frame, first part)."** Film work needs a phone. The fallback is the ten readings. Using them: positions 0.0, 1.0, 5.0, 11.0, 19.5, 30.5, 44.5, 60.0, 78.5, 99.0 cm at 0.05 s spacing. First differences 1.0, 4.0, 6.0, 8.5, 11.0, 14.0, 15.5, 18.5, 20.5 cm. Second differences 3.0, 2.0, 2.5, 2.5, 3.0, 1.5, 3.0, 2.0 cm. The second differences scatter around a mean of 2.44 cm. A reading error of 2–3 mm (from line 29) is the only error figure available without a film, so the reader must take it from the text. Solvable from the text.

**P1b. Line 51.** Telescoping: the sum of second differences equals (last gap) − (first gap) = 20.5 − 1.0 = 19.5 cm, so the mean is 19.5/8 = 2.4375 cm. Then g = 0.024375 m ÷ (0.05 s)² = 9.75 m/s². Error: the four readings x₀, x₁, x₍ₙ₋₁₎, xₙ each carry ±e, so the sum carries at most 4e and the mean at most e/2. With e = 0.3 cm, the error in the mean is ±0.15 cm, so g = 9.75 ± 0.6 m/s², about 6 %. Within the 10 % the text asks for. Solvable.

**P2. Line 141 (balloon).** V = (4/3)πr³, so dV/dr = 4πr² = 4π(100) = 1256.6 cm² at r = 10. With dr/dt = 1 cm/s, dV/dt = 1257 cm³/s, about 1,260. Check: V(10.05) − V(9.95) = (4/3)π(1015.08 − 985.07) = 125.7 cm³. Divided by 0.1 s, that is 1257 cm³/s. Solvable. The check relies on r moving at a steady 1 cm/s, which the text supplies.

**P3. Line 209 (free fall).** Velocity v = gt, position x = ½gt². For h = 20 m: t = √(2h/g) = √(40/9.8) = 2.02 s. Landing speed v = 9.8 × 2.02 ≈ 19.8 m/s. The estimate √(h/g) = √(20/9.8) = 1.43 s. Ratio 2.02/1.43 ≈ 1.41 = √2. The estimate is about 29 % short, matching the text's "about 30 %" (line 211). Solvable, given the falling-time estimate from U01.

## Three questions

1. **What question was this text answering?** How can a falling ball's measured positions be turned into its velocity, its acceleration and a rule for its position at every moment?
2. **Three things to write on a card:** (a) velocity and acceleration are rates of change, the derivative as the limit of Δx/Δt; (b) the power, product and chain rules, with integration as the reverse, so that the integral is accumulated change and FTC links them; (c) for constant acceleration, v = v₀ + at, x = x₀ + v₀t + ½at², and falling from rest gives x = ½gt².
3. **What did the text promise would come later?** A computer example of a ratio of small numbers going wrong (line 105); that strip sums would be handed to a computer (line 165); a ball thrown upward, which the text does deliver at line 205; air resistance, deferred to "Force and motion in space" (line 203). The first two do not appear in this text.

## Output

Report file: spaces/physics/plan/08-quality/results/pilot/U02/cold_read_report_round2.md
