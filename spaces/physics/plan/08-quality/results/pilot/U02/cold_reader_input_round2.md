# What you know

The reader has studied the units below and nothing else. You may use any item listed without explaining it, though a one-clause reminder is welcome when an item was met long ago. Anything not listed, and not in this unit's own 'Teaches' list, must be defined where it first appears or left out.

- **U01 How big, how many, how sure**: powers of ten and scientific notation; logarithms and log scales; algebra as rearranging relations; proportionality and ratios; angles in radians and small-angle estimates; areas, volumes and how they scale with size; physical quantities, SI units and dimensions; dimensional analysis (pendulum period, falling time); order-of-magnitude (Fermi) estimation; measurement, mean, spread and significant figures; reading and making graphs.

---

# The text

# Change

## 1. A ball, frame by frame

Tape a tape measure to a door frame so that it hangs straight down, its zero at the top. Stand a phone on a chair a couple of metres away, set its camera to slow motion, and start filming. Hold a small ball level with the zero mark and let go. Catch it, or let it bounce; what matters is the second or so before it reaches the floor.

Now play the film back one frame at a time. A phone in slow motion takes about 240 pictures every second, and each picture is a *frame*. Most phones let you drag a slider through a video and see the frames one by one; if yours does not, a free video editor will. In each frame the ball sits beside some mark on the tape. Read the mark level with the ball's bottom edge. The edge is slightly blurred, because the ball moves a little while each picture is being taken, so you will be guessing to within a few millimetres. That guess is the main limit on everything that follows, and it is worth deciding at the start how big you think it is.

Two hundred and forty frames a second is more than you need. Step through neighbouring frames just after release and you will see the ball hardly move from one to the next, by less than you can read. So read every twelfth frame instead. Twelve frames at 240 a second is one twentieth of a second, 0.05 s, a fraction of a blink. Starting from the last frame in which the ball has not yet moved, here is what one such film gave, in centimetres below the release point, at intervals of 0.05 s:

0.0, 1.0, 5.0, 11.0, 19.5, 30.5, 44.5, 60.0, 78.5, 99.0.

Ten readings cover 0.45 s and almost exactly a metre. The ball is gathering pace, which you knew. The interesting question is *how* it gathers pace, and the readings as they stand do not say. Something must be done to them.

The first thing to try is to look at the gaps. Between the first reading and the second the ball fell 1.0 cm; between the second and third, 4.0 cm; then 6.0, 8.5, 11.0, 14.0, 15.5, 18.5 and 20.5 cm. Each of these is a *difference*: a later reading minus the one before. In each twentieth of a second the ball covers more ground than in the one before, and by the end it is covering twenty times as much as at the start.

The gaps grow. Do they grow in any orderly way? Do the same trick again, to the gaps themselves. From 1.0 to 4.0 is an increase of 3.0; from 4.0 to 6.0, an increase of 2.0; then 2.5, 2.5, 3.0, 1.5, 3.0 and 2.0. These are differences of differences, and they are called *second differences* to tell them from the gaps of the row before, the *first differences*. There are three rows now, each one shorter than the last: ten positions, nine first differences, eight second differences.

Look at the third row. The positions run from nothing to a metre. The first differences climb steadily from 1 to 20 cm. The second differences do not climb at all. They wander between 1.5 and 3.0 cm, with no sign of growing or shrinking from start to end, and they wander by about the amount you would expect if each reading were off by two or three millimetres. Take that scatter away in your mind and what is left is a single number, the same in every frame: the gaps grow by the same amount each time, about 2.4 cm per twentieth of a second.

This is worth a moment's surprise. Nothing in the act of letting go of a ball says that its gaps should grow by equal steps. They might have doubled each time, or grown quickly and then levelled off. A ball dropped into water does level off. In air, over a metre, the readings say that the ball does the simplest thing that a changing motion can do after standing still: in every equal slice of time it adds the same amount to its speed.

