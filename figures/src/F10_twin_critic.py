import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

rng = np.random.default_rng(0)
Ns = [1, 2, 5, 10, 20, 50]
R = 100000
res = {k: [] for k in ('single', 0.0, 0.8, 1.0)}
for N in Ns:
    e1 = rng.standard_normal((R, N))
    z = rng.standard_normal((R, N))
    idx = e1.argmax(1)
    q1 = e1[np.arange(R), idx]
    res['single'].append(q1.mean())
    for rho in (0.0, 0.8, 1.0):
        e2 = rho * e1 + np.sqrt(1 - rho**2) * z
        q2 = e2[np.arange(R), idx]
        res[rho].append(np.minimum(q1, q2).mean())
for k, v in res.items():
    print(k, np.round(v, 3))

fig, ax = plt.subplots(figsize=(FULL_W, 2.5))
ax.hlines(0, 0.85, 60, color=INK2, lw=0.6)
ax.plot(Ns, res['single'], color=INK, lw=1.8, marker='o', ms=3.5)
ax.plot(Ns, res[0.8], color=ORANGE_D, lw=1.6, marker='o', ms=3.5)
ax.plot(Ns, res[0.0], color=BLUE, lw=1.8, marker='o', ms=3.5)
ax.set_xscale('log')
ax.set_xticks(Ns); ax.set_xticklabels([str(n) for n in Ns])
ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())
ax.set_xlim(0.85, 90)
ax.set_xlabel(r'number $N$ of candidate actions (log scale)')
ax.set_ylabel('bias of the bootstrap value')
ax.set_ylim(-0.75, 2.5)
ax.set_xlim(0.85, 300)
ax.spines['bottom'].set_bounds(0.85, 60)
ax.text(62, res['single'][-1] + 0.17, 'single critic at its own choice, $\\mathbb{E}[\\widehat Q_1(a^\\ast)]$\n= twin min with identical errors', color=INK, fontsize=8, ha='left', va='center')
ax.text(62, res[0.8][-1] - 0.05, 'twin min, errors\ncorrelated 0.8', color=ORANGE_D, fontsize=8, ha='left', va='center')
ax.text(62, res[0.0][-1] - 0.02, 'twin min, independent\nerrors', color=BLUE, fontsize=8, ha='left', va='center')
ax.text(6, 0.05, 'true value $=0$', color=INK2, fontsize=8, ha='left', va='bottom')
fig.tight_layout()
save(fig, 'F10_twin_critic')
