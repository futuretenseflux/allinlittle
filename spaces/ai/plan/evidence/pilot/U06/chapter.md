*U06 · Chains*

On the screen is the last machine we built, the curve fitter from U05. It takes one input *x*, makes up the powers *x*, *x*², *x*³, gives each its own knob, adds an offset, and is scored by its mean squared error on a small table of points. Beside it sits the slope we worked out by hand so that gradient descent could move its four knobs: one partial derivative for each knob, each written out on paper before a single line of training code could run. Above that is the slope of the linear model from U04, also by hand, and above that the slope of the one-knob machine from U03, the first one we ever derived.

Every machine so far has cost us that piece of paper. Change the machine, and the paper has to be written again. There was a second way, and we used it as a check. In U03 we wrote `numeric_slope`, which measures a slope by running the machine at a knob setting and again at a nearby one and dividing the rise by the distance. It needs no paper at all. But we have met its bill before, in U03, when we checked slopes with `numeric_slope` and saw that each knob we measured meant at least one more run of the whole machine. The curve fitter has four knobs, so that is four extra runs for every step of descent. A machine with ten thousand knobs would need ten thousand extra runs for every single step. Paper does not scale, and measuring does not scale either.

So this unit asks one question, and every scene in it works towards the answer. Can the computer find every slope itself, exactly, for about the price of one run of the machine?

&nbsp;

We start smaller than any machine. Take a knob *w*, and from it make a new number *u* by multiplying by 3 and adding 1. Then make a second number *L* by squaring *u*. Written as two lines, *u* = 3*w* + 1, and then *L* = *u*². The first line feeds the second. If we set *w* = 1, then *u* = 4 and *L* = 16.

Now we nudge *w*, the way U03 taught us, and watch both numbers move. We nudge by a small amount *h*, and record three things: how far *u* moved, how far *L* moved, and the ratios between them. The program that makes this table is in the build notes; here is what it printed for *w* = 1.

| *h* | change in *u* | change in *u* ÷ *h* | change in *L* | change in *L* ÷ change in *u* | change in *L* ÷ *h* |
|---|---|---|---|---|---|
| 0.1 | 0.3 | 3.0000 | 2.49 | 8.3000 | 24.9000 |
| 0.01 | 0.03 | 3.0000 | 0.2409 | 8.0300 | 24.0900 |
| 0.001 | 0.003 | 3.0000 | 0.024009 | 8.0030 | 24.0090 |

Read the columns one at a time. The change in *u* is always exactly three times *h*. That is no surprise: *u* is a straight line in *w* with slope 3, and a straight line rises by the same amount for every step along. The next column is the interesting one. It divides the change in *L* by the change in *u*, so it asks how fast *L* moves for each unit that *u* moves. With the biggest nudge it reads 8.3; then 8.03; then 8.003. These numbers are closing on 8. And the last column, the change in *L* for each unit of *w*, reads 24.9, then 24.09, then 24.009. That one is closing on 24.

Here is a coincidence that is worth staring at. Three times eight is twenty-four.

One point could be luck, so we move to two more. At *w* = 0, *u* = 1 and *L* = 1. The change in *u* is again three times *h*, every time. The ratio of the change in *L* to the change in *u* reads 2.3, 2.03, 2.003, closing on 2. The overall slope reads 6.9, 6.09, 6.009, closing on 6. At *w* = 2, *u* = 7 and *L* = 49; the middle ratio reads 14.3, 14.03, 14.003, closing on 14, and the overall slope reads 42.9, 42.09, 42.009, closing on 42.

Three times two is six. Three times fourteen is forty-two. At every point we tried, the slope of *L* with respect to *w* is the slope of *u* with respect to *w* multiplied by the slope of *L* with respect to *u*.

There is something to notice about those middle numbers, 2, 8 and 14. They are twice *u*, which is what U03's power rule gives for the slope of *u*² with respect to *u*. So the middle column is the slope of the second stage on its own, as if *u* were the knob, and the first column is the slope of the first stage on its own. Neither stage knows anything about the other. A function whose input is the output of another function is called a composite function; this one is the squaring function fed by the multiply-and-add function, and its slope seems to be the product of the slopes of its two stages.

&nbsp;

Seeming is not enough, so we look for the reason. It helps to picture two gears in a row. The first gear is driven by *w* and turns *u*; it has a rate of 3, so every small turn of *w* becomes three times as much turn in *u*. The second gear is driven by *u* and turns *L*; at *w* = 1 its rate is 8, so every small turn of *u* becomes eight times as much turn in *L*. Turn *w* by a little and the motion passes through both gears in turn. By the time it reaches *L* it has been multiplied by 3 and then by 8.