**Before reading on (U02-P1, Frame by frame, first part).** Make your own film. Read the ball's position in at least eight frames spaced equally in time; every twelfth frame at 240 frames per second is a good spacing, but use whatever your phone allows and work out the time between your chosen frames from its frame rate. Write down the three rows: positions, first differences, second differences. Decide how large your reading error is, by reading the same frame three times on different occasions and seeing how much you disagree with yourself. If you have no phone that films in slow motion, work with the ten readings above; everything that follows can be done with them.

If your second differences, like the ones above, scatter about a steady value without drifting up or down, you have found the thing this unit is about. You have a column of numbers near 2.4 cm (or near some other value, if you chose a different spacing between frames) that ought to mean something. It is time to say what.

## 2. Speed, and how speed changes

A gap of 1.0 cm in a twentieth of a second is a speed. Speed is distance divided by the time taken, so the first gap means the ball moved, on average over that twentieth of a second, at 1.0 cm divided by 0.05 s, which is 20 cm/s, or 0.2 m/s. The last gap, 20.5 cm in the same time, means 410 cm/s, or 4.1 m/s, a brisk running pace. Each first difference, divided by the time between frames, is the *average speed* over that interval: the steady speed that would have covered the same ground in the same time. In metres per second the nine average speeds are 0.2, 0.8, 1.2, 1.7, 2.2, 2.8, 3.1, 3.7 and 4.1.

We need a short way to write "the change in". The Greek capital delta, Δ, is used for it: Δ*x* means the change in *x*, a later value minus an earlier one, and Δ*t* means the change in time *t* between them. The average speed over an interval is then Δ*x*/Δ*t*. Any quantity divided by the time over which it changed is called a *rate of change*, and an average speed is the rate of change of position.

Speed is not quite enough to describe motion along a line, because it does not say which way. A ball can go down at 4 m/s or up at 4 m/s. So we pick a direction to call positive, here downward, since that is how the tape measure reads, and we give speeds a sign: plus for motion in the positive direction, minus for the other. A speed with its sign attached is a *velocity*. For the dropped ball every velocity is positive and velocity and speed agree; the difference will start to matter later in this chapter, when a ball is thrown upward.

Now the second differences. Each one is the change between two neighbouring first differences, so divided by Δ*t* it becomes the change between two neighbouring average velocities: 0.2 m/s to 0.8 m/s is a change of 0.6 m/s, and so on. These changes in velocity happen once every 0.05 s, so to find how much the velocity changes in a whole second we divide by Δ*t* once more. Taking the mean second difference, 2.44 cm, the velocity grows by 2.44 cm ÷ 0.05 s, about 49 cm/s, in each twentieth of a second, and so by about 49 ÷ 0.05 ≈ 975 cm/s in each second. That is the rate of change of velocity, and it is called *acceleration*. Its units are metres per second, per second: m/s per s, written m/s². The ball's acceleration is about 975 cm/s², or close to 10 m/s². Every second the ball falls, it is moving 10 m/s faster than a second before, which adds up quickly: a stone dropped from a cliff is moving at about 30 m/s, motorway speed, after three seconds.

Notice what the double division by Δ*t* has done. A second difference is a distance, and it depends on how far apart in time you chose your frames: had you read every sixth frame instead of every twelfth, the second differences would have been four times smaller. Dividing by Δ*t*² removes that choice and leaves a quantity that belongs to the ball alone.

This acceleration of a body falling freely near the ground has its own letter, *g*. Measured with good equipment it is 9.8 m/s², and in this book "about 10 m/s²" will do whenever a rough answer is enough.

**Before reading on (U02-P1, Frame by frame, second part).** From your own second differences find *g* and say how uncertain it is. One way to get the uncertainty: add up the row of second differences. Each is a first difference minus the one before, so the sum is (second gap − first gap) + (third gap − second gap) + … + (last gap − last-but-one gap), and everything cancels except the last gap minus the first. The mean of the second differences therefore depends on only four of your readings: the first two and the last two. Each reading could be off by your reading error; in the worst case the four errors add. See how large an error in *g* that makes. You should land within about 10 % of 9.8 m/s².

