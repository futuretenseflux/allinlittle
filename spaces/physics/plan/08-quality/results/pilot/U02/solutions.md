# U02 *Change* — solutions to P1–P3 (pilot, beats 1–4)

All numbers below were recomputed in Python (script and output at the end).

---

## U02-P1 Frame by frame (experiment; beats 1 and 2)

**First part (beat 1): readings and differences.** Use the film's frame rate to fix the time between the frames you read. At 240 frames per second, reading every 12th frame gives Δ*t* = 12/240 s = 0.05 s. (At 120 frames per second, read every 6th frame for the same spacing.) Ten frames then cover 0.45 s, during which the ball falls about a metre, so a 1 m drop beside a 1.5 m or 2 m tape is the right scale. Fewer frames than eight leave too few second differences to see a pattern; a spacing much shorter than 0.05 s makes the second differences (which equal *g* Δ*t*²) smaller than the reading error.

With the example readings from the text (cm): 0.0, 1.0, 5.0, 11.0, 19.5, 30.5, 44.5, 60.0, 78.5, 99.0

- first differences: 1.0, 4.0, 6.0, 8.5, 11.0, 14.0, 15.5, 18.5, 20.5
- second differences: 3.0, 2.0, 2.5, 2.5, 3.0, 1.5, 3.0, 2.0

The second differences show no trend from start to end; they scatter about a mean of 2.44 cm with a spread (standard deviation) of about 0.5 cm, ranging from 1.5 to 3.0 cm.

To estimate your reading error, read the same frame several times on different occasions. With a blurred edge and millimetre marks, a disagreement of 2–3 mm is typical. The example readings each lie within 0.4 cm of the ideal ½ · 9.8 · *t*² values (within 0.25 cm except the reading at 0.30 s, which is 0.4 cm high); the four readings used in step 3 below are each within 0.25 cm, so ±0.3 cm is a fair reading error for them.

**Second part (beat 2): *g* with an uncertainty.**

1. Mean second difference: the eight values sum to 19.5 cm, so the mean is 2.44 cm. Notice the sum is just the last first difference minus the first: 20.5 − 1.0 = 19.5 cm. Everything in between cancels.
2. Acceleration: a second difference is *a* Δ*t*², so *a* = 2.44 cm ÷ (0.05 s)² = 2.44 cm ÷ 0.0025 s² = 975 cm/s² = 9.75 m/s².
3. Uncertainty: the mean is (*x*₁₀ − *x*₉ − *x*₂ + *x*₁)/8, which uses only four readings. If each could be off by 0.3 cm, the worst case is when all four errors push the same way, giving 1.2 cm on 19.5 cm, or 6 %. So *g* = 9.75 ± 0.6 m/s², which is 9.2 to 10.4 m/s². This includes 9.8 m/s².
4. If your reading error is 0.5 cm, the same steps give about ±10 %. If your result is off by much more than that, the usual causes are: a wrong time between frames (check the frame rate your phone really used; some phones save slow-motion video at 30 frames per second for playback, which leaves the time between frames wrong by a factor of 8); a camera too close, so the ball and tape are at different distances and parallax shifts the readings; or a tape that does not hang vertically.

Why the second differences need not wait for release: shifting every time by a constant *s* changes ½*g*(*t* + *s*)² into ½*g t*² + *g s t* + ½*g s*². The added steady-motion part adds the same amount to every first difference and nothing to the second differences.

---

## U02-P2 A balloon being blown up (derive; beat 3)

The goal is d*V*/d*t* when *r* = 10 cm and d*r*/d*t* = 1 cm/s, with *V* = (4/3)π*r*³.

1. Volume depends on time only through the radius, so use the chain rule: d*V*/d*t* = (d*V*/d*r*) × (d*r*/d*t*).
2. Power rule: d*V*/d*r* = (4/3)π × 3*r*² = 4π*r*².
3. At *r* = 10 cm: d*V*/d*t* = 4π × (10 cm)² × 1 cm/s = 400π cm³/s ≈ 1,257 cm³/s, about 1.26 litres per second.

