---
title: Repeating the batch
---

Six thousand empty batches out of ten thousand is a prediction rounded to the nearest thousand. The more precise probability of an empty batch gives about 5,987. The count itself will fluctuate from one experiment to the next, as the total payment fluctuates from one batch to the next.

A {term: simulation} makes new records using instructions for the rule. In Python, `Random` makes a generator whose `random()` instruction supplies numbers from 0 up to 1 with approximately uniform chances, so values below 0.05 occur about one time in twenty. The generator follows a repeatable sequence. A {term: seed} is a number that selects where the generator begins. Run the first box and it prints the opening rare record.

:::python
```python
from random import Random

def rare_batch(generator, size):
    rewards = []
    for trial in range(size):
        reward = 0
        if generator.random() < 0.05:
            reward = 20
        rewards.append(reward)
    return rewards

seed = 2026
print(rare_batch(Random(seed), 10))
```
`range(size)` gives the loop as many passes as there are trials. `append` puts one reward at the end of the list.
:::

The first box defines a {term: function}, a named set of instructions we can call with a generator and a batch size. The word `return` hands the finished list back to the caller. Running code in these boxes from the top lets later boxes use earlier definitions. Below, we start the sequence again at the same seed, but make one generator for the entire experiment. Starting a new generator at 2026 inside the loop would give ten thousand copies of the first batch.

:::python
```python
generator = Random(seed)
number_of_batches = 10000
means = []
empty = 0
for batch_number in range(number_of_batches):
    rewards = rare_batch(generator, 10)
    mean = sum(rewards) / len(rewards)
    means.append(mean)
    if mean == 0:
        empty = empty + 1
    copied = []
    for reward in rewards:
        copied.extend([reward] * 10)
    assert sum(copied) / len(copied) == mean

print(seed, number_of_batches)
print(empty, empty / number_of_batches)
print(sum(means) / number_of_batches)
print(sum((x - 1)**2 for x in means) / len(means))
```
`sum` adds the entries and `len` counts them. `extend` adds a whole list, here ten copies of the reward. `assert` stops the program if the two means differ.
:::

This run prints 6,001 empty batches, a fraction of 0.6001, and an average of batch means of 0.9988. The calculation of an expectation by averaging simulated draws is called {term: Monte Carlo estimation}. Each batch mean estimates 1 from ten draws, and averaging all ten thousand means estimates the same number from a hundred thousand draws. Running ten thousand batches also estimates a *different* quantity, the chance of an empty batch. For that calculation each batch contributes 1 if it is empty and 0 otherwise.

For a check, record the seed, batch size and number of batches with the results. Change the seed to 2027 in the first box and run both boxes again. Compare the two empty fractions with 0.5987 and the two averages with 1. The copied rows are a stronger test. Since every copied mean must agree exactly with its source mean, a single disagreement shows a mistake in the calculation. The last line checks the variance too. Here `**2` squares each gap from the known mean of 1 before we average. The result for seed 2026 is 1.9088, close to 1.9.

If the law were hidden again and all we had was the opening line of zeros, no simulation of that law would be available. A way to get at the uncertainty would have to work from one record.

:::try P8 answer="0" ask="What mean do you always get by resampling ten zeros?"
**Work with one sample.** Put the opening ten rare rewards in a list. Draw a position uniformly, record its reward, and allow that position to be drawn again. Do this ten times and find the mean of the new list. What means can this procedure produce? Compare the spread of these means with the spread calculated for ten fresh trials.
:::hint
The draw changes the position. Check whether changing positions changes their values.
:::
:::hint
Look for a fresh ten-trial mean of positive probability that might never appear in the resampled lists.
:::
:::solution
Every entry in the new list is zero and every mean is zero. There is no spread. For ten fresh trials, the mean can be 2 with probability about 0.315, for example. The fresh means have variance 1.9.
:::
:::taught
Reusing a record to recreate chance can miss outcomes the record never contains.
:::
:::
