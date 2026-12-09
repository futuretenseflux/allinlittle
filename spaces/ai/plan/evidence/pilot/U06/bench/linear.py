"""bench.linear (U04-U05) -- MINIMAL STAND-IN for the U06 pilot (lstsq only)."""
import numpy as np


def lstsq(X, y):
    """Least squares with a column of ones: returns (w, b) from the normal equations."""
    X = np.asarray(X, dtype=float)
    N = X.shape[0]
    X1 = np.concatenate([X, np.ones((N, 1))], axis=1)  # (N, d+1)
    wb = np.linalg.solve(X1.T @ X1, X1.T @ np.asarray(y, dtype=float))
    return wb[:-1], wb[-1]
