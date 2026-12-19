"""Compare the payoff of one choice across repeated batches of ten trials.

From spaces/rl, run `python3 -m bench.samples --seed 2026`.
"""

import argparse
from fractions import Fraction
from math import comb
from random import Random
from statistics import mean, pvariance


PAYOFF = 20
WIN_PROBABILITY = Fraction(1, 20)
DRAWS = 10
COPIES = 10


def exact_rare():
    """Return the exact mean payoff, variance of a batch mean, and P(no wins)."""
    amounts = []
    probabilities = []
    for wins in range(DRAWS + 1):
        amounts.append(Fraction(wins * PAYOFF, DRAWS))
        probabilities.append(
            comb(DRAWS, wins)
            * WIN_PROBABILITY**wins
            * (1 - WIN_PROBABILITY) ** (DRAWS - wins)
        )

    expected = sum(amount * chance for amount, chance in zip(amounts, probabilities))
    variance = sum(
        (amount - expected) ** 2 * chance
        for amount, chance in zip(amounts, probabilities)
    )
    return expected, variance, probabilities[0]


def simulate(seed, batches):
    """Return the batch means before and after repeating each batch's entries."""
    rng = Random(seed)
    probability = float(WIN_PROBABILITY)
    original_means = []
    copied_means = []
    for _ in range(batches):
        rewards = []
        for _ in range(DRAWS):
            reward = PAYOFF if rng.random() < probability else 0
            rewards.append(reward)

        original_means.append(sum(rewards) / len(rewards))
        copied_rewards = rewards * COPIES
        copied_means.append(sum(copied_rewards) / len(copied_rewards))

    return original_means, copied_means


def summarize(batch_means):
    """Estimate mean payoff, variance of a batch mean, and P(no wins)."""
    return (
        mean(batch_means),
        pvariance(batch_means),
        batch_means.count(0) / len(batch_means),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=2026, help="random seed (default 2026)")
    parser.add_argument(
        "--batches", type=int, default=10_000, help="number of batches (default 10000)"
    )
    args = parser.parse_args()
    if args.batches < 1:
        parser.error("--batches must be positive")

    original, copied = simulate(args.seed, args.batches)
    exact = exact_rare()
    choices = (
        ("Steady", DRAWS, (1, 0, 0), (1, 0, 0)),
        ("Rare", DRAWS, exact, summarize(original)),
        ("Rare, copied", DRAWS * COPIES, exact, summarize(copied)),
    )

    print(f"Seed {args.seed}, batches per choice {args.batches:,}")
    print(f"Each rare batch has {DRAWS} independent trials. Its copies reuse those trials.")
    print("Simulated variance divides by the number of batches.")
    print()
    print(
        "Choice        Source     Entries  Source trials"
        "   Mean payoff  Variance of mean   Empty fraction"
    )
    for choice, entries, prediction, simulation in choices:
        for source, results in (("Exact", prediction), ("Simulated", simulation)):
            expected, variance, empty = (float(result) for result in results)
            print(
                f"{choice:<13} {source:<9} {entries:>8} {DRAWS:>14} "
                f"{expected:>13.6f} {variance:>17.6f} {empty:>16.6f}"
            )


if __name__ == "__main__":
    main()
