"""G7: DDPM (noise prediction, ancestral sampler) and flow matching (straight paths,
Euler sampler) on hand-made 2-D two-moons data. Compare samples to data by energy distance."""
import math, time, sys, numpy as np, torch, torch.nn as nn
torch.set_num_threads(1); torch.manual_seed(0)

def two_moons(n, noise=0.08, seed=None):
    g = torch.Generator().manual_seed(seed) if seed is not None else None
    t = torch.rand(n, generator=g) * math.pi; top = torch.rand(n, generator=g) < 0.5
    x = torch.where(top, torch.cos(t), 1 - torch.cos(t)); y = torch.where(top, torch.sin(t), 0.5 - torch.sin(t))
    pts = torch.stack([x - 0.5, y - 0.25], 1) * 1.5      # roughly centred, unit-ish scale
    return pts + noise * torch.randn(n, 2, generator=g)

def mmd(a, b, bw=0.1):   # squared MMD, Gaussian kernel of width bw (sensitive to fine structure)
    k = lambda u, v: torch.exp(-torch.cdist(u, v) ** 2 / (2 * bw * bw)).mean()
    return (k(a, a) + k(b, b) - 2 * k(a, b)).item()

def energy_distance(a, b):   # 2E|a-b| - E|a-a'| - E|b-b'|  (0 iff same distribution)
    return (2 * torch.cdist(a, b).mean() - torch.cdist(a, a).mean() - torch.cdist(b, b).mean()).item()

FREQS = torch.tensor([1., 2., 4., 8., 16.]) * math.pi
class MLP(nn.Module):   # input: point (2) + sinusoidal time features (10) -> 2
    def __init__(self, h=128):
        super().__init__()
        self.f = nn.Sequential(nn.Linear(2 + 2 * len(FREQS), h), nn.SiLU(), nn.Linear(h, h), nn.SiLU(),
                               nn.Linear(h, h), nn.SiLU(), nn.Linear(h, 2))
    def forward(self, x, t):   # t in [0,1], shape (n,)
        ft = t[:, None] * FREQS
        return self.f(torch.cat([x, torch.sin(ft), torch.cos(ft)], 1))

def train(model, loss_fn, steps, bs=256, lr=1e-3):
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for i in range(steps):
        loss = loss_fn(model, two_moons(bs))
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return loss.item()

# ---------------- DDPM ----------------
T = 100
betas = torch.linspace(1e-4, 0.15, T); alphas = 1 - betas; abar = torch.cumprod(alphas, 0)

def ddpm_loss(model, x0):
    t = torch.randint(0, T, (len(x0),)); eps = torch.randn_like(x0)
    xt = abar[t].sqrt()[:, None] * x0 + (1 - abar[t]).sqrt()[:, None] * eps
    return ((model(xt, t.float() / T) - eps) ** 2).mean()

@torch.no_grad()
def ddpm_sample(model, n):
    x = torch.randn(n, 2)
    for t in reversed(range(T)):
        eps = model(x, torch.full((n,), t / T))
        x = (x - betas[t] / (1 - abar[t]).sqrt() * eps) / alphas[t].sqrt()
        if t > 0: x = x + betas[t].sqrt() * torch.randn_like(x)
    return x

# ---------------- flow matching ----------------
def fm_loss(model, x1):
    x0 = torch.randn_like(x1); t = torch.rand(len(x1))
    xt = (1 - t)[:, None] * x0 + t[:, None] * x1
    return ((model(xt, t) - (x1 - x0)) ** 2).mean()

@torch.no_grad()
def fm_sample(model, n, steps=100):
    x = torch.randn(n, 2)
    for i in range(steps): x = x + model(x, torch.full((n,), i / steps)) / steps
    return x

if __name__ == '__main__':
    STEPS = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    N = 2000
    real_a, real_b = two_moons(N, seed=1), two_moons(N, seed=2)
    noise = torch.randn(N, 2)
    print(f"real vs real  : energy {energy_distance(real_a, real_b):.4f}  MMD(bw .1) {mmd(real_a, real_b):.4f}")
    print(f"noise vs real : energy {energy_distance(noise, real_a):.4f}  MMD(bw .1) {mmd(noise, real_a):.4f}")
    out = {}
    for name, loss_fn, sampler in (("DDPM", ddpm_loss, ddpm_sample), ("flow matching", fm_loss, fm_sample)):
        torch.manual_seed(0); m = MLP(); t = time.time()
        final = train(m, loss_fn, STEPS); tt = time.time() - t
        t = time.time(); s = sampler(m, N); ts = time.time() - t
        out[name] = s
        print(f"{name:14s}: train {STEPS} steps {tt:.1f}s (last loss {final:.3f}), sample {N} pts {ts:.2f}s, "
              f"vs real: energy {energy_distance(s, real_a):.4f}  MMD(bw .1) {mmd(s, real_a):.4f}", flush=True)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(12, 4), sharex=True, sharey=True)
    for a, (title, pts) in zip(ax, [("real data", real_a)] + list(out.items())):
        a.scatter(pts[:, 0], pts[:, 1], s=2); a.set_title(title); a.set_aspect("equal")
    ax[0].set_xlim(-3, 3); ax[0].set_ylim(-2.5, 2.5)
    plt.tight_layout(); plt.savefig("g7_samples.png", dpi=80); print("wrote g7_samples.png")
