"""G9: (a) 10-armed Bernoulli bandit: epsilon-greedy vs UCB1 vs Thompson sampling,
2000 steps, 200 runs (vectorised over runs). (b) k-means and a 2-component Gaussian
mixture fitted by EM on 2-D blobs; check the log-likelihood never decreases."""
import time, numpy as np

# ---------------- (a) bandits ----------------
def bandit(policy, runs=200, steps=2000, K=10, seed=0, eps=0.1):
    rng = np.random.default_rng(seed)
    mu = rng.uniform(0, 1, (runs, K))                 # true arm probabilities, one bandit per run
    best = mu.max(1); R = np.arange(runs)
    n = np.zeros((runs, K)); s = np.zeros((runs, K)); regret = np.zeros((runs, steps))
    for t in range(steps):
        if policy == "eps-greedy":
            est = np.where(n > 0, s / np.maximum(n, 1), np.inf)        # try every arm once first
            a = np.where(rng.random(runs) < eps, rng.integers(K, size=runs), est.argmax(1))
        elif policy == "UCB1":
            ucb = np.where(n > 0, s / np.maximum(n, 1) + np.sqrt(2 * np.log(t + 1) / np.maximum(n, 1)), np.inf)
            a = ucb.argmax(1)
        else:   # Thompson sampling with Beta(1,1) priors
            a = rng.beta(1 + s, 1 + n - s).argmax(1)
        r = rng.random(runs) < mu[R, a]
        n[R, a] += 1; s[R, a] += r
        regret[:, t] = best - mu[R, a]
    return regret.cumsum(1)

# ---------------- (b) k-means and EM for a 2-component GMM ----------------
def blobs(n=600, seed=0):
    rng = np.random.default_rng(seed)
    a = rng.multivariate_normal([0, 0], [[1, 0.6], [0.6, 1]], n // 2)
    b = rng.multivariate_normal([3, 2], [[0.5, -0.2], [-0.2, 0.8]], n - n // 2)
    return np.vstack([a, b])

def kmeans(X, k=2, iters=50, seed=0):
    rng = np.random.default_rng(seed); C = X[rng.choice(len(X), k, replace=False)]
    for i in range(iters):
        lab = ((X[:, None] - C[None]) ** 2).sum(2).argmin(1)
        newC = np.array([X[lab == j].mean(0) for j in range(k)])
        if np.allclose(newC, C): break
        C = newC
    return C, lab, i + 1

def gauss_pdf(X, m, S):
    d = X - m; Si = np.linalg.inv(S)
    return np.exp(-0.5 * np.einsum('ni,ij,nj->n', d, Si, d)) / (2 * np.pi * np.sqrt(np.linalg.det(S)))

def em(X, means, iters=100):
    k = len(means); w = np.full(k, 1 / k); S = np.array([np.cov(X.T)] * k); m = means.copy(); lls = []
    for _ in range(iters):
        p = np.stack([w[j] * gauss_pdf(X, m[j], S[j]) for j in range(k)], 1)   # E-step
        lls.append(np.log(p.sum(1)).sum())
        g = p / p.sum(1, keepdims=True)
        Nk = g.sum(0); w = Nk / len(X)                                          # M-step
        m = (g.T @ X) / Nk[:, None]
        S = np.array([((g[:, j, None] * (X - m[j])).T @ (X - m[j])) / Nk[j] for j in range(k)])
    return w, m, S, np.array(lls)

if __name__ == '__main__':
    T0 = time.time()
    for pol in ("eps-greedy", "UCB1", "Thompson"):
        t = time.time(); c = bandit(pol)
        print(f"{pol:10s} mean cumulative regret: t=100 {c[:,99].mean():6.1f}  t=500 {c[:,499].mean():6.1f}  "
              f"t=2000 {c[:,-1].mean():6.1f} (sd {c[:,-1].std():.1f})  {time.time()-t:.2f}s")
    t = time.time(); X = blobs()
    C, lab, it = kmeans(X)
    print(f"k-means: converged in {it} iterations, centres {np.round(C, 2).tolist()}")
    w, m, S, lls = em(X, C)
    diffs = np.diff(lls)
    print(f"EM: log-lik {lls[0]:.2f} -> {lls[-1]:.2f} over {len(lls)} iterations; "
          f"smallest step {diffs.min():.3e}; decreases (< -1e-9): {(diffs < -1e-9).sum()}")
    print(f"EM: weights {np.round(w, 3).tolist()}, means {np.round(m, 2).tolist()}  ({time.time()-t:.2f}s)")
    print(f"total {time.time()-T0:.1f}s")
