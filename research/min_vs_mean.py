"""Two reward models, best-of-n: mean true quality of the answer picked by one model, the mean, or the minimum.
True quality ~ N(0,1). Errors: ordinary = N(0,.7^2); glitch = N(0,.3^2) plus, with prob 2%, +5 (each model separately, or both together)."""
import numpy as np
rng = np.random.default_rng(0); T = 20000
def err(kind, sh):
    if kind == 'ordinary': return [.7 * rng.normal(size=sh) for _ in 'ab']
    g = [rng.random(sh) < .02 for _ in 'ab']
    if kind == 'shared glitch': g[1] = g[0]
    return [.3 * rng.normal(size=sh) + 5 * x for x in g]
print('best possible = mean of the true maximum')
for kind in ('ordinary', 'separate glitch', 'shared glitch'):
    for n in (4, 16, 64, 256):
        o = []
        for _ in range(max(1, n // 64)):
            t = T // max(1, n // 64); q = rng.normal(size=(t, n)); a, b = err(kind, q.shape); i = np.arange(t)
            o.append([q[i, s.argmax(1)].mean() for s in (q + a, q + (a + b) / 2, q + np.minimum(a, b))] + [q.max(1).mean()])
        o = np.mean(o, 0); print(f'{kind:16s} n={n:3d}  one {o[0]:.2f}  mean {o[1]:.2f}  min {o[2]:.2f}  best possible {o[3]:.2f}')