![Two gears: w turns u at rate 3, u turns L at rate 8; L turns 24 times as far as w.](figures/gears.png)

Now say the same thing with the nudges instead of gears. A small change *h* in *w* arrives at *u* as about 3 × *h*. That change in *u* is itself small, so it arrives at *L* multiplied by the slope of the second stage at the current *u*, which is 8. The change in *L* is therefore about 8 × 3 × *h*, and dividing by *h* gives 24. The word "about" is doing honest work here. For the first stage the 3 is exact, because the stage is a straight line. For the second stage, 8 is only the slope at the point; over a stretch of length 0.3 the curve bends a little, which is why the table reads 8.3 and not 8. As *h* shrinks the bending matters less and less, and the products settle on exactly the numbers the stages' own slopes give.

This is the rule the unit is named for. Write the slope of *u* with respect to *w* as d*u*/d*w*, and the slope of *L* with respect to *u* as d*L*/d*u*. Then

d*L*/d*w* = d*L*/d*u* · d*u*/d*w*,

which reads aloud as: the slope of *L* with respect to *w* equals the slope of *L* with respect to *u*, times the slope of *u* with respect to *w*. This is the chain rule: when one quantity drives a second, and the second drives a third, the rate of the third with respect to the first is the product of the rates along the chain. Each rate is measured at the point we are standing on, with the values that the earlier stages actually produced there.

The rule earns its keep at once. In U03 we found the slope of the one-knob machine's error on a single example, (*w*·*x* − *y*)², by expanding the bracket into *w*²*x*² − 2*wxy* + *y*² and applying the power rule term by term. That gave 2*wx*² − 2*xy*. Take *x* = 2, *y* = 3 and *w* = 1, and it gives 8 − 12, which is −4.

Now do it as a chain without expanding anything. Call the inside of the bracket *r*, so *r* = *w*·*x* − *y*, and the error is *r*². The first stage has slope d*r*/d*w* = *x*, because *r* is a straight line in *w* whose steepness is *x*. The second stage has slope d*L*/d*r* = 2*r*, by the power rule. At our numbers *r* = 2 − 3 = −1, so the chain rule gives 2 × (−1) × 2 = −4. The same −4, and `numeric_slope` on the same function prints −4.0 as well. The bracket never had to be opened.

One small warning about words before we go further. The knob is *w*. The slope of the error with respect to the knob is ∂*L*/∂*w*. They are different numbers, measured in different ways, and the two blur together when sentences get long: "the slope for *w*" means ∂*L*/∂*w*, and never *w* itself.

&nbsp;

A real error is longer than two stages. The error of the two-knob line from U03 on one example is *L* = (*w*·*x* + *b* − *y*)², and we would like to treat it the way we treated the gears, as a row of small stages each with its own rate. So we break it into the smallest steps a computer takes. First multiply *w* by *x*; call the result *m*. Then add *b* to *m*; call the result *a*. Then subtract *y* from *a*; call that *r*. Then square *r*, and that is *L*. Four steps, each doing one thing, each taking the results of earlier steps or the original numbers as its inputs.

We can draw this. Put each of the original numbers, *w*, *x*, *b* and *y*, in a circle of its own. Put each step, *m*, *a*, *r* and *L*, in a circle too, and draw a line into it from each circle it takes as an input. The drawing runs from the knobs and data at the bottom to the error at the top. A drawing like this, with one circle for each number and a line from each input to the step that uses it, is called a calculation graph, and each circle in it is called a node. The word "graph" here means a drawing of steps and their links, not the curve of a function that we drew in U01; the two meanings share a word and nothing else.

What makes the drawing useful is that each node is small enough to know its own slopes. We ask, for each kind of node, how fast its output moves when one of its inputs moves and the others stay put.

An adding node, *a* = *m* + *b*, moves up by exactly as much as either input moves. Its slope with respect to *m* is 1, and with respect to *b* is also 1. It passes any change straight through.

A subtracting node, *r* = *a* − *y*, moves up with *a* and down with *y*. Its slopes are 1 with respect to *a* and −1 with respect to *y*.

A multiplying node, *m* = *w*·*x*, is the one to look at carefully. If *x* stays fixed, *m* is a straight line in *w* with steepness *x*, so the slope with respect to *w* is *x*. If *w* stays fixed, the slope with respect to *x* is *w*. Each input is handed the other input's value. That is the whole of it, and it is worth saying slowly, because it is the rule we will type into a program later.

