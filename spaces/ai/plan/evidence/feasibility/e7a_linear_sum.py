"""E7a: a linear model y = w1*a + w2*b learns the sum by gradient descent, plain Python."""
import random, time

random.seed(0)
t0 = time.time()
w1, w2 = random.uniform(-1, 1), random.uniform(-1, 1)
print(f"start: w1={w1:.4f} w2={w2:.4f}")
lr = 0.1
for step in range(1, 2001):
    a, b = random.uniform(-1, 1), random.uniform(-1, 1)    # one random pair per step (SGD)
    err = (w1 * a + w2 * b) - (a + b)                      # prediction - target
    w1 -= lr * 2 * err * a                                 # d(err^2)/dw1 = 2*err*a
    w2 -= lr * 2 * err * b
    if step in (1, 10, 50, 100, 200, 500, 1000, 2000):
        print(f"step {step:5d}: w1={w1:.6f} w2={w2:.6f} sq.err={err*err:.2e}")
print(f"check: 123+456 -> {w1*123 + w2*456:.4f}   time {time.time()-t0:.3f}s")
