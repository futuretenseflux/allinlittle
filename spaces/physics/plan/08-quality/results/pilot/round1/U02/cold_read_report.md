# U02 cold read: "Change" (falling ball, derivative, integral)

Reader: knows only the U01 list plus school arithmetic. Read once, in order, from the text in cold_reader_input.md. Physics and calculus knowledge set aside.

## Counts

| Code | Count |
|---|---|
| U | 2 |
| J | 8 |
| W | 3 |
| A | 6 |
| L | 2 |
| P | 1 |
| **Total** | **22** |

## Most serious

1. **J, line 69 (paragraph "What rule gives equal second differences?")**: the second differences fix only the coefficient of t². Constant and linear terms (x₀, v₀) are not fixed by them. The text then states "The rule for the falling ball is x(t) = ½gt²" without saying that the ball starts at zero position with zero speed at release. The reader cannot tell which assumption was used.
2. **J, line 173 ("To integrate v, we need a function whose derivative is v, and the rules of the last section, run backwards, find one.")**: the rules covered so far are powers, constant multiples and sums. They do not give an antiderivative for every function. The sentence overstates what the rules do.
3. **W, line 209 ("...changes at a rate that depends on how much there is left... and that needs a new kind of function")**: a new kind of function is announced with no reason beyond the analogy, and it is not introduced in this text.

## All findings

Each finding gives the paragraph's opening words, the code, and what is missing.

1. **J, low.** "Two hundred and forty frames a second is more than you need." The claim that the ball moves less than 1 mm between neighbouring frames near the start cannot be checked until the motion law is known (it is about 0.09 mm, from ½g(1/240)²). The reader is asked to accept it on trust.
2. **J, low.** "Notice also what the second differences do not care about." Shifting the time origin leaves second differences unchanged only for motion of the form ½at² (or any quadratic). The text asserts it for the general case before the quadratic is found.
3. **W, low.** "This is worth a moment's surprise." Why constant change of speed is the hypothesis to test is given only as "the simplest thing that a changing motion can do". No reason is given that the simplest case should hold here.
4. **L, low.** "This is worth a moment's surprise" through the time-shift paragraph. About 600 words of argument pass with no reading to do, see, or check.
5. **J, medium.** "**Before reading on (U02-P1, Frame by frame, second part).**" "Adding up a row of second differences cancels everything except the last first difference and the first one." The telescoping sum (the sum of Δ²ᵢ equals Δ₉ − Δ₁) is not shown. Without it, the claim that the mean depends on only four readings cannot be checked.
6. **J, medium.** "The rule for the falling ball is" (paragraph "What rule gives equal second differences?"). See Most serious item 1.
7. **W, low.** "What rule gives equal second differences? Try the simplest rules in turn." The step to ct² is given as the next simplest rule, but no reason is given why a power of t should be the form to try at all.
8. **A, low.** "Plot the ten readings with time across and distance fallen upward" (paragraph "You met graphs in *How big, how many, how sure*"). "Upward" is ambiguous: the earlier text measures positions downward from release, so "upward" on a vertical axis is not explained.
9. **U, low.** "The same thing in the picture" (paragraph starting "The same thing in the picture"): "Figure D1" is referred to. No figure is supplied, so a reader working from this text has no picture of the chords settling on the tangent.
10. **A, low.** "Picture a rectangle whose sides are both growing" (paragraph "The second rule answers a question about area."). The letter g, the acceleration of gravity, is reused as a function. The text warns of this, but the clash remains a change of meaning for one symbol.
11. **U, low.** "The power rule is true for powers that are not whole numbers as well" (paragraph starting that way). Fractional and negative powers (t^½, t^−½) are not in the U01 list. They are explained only through the product t^½ × t^½ = t and the rule's application. The reader must accept t^−½ = 1/√t on trust.
12. **A, low–medium.** "Over a short time Δt the radius grows by Δr" (paragraph "The third rule..."). The text warns, in "It is tempting to read dx/dt as..." (paragraph starting "It is tempting"), not to read d/dt as a small ratio. The chain-rule step then cancels Δr's and writes dA/dt = dA/dr × dr/dt as if it were a fraction identity. The reader is not told that the cancellation is done before the limit.
13. **J, low.** "Now let the end move on by a short time h" (paragraph starting that way). The step "the 'nearly' becomes exact" needs the velocity to vary continuously within each strip. Continuity is never stated.
14. **J, medium.** "To integrate v, we need a function whose derivative is v, and the rules of the last section, run backwards, find one." See Most serious item 2.
15. **A, medium.** "Let D(t) be the integral of v from 0 up to some time t" (paragraph starting "Strip sums work for any record"). The symbol t is used both as the upper limit and as the integration variable. The variable-limit form ∫₀ᵗ v(s) ds is never written, so the reader may write ∫₀ᵗ v(t) dt literally. The text says "Here t is the right-hand end", which resolves it only after the fact.
16. **A, low–medium.** "If F is any antiderivative of v, then ∫ₐᵇ v(t) dt = F(b) − F(a)" (paragraph starting "If F is any antiderivative of v"). The letter a has meant acceleration since "ah²" (paragraph starting "Notice what the double division..."), and is used again as acceleration from "Motion with an unchanging acceleration a" onward. Here a is a limit of integration.
17. **J, low.** "An antiderivative is never quite unique" (paragraph starting that way). "These are the only possibilities" is argued by the two-cars analogy. That a function with zero derivative must be constant is assumed, not shown.
18. **J, low.** "One more relation is often handy, because it leaves out the time" (paragraph starting that way). "Multiply out and collect terms, and the time disappears" skips the algebra that is the substance of the step: the fraction work gives (v − v₀)(v + v₀)/(2a), which the reader must reproduce.
19. **L, low.** "Two more facts were used above without fuss" through the product-rule derivation. About a page of argument before the first check at "Check it on something we know" (paragraph starting "Check it on something we know").
20. **A, low.** "Any body dropped near the ground, if it is dense enough and slow enough" (paragraph starting "These three equations..."). "Dense enough and slow enough" has no threshold. "Whatever its weight" is asserted and is an overgeneralisation.
21. **W, medium.** "A falling ball is the easy kind of change" (final paragraph). A cooling cup of tea and a pile of coins are said to "need a new kind of function", with no reason given beyond the analogy, and no such function is introduced here.
22. **P, low–medium.** "**Before reading on (U02-P1, Frame by frame, first part).**" The task needs a phone capable of slow motion and a tape measure. The text gives no fallback, although the readings in the list of ten values could serve. A reader without equipment is stuck at this point.

