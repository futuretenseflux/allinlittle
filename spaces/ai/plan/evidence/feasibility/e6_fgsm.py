"""E6: fast-gradient-sign adversarial examples against the E5 MLP (run e5_digits.py first).
x_adv = clip(x + eps * sign(d loss / d x), 0, 1). As a control, the same-size
perturbation with random signs."""
import os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(1); torch.manual_seed(0)
t0 = time.time()
X, y = load_digits(return_X_y=True)
_, Xte, _, yte = train_test_split(X / 16.0, y, test_size=0.25, random_state=0, stratify=y)
x = torch.tensor(Xte, dtype=torch.float32); y = torch.tensor(yte)

mlp = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))
mlp.load_state_dict(torch.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e5_mlp.pt")))
mlp.eval()

x.requires_grad_(True)
F.cross_entropy(mlp(x), y).backward()
grad_sign = x.grad.sign()
x = x.detach()

acc = lambda inp: (mlp(inp).argmax(1) == y).float().mean().item()
print(f"{'eps':>5} | {'FGSM acc':>8} | {'random-sign acc':>15}")
rows = []
with torch.no_grad():
    for eps in [0.0, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3]:
        adv = (x + eps * grad_sign).clamp(0, 1)
        rnd = (x + eps * torch.randint(0, 2, x.shape).float().mul(2).sub(1)).clamp(0, 1)
        rows.append((eps, acc(adv), acc(rnd)))
        print(f"{eps:5.2f} | {rows[-1][1]:8.4f} | {rows[-1][2]:15.4f}")
print(f"time {time.time()-t0:.2f}s")
