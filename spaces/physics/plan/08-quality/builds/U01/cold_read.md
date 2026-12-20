# Cold read of U01 (files 01–11), school-arithmetic learner

Read once, in order. Hints, solutions and gate answers skipped. Marks: **B** = blocking, m = minor.
Codes: U undefined, J jump, W why, P problem, A ambiguous, L long.

## Tally

| Code | Total | Blocking |
|---|---|---|
| U | 16 | 2 |
| J | 14 | 3 |
| W | 4 | 0 |
| P | 1 | 0 |
| A | 13 | 0 |
| L | 0 | 0 |
| **All** | **48** | **5** |

Nothing runs past a page without something to do, so L is 0. File 04 is the nearest: about 400 words, five ideas, no figure or problem.

## Findings

### 01-thumb-and-key
1. "Try these three before reading…" (gate, question 2): m, U. Period, units, √ and m/s² are all used before they are explained. A reader who cannot do it just goes on, so this costs little.
2. "A thumb, a ruler and some arithmetic will answer both questions…": **B**, J. The opening asks "How far? And how big?" A thumb gives only an angle, which is size over distance, so it cannot give both. Later the Moon's distance (3.8×10^8 m) and its angle (0.5°) are simply handed over. The reader leaves thinking a thumb and a ruler find the Moon's distance. What is missing is a statement that the distance is taken as known and only the size is found.
3. "That is the point of it." (about the timing scatter): m, A. "It" could mean the scatter, the repeating, or the clumsiness.

### 02-too-big-too-small
4. "Write 6,400,000 meters…": m, J. Negative powers are defined only by example (10^-3 is a thousandth). Nothing says that multiplying by 10^-3 removes factors of ten, though the closing "Try one" needs that. The step $(3\times10^4)(2\times10^5)=6\times10^9$ multiplies 3 by 2 without saying so.
5. "The count of factors of ten has a name.": m, J. A log such as 11.18 is "a count between whole numbers". What a fractional count of factors means is never said, and the reader must trust "a key for it" and a reverse key for $10^{4.66}$.
6. Aside, "So 3 GW is…": m, U. The watt is not defined until file 10.

### 03-the-angle-of-a-thumb
7. "Your thumb and the Moon cover the same patch of sky…": **B**, J. File 01 said the thumb hides the Moon "and a good deal of sky on either side", so the two angles differ. Problem P2 then asks for the thumb's angle (0.033 rad) and the Moon's (0.0087 rad), and they are not equal. The figure and caption also claim equal angles. The text never says the thumb is wider than the Moon, or what the thumb is for.
8. "…A full turn has an arc of $2\pi r$…": **B**, U. π is never named or given a value (about 3.14). It is needed here, in the circle area (file 04), the sphere area (05), "compare with 2π" (06, P4) and 4πd² (11, P8). Only by dividing 360 by 57 could a reader guess 2π is about 6.3.
9. "When the angle is small, the straight width…": m, J. "The circle around your eye" is never drawn and its radius is never said to be the distance. "Small" is not quantified.
10. "≈" first appears here: m, U. It is never introduced.
11. Figure (eye, thumb, Moon): m, A. The Moon's mark stops well inside the two lines, but the thumb's mark fills them. It looks as though the Moon covers less.
12. P2, last part (Moons across the Earth–Sun distance): m, W. No reason is given for wanting this. Logs are not needed to divide two powers of ten that the reader can already count.

### 04-the-same-to-both-sides
13. "A second relation will be needed soon…": m, W. Mass equals density times volume is never used. Only "a liter is 1 kg" is used later, in file 10.
14. "The root of a product is the product of the roots…": m, J. "which is why $\sqrt{10^6}=10^3$" does not follow unless one first writes $10^6=10^3\times10^3$.
15. "Build both into cubes of the same side…": m, A. It can be read as two cubes of equal side, which would give equal volumes.

### 05-square-and-cube
16. "A leg holds its load…": m, U. "Cross-section" is used before it is explained (file 10 is the first place). The step "strength therefore grows as $L^2$" is assumed, not argued.
17. "That is why an elephant's legs…": m, A. "Cross-section grew faster than $L^2$" and "thick in proportion to their length" are unclear. It is not said what L is, or faster than what.