With *g* in hand, we can go back to the readings and ask for more than a number. Each reading is the answer to a question: where is the ball at time *t*? If there is a rule that gives the answer for every *t*, not just at our ten frames, it would tell us where the ball is between frames, and before and after them too. A rule that takes one number, the *input*, and gives exactly one number back, the *output*, is called a *function*. Position is a function of time. We write *x*(*t*) for the position at time *t*, read "*x* of *t*"; the brackets here do not mean multiplication but "evaluated at". So *x*(0.25) is where the ball is at a quarter of a second, and our readings say that *x*(0.25) is about 30.5 cm.

What rule gives equal second differences? Try the simplest rules in turn, powers of *t*, since the readings grow faster and faster as *t* grows. If *x*(*t*) = *ct*, with *c* some fixed number, the first differences are all equal to *c* Δ*t* and the second differences are zero: that is steady motion, and it is not our ball. Something must grow faster than *t*, and the next simplest thing is *t*². So try *x*(*t*) = *ct*². Here is the algebra, slowly, because it is the one step of this section where it is easy to lose your footing. Write *h* for the time step Δ*t* to keep things short. A first difference is

*x*(*t* + *h*) − *x*(*t*) = *c*(*t* + *h*)² − *ct*² = *c*(2*th* + *h*²),

since (*t* + *h*)² = *t*² + 2*th* + *h*². That depends on *t*, so the gaps grow, as they should. A second difference is the next first difference minus this one. The next one is the same expression with *t* replaced by *t* + *h*, namely *c*(2(*t* + *h*)*h* + *h*²), and subtracting leaves

second difference = *c* × 2*h*².

The *t* has gone. Equal second differences are exactly what *ct*² produces, at every time. And since the second difference is the acceleration times *h*², as we found from the film, 2*ch*² = *ah*², which fixes *c* = *a*/2.

The second differences fix only this much. Adding a steady motion, a term *bt* for some fixed *b*, adds the same amount *bh* to every first difference and nothing to the second differences; adding a fixed number adds nothing to either. So equal second differences allow *x*(*t*) = ½*at*² + *bt* + (fixed number), and the extra terms are settled by where the clock and the tape start. Count *t* from the moment of release and *x* from the release point: then *x*(0) = 0, so the fixed number is zero, and the ball starts from rest, so it has no steady motion and *b* is zero too. This also shows why the second differences do not care when you start your readings. Shift every time by some *s*, and ½*a*(*t* + *s*)² = ½*at*² + *ast* + ½*as*²: the shift only adds a steady motion and a fixed number, which leave the second differences alone. That matters, because the moment of release is the hardest frame to pick out in the whole film. With *t* and *x* both counted from release, the rule for the falling ball is

*x*(*t*) = ½ *g t*²,

with *t* counted from release. Check it on the last reading: ½ × 9.8 m/s² × (0.45 s)² = 0.99 m, and the film said 99.0 cm.

You met graphs in *How big, how many, how sure*: you plot each input along the horizontal axis and the output it gives up the vertical one. The *graph of a function* is that picture made for every input at once, which draws a curve. Plot the ten readings with time along the horizontal axis and distance fallen up the vertical axis, and they lie along a curve that starts flat and bends ever more steeply upward. This shape, the graph of a constant times *t*², is called a *parabola*.

Draw a straight line between two points on the curve, say the readings at 0.20 s and 0.25 s. Such a line, joining two points of a curve, is a *chord*. Its slope, rise over run in the sense you used for straight-line graphs in *How big, how many, how sure*, is (30.5 − 19.5) cm ÷ 0.05 s: exactly the average velocity over that interval. So every average velocity we worked out is the slope of a chord, and where the curve is steep the ball is fast. The steepness of the graph of position is the velocity.

But a curve has a different steepness at every point, and a chord only gives the average over a stretch. The ball does not move at "2.2 m/s on average between 0.20 and 0.25 s"; at each moment it moves at some definite speed, the one a speed camera would catch. What is that speed, at one instant?

## 3. The derivative

The difficulty is in the definition. Speed is distance divided by time, and at a single instant the ball covers no distance in no time; 0 ÷ 0 is not a number. Yet the speed camera gets an answer. It does so by timing the ball over a very short stretch, and the question is whether the answer settles down as the stretch gets shorter.

