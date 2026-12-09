"""E2: a character-level tiny GPT trained on names.txt, from scratch in PyTorch.

usage: python e2_tiny_gpt.py [--n_embd 64] [--n_layer 2] [--steps 3000] [--samples 10]
Also used by E7 (scaling study) with different --n_embd.
"""
import argparse, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)
ap = argparse.ArgumentParser()
ap.add_argument("--n_embd", type=int, default=64)
ap.add_argument("--n_layer", type=int, default=2)
ap.add_argument("--n_head", type=int, default=4)
ap.add_argument("--steps", type=int, default=3000)
ap.add_argument("--batch", type=int, default=32)
ap.add_argument("--lr", type=float, default=3e-3)
ap.add_argument("--samples", type=int, default=10)
ap.add_argument("--seed", type=int, default=0)
args = ap.parse_args()
torch.manual_seed(args.seed)

# ---- data: each name becomes "." + name + "." ; '.' is start/end token ----
here = os.path.dirname(os.path.abspath(__file__))
words = [w.strip() for w in open(os.path.join(here, "names.txt")) if w.strip()]
chars = sorted(set("".join(words)))
stoi = {c: i + 1 for i, c in enumerate(chars)}; stoi["."] = 0
itos = {i: c for c, i in stoi.items()}
V = len(stoi)
T = max(len(w) for w in words) + 1          # context length

def encode(w):  # input = ".name", target = "name." ; pad targets with -1
    x = [0] + [stoi[c] for c in w]
    y = [stoi[c] for c in w] + [0]
    x += [0] * (T - len(x)); y += [-1] * (T - len(y))
    return x, y

g = torch.Generator().manual_seed(42)
perm = torch.randperm(len(words), generator=g).tolist()
n_val = 2000
val_w = [words[i] for i in perm[:n_val]]; train_w = [words[i] for i in perm[n_val:]]
def tensors(ws):
    xy = [encode(w) for w in ws]
    return torch.tensor([a for a, _ in xy]), torch.tensor([b for _, b in xy])
Xtr, Ytr = tensors(train_w); Xva, Yva = tensors(val_w)


class Block(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, h, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
        self.register_buffer("mask", torch.triu(torch.ones(T, T, dtype=torch.bool), 1))

    def forward(self, x):
        t = x.size(1)
        h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=self.mask[:t, :t], need_weights=False)[0]
        return x + self.mlp(self.ln2(x))


class GPT(nn.Module):
    def __init__(self, d, L, h):
        super().__init__()
        self.tok, self.pos = nn.Embedding(V, d), nn.Embedding(T, d)
        self.blocks = nn.Sequential(*[Block(d, h) for _ in range(L)])
        self.ln, self.head = nn.LayerNorm(d), nn.Linear(d, V)

    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.size(1)))
        return self.head(self.ln(self.blocks(x)))


model = GPT(args.n_embd, args.n_layer, args.n_head)
n_params = sum(p.numel() for p in model.parameters())
opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, args.steps, eta_min=args.lr / 10)

def loss_on(X, Y):
    return F.cross_entropy(model(X).reshape(-1, V), Y.reshape(-1), ignore_index=-1)

@torch.no_grad()
def evaluate():
    model.eval()
    i = torch.randint(len(Xtr), (n_val,), generator=g)
    tr, va = loss_on(Xtr[i], Ytr[i]).item(), loss_on(Xva, Yva).item()
    model.train(); return tr, va

t0 = time.time()
tr0, va0 = evaluate()
print(f"params {n_params}  vocab {V}  T {T}  train names {len(train_w)}")
print(f"start: train loss {tr0:.4f} val loss {va0:.4f}  (uniform = {torch.log(torch.tensor(V*1.)).item():.4f})")
for step in range(1, args.steps + 1):
    i = torch.randint(len(Xtr), (args.batch,))
    loss = loss_on(Xtr[i], Ytr[i])
    opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    if step % 500 == 0:
        print(f"step {step} batch loss {loss.item():.4f} ({time.time()-t0:.0f}s)", flush=True)
tr1, va1 = evaluate()
train_time = time.time() - t0
print(f"end: train loss {tr1:.4f} val loss {va1:.4f}")

@torch.no_grad()
def sample():
    model.eval()
    idx = torch.zeros(1, 1, dtype=torch.long)
    out = []
    while len(out) < T - 1:
        p = F.softmax(model(idx)[0, -1], -1)
        c = torch.multinomial(p, 1).item()
        if c == 0: break
        out.append(itos[c]); idx = torch.cat([idx, torch.tensor([[c]])], 1)
    return "".join(out)

train_set = set(words)
names = [sample() for _ in range(args.samples)]
for n in names:
    print(f"  {n:15s} {'(in training data)' if n in train_set else '(new)'}")
print(f"RESULT n_embd={args.n_embd} n_layer={args.n_layer} params={n_params} steps={args.steps} "
      f"val_start={va0:.4f} val_end={va1:.4f} train_end={tr1:.4f} train_time={train_time:.1f}s "
      f"total_time={time.time()-t0:.1f}s")
