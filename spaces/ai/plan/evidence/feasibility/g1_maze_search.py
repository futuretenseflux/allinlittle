"""G1: BFS vs uniform-cost vs A* on random 40x40 weighted mazes (pure Python).
Cells: ~20% walls; open cells cost 1 ("road", 85%) or 5 ("mud", 15%) to enter.
Lesson: A* with an admissible heuristic (Manhattan x min cell cost) finds the same
optimal cost as uniform-cost search while expanding fewer nodes."""
import heapq, random, time
from collections import deque

N, SEEDS = 40, range(5)
start, goal = (0, 0), (N - 1, N - 1)

def make_maze(seed):
    rng = random.Random(seed)
    cost = [[1 if rng.random() < 0.85 else 5 for _ in range(N)] for _ in range(N)]
    wall = [[rng.random() < 0.20 for _ in range(N)] for _ in range(N)]
    wall[0][0] = wall[N-1][N-1] = False
    return cost, wall

def nbrs(p, cost, wall):
    r, c = p
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < N and 0 <= nc < N and not wall[nr][nc]:
            yield (nr, nc), cost[nr][nc]   # cost of entering the cell

def rebuild(parent, p):
    out = [p]
    while parent[p] is not None:
        p = parent[p]; out.append(p)
    return out[::-1]

def bfs(cost, wall):   # ignores weights: fewest steps
    parent = {start: None}; q = deque([start]); expanded = 0
    while q:
        p = q.popleft(); expanded += 1
        if p == goal: return rebuild(parent, p), expanded
        for n, _ in nbrs(p, cost, wall):
            if n not in parent: parent[n] = p; q.append(n)
    return None, expanded

def best_first(cost, wall, h):   # h = 0 -> uniform-cost ; Manhattan -> A*
    g = {start: 0}; parent = {start: None}; pq = [(h(start), 0, start)]; done = set(); expanded = 0
    while pq:
        f, gp, p = heapq.heappop(pq)
        if p in done: continue
        done.add(p); expanded += 1
        if p == goal: return rebuild(parent, p), expanded
        for n, c in nbrs(p, cost, wall):
            ng = gp + c
            if ng < g.get(n, 1e18):
                g[n] = ng; parent[n] = p
                heapq.heappush(pq, (ng + h(n), ng, n))
    return None, expanded

manh = lambda p: abs(p[0]-goal[0]) + abs(p[1]-goal[1])   # admissible: min cell cost is 1
t0 = time.time()
tot = {"BFS": 0, "UCS": 0, "A*": 0}
for seed in SEEDS:
    cost, wall = make_maze(seed)
    pc = lambda path: sum(cost[r][c] for r, c in path[1:])
    res = {"BFS": bfs(cost, wall), "UCS": best_first(cost, wall, lambda p: 0),
           "A*": best_first(cost, wall, manh)}
    line = " | ".join(f"{k}: cost={pc(p):3d} expanded={e:4d}" for k, (p, e) in res.items())
    print(f"seed {seed}: {line}")
    assert pc(res["A*"][0]) == pc(res["UCS"][0]), "A* must match UCS optimal cost"
    for k in tot: tot[k] += res[k][1]
print("total expanded over seeds:", tot, f"A*/UCS = {tot['A*']/tot['UCS']:.2f}")
print(f"total wall-clock {time.time()-t0:.3f}s")
