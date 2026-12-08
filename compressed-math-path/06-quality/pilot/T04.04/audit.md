Counts: mathematical errors 0 serious / 4 minor; spec misses 3; style rating 4/5.

# Audit of T04.04 (unit.md, solutions.md)

## 1. Mathematics

Checked every definition, theorem and proof in the chapter, and every worked number and solution. Computed with python3/sympy: the gap numbers 0.21, 0.0201, 0.002001; the Jacobians and determinants (8 for z^2 at 1+i, 10 and 4x^2+4y^2+2y for map B, and the circle x^2+(y+1/4)^2=1/16); the image area 0.00080000667 (=4s^2(2+s^2/6)); sqrt(101)=10.04988 and 1/(2 sqrt c) bounds; the P3, P4, P6, P7, P9, P10 solutions; all ten scales items (items 1-10 correct, including item 7 factored form). Proofs of uniqueness, continuity, chain rule, inverse derivative, Fermat, Rolle, MVT, Cauchy MVT (phi(a)=phi(b) verified), mean value inequality, the cusp counterexample (0,2) vs (4c,6c^2), and continuous-partials theorem are correct. No serious errors.

Minor errors:
1. "exactly the image of the linear map $Df(a,b)$, translated to the point of the graph" (Sec. 2). The plane is the graph of Df(a,b) translated, not its image (the image is all of R). Correction: "the graph of the linear map Df(a,b), translated".
2. "$=hk\,\partial_y\partial_xf(\xi,\eta)$" and "$hk\,\partial_x\partial_yf(\xi',\eta')$" (Sec. 7 proof idea). By the chapter's left-to-right convention, differentiating first in x then in y is $\partial_x\partial_y$. The two labels are swapped. Correction: exchange them. The conclusion is unaffected.
3. "Divide by $h$ inside the absolute value, which is allowed because $|h|=|h|$" (Sec. 1). The justification is empty. Correction: "because |h|/|h|=1, so the ratio is |(f(a+h)-f(a))/h - c|".
4. Solutions P1: "at window half-widths $0.1,0.01,0.001$". The instrument and chapter use $\{1,0.1,0.01\}$. Correction: use the same widths, or say the step h.

Also noted, not errors: Gate answer 3 only points to Section 5 for Rolle's proof, and gate answer 4 gives the function without the check.

## 2. Spec fidelity

All eight beats appear in the spec's order (Secs. 1-8), including the boxed LINEARIZE card, the inverse function and rational powers, parametric and implicit (L2) differentiation, the monsters (|x|, step, x|x|, x^2 1_Q, both two-variable examples), Fermat/Rolle/MVT/Cauchy/mean value inequality, APPROXIMATE, the Hessian and the mixed-partial counterexample, and the Plane Mapper close with the Jacobian preview of T07.01, T04.10, T04.09. Gate, both diagrams and both instrument presets are present. P1-P10 sit at their marked beats (P1, P4 in Sec. 1; P2, P3, P9 after the chain rule; P5 Sec. 4; P6, P7 Sec. 5; P8 Sec. 6; P10 Sec. 7). Word count 7,611 is in range. Hints (three each), solutions and a "taught" sentence per problem are present. Every L3 theorem has a kernel of 14-23 words (max 23, continuous partials).

Misses:
1. Stakes beat: no explicit passage that linear problems are the solvable ones and linear algebra therefore reaches the nonlinear world. Only a phrase in the Definition section ("Linear maps are exactly the objects of Book 3").
2. Fermat's theorem has no stated kernel and no ledger entry, though the ledger lists the other results of Sec. 5.
3. Section 3 says fluency "is trained in the scales at the end of the chapter", but the scales are only in solutions.md and the unit has none. The same applies to the gate answers ("end of the book's solutions").

## 3. Style

Best sentences:
- "The map is curved at large scale and straight under the microscope, and what it becomes under the microscope is a rotation combined with a scaling."
- "Straight-line rays are blind to a curve that approaches the origin tangentially to the $x$-axis."
- "Rolle is not a statement about slopes."
- "Differentiability can be lost one derivative later."
- "A quantity that does not depend on $t$ and tends to zero is zero; hence $Mv=0$."

Worst sentences:
- "If you want the second map of the instrument should compute: the map ..." (Sec. 8; garbled).
- "Fermat is a proof in four lines and it is the proof that the derivative is a necessary-condition detector." (flat, jargon)
- "The kernel again: a linear map that is $o(|h|)$ is zero, since scaling a fixed vector toward $0$ leaves the ratio unchanged." (verbatim kernel repeated each time, mechanical)
- "All of these are routine, and your fluency with them is trained in the scales at the end of the chapter." (points to material not in the chapter)
- "In the same way the continuous condition fails for $f=xy/(x^2+y^2)$: the partials exist everywhere, and have no limit at the origin." (awkward)

Rating 4/5. The chapter is continuous prose with problems placed in the story, no bullets in the narrative, no forbidden words ("less obvious" in Sec. 1 is the nearest) and no exclamation marks. It loses a point for the mechanical repeated kernels, a few garbled or clipped sentences, and thin motivation in the rules section (Sec. 3 opens on a list of rules with little pull).
