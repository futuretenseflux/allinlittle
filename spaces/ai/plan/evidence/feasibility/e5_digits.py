"""E5: 8x8 digits (sklearn load_digits).
 (a) softmax regression in NumPy with a hand-derived gradient
 (b) a small MLP and a small CNN in PyTorch  (the MLP is saved for E6)
 (c) a small VAE with a 2-D latent: test ELBO and k-NN accuracy on the latent means
"""
import os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

torch.set_num_threads(1); torch.manual_seed(0); rng = np.random.default_rng(0)
X, y = load_digits(return_X_y=True)
X = X / 16.0                                     # pixels in [0, 1]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
print(f"train {len(Xtr)}  test {len(Xte)}")

# ---------------- (a) softmax regression, NumPy ----------------
t0 = time.time()
W = np.zeros((64, 10)); b = np.zeros(10)
Y = np.eye(10)[ytr]
for epoch in range(500):                          # full-batch gradient descent
    z = Xtr @ W + b
    z -= z.max(1, keepdims=True)
    P = np.exp(z); P /= P.sum(1, keepdims=True)
    # d(mean cross-entropy)/dz = (P - Y)/N  ->  dW = X^T (P - Y)/N
    G = (P - Y) / len(Xtr)
    W -= 0.5 * (Xtr.T @ G + 1e-4 * W); b -= 0.5 * G.sum(0)
acc_a = ((Xte @ W + b).argmax(1) == yte).mean()
print(f"(a) softmax regression: test acc {acc_a:.4f}  time {time.time()-t0:.2f}s")

# ---------------- (b) MLP and CNN, PyTorch ----------------
Xtr_t, Xte_t = torch.tensor(Xtr, dtype=torch.float32), torch.tensor(Xte, dtype=torch.float32)
ytr_t, yte_t = torch.tensor(ytr), torch.tensor(yte)

def train(model, epochs, reshape=lambda x: x):
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    for _ in range(epochs):
        perm = torch.randperm(len(Xtr_t))
        for i in range(0, len(perm), 64):
            j = perm[i:i + 64]
            loss = F.cross_entropy(model(reshape(Xtr_t[j])), ytr_t[j])
            opt.zero_grad(); loss.backward(); opt.step()
    model.eval()
    with torch.no_grad():
        return (model(reshape(Xte_t)).argmax(1) == yte_t).float().mean().item()

t0 = time.time()
mlp = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))
acc_mlp = train(mlp, 60)
torch.save(mlp.state_dict(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "e5_mlp.pt"))
print(f"(b) MLP 64-128-10: test acc {acc_mlp:.4f}  time {time.time()-t0:.2f}s")

t0 = time.time()
cnn = nn.Sequential(nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),      # 16x4x4
                    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),     # 32x2x2
                    nn.Flatten(), nn.Linear(128, 10))
acc_cnn = train(cnn, 60, reshape=lambda x: x.view(-1, 1, 8, 8))
print(f"(b) CNN 2 conv layers: test acc {acc_cnn:.4f}  time {time.time()-t0:.2f}s")

# ---------------- (c) VAE with 2-D latent ----------------
class VAE(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(64, 128), nn.ReLU())
        self.mu, self.logvar = nn.Linear(128, 2), nn.Linear(128, 2)
        self.dec = nn.Sequential(nn.Linear(2, 128), nn.ReLU(), nn.Linear(128, 64))
    def forward(self, x):
        h = self.enc(x); mu, logvar = self.mu(h), self.logvar(h)
        z = mu + torch.randn_like(mu) * (0.5 * logvar).exp()      # reparameterisation
        return self.dec(z), mu, logvar

def neg_elbo(model, x):
    """-ELBO per image in nats: Bernoulli reconstruction (pixels in [0,1]) + KL to N(0, I)."""
    logits, mu, logvar = model(x)
    rec = F.binary_cross_entropy_with_logits(logits, x, reduction="sum") / len(x)
    kl = (-0.5 * (1 + logvar - mu ** 2 - logvar.exp()).sum()) / len(x)
    return rec + kl, rec, kl

t0 = time.time()
vae = VAE(); opt = torch.optim.Adam(vae.parameters(), lr=1e-3)
with torch.no_grad(): start = neg_elbo(vae, Xte_t)[0].item()
for epoch in range(200):
    perm = torch.randperm(len(Xtr_t))
    for i in range(0, len(perm), 64):
        loss = neg_elbo(vae, Xtr_t[perm[i:i + 64]])[0]
        opt.zero_grad(); loss.backward(); opt.step()
vae.eval()
with torch.no_grad():
    nelbo, rec, kl = (v.item() for v in neg_elbo(vae, Xte_t))
    ztr = vae.mu(vae.enc(Xtr_t)).numpy(); zte = vae.mu(vae.enc(Xte_t)).numpy()
knn = KNeighborsClassifier(5).fit(ztr, ytr)
acc_knn = knn.score(zte, yte)
print(f"(c) VAE 2-D latent: test ELBO {-start:.2f} -> {-nelbo:.2f} nats/image "
      f"(recon {rec:.2f}, KL {kl:.2f}); 5-NN acc on 2-D latents {acc_knn:.4f}  time {time.time()-t0:.2f}s")
print(f"RESULT softmax={acc_a:.4f} mlp={acc_mlp:.4f} cnn={acc_cnn:.4f} vae_elbo={-nelbo:.2f} knn_latent={acc_knn:.4f}")
