"""bench.check (U03) -- MINIMAL STAND-IN written for the U06 pilot."""


def numeric_slope(f, w, h=1e-6):
    """Slope of f at w, measured over a small step to each side of w."""
    return (f(w + h) - f(w - h)) / (2 * h)


def forward_slope(f, w, h=1e-6):
    """One-sided version: one extra run of f beyond f(w)."""
    return (f(w + h) - f(w)) / h