Try it with the rule we found, using *g* = 9.8 m/s², so that *x*(*t*) = 4.9*t*² in metres when *t* is in seconds. Ask for the velocity at *t* = 0.3 s. Over the interval from 0.3 s to 0.4 s the average velocity is (*x*(0.4) − *x*(0.3)) ÷ 0.1 = (0.784 − 0.441) ÷ 0.1 = 3.43 m/s. Over the shorter interval from 0.3 s to 0.31 s it is 2.989 m/s; from 0.3 s to 0.301 s, 2.9449 m/s; from 0.3 s to 0.3001 s, 2.94049 m/s. Each time the interval shrinks tenfold, the answer moves less, and it is closing in on 2.94 m/s.

Algebra shows exactly what is going on. Over an interval of length *h* starting at 0.3 s, the first-difference formula of the last section, divided by *h*, gives the average velocity

Δ*x*/Δ*t* = 4.9 × (2 × 0.3 + *h*) = 2.94 + 4.9*h* m/s.

Every one of the numbers above is 2.94 plus 4.9 times the interval. As *h* is made smaller and smaller, the second part becomes as small as you please, and what is left is 2.94 m/s. Nothing ever divides 0 by 0: we never set *h* to zero, we only ask what value the average approaches as *h* goes towards zero. That value is called the *limit*, written

lim (*h* → 0) of (2.94 + 4.9*h*) = 2.94,

and read "the limit, as *h* tends to zero, of 2.94 plus 4.9*h*". The velocity at an instant, the *instantaneous velocity*, is the limit of the average velocity over an interval starting there, as the interval shrinks.

The same thing in the picture: chords from the point at 0.3 s to points closer and closer along the curve swing round and settle on one straight line that just grazes the curve at that point (Figure D1). You can draw this yourself on your plot from the film: lay a ruler from the point at 0.30 s to the point at 0.45 s, then to the one at 0.35 s, then to a point you sketch on the curve at 0.32 s, and watch the ruler's angle change less each time. That line is the *tangent* to the curve there, and its slope is the instantaneous velocity. The steepness of a curve at a point, which was a vague phrase a page ago, now has a precise meaning: the slope of the tangent.

Nothing in this was special to falling balls. Take any function *f*(*t*). Its rate of change at *t* is

the limit as *h* → 0 of (*f*(*t* + *h*) − *f*(*t*))/*h*,

and this is called the *derivative* of *f*. Finding it is called *differentiating*. Two notations are in use and you will need both. One writes the derivative of *f* as *f*′(*t*), "*f* prime of *t*", which is short and shows that the derivative is itself a new function of *t*. The other writes d*f*/d*t*, which keeps the memory of Δ*f*/Δ*t*, the ratio it came from. In this notation the velocity is

*v* = d*x*/d*t*,

and the acceleration, the rate of change of velocity, is *a* = d*v*/d*t*.

It is tempting to read d*x*/d*t* as "a very small distance divided by a very small time". Resist it. A derivative is not any particular ratio of small numbers; it is the value those ratios approach. The difference sounds like hair-splitting, and on paper it usually is. On a computer it is not, and late in this unit you will watch a ratio of very small numbers go badly wrong while the limit it is supposed to approach stays perfectly well behaved.

