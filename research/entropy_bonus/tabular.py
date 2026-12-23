"""Fixed points of the one-step entropy bonus: pi(.|s) prop. exp(Q^pi(s,.)/beta), ordinary Q^pi.
Exact tabular checks. Run: python3 tabular.py   (a few seconds, NumPy + SciPy only)"""
import numpy as np
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(0)

def softmax(x):
    x = x - x.max(-1, keepdims=True); e = np.exp(x); return e / e.sum(-1, keepdims=True)

def Qpi(P, R, g, pi):                       # P: S,A,S (rows may sum to <1: termination)
    S = len(R); r = (pi * R).sum(1); M = np.einsum('sa,sat->st', pi, P)
    return R + g * P @ np.linalg.solve(np.eye(S) - g * M, r)

def Vopt(P, R, g):
    V = np.zeros(len(R))
    for _ in range(int(40 / (1 - g))): V = (R + g * P @ V).max(1)
    return V

def soft_policy(P, R, g, b):                # proper entropy regularization
    V = np.zeros(len(R))
    for _ in range(int(40 / (1 - g))):
        Q = (R + g * P @ V) / b; m = Q.max(1); V = b * (m + np.log(np.exp(Q - m[:, None]).sum(1)))
    return softmax((R + g * P @ V) / b)

def naive_flow(P, R, g, b, pi0, steps=20000, lr=.2, tol=1e-12):
    """Damped iteration in logits; same fixed points as the policy-gradient ODE."""
    th = np.log(np.clip(pi0, 1e-300, 1))
    for _ in range(steps):
        new = (1 - lr) * th + lr * Qpi(P, R, g, softmax(th)) / b; new -= new.mean(1, keepdims=True)
        if abs(new - th).max() < tol: break
        th = new
    pi = softmax(th); return pi, abs(pi - softmax(Qpi(P, R, g, pi) / b)).max()

# ---------- 1. Lipschitz constant of the Boltzmann average (uniqueness for every beta if gamma*L<1)
def lip(A):
    def f(z):                               # one good action, A-1 equal bad ones (checked against random x below)
        p = np.exp(z) / (np.exp(z) + A - 1); m = p * z
        return 1 + 2 * (1 - p) * max(m - 1, 0)
    z = np.linspace(0, 40, 400001); p = np.exp(z) / (np.exp(z) + A - 1)
    return (1 + 2 * (1 - p) * np.maximum(p * z - 1, 0)).max()
def lip_random(A, n=200000):
    x = rng.normal(size=(n, A)) * rng.uniform(0, 12, (n, 1)); p = softmax(x); m = (p * x).sum(1, keepdims=True)
    return np.abs(p * (1 + x - m)).sum(1).max()
print('1. L_A = sup-norm Lipschitz constant of Q -> sum softmax(Q/b) Q, any b; unique if gamma < 1/L_A')
for A in (2, 3, 4, 10, 100): print(f'   A={A:3d}  L={lip(A):.3f}  random search {lip_random(A):.3f}  gamma < {1/lip(A):.3f}')

# ---------- 2. stay/quit: window of beta with several fixed points
def sq(g, r=1.):
    P = np.zeros((1, 2, 1)); P[0, 0, 0] = 1; return P, np.array([[r, 0.]])
print('2. stay/quit (reward r=1 per stay). Poor solution exists iff beta > beta_fold; J*=1/(1-gamma)')
for g in (.9, .95, .99, .999):
    # fixed point: r/b = (1-g p) logit(p) =: h(p); poor branch ends at the first local maximum of h
    p = np.linspace(.5, 1 - 1e-7, 2000001); h = (1 - g * p) * np.log(p / (1 - p)); d = np.diff(h)
    i = np.where((d[:-1] > 0) & (d[1:] <= 0))[0]
    if len(i) == 0: print(f'   gamma={g}: h monotone, unique for every beta'); continue
    j = i[0] + 1 + np.argmin(h[i[0] + 1:]) ; 
    print(f'   gamma={g}: several fixed points for beta in ({1/h[i[0]+1]:.2f}, {1/h[j]:.2f}) r, i.e. beta/J* in ({(1-g)/h[i[0]+1]:.4f}, {(1-g)/h[j]:.4f})')

# ---------- 3. bound J*-J <= beta max_s H(pi_s)/(1-gamma) at every fixed point; random MDPs, multiplicity
print('3. random MDPs: bound and multiplicity')
viol = 0; tot = 0; multi = 0; worst = 0
for _ in range(300):
    S, A, g = rng.integers(2, 7), rng.integers(2, 4), rng.choice([.9, .97, .99])
    P = np.zeros((S, A, S))
    for s in range(S):
        for a in range(A): P[s, a, rng.integers(S)] = rng.choice([1., 1., .0])   # deterministic, some terminate
    R = rng.random((S, A)) * (rng.random((S, A)) < .4)
    V = Vopt(P, R, g); b = 10 ** rng.uniform(-1.5, 1.5)
    sols = []
    for k in range(6):
        pi0 = np.full((S, A), 1 / A) if k == 0 else softmax(rng.normal(size=(S, A)) * 15)
        pi, res = naive_flow(P, R, g, b, pi0, 4000)
        if res > 1e-7: continue
        H = (-(pi * np.log(np.clip(pi, 1e-300, 1))).sum(1)).max(); Vp = (pi * Qpi(P, R, g, pi)).sum(1)
        tot += 1; bd = b * H / (1 - g); viol += (V - Vp).max() > bd * (1 + 1e-7) + 1e-7; worst = max(worst, (V - Vp).max() / max(bd, 1e-12))
        if not any(abs(pi - q).max() < 1e-3 for q in sols): sols.append(pi)
    multi += len(sols) > 1
print(f'   {tot} fixed points, bound violated {viol} times, largest gap/bound {worst:.3f}; MDPs with several solutions found: {multi}/300')

# ---------- 4. mirror example: each method fails where the other succeeds
print('4. return as a fraction of J*, start from the uniform policy, gamma=.99, r=1')
g = .99; P1, R1 = sq(g)
# state 0: a=0 -> work loop (reward 1, one effective action: both identical would add entropy, so use a forced state), a=1 -> play loop
# play loop: two actions with the same effect and no reward; work loop: action 1 ends the episode
P2 = np.zeros((3, 2, 3)); R2 = np.zeros((3, 2)); P2[0, 0, 1] = 1; P2[0, 1, 2] = 1
P2[1, 0, 1] = 1; R2[1, 0] = 1; P2[1, 1, 1] = 1; R2[1, 1] = -100.; P2[2, :, 2] = 1
for name, (P, R) in dict(stay_quit=(P1, R1), work_or_play=(P2, R2)).items():
    V = Vopt(P, R, g)[0]
    for b in (.5, 1, 2, 3, 4, 10):
        n, res = naive_flow(P, R, g, b, np.full(R.shape, .5)); s = soft_policy(P, R, g, b)
        f = lambda pi: (pi * Qpi(P, R, g, pi)).sum(1)[0] / V
        print(f'   {name:12s} beta={b:4}: one-step bonus {f(n):6.3f}   entropy in return {f(s):6.3f}   (residual {res:.0e})')