A power node, *L* = *r*², raises its single input to a fixed power. Its slope comes straight from U03's power rule: the power times the input raised to one less, here 2*r*. For a fixed power *n* it would be *n* times *r* to the power *n* − 1.

These slopes of one node with respect to one of its own inputs, worked out as though nothing else in the graph existed, are called local slopes. A node knows its local slopes the moment it knows its inputs' values, and it needs nothing else to know them.

&nbsp;

Now we put numbers in. Take *w* = 1.5, *b* = 0.5, *x* = 2 and *y* = 4, and work up the graph from the bottom. The multiply node gives *m* = 3. The add node gives *a* = 3.5. The subtract node gives *r* = −0.5. The square gives *L* = 0.25. Walking from the inputs to the error like this, filling in every node's value in turn, is called the forward pass. It is nothing more than running the machine, with every intermediate number written down instead of thrown away.

Then we go the other way. We want the slope of *L* with respect to every node, and we already know one of them without doing anything: the slope of *L* with respect to itself is 1, because if *L* moves by a little then *L* moves by that little. So we write 1 next to *L*.

Step down to *r*. The square node's local slope is 2*r*, which at our numbers is 2 × (−0.5) = −1. The chain rule says the slope of *L* with respect to *r* is the slope of *L* with respect to the square node's output, which is 1, times the local slope, −1. So we write −1 next to *r*.

Step down to *a*. The subtract node's local slope with respect to *a* is 1. Multiply by the slope already written at *r*: −1 × 1 = −1. Write −1 next to *a*. The same node hands *y* its local slope −1 times the slope at *r*, so *y* gets +1.

Step down to *m* and *b*. The add node gives each a local slope of 1, so each receives −1 × 1 = −1. The slope of *L* with respect to *b* is −1.

Step down to *w* and *x*. The multiply node hands *w* the value of *x*, which is 2, so the slope of *L* with respect to *w* is −1 × 2 = −2. It hands *x* the value of *w*, 1.5, so *x* gets −1.5.

Walking back from the error to the inputs like this, starting with a slope of 1 at the error and at each node multiplying the slope already found above it by a local slope, is called the backward pass. Every slope it writes is the chain rule applied once more, each new link in the chain multiplying on to a product that is already known.

