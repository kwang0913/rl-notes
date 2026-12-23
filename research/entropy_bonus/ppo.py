"""Small PPO (PyTorch, CPU) with three treatments of entropy. Vectorized stay/quit and CartPole.
usage: ppo.py OUT.json [controls]   runs the main grid (148 runs, 2-3 min on 18 cores) or the controls
modes: onestep = usual PPO bonus; proper = entropy also in the return; anneal = one-step, coefficient to 0;
       warm = coefficient .01 for the first third, then c (does a good policy survive?)"""
import sys, json, time, itertools, multiprocessing as mp
import numpy as np, torch, torch.nn as nn
torch.set_num_threads(1)

class StayQuit:                       # one state; action 0: reward 1 (+noise), continue; action 1: episode ends
    od, na = 1, 2
    def __init__(s, n, rng, noise=0.): s.n, s.rng, s.noise = n, rng, noise; s.t = np.zeros(n)
    def obs(s): return np.ones((s.n, 1), np.float32)
    def step(s, a):
        r = (a == 0) * 1. + s.noise * s.rng.normal(size=s.n); s.t += 1
        term = a == 1; trunc = (s.t >= 1000) & ~term; L = s.t.copy(); s.t[term | trunc] = 0
        return r, term, trunc, s.obs(), L
class CartPole:                       # Gymnasium's CartPole-v1 dynamics, vectorized; reward 1 per step, limit 500
    od, na = 4, 2
    def __init__(s, n, rng, noise=0.): s.n, s.rng = n, rng; s.x = s.new(n); s.t = np.zeros(n)
    def new(s, k): return s.rng.uniform(-.05, .05, (k, 4))
    def obs(s): return s.x.astype(np.float32)
    def step(s, a):
        x, v, th, w = s.x.T; f = np.where(a == 1, 10., -10.); c, sn = np.cos(th), np.sin(th)
        tmp = (f + .05 * w * w * sn) / 1.1; tha = (9.8 * sn - c * tmp) / (.5 * (4 / 3 - .1 * c * c / 1.1)); xa = tmp - .05 * tha * c / 1.1
        s.x = np.stack([x + .02 * v, v + .02 * xa, th + .02 * w, w + .02 * tha], 1); s.t += 1
        term = (abs(s.x[:, 0]) > 2.4) | (abs(s.x[:, 2]) > 12 * 2 * np.pi / 360); trunc = (s.t >= 500) & ~term
        last = s.obs(); d = term | trunc; L = s.t.copy(); s.x[d] = s.new(d.sum()); s.t[d] = 0
        return np.ones(s.n), term, trunc, last, L