### 06-what-a-time-is-made-of
18. "For this to be a time, the mass and the length must disappear…": **B**, U. The argument needs negative and fractional exponents. Those are $[T]^{-2c}$, $c=-\tfrac12$, $h^{1/2}g^{-1/2}=\sqrt{h/g}$, and adding exponents on $[L]$. A reader with school arithmetic has met only $10^{-3}$ as "a thousandth". Nothing says that a power of ½ is a root or that a power of −1 is a division. Without this the key step cannot be followed.
19. "How long does a stone take to fall…": m, J. Why only m, h and g "could matter", and why a combination must be a product of powers, are stated rather than argued. Dropping air, shape and the like is itself an assumption.
20. "A dropped stone gains speed…": m, J. The step from "9.8 m/s each second" to the unit $\mathrm{m/s^2}$ is deferred. A reader can half-guess it.
21. "…a pure number can multiply any combination…": m, U. "Pure number" is never defined.
22. P4, "Compare it with 2π": m, W. No reason is given for expecting 2π.
23. $m^a h^b g^c$: m, A. "m" is both mass and meters. [M] and the prefix M clash, and "g" could be grams.
24. P4, "…compare it with 2π": m, P. The value of 2π is not in the text.

### 07-how-many
25. "…a factor of order one is a fine thing to be ignorant of": m, U. "Order one" is undefined, and 6.3 is called order one.
26. "A grain is a small cube about 0.03 cm…": m, A. File 02 says a grain is about a millimeter (0.1 cm) and plots it at $10^{-3}$ m. The two differ by a factor of about 3, which is a factor of about 30 in the grain count.
27. "A mole is a count…": m, U. "Molecule", "gas", "room temperature and ordinary pressure" and "24 liters" are all asserted. "The rest of the book depends on" is vague as a reason.
28. "Each cubic centimeter holds…": m, J. 1 liter = 1000 cm³ is not stated.

### 08-how-sure
29. The `:::python` block: m, U. It needs Python, list syntax and `**`, and no way to run it is given. The reader can do the same sums by hand, as the text shows.
30. "Divide by $N-1=4$…": m, J. N is not defined. "Used up one of them" is a slogan, not a reason. The reader is not told why one takes the root, which is to get back to seconds.
31. "The spread of the mean…" and "$1.42\pm0.013$": m, U. The "±" is never explained. The reader is not told what range it claims, so "uncertain" could be taken as a guaranteed bound.
32. "Do two results agree?…": m, W. The root-sum-square rule and "twice" are given without reasons.
33. "The pendulum has a prediction too…": **B**, J. The 2π came from the same data (a measured ratio of about 6.3, "compared with 2π"). Calling $2\pi\sqrt{\ell/g}$ a prediction and then checking the measurement against it is circular. Nothing independent supplies 2π. The reader would conclude a theory was tested, which is not so. P1 inherits this.

### 09-a-line-on-log-paper
34. "The slope has a reason…": m, J. A line "$\log y=\log C+n\log x$" having slope n needs "slope is the coefficient of x", which was only shown for y = 2x. Axes called x and y appear without introduction.
35. "Another property is easy to miss…": m, U/W. "Power law" is never defined, and nothing later uses this property.
36. Figure: m, A. The unexplained grey line (slope 1) is labelled "L". The caption speaks only of the $L^2$ line. The axes are not named.

### 10-light-into-water
37. "…needs three new words…": m, A. More than three arrive (energy, power, joule, watt, specific heat, flux, cross-section, kelvin). Energy is defined as "whatever the kettle supplies", which is circular.
38. "Warming a mass $m$ by a rise $\Delta T$…": m, U. Δ is not explained, though "a rise" hints at it.
39. Same line: m, A. T has now been the period, the time dimension [T] and a temperature.
40. "A liter of water heated by 80 K…": m, J. The 80 assumes a 20 °C start and a 100 °C boil, neither stated.
41. The figure and "Seen from the Sun the bottle is a rectangle…": m, A. The rays converge and hit the edge of the rectangle. The text says the rectangle is seen face-on from the Sun.
42. "…so start the water at the temperature of the shade": m, A. It is unclear whether this means cooler water.

### 11-a-sun-of-coal
43. "The bottle lost some of what the air left it to reflection and to the air…": m, A. The sentence is garbled.
44. "$L=4\pi d^2\times$ flux": m, A. L was a length and a side; here it is power. d was distance in d = vt.
45. "…is a datum for now": m, U. The word is not explained.
46. P8, "From the seed card alone": m, U. "Seed card" is not defined. It is presumably the ledger.
47. "Whatever you found, it is some thousands of years…": m, J. That "rock and fossil show" the Earth is far older than that is asserted. "Not burning" could mean a different kind of burning.
48. "*What is conserved* meets…gravitational contraction": m, U. The forward references use words that are not yet meaningful. These are promises only.

## Attempts at the `:::try` problems (hints and solutions not used)

I have no hands, thumb or stopwatch, so wherever the problem says "your own" I used the text's own numbers.

