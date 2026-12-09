"""G5: DQN on hand-written CartPole: replay buffer + target network, and an ablation
without the target network (bootstrap targets from the online network)."""
import random, time, sys, numpy as np, torch, torch.nn as nn
from g_cartpole import CartPole
torch.set_num_threads(1)

def net(): return nn.Sequential(nn.Linear(4, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 2))

def evaluate(q, seed, n=10):
    env = CartPole(10_000 + seed); tot = 0
    for _ in range(n):
        s, done = env.reset(), False
        while not done:
            with torch.no_grad(): a = q(torch.tensor(s)).argmax().item()
            s, r, done, _ = env.step(a); tot += r
    return tot / n

import os
LR, SYNC, BUF = float(os.environ.get("LR", 1e-4)), int(os.environ.get("SYNC", 500)), 50_000
def run(use_target, seed, steps=30_000, check_every=3_000, batch=64, gamma=0.99,
        lr=LR, target_sync=SYNC, buf_size=BUF, warmup=1_000):
    random.seed(seed); torch.manual_seed(seed); env = CartPole(seed)
    q, q_tgt = net(), net(); q_tgt.load_state_dict(q.state_dict())
    opt = torch.optim.Adam(q.parameters(), lr=lr)
    buf, curve = [], []
    s = env.reset()
    for t in range(1, steps + 1):
        eps = max(0.05, 1.0 - t / 10_000)                    # linear decay over 10k steps
        if random.random() < eps: a = random.randrange(2)
        else:
            with torch.no_grad(): a = q(torch.tensor(s)).argmax().item()
        s2, r, done, fell = env.step(a)
        buf.append((s, a, r, s2, float(fell)))                # time-limit end is not a true terminal
        if len(buf) > buf_size: buf.pop(0)
        s = env.reset() if done else s2
        if t >= warmup:
            S, A, R, S2, D = map(torch.tensor, zip(*random.sample(buf, batch)))
            with torch.no_grad():
                nxt = (q_tgt if use_target else q)(S2.float()).max(1).values
                y = R.float() + gamma * (1 - D.float()) * nxt
            pred = q(S.float()).gather(1, A[:, None]).squeeze(1)
            loss = nn.functional.smooth_l1_loss(pred, y)
            opt.zero_grad(); loss.backward(); opt.step()
        if use_target and t % target_sync == 0: q_tgt.load_state_dict(q.state_dict())
        if t % check_every == 0: curve.append(evaluate(q, seed))
    with torch.no_grad(): qmax = q(torch.tensor([env.reset() for _ in range(100)])).max().item()
    return curve, qmax

if __name__ == '__main__':
    T0 = time.time()
    seeds = [int(x) for x in sys.argv[1:]] or [0, 1, 2]
    import os; modes = [m == 'T' for m in os.environ.get('MODES', 'TF')]
    for use_target in modes:
        for seed in seeds:
            t = time.time(); c, qmax = run(use_target, seed)
            print(f"target_net={use_target!s:5} seed={seed} greedy return (10 eps) at steps 3k..30k: "
                  f"{[round(x) for x in c]} max Q(start states)={qmax:.1f}  {time.time()-t:.1f}s", flush=True)
    print(f"total {time.time()-T0:.1f}s")