Taking a limit every time you want a rate would be tiresome. Fortunately a few rules cover almost everything, and the first comes straight from the falling ball. Repeat the algebra above at a general time *t* instead of 0.3 s, for the function *t*²: the average rate over an interval *h* is ((*t* + *h*)² − *t*²)/*h* = 2*t* + *h*, whose limit is 2*t*. So the derivative of *t*² is 2*t*. Multiplying a function by a fixed number multiplies its rate by the same number, so 4.9*t*² has derivative 9.8*t*, and at 0.3 s that is 2.94 m/s, as before. The velocity of a falling ball is *v* = *gt*: it grows by *g* every second, which is what "acceleration *g*" was supposed to mean.

Do the same for *t*³. Since (*t* + *h*)³ = *t*³ + 3*t*²*h* + 3*th*² + *h*³, the average rate is 3*t*² + 3*th* + *h*², and as *h* → 0 the last two terms vanish, leaving 3*t*². Two simpler cases complete the pattern. The function *t* (that is, *t*¹) changes by exactly *h* when *t* changes by *h*, so its derivative is 1. A constant does not change at all, so its derivative is 0. Line them up: *t* gives 1, *t*² gives 2*t*, *t*³ gives 3*t*². The power comes down in front and the power drops by one. This is the *power rule*:

the derivative of *t*ⁿ is *n t*ⁿ⁻¹.

Two more facts were used above without fuss, and they are worth stating once. A fixed multiple of a function has that multiple of its derivative, and the derivative of a sum is the sum of the derivatives, because the change in a sum is the sum of the changes.

The second rule answers a question about area. Picture a rectangle whose sides are both growing: a patch of frost spreading across a window pane, say, its width *u* and height *w* each increasing with time. In a short time *h* the width grows by Δ*u* and the height by Δ*w*. The new area is the old one plus three pieces: a strip along the side, of area Δ*u* × *w*; a strip along the top, *u* × Δ*w*; and a small corner rectangle, Δ*u* × Δ*w*. Divide the change in area by *h*:

Δ(*uw*)/*h* = (Δ*u*/*h*) *w* + *u* (Δ*w*/*h*) + (Δ*u*/*h*) Δ*w*.

Now let *h* go to zero. The first two pieces settle to *u*′*w* and *uw*′. The corner piece is a rate, Δ*u*/*h*, which settles to *u*′, multiplied by Δ*w*, which shrinks to nothing; so the corner piece vanishes. That last step is the one to look at twice: the two strips are long and thin, and their area per unit time stays finite, while the corner is thin in both directions and its contribution dies away. What survives is the *product rule*:

(*uw*)′ = *u*′*w* + *uw*′.

Check it on something we know, before reading on: write *t*³ as *t* × *t*² and apply the rule. You should get 1 × *t*² + *t* × 2*t* = 3*t*², which agrees with the expansion. Check it with numbers too: at *t* = 2 the rule says the rate of *t*³ is 3 × 4 = 12, and the average rate of *t*³ from 2 to 2.001 is (2.001³ − 8)/0.001 = 12.006. The product rule also carries the power rule to every whole number: if *t*ⁿ has derivative *nt*ⁿ⁻¹, then *t*ⁿ⁺¹ = *t* × *t*ⁿ has derivative *t*ⁿ + *t* × *nt*ⁿ⁻¹ = (*n* + 1)*t*ⁿ, which is the rule again one step higher. Starting from *t*¹ it climbs the whole ladder.

The power rule is true for powers that are not whole numbers as well, which we will state rather than prove. The square root of *t* is written *t* to the power ½, because √*t* × √*t* = *t*¹ and powers add when multiplied, as with powers of ten; and a negative power means one over the positive power, as 10⁻³ means 1/10³. So the rule says the derivative of √*t* is ½ *t*^−½, which is 1/(2√*t*). At *t* = 4 that is 0.25, and the average rate from 4 to 4.01, (√4.01 − 2)/0.01, is 0.2498. You will meet more checks of this kind; a rule that survives one is worth trusting, and one that fails one is wrong.

The third rule is for quantities that depend on time only through something else. Blow up a balloon steadily, so that its radius *r* grows at a constant rate, say 1 cm every second. The rubber skin has area *A* = 4π*r*². How fast is the skin's area growing? The area depends on the radius, and the radius depends on time: the area is a *function of a function*, or *composition*, *A*(*r*(*t*)). Over a short time Δ*t* the radius grows by Δ*r* and the area by Δ*A*, and simple multiplication says

Δ*A*/Δ*t* = (Δ*A*/Δ*r*) × (Δ*r*/Δ*t*),

since the Δ*r*'s cancel. This cancelling is ordinary arithmetic on actual small changes, done before any limit is taken; it is not a licence to cancel the d's of a derivative. In words: how much area per second equals how much area per centimetre of radius, times how many centimetres of radius per second. As Δ*t* shrinks, Δ*r* shrinks with it, and each ratio on the right settles to a derivative: Δ*A*/Δ*r* to the rate of 4π*r*² with respect to *r*, which by the power rule is 8π*r*, and Δ*r*/Δ*t* to d*r*/d*t*. So