Noted but not coded: "a stone dropped from a cliff... motorway speed" is fine. The comparison "roughly the area of a postcard" for about 250 cm² (paragraph "When the radius is 10 cm") is off, because a postcard is about 150 cm².

## Problems in the text, attempted from the text alone

**P1a, "Make your own film" (line 35).** I cannot film. Using the ten readings given (line 21), the second differences are 3.0, 2.0, 2.5, 2.5, 3.0, 1.5, 3.0, 2.0 cm. Their mean is 2.44 cm and their standard deviation is about 0.56 cm. If each reading has independent error σ, the second difference has variance 6σ² (coefficients 1, −2, 1), so σ ≈ 0.56/√6 ≈ 0.23 cm, about 2.3 mm. That agrees with the text's "two or three millimetres".

**P1b, g and its uncertainty (line 53).** The telescoping sum gives mean second difference = (Δ₉ − Δ₁)/8 = (20.5 − 1.0)/8 = 2.4375 cm. Then g = 2.4375 cm ÷ (0.05 s)² = 975 cm/s² = 9.75 m/s². The four readings used are x₁₀, x₉, x₂ and x₁. In the worst case their errors add: 4σ/8 = σ/2 ≈ 0.12 cm. That gives an error in g of 0.12 cm ÷ 0.0025 s² ≈ 46 cm/s² ≈ 0.46 m/s², so g = 9.75 ± 0.46 m/s², about 5 %, within the stated 10 %.

**P2, balloon (line 141).** V = (4/3)πr³, so dV/dr = 4πr² by the power rule, and dV/dt = 4πr² × dr/dt by the chain rule. At r = 10 cm with dr/dt = 1 cm/s: dV/dt = 4π × 100 × 1 ≈ 1257 cm³/s, which rounds to the text's "about 1,260". Check without rules: V(10.05) − V(9.95) = (4/3)π(1015.075 − 985.075) = (4/3)π × 30.0 ≈ 125.66 cm³. Divided by 0.1 s, that is about 1257 cm³/s, which agrees.

**P3, free fall (line 205).** From v = gt (v₀ = 0) and x = ½gt²: t = √(2h/g) = √(40/9.8) ≈ 2.02 s, and v = gt ≈ 19.8 m/s (equal to √(2gh) ≈ 19.8). The dimensional estimate √(h/g) = √(20/9.8) ≈ 1.43 s is short by a factor √2 (about 29 % short). The comparison shows that dimensional analysis gets the form right but cannot supply the pure number. The number comes from the ½ in ½gt², that is, from the triangle under the velocity line.

## Three questions

1. **What question was this text answering?** How a falling ball's position changes with time: what rule gives its distance fallen at every instant, and how velocity and acceleration are found from it. The answer is x(t) = ½gt².
2. **Three things to write on a card:**
   - Second differences of equally spaced positions are constant for uniform acceleration, so a = Δ²x/Δt².
   - The derivative is the limit of an average rate. Power, product and chain rules find it; velocity is dx/dt.
   - The integral is the limit of strip sums. ∫ₐᵇ v dt = F(b) − F(a), where F is an antiderivative. This gives x = x₀ + v₀t + ½at² and v² = v₀² + 2a(x − x₀).
3. **What did the text promise would come later?**
   - "late in this unit you will watch a ratio of very small numbers go badly wrong" while the limit stays well behaved. This text does not deliver it.
   - Motion with a changing acceleration, such as tea cooling or coins removed when they land heads, "needs a new kind of function". Not delivered here.
   - How much air affects a falling body is "a question for *Force and motion in space*" (a later unit, not in this text).
   - "Every derivation that follows will lean on them" (the three rules). Not verifiable from this text.
   - Going from velocities back to distance "turns out to be the same thing run backwards". This is delivered in the integral section.
