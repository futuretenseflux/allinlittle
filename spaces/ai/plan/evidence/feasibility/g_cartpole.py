"""CartPole dynamics written by hand (same equations as the classic Barto/Sutton/Anderson
cart-pole used by Gym's CartPole-v0): 4-D state, 2 actions, +1 reward per step,
episode ends if |angle| > 12 deg, |x| > 2.4, or after 200 steps."""
import math, random

class CartPole:
    g, mc, mp, l, F, dt = 9.8, 1.0, 0.1, 0.5, 10.0, 0.02   # l = half pole length
    def __init__(self, seed=None, max_steps=200):
        self.rng = random.Random(seed); self.max_steps = max_steps
    def reset(self):
        self.s = [self.rng.uniform(-0.05, 0.05) for _ in range(4)]; self.t = 0
        return list(self.s)
    def step(self, a):
        x, xd, th, thd = self.s
        f = self.F if a == 1 else -self.F
        ct, st = math.cos(th), math.sin(th)
        mtot = self.mc + self.mp
        tmp = (f + self.mp * self.l * thd * thd * st) / mtot
        thacc = (self.g * st - ct * tmp) / (self.l * (4.0 / 3.0 - self.mp * ct * ct / mtot))
        xacc = tmp - self.mp * self.l * thacc * ct / mtot
        x, xd = x + self.dt * xd, xd + self.dt * xacc            # explicit Euler
        th, thd = th + self.dt * thd, thd + self.dt * thacc
        self.s = [x, xd, th, thd]; self.t += 1
        fell = abs(x) > 2.4 or abs(th) > 12 * math.pi / 180
        return list(self.s), 1.0, fell or self.t >= self.max_steps, fell