d*A*/d*t* = 8π*r* × d*r*/d*t*.

When the radius is 10 cm, the skin is growing at 8π × 10 cm × 1 cm/s, about 250 cm² every second, about one and a half postcards. The rate depends on *r*: a big balloon gains skin faster than a small one, at the same steady rate of swelling, because each extra centimetre of radius must be wrapped round a bigger surface. The general statement is the *chain rule*: if *y* depends on *u*, and *u* on *t*, then

d*y*/d*t* = (d*y*/d*u*) × (d*u*/d*t*),

or, in the other notation, the derivative of *f*(*u*(*t*)) is *f*′(*u*(*t*)) × *u*′(*t*). The outer function's rate, taken at the current value of the inner one, times the inner function's rate.

**Before reading on (U02-P2, A balloon being blown up).** The balloon's volume is (4/3)π*r*³, and its radius still grows at 1 cm/s. Use the power rule and the chain rule to find how fast the volume grows at the moment the radius is 10 cm. Then check your answer without any rules: compute the volume a twentieth of a second before and a twentieth of a second after that moment, and divide the difference by the time between them.

The volume grows at about 1,260 cm³ per second, a litre and a quarter, and the two volumes a tenth of a second apart differ by almost exactly a tenth of that. You may have noticed that 4π*r*², the rate of the volume per centimetre of radius, is the skin's area: blowing the radius up by a little wraps a thin shell of that area round the outside. The rules are not just algebra. Each says something you could have seen.

With these three rules, and the habit of checking each result against a difference, any rate built from powers, products and compositions can be found in a few lines. Every derivation that follows will lean on them. But we have only answered half of the question the falling ball raised. Going from positions to velocities is differentiating. The opposite journey, from a record of velocities back to the distance travelled, is just as common and turns out to be the same thing run backwards.

## 4. The integral

A car's speedometer tells you how fast you are going, not how far you have gone. Suppose all you have is a record of the speedometer, sampled once a second, and you want the distance. If the speed were steady, say 20 m/s for 30 s, the answer would be speed times time, 600 m. Draw that record as a graph, speed up, time across, and it is a horizontal line at height 20 m/s running from 0 to 30 s. The distance, 20 m/s × 30 s, is the area of the rectangle under that line, counted in its own units: metres per second up, seconds across, metres in the area.

When the speed changes, cut time into thin slices, each short enough that the speed hardly changes within it. In each slice, distance is very nearly the speed at the start of the slice times the slice's width, which is the area of a thin rectangle standing on that slice, a *strip*. Add the strips and you have the distance, nearly. Make the strips thinner and the "nearly" improves.