**Check by differences.** The radius grows steadily at 1 cm/s, so 0.05 s before the moment it is 9.95 cm and 0.05 s after it is 10.05 cm.

- *V*(9.95 cm) = (4/3)π × 9.95³ = 4,126.27 cm³
- *V*(10.05 cm) = (4/3)π × 10.05³ = 4,251.94 cm³
- difference ÷ 0.1 s = 1,256.6 cm³/s

This matches 400π = 1,256.6 to within 0.001 %. A one-sided difference, from 10.00 to 10.10 cm, gives 1,269 cm³/s, which is 1 % high. Centring the interval on the moment you want is the better habit.

**Picture.** 4π*r*² is the balloon's surface area. A thin extra shell of thickness Δ*r* adds about 4π*r*² Δ*r* of volume. Units: cm² × cm/s = cm³/s.

---

## U02-P3 Free fall solved (derive; beat 4; gate)

Take downward as positive, *t* = 0 at release, *x*₀ = 0 and *v*₀ = 0.

1. **Velocity.** d*v*/d*t* = *g*, a constant. A function with derivative *g* is *gt* + *C*. At *t* = 0 the velocity is 0, so *C* = 0, and *v* = *gt*.
2. **Position.** d*x*/d*t* = *gt*. By the power rule run backwards, ½*gt*² has derivative *gt*, so *x* = ½*gt*² + *C*′. At *t* = 0 the position is 0, so *C*′ = 0, and *x* = ½*gt*².
   Check by differentiating twice: ½*gt*² → *gt* → *g*.
3. **Time to fall *h* = 20 m.** From *h* = ½*gt*², *t* = √(2*h*/*g*) = √(40 m ÷ 9.8 m/s²) = √4.08 s² = 2.02 s.
4. **Impact speed.** *v* = *gt* = 9.8 × 2.02 = 19.8 m/s. The time-free relation gives the same: *v* = √(2*gh*) = √392 = 19.8 m/s, about 71 km/h.
5. **Comparison with dimensional analysis.** The estimate is √(*h*/*g*) = √(20/9.8) = 1.43 s. The ratio of the true time to the estimate is 2.02/1.43 = 1.414 = √2, a pure number that does not depend on *h* or *g*. Dimensional analysis was right about everything except this factor, which it cannot supply. The factor comes from the ½ in ½*gt*², that is, from the distance being the area of a triangle, half base times height.

Check the limits: a larger *g* gives a shorter time, and a larger *h* gives a longer one, growing as √*h*, so a fall four times as high takes twice as long. Units: √(m ÷ m/s²) = √(s²) = s.

---

## Python check (run 2026-12-20)

```python
import math
x=[0.0,1.0,5.0,11.0,19.5,30.5,44.5,60.0,78.5,99.0]
d1=[b-a for a,b in zip(x,x[1:])]; d2=[b-a for a,b in zip(d1,d1[1:])]
m=sum(d2)/len(d2); h=0.05
print(d1, d2, m, m/h**2, 4*0.3/(d1[-1]-d1[0]))
V=lambda r:4/3*math.pi*r**3
print(4*math.pi*100, V(9.95), V(10.05), (V(10.05)-V(9.95))/0.1, (V(10.1)-V(10))/0.1)
g=9.8; t=math.sqrt(2*20/g)
print(t, g*t, math.sqrt(2*g*20), math.sqrt(20/g), t/math.sqrt(20/g))
```

Output:

```
[1.0, 4.0, 6.0, 8.5, 11.0, 14.0, 15.5, 18.5, 20.5] [3.0, 2.0, 2.5, 2.5, 3.0, 1.5, 3.0, 2.0] 2.4375 974.9999999999998 0.061538461538461535
1256.6370614359173 4126.2719873811775 4251.936740722322 1256.647533411442 1269.2453199523152
2.0203050891044216 19.798989873223334 19.79898987322333 1.4285714285714286 1.4142135623730951
```