def run(cfg):
    env_name, mode, c, norm, noise, updates, seed = cfg
    torch.manual_seed(seed); rng = np.random.default_rng(seed); N, T, g, lam, eps = 16, 128, .99, .95, .2
    env = dict(sq=StayQuit, cp=CartPole)[env_name](N, rng, noise)
    mk = lambda o: nn.Sequential(nn.Linear(env.od, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(), nn.Linear(64, o))
    pi, vf = mk(env.na), mk(1)
    with torch.no_grad(): pi[-1].weight *= .01; pi[-1].bias *= 0
    opt = torch.optim.Adam([*pi.parameters(), *vf.parameters()], 3e-4 if env_name == 'cp' else 1e-3); vs = 1.; hist = []; ents = []; adv_sd = []
    for u in range(updates):
        frac = u / updates; b = c * max(0., 1 - frac / .7) if mode == 'anneal' else (.01 if mode == 'warm' and frac < 1 / 3 else c)
        O, A, LP, R, V, NV, D, E = [], [], [], [], [], [], [], []; lens = []
        for _ in range(T):
            o = torch.as_tensor(env.obs())
            with torch.no_grad(): d = torch.distributions.Categorical(logits=pi(o)); a = d.sample(); v = vf(o)[:, 0] * 100
            r, term, trunc, last, L = env.step(a.numpy())
            with torch.no_grad(): nv = vf(torch.as_tensor(last))[:, 0].numpy() * 100 * ~term
            h = d.entropy().numpy()
            if mode == 'proper': r = r + b * h
            O.append(o); A.append(a); LP.append(d.log_prob(a)); R.append(r); V.append(v.numpy()); NV.append(nv); D.append(term | trunc); E.append(h); lens += list(L[term | trunc])
        adv = np.zeros((T, N)); last_a = 0.
        for t in reversed(range(T)): last_a = R[t] + g * NV[t] - V[t] + g * lam * ~D[t] * last_a; adv[t] = last_a
        O, A, LP = torch.cat(O), torch.cat(A), torch.cat(LP); ret = torch.as_tensor((adv + np.array(V)).ravel(), dtype=torch.float32); adv = torch.as_tensor(adv.ravel(), dtype=torch.float32)
        adv_sd.append(float(adv.std()))
        for _ in range(4):
            for i in torch.randperm(N * T).split(512):
                d = torch.distributions.Categorical(logits=pi(O[i])); ad = adv[i]; bb = b
                if norm: ad = (ad - ad.mean()) / (ad.std() + 1e-8)
                else: ad = ad / max(b, 1.); bb = b / max(b, 1.)          # common rescaling of both terms, for Adam
                ra = (d.log_prob(A[i]) - LP[i]).exp()
                loss = -torch.min(ra * ad, ra.clamp(1 - eps, 1 + eps) * ad).mean() - bb * d.entropy().mean() + .5 * ((vf(O[i])[:, 0] - ret[i] / 100) ** 2).mean() * 10
                opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_([*pi.parameters(), *vf.parameters()], .5); opt.step()
        hist.append(float(np.mean(lens)) if lens else float('nan')); ents.append(float(np.mean(E)))
    k = max(1, updates // 10); fin = [x for x in hist[-k:] if x == x]
    return dict(cfg=cfg, length=float(np.mean(fin)) if fin else 1000., ent=float(np.mean(ents[-k:])), adv_sd=float(np.mean(adv_sd[-k:])), curve=hist[::max(1, updates // 40)])

if __name__ == '__main__':
    grid = []
    for seed in range(4):
        for mode in ('onestep', 'proper', 'anneal'):
            for c in (1., 3., 5., 10.): grid.append(('sq', mode, c, False, 0., 150, seed))
        for noise in (0., 100., 1000.):
            for c in (.01, .1): grid.append(('sq', 'onestep', c, True, noise, 150, seed))
        for mode in ('onestep', 'proper', 'anneal'):
            for c in (.01, 1., 3., 10., 30.): grid.append(('cp', mode, c, False, 0., 150, seed))
        for c in (0., .01, .1, .5): grid.append(('cp', 'onestep', c, True, 0., 150, seed))
    if len(sys.argv) > 2 and sys.argv[2] == 'controls':      # bistability (start from a good policy) and noise without entropy
        grid = [('cp', m, c, False, 0., 300, s) for s in range(3) for m in ('warm', 'onestep') for c in (3., 10., 30.)]
        grid += [('sq', 'warm', c, False, 0., 200, s) for s in range(3) for c in (5., 10.)]
        grid += [('sq', 'onestep', 0., True, z, 150, s) for s in range(4) for z in (100., 1000.)]
    t = time.time()
    with mp.Pool(18) as p: out = p.map(run, grid, chunksize=1)
    json.dump(out, open(sys.argv[1], 'w')); print(f'{len(grid)} runs, {time.time()-t:.0f}s')
    for key in sorted({tuple(map(str, r['cfg'][:5])) for r in out}):
        rs = [r for r in out if tuple(map(str, r['cfg'][:5])) == key]
        print(*[f'{k:8s}' for k in key], 'len', ' '.join(f"{r['length']:6.1f}" for r in rs), ' ent %.2f adv_sd %.1f' % (np.mean([r['ent'] for r in rs]), np.mean([r['adv_sd'] for r in rs])))