Try it on the falling ball, whose velocity we now know exactly: *v* = 9.8*t* m/s. How far does it fall in its first two seconds? Cut the two seconds into *N* strips, each of width *h* = 2/*N* s, and let each strip take the velocity at its left edge. The heights are 9.8 × 0, 9.8 × *h*, 9.8 × 2*h*, and so on up to 9.8 × (*N* − 1)*h*, so the strips add to

9.8*h*² × (0 + 1 + 2 + … + (*N* − 1)).

The sum of the whole numbers up to *N* − 1 has a short trick: write the list forwards and backwards and add the two in pairs; each pair makes *N* − 1, and there are *N* pairs, so twice the sum is *N*(*N* − 1), and the sum is *N*(*N* − 1)/2. The strips therefore add to 9.8 × (2/*N*)² × *N*(*N* − 1)/2 = 19.6 × (1 − 1/*N*) metres. With 10 strips that is 17.64 m; with 100 strips, 19.404 m; with 1,000, 19.580 m. Had we used each strip's right edge instead, the strips would have stood a little too tall, and given 21.56 m, 19.796 m and 19.620 m. The low estimates rise and the high ones fall, and both close on 19.6 m (Figure D2). That is also the area of the triangle under the straight line *v* = 9.8*t*: half its base, 2 s, times its height, 19.6 m/s. It agrees with the rule from the film, ½ × 9.8 × 2² = 19.6 m.

The limit of these strip sums, as the strips are made ever thinner, is called the *integral* of the velocity over the time from 0 to 2 s, and finding it is called *integrating*. It is written

∫₀² *v*(*t*) d*t* = 19.6 m.

The tall thin sign is an old-fashioned S, for sum. The d*t* stands where the strip width stood, as a reminder of where the integral came from, and the numbers at the foot and head of the sign, the *limits of integration*, say where the sum starts and stops. The integral of a rate is the total amount that has built up, the *accumulated change*; integrating a velocity gives a distance, as integrating the rate of flow from a tap gives the water in the bath.

Strip sums work for any record, and later in this unit you will hand them to a computer. But for a velocity given by a formula there is a far shorter route, and it comes from asking how the accumulated distance itself changes. Let *D*(*t*) be the distance covered by time *t*, the integral of *v* from 0 up to *t*. Since *t* now names the right-hand end of the region being summed, we need another letter for the time that runs across the strips inside it; call it *s*, and write

*D*(*t*) = ∫₀ᵗ *v*(*s*) d*s*.

The letter *s* is used up inside the sum and does not appear in the answer; *D* is a function only of where the right-hand end is. Now let the end move on by a short time *h*. The accumulated distance gains one more thin strip, of width *h* and height very nearly *v*(*t*), since a ball's velocity cannot jump in an instant and so hardly changes across a thin strip. So

*D*(*t* + *h*) − *D*(*t*) ≈ *v*(*t*) × *h*,

and dividing by *h* and letting *h* shrink, the "nearly" becomes exact:

d*D*/d*t* = *v*(*t*).

The rate at which accumulated distance grows is the velocity. Put that way it sounds obvious, which is to its credit, but look at what it buys. To integrate *v*, we need a function whose derivative is *v*. For the velocities in this chapter, which are built from powers of *t*, the power rule run backwards finds one. Such a function is called an *antiderivative* of *v*. The velocity 9.8*t* is the derivative of 4.9*t*², so 4.9*t*² is an antiderivative of it.

An antiderivative is never quite unique. The functions 4.9*t*², 4.9*t*² + 3 and 4.9*t*² − 100 all have derivative 9.8*t*, because adding a constant changes no rate. And these are the only possibilities: picture two cars whose speedometers show identical records all the way; they stay exactly the same distance apart, so their positions differ by a constant, whatever it is. That constant is not decided by the velocity at all. It is decided by where you start, and it drops out of any difference between two times. If *F* is any antiderivative of *v*, then

∫ from *t*₁ to *t*₂ of *v*(*t*) d*t* = *F*(*t*₂) − *F*(*t*₁),

which is the change in *F* between the two times *t*₁ and *t*₂. Check it on the ball: *F*(*t*) = 4.9*t*², and *F*(2) − *F*(0) = 19.6 m − 0, the value the strip sums closed in on. This relation, that integrating a rate gives the accumulated change and that differentiating an accumulation gives back the rate, is called the *fundamental theorem of calculus*. It makes every integral you can guess into a differentiation you can check: whatever answer you propose, differentiate it, and see whether you get back what you started with.

Now the falling ball can be solved completely, and nothing special to falling is needed; only that the acceleration stays the same throughout. Motion with an unchanging acceleration *a* is called *uniform acceleration*. We have two integrations to do, and two starting values to fix them: the velocity at *t* = 0, called *v*₀ ("*v* nought"), and the position at *t* = 0, called *x*₀.

First, velocity. Its rate of change is the constant *a*. A function whose derivative is the constant *a* is *at*, plus any constant; at *t* = 0 the velocity must be *v*₀, so the constant is *v*₀:

*v* = *v*₀ + *at*.

Second, position. Its rate of change is *v*₀ + *at*. By the power rule run backwards, *v*₀*t* has derivative *v*₀, and ½*at*² has derivative *at*. Add the starting position as the constant:

*x* = *x*₀ + *v*₀*t* + ½*at*².

Differentiate it to check: the derivative is 0 + *v*₀ + *at*, which is *v*, and the derivative of that is *a*. At *t* = 0 it gives *x*₀. With *x*₀ = 0, *v*₀ = 0 and *a* = *g*, it is the rule we pulled out of the film.