![The slope column for L = (w·x + b − y)² at w = 1.5, b = 0.5, x = 2, y = 4: each node's value on the left, its slope on the right, filled from the top down.](figures/slope_column.png)

We have two slopes we care about, ∂*L*/∂*w* = −2 and ∂*L*/∂*b* = −1, and two ways to check them. U03 would have found ∂*L*/∂*w* = 2(*w*·*x* + *b* − *y*)·*x*, which at our numbers is 2 × (−0.5) × 2 = −2, and ∂*L*/∂*b* = 2(*w*·*x* + *b* − *y*) = −1. And `numeric_slope`, nudging each knob in turn with the others held still, prints −2.0 and −1.0. All three methods agree.

Look back at what the backward pass needed. At the square node it needed the value of *r*. At the multiply node it needed the values of *w* and *x*. Every local slope except the adding and subtracting ones is made from values, and those values exist only because the forward pass wrote them down. The backward pass cannot run on an empty graph. The order is forward first, always, and then backward.

&nbsp;

There is a case our graph did not have, and it is the case that matters most. Take the expression *w*·*w*, and draw it as a graph. There is one knob node, *w*, and one multiply node. The multiply node has two inputs, and both of them are *w*: two lines run from the same circle into the same node.

Set *w* = 3, so the multiply node holds 9. Now apply the rule we found: a multiply node hands each input the other input's value. The first input is handed the value of the second, which is 3. The second input is handed the value of the first, which is also 3. Both of these slopes are on their way to the same node, *w*. Two routes lead back to one place.

We know the right answer from U03. The slope of *w*² is 2*w*, which at *w* = 3 is 6. And `numeric_slope` prints 6.0. Neither route alone gives 6. Each gives 3. The two must be added.

The reason is the same as for the gears, followed one step further. Nudge *w* by a small *h*. That nudge does not travel down one line of the graph; it travels down every line that leaves *w*. Along the first route it changes the multiply node's first input by *h*, and that changes the product by about 3*h*. Along the second route it changes the second input by *h* as well, and that changes the product by about another 3*h*. Both changes happen at once, and the product feels both: about 6*h* in all. Slopes that arrive at a node along separate routes are the separate effects of one nudge, and the total effect is their sum.

Something familiar falls out of this. Take two functions of *w*, call them *f* and *g*, and multiply them. The multiply node hands *f* the value of *g*, and hands *g* the value of *f*. Each of those then travels down into *w* through its own stage, so by the chain rule the route through *f* brings back *g* times the slope of *f*, and the route through *g* brings back *f* times the slope of *g*. Both routes end at *w*, so we add them, and the slope of the product is the slope of *f* times *g*, plus *f* times the slope of *g*. That sentence is the product rule, and we have found it without being told it: it is the chain rule plus the adding of routes. As a check, take *f* = *w* + 1 and *g* = 2*w* − 1 at *w* = 2. Then *f* = 3 with slope 1, and *g* = 3 with slope 2, so the rule gives 1 × 3 + 3 × 2 = 9. `numeric_slope` on (*w* + 1)(2*w* − 1) at *w* = 2 prints 9.0.

The case looks rare when it is *w*·*w*. It is not rare. In every machine we have trained, one knob serves every example in the table. The mean squared error of the one-knob machine on twenty examples uses *w* twenty times, once inside each squared error, and so the graph has twenty routes from the error back to *w*. The slope we have always computed by summing over examples, ever since the Σ of U02, is this adding of routes, written in another way.

&nbsp;

There is a catch in the backward pass that the four-step chain hid from us. In the *w*·*w* graph, suppose we visited *w* and passed its slope on before both shares had arrived. We would pass on 3 instead of 6, and every node below would inherit the mistake. A node's slope is complete only when every node that used it has passed its share back. So the order in which we visit nodes matters, and we need a rule for it.

The rule comes from a fact about how the graph is built. A node can only be made after its inputs exist. When the computer runs the forward pass, it creates *m* after *w* and *x*, *a* after *m* and *b*, and so on up to *L*. So let us stamp every node with a number as it is created: 0 for the first node made, 1 for the next, and so on. Every node's stamp is then larger than the stamps of all its inputs. Turn that around: every node that uses a given node has a larger stamp than it.

So if we visit nodes in order of their stamps, largest first, then by the time we reach any node, every node that used it has already been visited and has already passed its share down. Its slope is complete. When the engine we are about to build runs the forward pass for *L* = (*w*·*x* + *b* − *y*)², creating *w*, *b*, *x* and *y* in that order and then the four steps, the order it prints for the backward pass, counting stamps from the first knob, is *L* (stamp 7), *r* (6), *a* (5), *m* (4), *y* (3), *x* (2), *b* (1), *w* (0). Each node appears after everything that used it.

Before we read on, we write this rule down in our own words, in a sentence or two, somewhere we will find it again. The rule says when a node's answer is ready to be used, and it will come back.

Now count the work. We measure it in arithmetic operations: one for every add, subtract, multiply or power the computer does. For the four-step error, the forward pass does four. In the backward pass, every line between a node and one of its inputs needs one multiplication, the slope from above times the local slope, and one addition, to add that share into the input's slope. The graph has seven such lines (two each into the multiply, add and subtract nodes, one into the square), so that is fourteen operations, plus one more to work out the square's local slope, 2*r*. Fifteen in all, a little under four times the forward pass.

That is no bargain for two knobs. Numerical slopes for *w* and *b* would need two extra runs on top of the first one, three runs of four operations each, which is twelve. The bargain appears when we count how each side grows. Take a machine that multiplies each of *d* inputs by its own knob, adds the products, subtracts the target, and squares, on one example. Counting operations in the graph the engine builds:

| knobs | forward pass | backward pass | numerical slopes, (knobs + 1) runs |
|---|---|---|---|
| 1 | 3 | 11 | 6 |
| 10 | 21 | 83 | 231 |
| 100 | 201 | 803 | 20,301 |
| 1,000 | 2,001 | 8,003 | 2,003,001 |

The backward pass costs about four times the forward pass whether there is one knob or a thousand; the ratio goes 3.67, 3.95, 4.00, 4.00. The numerical slopes cost one more forward pass for every knob, so their cost grows with the knob count multiplied by the size of the machine. At a thousand knobs, one forward and one backward pass together come to 10,004 operations; numerical slopes come to 2,003,001, two hundred times as many.

![Operations per step against the number of knobs, on axes where each mark is ten times the one before: numerical slopes rise much more steeply than one forward and one backward pass.](figures/op_counts.png)

The bill from the start of the unit is paid. Every slope, exact, for the price of about five runs of the machine instead of one per knob.

&nbsp;

Look again at the slope column in the picture, the cells down the right-hand side. Each cell was filled from the cell of the node it feeds, by one multiplication. The slope at *r* was built from the slope at *L*. The slope at *a* was built from the slope at *r*. No cell was ever worked out twice, and no cell was worked out from scratch: each one reused an answer that was already sitting in the cell above it. Where two routes met, at a reused knob, the cell was filled by adding two answers that were already there.

The backward pass has a name. It is called backpropagation, because it carries slopes backward through the calculation. Its more formal name, which libraries use, is reverse-mode automatic differentiation: automatic because the computer does it from the calculation itself with no paper, differentiation because what it produces are derivatives, and reverse-mode because it runs from the error back towards the knobs.

Backpropagation is the first time in this path that we meet an idea that will come back many times, and it gets a name of its own now. We call it Big from small, and its sentence is this: solve the big problem by combining solved smaller ones, each solved once. Its picture is a grid of cells, each filled from its neighbours. Here the grid is a single column of slopes, each cell filled from the cells after it. The big problem is the slope of the error with respect to every knob. The smaller problems are the slopes with respect to each intermediate node. Each is solved once and then reused by every node below it. U11 will take this idea and make it the centre of a whole unit, in a setting with nothing to do with slopes, and the column we have drawn here will turn out to be one instance of something much larger.

&nbsp;

We now know exactly what the computer must do. It must remember, for every node, its value, its slope, the nodes it was made from, and its local slopes. It must make a new node for every add, subtract, multiply, divide or power. And it must walk back through the nodes in reverse stamp order, multiplying and adding. To write this in Python we need a few pieces of the language we have not used yet, and we learn them here, on the engine itself.

The first piece is a way to bundle several numbers together under one name and give the bundle its own behaviour. Here is the beginning of the engine, written that way.

```python
class Value:
    made = 0  # how many Values exist so far; each new one takes the next stamp

    def __init__(self, data, parents=[], local=[]):
        self.data = float(data)
        self.grad = 0.0
        self.parents = parents  # never changed after this line
        self.local = local
        self.stamp = Value.made
        Value.made += 1

    def __repr__(self):
        return f"Value(data={self.data:.6g}, grad={self.grad:.6g})"
```

Read it from the top. The line `class Value:` says we are describing a new kind of thing called `Value`. A description like this, which says what every thing of a new kind stores and how it behaves, is called a class. The line `made = 0` stores a name on the class itself, shared by every `Value` there will ever be; we use it as the counter that hands out stamps. Then come two `def` blocks indented inside the class. A function written inside a class like this is called a method, and every method receives, as its first argument, the particular thing it is working on, which by custom is called `self`.

The first method has the odd name `__init__`, with two underscores on each side. Python runs it whenever a new `Value` is made, and its job is to fill in the new thing's stored numbers: `self.data` is its value, `self.grad` is the slope of the error with respect to it, starting at zero, `self.parents` is the list of nodes it was made from, `self.local` is the list of its local slopes, one for each parent, and `self.stamp` is its creation stamp. A name attached to a thing with a dot, like `self.data`, is called an attribute of that thing; each `Value` carries its own. `float(data)` turns whatever number we are given into a decimal number. The parts `parents=[]` and `local=[]` give default values, used when the caller leaves those arguments out, which is what happens for a knob, since a knob is made from nothing. The second method, `__repr__`, says how a `Value` should look when printed; the `f` before the quote marks lets us place numbers inside the text, and `:.6g` asks for at most six significant figures.

```python
w = Value(1.5)
b = Value(0.5)
print(w.data, w.grad, w.parents, w.stamp)
print(b.data, b.grad, b.parents, b.stamp)
print(Value.made)
```

```
1.5 0.0 [] 0
0.5 0.0 [] 1
2
```

Calling `Value(1.5)` makes a new `Value` and runs `__init__` on it with `data` set to 1.5. The two knobs come out with no parents, a slope of zero, and stamps 0 and 1, and the counter on the class has moved on to 2. Each thing a class makes is called an instance of that class: `w` and `b` are two instances of `Value`, each with its own attributes.

&nbsp;

Now the operations. When Python meets `w * 2.0` and `w` is a `Value`, it looks inside the class for a method called `__mul__` and runs it, with `self` set to `w` and the second argument set to 2.0. Methods with these double-underscore names, which Python calls on our behalf when it meets an operator such as `+`, `*` or `**`, are called special methods. They are how we teach Python what adding and multiplying mean for our new kind of thing. `__init__` and `__repr__` were special methods too.

```python
    def __add__(self, other):
        other = as_value(other)
        return Value(self.data + other.data, [self, other], [1.0, 1.0])

    def __sub__(self, other):
        other = as_value(other)
        return Value(self.data - other.data, [self, other], [1.0, -1.0])

    def __mul__(self, other):
        other = as_value(other)
        return Value(self.data * other.data, [self, other], [other.data, self.data])
```

Each of these is one node of the calculation graph, and each says everything a node needs to say. It computes its value, which is the forward pass for this step. It records its parents. And it records its local slopes, exactly the ones we worked out by hand: 1 and 1 for adding, 1 and −1 for subtracting, and for multiplying, each input is handed the other input's value. That last list, `[other.data, self.data]`, is the rule from the four-step graph turned into code.

The first line of each method deals with plain numbers. In `w * 2.0` the 2.0 is not a `Value`, and has no `.data`. The helper below, which lives outside the class, wraps it: `isinstance(x, Value)` is `True` when `x` is already a `Value`, and if it is not we make one.

```python
def as_value(x):
    if isinstance(x, Value):
        return x
    return Value(x)
```

```python
m = w * 2.0
print(m)
print(m.parents)
print(m.local, m.stamp)
```

```
Value(data=3, grad=0)
[Value(data=1.5, grad=0), Value(data=2, grad=0)]
[2.0, 1.5] 3
```

The new node holds 3. Its parents are `w` and a new `Value` holding the constant 2. Its local slopes are 2.0 for `w` (the value of the other input) and 1.5 for the constant. Its stamp is 3, because the constant was made a moment before it, with stamp 2.

Dividing and fixed powers follow the same pattern, and so does turning a number negative. For *u* = *s* / *o*, the local slope with respect to *s* is 1/*o*, because *s* is being multiplied by the fixed number 1/*o*; the local slope with respect to *o* is −*s* / *o*², which is U03's power rule applied to *o* to the power −1 and multiplied by *s*. A power node uses the power rule directly. Its power `n` is a plain number, fixed when the calculation is written, and never a knob.

```python
    def __truediv__(self, other):
        other = as_value(other)
        return Value(self.data / other.data, [self, other],
                     [1.0 / other.data, -self.data / other.data ** 2])

    def __pow__(self, n):  # n is a fixed plain number, not a Value
        return Value(self.data ** n, [self], [n * self.data ** (n - 1)])

    def __neg__(self):
        return Value(-self.data, [self], [-1.0])
```

There is one gap left. When Python meets `1 - w`, the left side is a plain number, and plain numbers know nothing of our class. Python then tries a second special method on the right-hand side, with an `r` in its name, for "reflected". We send each one back to the ordinary method after wrapping the plain number.

```python
    def __radd__(self, other):
        return as_value(other) + self

    def __rsub__(self, other):
        return as_value(other) - self

    def __rmul__(self, other):
        return as_value(other) * self

    def __rtruediv__(self, other):
        return as_value(other) / self
```

```python
w = Value(2.0)
print(1 - w, 3 / w, 2 * w + 1)
```

```
Value(data=-1, grad=0) Value(data=1.5, grad=0) Value(data=5, grad=0)
```

&nbsp;

Every `Value` now remembers its parents, and so the whole graph is there to be walked once the forward pass is done. Before walking back, we need to collect every node that the error was built from, each exactly once, and put them in reverse stamp order. Collecting each node once needs one more piece of Python.

```python
seen = set()
seen.add(w)
seen.add(b)
seen.add(w)
print(len(seen), w in seen, m in seen)
```

```
2 True False
```

We added `w` twice, and the collection still has two members. A set is a collection that holds each thing at most once, and that answers quickly whether a thing is in it, with `in`. That is exactly what we need to avoid visiting a node twice when two routes lead to it.

```python
def stamp_of(node):
    return node.stamp


def backward_order(L):
    """Every node L was built from, each once, latest-made first."""
    found = [L]
    seen = set()
    seen.add(L)
    i = 0
    while i < len(found):
        for p in found[i].parents:
            if p not in seen:
                seen.add(p)
                found.append(p)
        i += 1
    return sorted(found, key=stamp_of, reverse=True)
```

The loop walks down the list `found` while the list grows behind it. Each node's parents are added to the end of the list the first time they are met; the set stops them being added twice. When the loop reaches the end, `found` holds every node the error depends on. The last line puts them in order. `sorted` returns a new list in increasing order; `key=stamp_of` tells it to order the nodes by their stamps, and `reverse=True` asks for largest first. That line is the ordering rule we wrote down by hand.

```python
w, b = Value(1.5), Value(0.5)
L = (w * 2.0 + b - 4.0) ** 2
print(L)
for node in backward_order(L):
    print(node.stamp, node.data, len(node.parents))
```

```
Value(data=0.25, grad=0)
20 0.25 1
19 -0.5 2
18 4.0 0
17 3.5 2
16 3.0 2
15 2.0 0
14 0.5 0
13 1.5 0
```

This is the four-step error at our old numbers, built by Python's own arithmetic. The first line shows `w, b = Value(1.5), Value(0.5)`, which makes two names at once from two values separated by a comma. The forward pass happened as the expression was evaluated: *L* is 0.25. The stamps start at 13 because thirteen Values were made earlier in the same session, in the blocks above. Reading down: *L*, *r* = −0.5, the constant 4, *a* = 3.5, *m* = 3, the constant 2, *b* and *w*. Every node comes after every node that used it.

The backward pass is now a few lines.

```python
    def backward(self):
        order = backward_order(self)
        for node in order:
            node.grad = 0.0
        self.grad = 1.0
        for node in order:
            for i in range(len(node.parents)):
                node.parents[i].grad += node.local[i] * node.grad
```

```python
L.backward()
print(w.grad, b.grad)
L.backward()
print(w.grad, b.grad)
```

```
-2.0 -1.0
-2.0 -1.0
```

Three things in `backward` carry the whole of this unit. The last line is the chain rule: a parent's share is the local slope times the slope already found at this node. The `+=` on that line is the adding of routes: a share is added to whatever the parent has already received, never written over it. And the first loop sets every slope to zero before any shares are passed, so that shares from an earlier backward pass cannot pile up into this one. That is why the second call prints the same numbers as the first, −2 and −1, the slopes we found on paper.

&nbsp;

We have an engine. Now we need a reason to trust it on calculations we have not worked out by hand. The reason is the tool we already have. For any expression and any knob settings, we can ask the engine for every slope, then nudge each knob in turn by a tiny amount, measure the slope numerically with the same difference quotient `numeric_slope` uses, and compare. Comparing the engine's slopes with numerical slopes in this way is called a gradient check. Our version measures a little to each side of each knob, which is more accurate than measuring to one side only, and reports whether every pair agrees to six decimal places; the full function is in `bench/autodiff.py`, and the part that does the comparing reads like this.

```python
    passed = True
    for i in range(len(knobs)):
        if abs(engine[i] - numeric[i]) > tol * max(1.0, abs(numeric[i])):
            passed = False
    return passed, engine, numeric
```

The function hands back three things at once, separated by commas, and the caller can catch them in three names or print them together. Here it is on an expression where a node is reused: *a* = *w*·*b*, and then *a*·*a* + *a*, so *a* has three routes back to the error.

```python
def shared(k):
    a = k[0] * k[1]
    return a * a + a
print(gradient_check(shared, [1.639, 1.31]))
```

```
(True, [6.9353758, 8.67716102], [6.93537579898873, 8.6771610199321])
```

The engine says 6.9353758 and 8.67716102; the numerical slopes say 6.93537579898873 and 8.6771610199321. They agree far past six decimals. The engine is exact at the current knobs, up to the rounding of the last digit of the computer's arithmetic; the numerical slope is an approximation that happens to be a very good one here. In the exercises the engine is run against twenty expressions like this one, nine of them with a node used along more than one route, and it passes all twenty. The same twenty expressions, run against an engine where that one `+=` has been replaced by `=`, catch it in exactly those nine and miss it in the other eleven. A test only catches the mistake if it gives the mistake a chance to happen.

It is worth being clear about what the engine has and has not done. It has not found the formula for the slope. It has found a number, the slope at the knob settings we gave it. Change a knob and the graph must be built again with a new forward pass, and a new backward pass must be run. That is all we ever need for descent, which asks only for the slope where it stands.

&nbsp;

Here is the training loop that the engine makes possible. It works for any machine and any number of knobs, provided the error is written using `Value` arithmetic.

```python
def train(loss_fn, knobs, lr, steps):
    ws = []
    for k in knobs:
        ws.append(Value(k))
    losses = []
    for step in range(steps):
        L = loss_fn(ws)
        L.backward()
        for w in ws:
            w.data -= lr * w.grad
        losses.append(L.data)
    final = []
    for w in ws:
        final.append(w.data)
    return final, losses
```

Look at the loop in the middle. Each step builds the error from the current knobs, which is the forward pass; runs the backward pass; and moves every knob a small step against its slope. We recognise that last line. It is the Key we met in U03, Downhill: nudge every knob a little in the direction that lowers the error. In U03 the nudge was the learning rate times a slope we had derived on paper; in U04 and U05 it was the learning rate times a slope vector we had derived on paper and typed into `bench.linear.grad`. Here it is the learning rate times `w.grad`. The Finder is the same descent it always was. The only thing that moved is where the slope comes from.

We give it the one-knob machine of U02 first, with twenty points from `bench.scatter.line` (true slope 2, noise 0.1, seed 2).

```python
xs, ys = line(20, 2.0, 0.0, 0.1, seed=2)
def loss_onek(k):
    total = 0
    for i in range(len(xs)):
        total = total + (k[0] * xs[i] - ys[i]) ** 2
    return total / len(xs)
knobs, losses = train(loss_onek, [0.0], 0.5, 200)
print(knobs, losses[0], losses[-1])
```

```
[2.015945986317182] 1.099289906110247 0.009730703997960393
```

The error falls from about 1.10 to about 0.0097 in two hundred steps with learning rate 0.5, and the knob settles at 2.015946. The closed form for this machine, the sum of *x* times *y* over the sum of *x* squared, gives 2.015946 as well. Nowhere in this code did we write a slope.

Then the rest, with the same `train` and the same learning rate, each on its own data with one seed. The two-knob line of U03, on twenty points (seed 3), finishes at *w* = 1.557699 and *b* = 0.514293 after three hundred steps; the normal equations of U05 give the same two numbers. The linear model of U04 with three inputs and an offset, on thirty examples (seed 4), finishes after four hundred steps at 0.986525, −2.044201, 0.445862 and 0.317094, and the normal equations agree in every digit shown. The curve fitter of U05, with powers up to *x*³, on thirty points (seed 5), is the slowest to settle; after four thousand steps it finishes at −1.931956, 0.009118, 0.43168 and 0.973486, again matching the normal equations to six decimals. Four machines, one loop, no slope derived by hand.

&nbsp;

The operation counts promised that the engine would beat numerical slopes. Counting operations and timing a program are different things, so we time it, on one processor core. The machine is a linear model with no offset and *d* knobs, on twenty examples (seed 7), and we time one slope step each way: numerical slopes with the error written in plain numbers, one extra run per knob, against one forward and one backward pass through the engine.

| knobs | one plain run (ms) | numerical slopes (ms) | engine (ms) | numerical ÷ engine |
|---|---|---|---|---|
| 1 | 0.003 | 0.007 | 0.161 | 0.04 |
| 10 | 0.013 | 0.118 | 1.029 | 0.11 |
| 100 | 0.109 | 7.549 | 10.883 | 0.69 |
| 1,000 | 0.905 | 993.192 | 158.540 | 6.26 |

The first rows are not what the counting led us to expect, and the reason is worth understanding. At one knob the engine is more than twenty times slower than numerical slopes. At a hundred knobs it is still slower. Every node in our engine is a Python instance with five attributes and two lists, made and later collected, and one engine step at a hundred knobs takes about a hundred times as long as one plain run of the machine, where the counting said it should take about five. That overhead is a fixed multiple; it does not grow with the knob count. What does grow is visible down the columns. From 10 knobs to 100, numerical slopes took 64 times as long, and from 100 to 1,000, 132 times as long, because each tenfold increase in knobs makes each run ten times bigger and also ten times as many runs. Over the same steps the engine took about 11 and about 15 times as long, roughly in proportion to the size of the calculation. By a thousand knobs the engine is more than six times faster, and the gap widens with every knob added. The slopes from the two methods never differ by more than 0.0000005. Libraries that do this for a living cut the overhead by making each node a whole table of numbers rather than one, which is a story for U20; the shape of the curves is the part that will not change.

&nbsp;

Our engine knows four kinds of step: adding, multiplying, dividing and raising to a fixed power, with subtracting and turning negative as relatives of the first two. Every machine we have built so far is made from those, and every one of them gives one definite answer for each input. Neither of those will stay true for long. U07 brings chance into the machines, with answers that are drawn rather than computed. U08 builds an error for machines whose answers are a matter of chance, and that error needs two new kinds of step, each of which will become a new kind of node in this same engine, with its own local slope. When they arrive, nothing else in the engine will need to change: a node will still know its parents and its local slopes, and the backward pass will still walk the stamps in reverse, multiplying and adding.
