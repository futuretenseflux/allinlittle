---
title: The machine with one knob
---

The machine that tries was given the rules of a place, the grid and its walls, and it worked out every answer when asked. Here is a problem with no rules to give. A delivery van made five trips, and a dispatcher wrote down how far each went and how long it took. Each dot below is one trip, with the distance in kilometers across and the minutes up.

:::widget knob start=1 nudge=0.3
Before you press anything: where do you think the red line should end up?
:::

The dots rise to the right, roughly in a line from the corner. So the machine's guess for any trip is a multiple of its distance, and the multiple is a single number, the {term: knob}. Written out, $\text{time}=\red{\text{knob}}\times\text{distance}$. With the knob at 1, the guess for the 8-kilometer trip is 8 minutes, and the van took 19. The red line is the guess for every distance at once.

A guess can be wrong, so we count by how much. For each trip the machine finds the gap between its guess and the true time, and it does not care whether the guess was too high or too low: a guess 3 minutes short and a guess 3 minutes long are the same size of wrong. The gaps are drawn in gold. Added up over the five trips they make the {term: total miss}, and with the knob at 1 the total miss is 35 minutes. The best knob is the one with the smallest.

The machine does not know that. What it can do is try. It tries the knob a little higher, and a little lower, adds up the misses for each, and keeps whichever of the three, higher, lower or where it was, has the smallest total miss. Then it does the same again from wherever it now is. One such round is a {term: nudge}, and the bars on the right are the total miss after each. Press *nudge* a few times, or *nudge until it stops*. The line swings toward the dots, the bars fall, and when neither a higher nor a lower knob helps, the machine stays where it is.

The cell below does the same on the same five trips. It prints the knob after each nudge and the total miss that goes with it.

:::python
distance = [2, 3, 5, 6, 8]         # kilometers
minutes = [5, 8, 11, 16, 19]       # how long each trip took

def miss(knob):
    return sum(abs(t - knob * d) for d, t in zip(distance, minutes))

knob, nudge = 1.0, 0.3             # where the knob starts, and the nudge size
for step in range(1, 81):
    best = min([knob, knob + nudge, knob - nudge], key=miss)
    if best == knob:
        break
    knob = round(best, 2)
    print(step, knob, round(miss(knob), 1))
:::

It prints five lines, from 1.3 with a total miss of 27.8 to 2.5 with 4.0, and then it stops. Neither 2.8 nor 2.2 does better than 2.5. No knob does much better, either: the least total miss for these five trips is 3.75, at a knob of about 2.4. The machine stopped near it without ever being told where it was.

The nudge size matters. Change 0.3 to 2 and the first nudge lands the knob on 3.0, a total miss of 13.0, and the second finds nothing better, so it stops there, well short of the best. Change it to 0.01 and each nudge changes almost nothing: after eighty of them the knob is only at 1.8, with a total miss of 15.8. The start matters little. Put 4.0 or 0.0 where 1.0 is, keep the nudge at 0.3, and the knob still ends at 2.5.

What the machine now holds is one number. It has not understood vans or roads. When it is asked about a new trip, it multiplies.

:::try P4 answer="2.4" ask="Where the knob settles"
**Find the setting.** In the sentence under the chart, set the nudge size to 0.1 and leave the start at 1. Before you run it, decide where you think the knob will settle. Then run it until it stops, and read off the knob.

:::hint
With a nudge of 0.3 the knob stopped at 2.5. A smaller nudge can stop closer to the best knob.
:::
:::hint
The best knob is about 2.4, and a nudge of 0.1 can land on it.
:::
:::solution
The knob settles at 2.4 after 14 nudges, with a total miss of 3.8. The nudges of 0.3 stopped at 2.5 with 4.0, because from 2.5 both 2.8 and 2.2 were worse. A smaller step can land closer, and the price is more rounds: 5 rounds of 0.3 became 14 rounds of 0.1.
:::
:::taught
A nudge of the right size settles the knob near the best; too large stops short, too small crawls.
:::
:::