One more relation is often handy, because it leaves out the time. From the first equation, *t* = (*v* − *v*₀)/*a*. Put that into the second: *x* − *x*₀ = *v*₀(*v* − *v*₀)/*a* + (*v* − *v*₀)²/(2*a*). Over the common denominator 2*a* the top is 2*v*₀*v* − 2*v*₀² + *v*² − 2*v*₀*v* + *v*₀², which is *v*² − *v*₀². So *x* − *x*₀ = (*v*² − *v*₀²)/(2*a*), and the time has disappeared:

*v*² = *v*₀² + 2*a*(*x* − *x*₀).

It says how fast a body is going once it has moved a given distance, whatever time that took. Check its units: m²/s² on the left, and m/s² × m on the right. Check a case: a ball dropped from rest and fallen 0.99 m, as in the film, should be moving at √(2 × 9.8 × 0.99) = 4.4 m/s, a little faster than the last average velocity, 4.1 m/s, which was an average over the final twentieth of a second, when the ball was still speeding up.

These three equations are all of uniformly accelerated motion. Falling is the case that matters most. A body dropped near the ground for which the push of the air is small compared with its weight, as it is for a stone or a ball falling a few metres, falls with the same acceleration, *g* ≈ 9.8 m/s², heavy or light: drop a marble and a cricket ball from the same height together and they land together. Motion under that acceleration alone is called *free fall*. A feather or a sheet of paper does not fall freely, because the air is not negligible for it; how much difference the air makes is a question for *Force and motion in space*.

The signs need care once motion can go both ways. Throw a ball straight up at 10 m/s, and choose upward as positive this time, so that *v*₀ = +10 m/s and the acceleration, which points down, is *a* = −9.8 m/s². The velocity is *v* = 10 − 9.8*t*, which falls through zero at *t* = 10/9.8 = 1.02 s: the top of the flight. There the height is *x* = 10 × 1.02 − 4.9 × 1.02² = 5.1 m, and *v*² = *v*₀² + 2*a*(*x* − *x*₀) gives the same, since 0 = 100 − 2 × 9.8 × 5.1. After that the velocity is negative and the ball comes down.

Now a trap worth falling into once. At the top of its flight, the ball's height divided by the time is 5.1 m ÷ 1.02 s = 5 m/s. Its velocity there is zero. The two are not the same, and are not meant to be. The height divided by the time is the average velocity since the throw, the slope of a chord from the start; the velocity is d*x*/d*t*, the slope of the tangent at the top of the curve, which is flat. Whenever you are tempted to replace a derivative by a quotient of the quantities themselves, picture this ball, hanging at the top of its flight with 5 m/s on one side of the equation and nothing on the other.

**Before reading on (U02-P3, Free fall solved).** Start from nothing but a constant acceleration *g* downward and a ball let go from rest. Integrate once to find its velocity and again to find how far it has fallen, fixing each constant from the starting values. Then find how long the ball takes to fall 20 m, about the height of a six-storey building, and how fast it is moving when it lands. Finally compare your time with the estimate √(*h*/*g*) that dimensional analysis gave in *How big, how many, how sure*, and say what the comparison tells you.

The fall takes √(2*h*/*g*) = √(40/9.8) s, just over 2 s, and the ball lands at about 20 m/s, 70 km/h. Dimensional analysis had already said that the time must be √(*h*/*g*) times some pure number, and was silent on what the number is. It is √2. The estimate fell short by about 30 %, which is what "within a factor of order one" honestly allows; the calculation replaces it with an exact answer, and the factor that dimensions could not see turns out to come from the ½ in ½*gt*², which is to say from the triangle under the velocity line.

A falling ball is the easy kind of change, because its rate of change of velocity is the same wherever the ball is and however fast it goes; a cup of tea cooling on the table, or a pile of coins from which you keep removing the ones that land heads, changes at a rate proportional to how much there is left to change, and no power of *t* has that property, since the rate of *t*ⁿ is *nt*ⁿ⁻¹, a different power, so it needs a new kind of function.
