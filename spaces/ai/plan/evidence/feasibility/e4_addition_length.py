"""E4: a small transformer learns addition written as text ("123+45=168$"),
trained on operands of up to 3 digits. We test exact-match on 3-digit sums
(in distribution) and 4- and 5-digit sums (out of distribution, longer than
anything seen), and compare plain vs reversed answer digits ("123+45=861$").

usage: python e4_addition_length.py --reverse 0|1 [--steps 6000]
"""
import argparse, os, random, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)
ap = argparse.ArgumentParser()
ap.add_argument("--reverse", type=int, default=0)
ap.add_argument("--steps", type=int, default=6000)
ap.add_argument("--d", type=int, default=128)
ap.add_argument("--layers", type=int, default=2)
ap.add_argument("--batch", type=int, default=128)
ap.add_argument("--lr", type=float, default=1e-3)
ap.add_argument("--eval_every", type=int, default=250)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--cosine", type=int, default=1)    # 1 = cosine LR decay + grad clipping (stabler)
args = ap.parse_args()
torch.manual_seed(args.seed); random.seed(args.seed)

VOCAB = list("0123456789+=$")       # '$' ends the answer, and pads
stoi = {c: i for i, c in enumerate(VOCAB)}
PAD = stoi["$"]
T = 32                               # positions available (5-digit problems need 19)

def rand_num(max_digits):
    n = random.randint(1, max_digits)
    return random.randint(10 ** (n - 1) if n > 1 else 0, 10 ** n - 1)

def fixed_num(digits):
    return random.randint(10 ** (digits - 1), 10 ** digits - 1)

def make(a, b):
    ans = str(a + b)
    if args.reverse: ans = ans[::-1]
    return f"{a}+{b}=", ans + "$"

L = 14                               # longest training string: '999+999=1998$' is 13 chars

def train_batch(n):
    xs, ys = [], []
    for _ in range(n):
        p, ans = make(rand_num(3), rand_num(3))
        s = [stoi[c] for c in p + ans]
        x = s[:-1] + [PAD] * (L - len(s) + 1)       # pad only to the longest training problem
        y = [-1] * (len(p) - 1) + s[len(p):] + [-1] * (L - len(s) + 1)  # loss on answer only
        xs.append(x); ys.append(y)
    return torch.tensor(xs), torch.tensor(ys)


class Block(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, 4, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
        self.register_buffer("mask", torch.triu(torch.ones(T, T, dtype=torch.bool), 1))
    def forward(self, x):
        t = x.size(1); h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=self.mask[:t, :t], need_weights=False)[0]
        return x + self.mlp(self.ln2(x))

class GPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(len(VOCAB), args.d), nn.Embedding(T, args.d)
        self.blocks = nn.Sequential(*[Block(args.d) for _ in range(args.layers)])
        self.ln, self.head = nn.LayerNorm(args.d), nn.Linear(args.d, len(VOCAB))
    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.size(1)))
        return self.head(self.ln(self.blocks(x)))

model = GPT()
opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, args.steps, eta_min=args.lr / 20) if args.cosine else None


@torch.no_grad()
def exact_match(digits, n=500):
    """Greedy-decode n problems whose two operands both have `digits` digits."""
    model.eval()
    probs = [make(fixed_num(digits), fixed_num(digits)) for _ in range(n)]
    idx = torch.tensor([[stoi[c] for c in p] for p, _ in probs])   # same prompt length
    for _ in range(digits + 2):
        nxt = model(idx)[:, -1].argmax(-1, keepdim=True)
        idx = torch.cat([idx, nxt], 1)
    plen = len(probs[0][0]); correct = 0
    for row, (_, ans) in zip(idx.tolist(), probs):
        out = "".join(VOCAB[i] for i in row[plen:])
        out = out[: out.index("$") + 1] if "$" in out else out
        correct += out == ans
    model.train()
    return correct / n

t0 = time.time()
hit95 = hit99 = None
for step in range(1, args.steps + 1):
    x, y = train_batch(args.batch)
    loss = F.cross_entropy(model(x).reshape(-1, len(VOCAB)), y.reshape(-1), ignore_index=-1)
    opt.zero_grad(); loss.backward()
    if args.cosine: torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    if sched: sched.step()
    if step % args.eval_every == 0:
        a3 = exact_match(3, 300)
        if hit95 is None and a3 >= 0.95: hit95 = step
        if hit99 is None and a3 >= 0.99: hit99 = step
        print(f"step {step:5d} loss {loss.item():.4f} 3-digit exact {a3:.3f} ({time.time()-t0:.0f}s)", flush=True)

train_time = time.time() - t0
res = {d: exact_match(d, 1000) for d in (1, 2, 3, 4, 5)}
print("final exact-match by operand length:", {k: round(v, 3) for k, v in res.items()})
print(f"RESULT reverse={args.reverse} cosine={args.cosine} steps={args.steps} d={args.d} layers={args.layers} "
      f"step_3digit_95={hit95} step_3digit_99={hit99} acc3={res[3]:.3f} acc4={res[4]:.3f} "
      f"acc5={res[5]:.3f} train_time={train_time:.1f}s total={time.time()-t0:.1f}s")
