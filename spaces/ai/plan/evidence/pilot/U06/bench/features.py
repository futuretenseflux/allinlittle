"""bench.features (U05) -- MINIMAL STAND-IN for the U06 pilot."""
import numpy as np


def powers(x, degree):
    """Columns x**1 ... x**degree for an array x; shape (N, degree)."""
    x = np.asarray(x, dtype=float)
    return np.stack([x ** k for k in range(1, degree + 1)], axis=1)  # (N, degree)
