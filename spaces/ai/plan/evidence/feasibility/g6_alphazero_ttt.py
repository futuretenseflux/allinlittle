"""G6: AlphaZero in miniature on tic-tac-toe. A small policy-value net guides MCTS (PUCT);
self-play games produce training targets (MCTS visit counts, final outcome); the net is
trained to imitate the search. Evaluated against the perfect minimax player from G2."""
import math, random, time, sys, numpy as np, torch, torch.nn as nn
from g2_tictactoe_mcts import winner, moves, play, other, terminal, perfect_move
torch.set_num_threads(1)

def encode(b, p):   # planes from the point of view of the player to move
    return [1.0 if c == p else 0.0 for c in b] + [1.0 if c == other(p) else 0.0 for c in b]

class Net(nn.Module):
    def __init__(self, h=64):
        super().__init__()
        self.body = nn.Sequential(nn.Linear(18, h), nn.ReLU(), nn.Linear(h, h), nn.ReLU())
        self.pi, self.v = nn.Linear(h, 9), nn.Linear(h, 1)
    def forward(self, x):
        z = self.body(x); return self.pi(z), torch.tanh(self.v(z)).squeeze(-1)

def predict(net, b, p):
    with torch.no_grad(): logits, v = net(torch.tensor(encode(b, p)))
    legal = moves(b); pr = torch.softmax(logits[legal], 0).numpy()
    return dict(zip(legal, pr)), v.item()

class Node:
    def __init__(self, b, p): self.b, self.p, self.kids, self.P, self.N, self.W = b, p, {}, {}, {}, {}

def outcome(b, p):   # terminal value for the player p to move at b
    w = winner(b); return 0.0 if w is None else (1.0 if w == p else -1.0)

def mcts(net, b, p, sims, rng, c_puct=1.5, noise=False):
    root = Node(b, p)
    def expand(node):
        pri, v = predict(net, node.b, node.p)
        if noise:
            d = rng.dirichlet([0.5] * len(pri))
            pri = {a: 0.75 * x + 0.25 * e for (a, x), e in zip(pri.items(), d)}
        node.P = pri; node.N = {a: 0 for a in pri}; node.W = {a: 0.0 for a in pri}
        return v
    expand(root); noise = False
    for _ in range(sims):
        node, path = root, []
        while True:                                             # select by PUCT
            tot = math.sqrt(sum(node.N.values()) + 1)
            a = max(node.P, key=lambda a: (node.W[a] / node.N[a] if node.N[a] else 0.0)
                    + c_puct * node.P[a] * tot / (1 + node.N[a]))
            path.append((node, a))
            if a not in node.kids:
                nb = play(node.b, a, node.p); child = Node(nb, other(node.p)); node.kids[a] = child
                v = outcome(nb, child.p) if terminal(nb) else expand(child)
                break
            node = node.kids[a]
            if terminal(node.b): v = outcome(node.b, node.p); break
        for n, a in reversed(path):                             # v is for player to move at child
            v = -v; n.N[a] += 1; n.W[a] += v
    return root.N

def self_play(net, sims, rng):
    b, p, hist = '.' * 9, 'X', []
    while not terminal(b):
        N = mcts(net, b, p, sims, rng, noise=True)
        pi = np.zeros(9); [pi.__setitem__(a, n) for a, n in N.items()]; pi /= pi.sum()
        hist.append((encode(b, p), pi, p))
        a = rng.choice(9, p=pi) if len(hist) <= 3 else int(pi.argmax())   # explore early moves
        b = play(b, a, p); p = other(p)
    w = winner(b)
    return [(x, pi, 0.0 if w is None else (1.0 if w == q else -1.0)) for x, pi, q in hist]

def evaluate(net, sims, games=50, seed=123):
    rng = random.Random(seed); nrng = np.random.default_rng(seed); res = {'draw': 0, 'win': 0, 'loss': 0}
    for g in range(games):
        side = 'X' if g % 2 == 0 else 'O'; b, p = '.' * 9, 'X'
        while not terminal(b):
            if p == side:
                if sims == 0: pri, _ = predict(net, b, p); a = max(pri, key=pri.get)   # raw policy
                else: N = mcts(net, b, p, sims, nrng); a = max(N, key=N.get)
            else: a = perfect_move(b, p, rng)
            b = play(b, a, p); p = other(p)
        w = winner(b); res['draw' if w is None else ('win' if w == side else 'loss')] += 1
    return res

if __name__ == '__main__':
    ITERS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    GAMES, SIMS, EVAL_SIMS = 25, 50, 50
    T0 = time.time(); torch.manual_seed(0); rng = np.random.default_rng(0)
    net = Net(); opt = torch.optim.Adam(net.parameters(), lr=3e-3, weight_decay=1e-4)
    def report(tag):
        r0, r1 = evaluate(net, 0), evaluate(net, EVAL_SIMS)
        print(f"[{tag}] vs perfect, 50 games: raw net {r0} | net+MCTS({EVAL_SIMS}) {r1}", flush=True)
    report("before training")
    buf = []
    for it in range(1, ITERS + 1):
        for _ in range(GAMES): buf += self_play(net, SIMS, rng)
        buf = buf[-5000:]
        X = torch.tensor([x for x, _, _ in buf]); PI = torch.tensor(np.array([p for _, p, _ in buf]), dtype=torch.float32)
        Z = torch.tensor([z for _, _, z in buf], dtype=torch.float32)
        for _ in range(100):                      # 100 minibatch steps per iteration
            i = torch.randint(len(buf), (128,))
            logits, v = net(X[i])
            lp = -(PI[i] * torch.log_softmax(logits, 1)).sum(1).mean(); lv = ((v - Z[i]) ** 2).mean()
            opt.zero_grad(); (lp + lv).backward(); opt.step()
        if it % 10 == 0 and (it <= 30 or it % 50 == 0):
            print(f"iter {it}: buffer {len(buf)}, policy CE {lp.item():.3f}, value MSE {lv.item():.3f}, {time.time()-T0:.0f}s", flush=True)
            report(f"after {it} iters")
    print(f"total {time.time()-T0:.1f}s")
