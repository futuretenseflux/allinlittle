"""E3: Grokking on modular addition (a + b) mod p.

A one-hidden-layer MLP on embedded inputs, trained full-batch with AdamW and
strong weight decay on a fraction of all p*p pairs. We log train/test accuracy
and report the step where train acc first crosses 99% and where test acc first
crosses 95%. Delayed generalisation = the second happens long after the first.

usage: python e3_grokking.py --p 97 --frac 0.4 --seed 0 --steps 20000
"""
import argparse, time, os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)

ap = argparse.ArgumentParser()
ap.add_argument("--p", type=int, default=97)
ap.add_argument("--frac", type=float, default=0.4)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--steps", type=int, default=20000)
ap.add_argument("--d", type=int, default=128)        # embedding width
ap.add_argument("--hidden", type=int, default=256)   # hidden width
ap.add_argument("--lr", type=float, default=1e-3)
ap.add_argument("--wd", type=float, default=1.0)
ap.add_argument("--log_every", type=int, default=100)
args = ap.parse_args()

torch.manual_seed(args.seed)
p = args.p

# ---- data: every pair (a, b), label (a+b) mod p, random split ----
a = torch.arange(p).repeat_interleave(p)
b = torch.arange(p).repeat(p)
y = (a + b) % p
perm = torch.randperm(p * p)
n_train = int(args.frac * p * p)
tr, te = perm[:n_train], perm[n_train:]


class MLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb = nn.Embedding(p, args.d)
        self.fc1 = nn.Linear(2 * args.d, args.hidden)
        self.fc2 = nn.Linear(args.hidden, p)

    def forward(self, a, b):
        x = torch.cat([self.emb(a), self.emb(b)], dim=-1)
        return self.fc2(F.relu(self.fc1(x)))


model = MLP()
opt = torch.optim.AdamW(model.parameters(), lr=args.lr,
                        weight_decay=args.wd, betas=(0.9, 0.98))


def acc(idx):
    with torch.no_grad():
        return (model(a[idx], b[idx]).argmax(-1) == y[idx]).float().mean().item()


t0 = time.time()
train_cross = test_cross = None
for step in range(1, args.steps + 1):
    logits = model(a[tr], b[tr])
    loss = F.cross_entropy(logits, y[tr])
    opt.zero_grad()
    loss.backward()
    opt.step()
    if step % args.log_every == 0 or step == 1:
        tra, tea = acc(tr), acc(te)
        if train_cross is None and tra >= 0.99:
            train_cross = step
        if test_cross is None and tea >= 0.95:
            test_cross = step
        if step % (args.log_every * 10) == 0 or step == 1:
            print(f"step {step:6d} loss {loss.item():.4f} train {tra:.3f} "
                  f"test {tea:.3f}  ({time.time()-t0:.0f}s)", flush=True)
        if test_cross is not None and step >= test_cross + 5 * args.log_every:
            break  # grokked; stop a little after

print(f"RESULT p={p} frac={args.frac} seed={args.seed} d={args.d} h={args.hidden} "
      f"lr={args.lr} wd={args.wd} train99_step={train_cross} test95_step={test_cross} "
      f"final_train={acc(tr):.3f} final_test={acc(te):.3f} steps_run={step} "
      f"time={time.time()-t0:.1f}s", flush=True)
