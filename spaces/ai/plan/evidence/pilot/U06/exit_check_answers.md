# U06 exit check — worked answers

**1.** Inner stage *u* = 3*w*² + 1, outer stage *L* = *u*³. At *w* = 1, *u* = 4. Slope of the outer stage: 3*u*² = 3 × 16 = 48. Slope of the inner stage: 6*w* = 6. Chain rule: 48 × 6 = **288**. (Engine check: 288.0, `runs/exit_check.txt`.)

**2.** Graph: *m* = *w*·*x*, *a* = *m* + *b*, *r* = *a* − *y*, *L* = *r*².
Forward: *m* = 6, *a* = 7, *r* = 3, *L* = 9.
Backward: slope 1 at *L*; at *r*, 1 × 2*r* = 6; at *a*, 6 × 1 = 6; at *m* and *b*, 6 × 1 = 6 each; at *w*, 6 × *x* = 18.
So **∂*L*/∂*w* = 18**, **∂*L*/∂*b* = 6**. (Engine check: 18.0 and 6.0.)

**3.** A nudge in a knob travels along every route that leaves it, and the final error feels all of the effects at once, so the shares arriving along separate routes are separate parts of one total and must be added. Storing with `=` keeps only the last share to arrive. Smallest exposing expression: *w* + *w* (or *w*·*w*). With storing, *w* + *w* gets slope 1 instead of 2 (buggy engine at *w* = 5 prints 1.0); *w*·*w* at *w* = 3 gets 3 instead of 6.

**4.** Numerical slopes: one run to stand on, plus at least one extra run per knob, so about **10,001 runs** per step (about 20,000 if each slope is measured to both sides). A backward pass costs a small fixed multiple of one forward pass, about four times by the count in this unit, so forward plus backward is about **five runs' worth**, whatever the knob count.

**5.**

```python
    def __mul__(self, other):
        other = as_value(other)
        return Value(self.data * other.data, [self, other], [other.data, self.data])
```

The forward part is `self.data * other.data`. The backward part is stored as local slopes: each input is handed the other input's value. During `backward()` each parent receives `local[i] * grad` with `+=`.
