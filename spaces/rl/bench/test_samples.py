"""From spaces/rl, run `python3 -m unittest bench.test_samples`."""

import unittest
from fractions import Fraction

from bench.samples import exact_rare, simulate, summarize


class SampleChecks(unittest.TestCase):
    def test_exact_batch_matches_hand_calculation(self):
        self.assertEqual(exact_rare(), (1, Fraction(19, 10), Fraction(19, 20) ** 10))

    def test_copies_preserve_each_batch_mean(self):
        original, copied = simulate(seed=2026, batches=100)
        self.assertIn(0, original)
        self.assertIn(2, original)
        self.assertEqual(copied, original)

    def test_seeded_simulation_approaches_the_exact_values(self):
        original, _ = simulate(seed=2026, batches=10_000)
        mean_payoff, variance, empty = summarize(original)
        self.assertAlmostEqual(mean_payoff, 1, delta=0.05)
        self.assertAlmostEqual(variance, 1.9, delta=0.10)
        self.assertAlmostEqual(empty, float(Fraction(19, 20) ** 10), delta=0.02)
