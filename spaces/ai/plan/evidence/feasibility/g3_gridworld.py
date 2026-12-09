"""G3: 6x6 gridworld MDP with walls, goal, pit and slip. Value iteration (planning with
the model) vs tabular Q-learning (learning from sampled experience)."""
import numpy as np, time, sys

LAYOUT = ["......",
          ".#..#.",
          ".#.P..",
          "...#..",
          ".#...G",
          "......"]
H, W = 6, 6
SLIP, STEP_R, GAMMA = 0.2, -0.04, 0.95
ACTS = [(-1, 0), (0, 1), (1, 0), (0, -1)]          # up right down left
ARROW = "^>v<"
cells = [(r, c) for r in range(H) for c in range(W) if LAYOUT[r][c] != '#']
idx = {p: i for i, p in enumerate(cells)}
S, A = len(cells), 4
terminal = np.array([LAYOUT[r][c] in "GP" for r, c in cells])
term_r = {'G': 1.0, 'P': -1.0}

def move(p, a):
    r, c = p[0] + ACTS[a][0], p[1] + ACTS[a][1]
    return (r, c) if 0 <= r < H and 0 <= c < W and LAYOUT[r][c] != '#' else p

# transition model P[s,a,s'] and expected reward R[s,a,s']: intended move w.p. 1-SLIP,
# each perpendicular direction w.p. SLIP/2
P = np.zeros((S, A, S)); R = np.zeros((S, A, S))
for s, p in enumerate(cells):
    if terminal[s]: continue
    for a in range(A):
        for a2, pr in ((a, 1 - SLIP), ((a + 1) % 4, SLIP / 2), ((a + 3) % 4, SLIP / 2)):
            s2 = idx[move(p, a2)]; P[s, a, s2] += pr
            q = cells[s2]; R[s, a, s2] = STEP_R + term_r.get(LAYOUT[q[0]][q[1]], 0.0)

def value_iteration(tol=1e-10):
    Q = np.zeros((S, A))
    for it in range(10000):
        V = Q.max(1) * ~terminal
        Qn = (P * (R + GAMMA * V[None, None, :])).sum(2)
        if np.abs(Qn - Q).max() < tol: return Qn, it
        Q = Qn
    return Q, it

def q_learning(episodes, seed=0, eps=0.2):
    rng = np.random.default_rng(seed)
    Q = np.zeros((S, A)); N = np.zeros((S, A))
    starts = np.flatnonzero(~terminal)
    cumP = P.cumsum(2)
    for ep in range(episodes):
        s = rng.choice(starts)                       # exploring starts
        for t in range(200):
            a = rng.integers(A) if rng.random() < eps else int(Q[s].argmax())
            s2 = int(np.searchsorted(cumP[s, a], rng.random()))   # sample environment
            r = R[s, a, s2]
            N[s, a] += 1; alpha = 1.0 / N[s, a] ** 0.6
            target = r + (0.0 if terminal[s2] else GAMMA * Q[s2].max())
            Q[s, a] += alpha * (target - Q[s, a])
            s = s2
            if terminal[s]: break
    return Q, N

def show(Q):
    g = [list(row) for row in LAYOUT]
    for s, (r, c) in enumerate(cells):
        if not terminal[s]: g[r][c] = ARROW[Q[s].argmax()]
    return "\n".join("".join(row) for row in g)

if __name__ == '__main__':
    episodes = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    t = time.time(); Qs, it = value_iteration(); tv = time.time() - t
    print(f"value iteration: {it} sweeps, {tv:.3f}s\n{show(Qs)}")
    t = time.time(); Ql, N = q_learning(episodes); tq = time.time() - t
    print(f"Q-learning: {episodes} episodes, {int(N.sum())} updates, {tq:.1f}s\n{show(Ql)}")
    nt = ~terminal
    visited = nt[:, None] & (N > 0)
    print(f"max |Q_learned - Q*| over visited (s,a): {np.abs(Ql - Qs)[visited].max():.4f}")
    well = nt[:, None] & (N >= 100)
    print(f"max |Q_learned - Q*| over (s,a) visited >=100 times ({well.sum()}/{visited.sum()} pairs): {np.abs(Ql - Qs)[well].max():.4f}")
    print(f"max |V_learned - V*| over non-terminal states: {np.abs(Ql.max(1) - Qs.max(1))[nt].max():.4f}")
    # greedy action matches if learned argmax is optimal under Q* (ties within 1e-9 allowed)
    match = [Qs[s, Ql[s].argmax()] >= Qs[s].max() - 1e-9 for s in np.flatnonzero(nt)]
    print(f"greedy action matches Q*: {sum(match)}/{len(match)} = {np.mean(match):.3f}")
    gap = [Qs[s].max() - Qs[s, Ql[s].argmax()] for s in np.flatnonzero(nt)]
    print(f"largest Q* value lost by a mismatched greedy action: {max(gap):.4f}")