**P2 (03).**
- Thumb: 2.0/60 = 0.033 rad (×57 ≈ 1.9°). It is not the Moon's angle, which sits oddly against the text (finding 7).
- Moon: 0.5/57 = 0.0088 rad. Diameter = 0.0088 × 3.8×10^8 = 3.3×10^6 m.
- Logs: log(1.5×10^11) = 11.18, log(3.3×10^6) = 6.52, difference 4.66, and 10^4.66 ≈ 4.6×10^4. About 46,000 Moons fit across the Earth–Sun distance. Done with the calculator key.

**P3 (05).** k = 1000. Weight ×1000³ = 10^9. Strength ×1000² = 10^6. Each unit of strength carries 10^9/10^6 = 1000 times the load, so the legs give way and the giant ant cannot stand.

**P4 (06).** Mass is the only quantity carrying [M], so a = 0. Then b + c = 0 and −2c = 1, so c = −½ and b = ½, and the form is √(ℓ/g). This is only about half followed (finding 18). Mean 14.2 s, so one period is 1.42 s. √(0.50/9.8) = 0.226 s, and 1.42/0.226 = 6.3. I know 2π only because 360/57 ≈ 6.3 in file 03.

**P5 (07).**
- Room: 4×5×2.5 = 50 m³ = 5×10^4 L. Divided by 24 gives about 2,100 mol, and ×6×10^23 gives about 10^27 molecules. Rooms of 20–100 m³ keep it within a factor of 2 or 3.
- Breaths: 15 a minute (12–20, by counting my own), 5.3×10^5 minutes a year, so 8×10^6 a year, and about 6×10^8 in 80 years (4×10^8 to 10^9). About 10^9. The text supplies neither the breathing rate nor the lifespan.

**P1 (08).** Mean 14.2, sd 0.29, spread of the mean 0.13 for ten swings, so one swing is 1.42 ± 0.01 s. 2π√(0.50/9.8) = 1.42 s, so it "agrees", but see finding 33. Ten more timings would make N = 15. The rule predicts a spread of about 0.29/√15 = 0.075 s for ten swings (0.0075 s per swing), a factor of 1.7 smaller. I could not take the new readings, so I cannot say what I find.

**P6 (09).**
- Log-log values: Mercury (−0.412, −0.618), Saturn (0.979, 1.469).
- Slope = (1.469 + 0.618)/(0.979 + 0.412) = 2.087/1.391 = 1.50. The exponent is 1.5 (3/2). I did not draw either plot, but the logs lie on a line.

**P7 (10).** No Sun or bottle, so these numbers are hypothetical. Say the rise is 2.0 K in 600 s on a 6.5 cm × 20 cm bottle. Energy = 0.5 × 4200 × 2.0 = 4,200 J, and power = 4,200/600 = 7.0 W. Cross-section = 0.065 × 0.20 = 0.013 m², so the flux is about 540 W/m². Reflection and heat loss push the result low. Reading error pushes either way, and its relative size is large for a small rise (0.2 K out of 2 K is 10 percent).

**P8 (11).**
- Sphere area 4π(1.5×10^11)² = 2.8×10^23 m². Power = 2.8×10^23 × 1.4×10^3 = 4.0×10^26 W.
- Energy = 2×10^30 kg × 3×10^7 J/kg = 6×10^37 J.
- Time = 6×10^37/4×10^26 = 1.5×10^11 s. Divided by 3.2×10^7 s a year gives about 4.7×10^3 years, about 5,000 years.
- Needs π ≈ 3.14, which the text never gives (finding 8).

## Closing questions

**What question was this chapter answering?** How do you get a trustworthy number for something too big, too many or too far to hold (the Moon's size, a room's molecules, the Sun's power), knowing how big it is, how many and how sure? It ends by asking how long a coal Sun could last.

**Three things for a card.**
1. A small angle in radians is size over distance. Counting factors of ten (logs) turns multiplying into adding. Stretching every length by k multiplies areas by k² and volumes by k³.
2. Dimensions fix the form of a relation but never its pure number. Estimate by bounding each factor. Report a mean with its spread (sd/√N). Two results disagree when the gap exceeds about twice their combined spread.
3. On log–log axes a power law is a straight line whose slope is its exponent. The Sun's power is the flux × 4πd², about 4×10^26 W. A Sun of coal would last about 5,000 years, which is far too short.

**What did it promise?**
- *Change*: g as a rate, the logs and graphs turned into functions, the pendulum's T ∝ √ℓ as a clock problem.
- *What is conserved*: the next candidate for the Sun's fuel, gravitational contraction.
- *The orbit*: why the planets' exponent is 3/2, and a weighing of the Sun's mass from the planets line.
- A later chapter on chance, to say why the spread falls as 1/√N.
- What actually powers the Sun, which the chapters ahead "go after".
