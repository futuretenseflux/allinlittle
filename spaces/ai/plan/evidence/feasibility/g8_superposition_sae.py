"""G8: toy model of superposition (20 sparse features -> 5 dims -> ReLU readout),
then a sparse autoencoder (L1) on the 5-D hidden activations. Count how many of the
true feature directions (columns of W) are matched by a dictionary atom with cosine > 0.9."""
import sys, time, torch, torch.nn as nn
torch.set_num_threads(1)
NF, NH = 20, 5
P_ACTIVE = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05     # feature sparsity
DICT = int(sys.argv[2]) if len(sys.argv) > 2 else 40              # SAE dictionary size
L1 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3

def batch(n):   # each feature on with prob P_ACTIVE, magnitude U(0,1)
    return torch.rand(n, NF) * (torch.rand(n, NF) < P_ACTIVE)

# ---- 1. toy model: x -> h = W x -> x' = ReLU(W^T h + b) ----
torch.manual_seed(0); t0 = time.time()
W = nn.Parameter(torch.randn(NH, NF) * 0.3); b = nn.Parameter(torch.zeros(NF))
opt = torch.optim.Adam([W, b], lr=3e-3)
for step in range(10000):
    x = batch(1024); xr = torch.relu(x @ W.T @ W + b)
    loss = ((xr - x) ** 2).sum(1).mean()
    opt.zero_grad(); loss.backward(); opt.step()
W = W.detach(); norms = W.norm(dim=0)
represented = norms > 0.5
print(f"toy model: loss {loss.item():.4f}, {int(represented.sum())}/{NF} features with ||W_i|| > 0.5 "
      f"in {NH} dims ({time.time()-t0:.1f}s)")
Wn = W / norms
cos = (Wn.T @ Wn).fill_diagonal_(0)
cr = cos[represented][:, represented]
print(f"  cosine between feature directions: max {cr.max():.2f}, min {cr.min():.2f} (20 directions in 5-D cannot be orthogonal)")

# ---- 2. sparse autoencoder on hidden activations h ----
t1 = time.time(); torch.manual_seed(1)
enc = nn.Linear(NH, DICT); dec = nn.Parameter(torch.randn(NH, DICT)); bd = torch.zeros(NH)   # no learned decoder bias: data is a cone from the origin
with torch.no_grad(): enc.weight.copy_((dec / dec.norm(dim=0)).T); enc.bias.zero_()   # tied init
opt = torch.optim.Adam(list(enc.parameters()) + [dec], lr=3e-3)
for step in range(20000):
    h = batch(1024) @ W.T
    D = dec / dec.norm(dim=0)                       # unit-norm dictionary atoms
    z = torch.relu(enc(h - bd)); hr = z @ D.T + bd
    loss = ((hr - h) ** 2).sum(1).mean() + L1 * z.abs().sum(1).mean()
    opt.zero_grad(); loss.backward(); opt.step()
D = (dec / dec.norm(dim=0)).detach()
with torch.no_grad():
    h = batch(10000) @ W.T; z = torch.relu(enc(h - bd)); hr = z @ D.T + bd
    fvu = ((hr - h) ** 2).sum() / ((h - h.mean(0)) ** 2).sum()
    alive = (z > 0).any(0)
best = (Wn.T @ D).max(1).values                     # best atom cosine for each true feature
print(f"SAE: dict {DICT}, L1 {L1}: recon frac. variance unexplained {fvu:.3f}, mean active atoms/input "
      f"{(z > 0).float().sum(1).mean():.2f}, alive atoms {int(alive.sum())} ({time.time()-t1:.1f}s)")
print(f"  best cosine per true feature: {[round(v, 2) for v in best.tolist()]}")
print(f"  recovered (cos > 0.9): {int((best > 0.9).sum())}/{NF} features; "
      f"{int((best[represented] > 0.9).sum())}/{int(represented.sum())} of the represented ones")
print(f"total {time.time()-t0:.1f}s")
