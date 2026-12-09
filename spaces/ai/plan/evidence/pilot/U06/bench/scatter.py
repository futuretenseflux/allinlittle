"""bench.scatter (U02, provided generator) -- MINIMAL STAND-IN for the U06 pilot."""
import numpy as np


def line(n, w, b, noise, seed):
    """n points near the line y = w*x + b, x in [-1, 1]. Returns lists xs, ys."""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(-1, 1, n)
    ys = w * xs + b + noise * rng.normal(size=n)
    return list(xs), list(ys)
