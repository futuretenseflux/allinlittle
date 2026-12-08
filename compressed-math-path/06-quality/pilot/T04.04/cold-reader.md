unit: T04.04   builder: not stated in inputs   reader: claude-haiku-5-5   words: 7,611 (wc -w of unit.md)
stuck points: U 9, S 3, C 2, J 0, A 6, N 1, F 1   (22 in total; 2.89 per 1,000 words)
problems: 15 of 15 solved (gate Q1-Q5, P1-P10). P1 was answered by reasoning because the Plane Mapper instrument is not available to this reader. All answers agree with solutions.md.
pass mark: FAILED (one F; U and N present; 2.89 per 1,000 words exceeds 2)

most serious:
1. [F] line 190, the parametric-curve claim. The text states that if x and y are differentiable and x'(t0)≠0 then dy/dx = y'(t)/x'(t). The argument needs x' to be continuous (so that t is a function of x near t0), and the stated hypotheses omit this. As stated the claim is false: x(t)=t+t²sin(1/t) has x'(0)=1, yet x is not monotone on any interval around 0, so t is not a function of x there. The text also says monotonicity is proved "in the next section". It is proved in Section 5, not the next section (Section 4).
2. [S] line 188, "The power rule holds for rational exponents." The proof covers positive integer p (through the binomial example) and q>0 (the inverse theorem applied to strictly increasing x^q). Negative p and negative q are not covered, but the claim is stated for all rational exponents.
3. [A] line 47 and every later "Kernel:" label. The label is never defined. It is also the name of ker T from T03.02, so a reader may take it as a claim about kernels. The text also points to "the scales at the end of the chapter" (line 143); the scales are in solutions.md, not in the unit.

clearest passage: lines 47-49, the proof of uniqueness of the derivative. Each step follows from the definition and from the one kernel stated just before it. Subtracting the expansions gives Mh = r2(h) - r1(h); the substitution h = tv gives a t-independent quotient that tends to 0; so Mv = 0. Nothing is used that the reader lacks.

log:
  [U] line 5 (gate Q1) "Define $Df(a)$ for $f\colon\mathbb{R}^n\to\mathbb{R}^m$" -- Df(a) is not in STATE; it is first defined at line 37, after the gate.
  [U] line 6 (gate Q2) "State and prove the chain rule in one variable" -- the chain rule is not in STATE; it is first stated at line 158.
  [U] line 7 (gate Q3) "Prove Rolle's theorem, and use the mean value theorem" -- neither is in STATE; they are first stated at lines 232 and 240.
  [U] line 8 (gate Q4) "both partial derivatives at $0$" -- partial derivatives are not in STATE; they are first defined at line 103.
  [U] line 85 "the volume factor of a map is $1$ plus the trace" -- the volume factor (T03.04) is not in STATE; STATE has only the area factor of T02.07.
  [U] line 123 "By the Cauchy-Schwarz inequality this is at most" -- the inequality is not in STATE and is not stated anywhere in the unit.
  [U] line 166 "the operator norm bounds a linear map (T03.07)" -- the reference is to a unit outside STATE; the defining property is restated at line 31, but the reader is not told where else it is established.
  [U] line 216 "the 'differential' would be the zero map in every direction" -- "differential" is used as a term but never defined.
  [U] line 272 "The delta from the last time APPROXIMATE appeared, in the Archimedean polygons" -- neither APPROXIMATE nor the Archimedean polygons are in STATE, so this earlier appearance cannot be found.
  [S] line 65 "Divide by $h$ inside the absolute value, which is allowed because $|h|=|h|$" -- the step needs |u/h| = |u|/|h| for real h, which the text does not give; the stated justification is a tautology.
  [S] line 139 "and $g(a+h)=g(a)+o(1)$ by continuity, which gives $g(a)Df(a)h+o(|h|)$" -- the term (f(a+h)-f(a)-Df(a)h)·g(a+h) needs g bounded near a, which is not stated; continuity gives it, but the step is not shown.
  [S] line 188 "The power rule holds for rational exponents." -- see the most serious list, item 2.
  [F] line 190 "If $x$ and $y$ are differentiable and $x'(t_0)\ne0$, then $dy/dx=y'(t)/x'(t)$ at $t_0$." -- false without continuity of x'; see the most serious list, item 1.
  [A] line 17 "send every grid point to its square" -- a grid point is not a square; the intended meaning (apply z ↦ z² to each grid square) is not stated.
  [A] line 47 "Kernel: a linear map that is $o(|h|)$ is zero" -- the "Kernel:" label is never defined and collides with ker T of T03.02; it recurs in every theorem's kernel note.
  [A] line 143 "your fluency with them is trained in the scales at the end of the chapter" -- the unit has no scales section; the scales appear only in solutions.md, which is not part of the unit.
  [A] line 190 "(we prove this from the sign of the derivative in the next section)" -- the monotonicity result is in Section 5, not the next section (Section 4).
  [A] line 182 "(L2, by the intermediate value theorem)" and headings at lines 194, 296, 334 "(L2)" -- the level tag L2 is never defined in the unit.
  [A] line 328 "If you want the second map of the instrument should compute" -- the sentence is garbled; the intended meaning is "The second map should be computed as follows" or similar.
  [N] line 304 "then again $=hk\,\partial_y\partial_xf(\xi,\eta)$" -- the section (line 298) defines ∂_i∂_j as differentiating first in i then j, so ∂_y∂_x here should be read as first y then x; but the proof takes the x-derivative first and then the y-derivative. The notation contradicts the section's own convention, though the symmetry argument still goes through.
  [C] line 115 "there $D_{(1,1)} f$ does not exist at all" -- the claim refers to the first Section 4 example, but Section 4 never computes the directional derivative along (1,1). The reader must work it out from f(t,t)=1/2 (the quotient is 1/(2t)).
  [C] line 322 "The exact area is $0.00080000667$" -- the value is correct (8·10⁻⁴ plus 4·(8/3)·(0.005)⁴, using the area formula for a conformal map), but the unit does not derive it and the reader cannot check it from STATE.

answer check (solutions.md read only after every problem was attempted):
  gate Q1 matches; gate Q2 matches; gate Q3 matches; gate Q4 matches; gate Q5 matches.
  P1 matches (rotation by π/4, scaling 2√2), reasoned without the instrument.
  P2 (a)-(c) matches; P3 (a) matches (matrix [[4,0],[4,-4]]), (b) matches (20/3 directional; steepest (2,1,3)/√14), (c) matches (z = 5x+3y-4).
  P4 (a)-(c) matches; P5 (a)-(c) matches; P6 (a)-(c) matches; P7 (a)-(c) matches; P8 matches; P9 matches; P10 (a), (b) match.
  The unit's "scales" items are in solutions.md only; I did not work them.
