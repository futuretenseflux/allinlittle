"""G2: tic-tac-toe. Minimax with/without alpha-beta (node counts), then MCTS (UCT)
with a fixed simulation budget against a perfect minimax player."""
import math, random, time
from functools import lru_cache

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in LINES:
        if b[i] != '.' and b[i] == b[j] == b[k]: return b[i]
    return None

def moves(b): return [i for i in range(9) if b[i] == '.']
def play(b, i, p): return b[:i] + p + b[i+1:]
def other(p): return 'O' if p == 'X' else 'X'
def terminal(b): return winner(b) is not None or '.' not in b

# ---------- plain minimax and alpha-beta, counting nodes visited ----------
count = 0
def minimax(b, p):            # value from X's point of view
    global count; count += 1
    w = winner(b)
    if w: return 1 if w == 'X' else -1
    if '.' not in b: return 0
    vals = [minimax(play(b, i, p), other(p)) for i in moves(b)]
    return max(vals) if p == 'X' else min(vals)

def alphabeta(b, p, a=-2, be=2):
    global count; count += 1
    w = winner(b)
    if w: return 1 if w == 'X' else -1
    if '.' not in b: return 0
    if p == 'X':
        v = -2
        for i in moves(b):
            v = max(v, alphabeta(play(b, i, p), 'O', a, be)); a = max(a, v)
            if a >= be: break
        return v
    v = 2
    for i in moves(b):
        v = min(v, alphabeta(play(b, i, p), 'X', a, be)); be = min(be, v)
        if a >= be: break
    return v

# ---------- perfect player (memoised minimax, random among best moves) ----------
@lru_cache(None)
def value(b, p):
    w = winner(b)
    if w: return 1 if w == 'X' else -1
    if '.' not in b: return 0
    vals = [value(play(b, i, p), other(p)) for i in moves(b)]
    return max(vals) if p == 'X' else min(vals)

def perfect_move(b, p, rng):
    scored = [(value(play(b, i, p), other(p)), i) for i in moves(b)]
    best = max(s for s, _ in scored) if p == 'X' else min(s for s, _ in scored)
    return rng.choice([i for s, i in scored if s == best])

# ---------- MCTS with UCT and random rollouts (no evaluation function) ----------
class Node:
    def __init__(self, b, p, parent=None, move=None):
        self.b, self.p, self.parent, self.move = b, p, parent, move   # p = player to move
        self.children, self.untried = [], moves(b) if not terminal(b) else []
        self.n, self.w = 0, 0.0    # w = wins for the player who moved INTO this node

def mcts_move(b, p, sims, rng, c=1.4):
    root = Node(b, p)
    for _ in range(sims):
        node = root
        while not node.untried and node.children:          # selection
            node = max(node.children, key=lambda ch: ch.w / ch.n + c * math.sqrt(math.log(node.n) / ch.n))
        if node.untried:                                      # expansion
            i = node.untried.pop(rng.randrange(len(node.untried)))
            ch = Node(play(node.b, i, node.p), other(node.p), node, i)
            node.children.append(ch); node = ch
        s, q = node.b, node.p                                  # rollout
        while not terminal(s):
            s = play(s, rng.choice(moves(s)), q); q = other(q)
        w = winner(s)
        while node is not None:                               # backup
            node.n += 1
            mover = other(node.p)
            node.w += 1.0 if w == mover else (0.5 if w is None else 0.0)
            node = node.parent
    return max(root.children, key=lambda ch: ch.n).move

def game(mcts_side, sims, rng):
    b, p = '.' * 9, 'X'
    while not terminal(b):
        i = mcts_move(b, p, sims, rng) if p == mcts_side else perfect_move(b, p, rng)
        b = play(b, i, p); p = other(p)
    w = winner(b)
    return 'draw' if w is None else ('mcts_win' if w == mcts_side else 'mcts_loss')

if __name__ == '__main__':
    T = time.time()
    for name, f in (("minimax", minimax), ("alpha-beta", alphabeta)):
        count = 0; t = time.time(); v = f('.' * 9, 'X')
        print(f"{name:11s} value of empty board = {v}, nodes visited = {count}, {time.time()-t:.2f}s")
    rng = random.Random(0)
    for sims in (10, 50, 200, 1000):
        t = time.time(); res = {'draw': 0, 'mcts_win': 0, 'mcts_loss': 0}
        for g in range(50):
            res[game('X' if g % 2 == 0 else 'O', sims, rng)] += 1   # alternate who starts
        print(f"MCTS {sims:5d} sims/move vs perfect, 50 games: {res}  draw rate {res['draw']/50:.2f}  ({time.time()-t:.1f}s)")
    print(f"total {time.time()-T:.1f}s")
