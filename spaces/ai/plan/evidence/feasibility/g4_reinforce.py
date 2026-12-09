"""G4: REINFORCE on hand-written CartPole, without and with a learned value baseline."""
import sys, time, numpy as np, torch, torch.nn as nn
from g_cartpole import CartPole
torch.set_num_threads(1)

def run(use_baseline, seed, max_episodes=1000, gamma=0.99, lr=1e-2):
    torch.manual_seed(seed); env = CartPole(seed)
    pi = nn.Sequential(nn.Linear(4, 32), nn.Tanh(), nn.Linear(32, 2))
    v = nn.Sequential(nn.Linear(4, 32), nn.Tanh(), nn.Linear(32, 1))
    opt = torch.optim.Adam(list(pi.parameters()) + list(v.parameters()), lr=lr)
    returns, solved_at = [], None
    for ep in range(max_episodes):
        s, done, states, acts = env.reset(), False, [], []
        while not done:
            with torch.no_grad():
                a = torch.distributions.Categorical(logits=pi(torch.tensor(s))).sample().item()
            states.append(s); acts.append(a)
            s, r, done, _ = env.step(a)
        T = len(acts); returns.append(T)
        G = np.zeros(T); g = 0.0
        for t in reversed(range(T)): g = 1.0 + gamma * g; G[t] = g      # reward-to-go
        S = torch.tensor(states); A = torch.tensor(acts); G = torch.tensor(G, dtype=torch.float32)
        logp = torch.log_softmax(pi(S), 1).gather(1, A[:, None]).squeeze(1)
        if use_baseline:
            b = v(S).squeeze(1)
            adv = G - b.detach()
            loss = -(logp * adv).mean() + ((b - G) ** 2).mean()
        else:
            loss = -(logp * G).mean()
        opt.zero_grad(); loss.backward(); opt.step()
        if solved_at is None and len(returns) >= 20 and np.mean(returns[-20:]) >= 195:
            solved_at = ep + 1; break
    return solved_at, returns

if __name__ == '__main__':
    T0 = time.time()
    for use_b in (False, True):
        for seed in (0, 1, 2):
            t = time.time(); solved, R = run(use_b, seed)
            chk = " ".join(f"ep{k}:{np.mean(R[max(0,k-20):k]):.0f}" for k in (100, 200, 300, 500, 1000) if k <= len(R))
            print(f"baseline={use_b!s:5} seed={seed} solved_at={solved} episodes_run={len(R)} "
                  f"last20_mean={np.mean(R[-20:]):.1f} [{chk}] {time.time()-t:.1f}s", flush=True)
    print(f"total {time.time()-T0:.1f}s")
