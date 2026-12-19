import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from scipy.optimize import minimize

a = np.linspace(-2, 2, 40001); da = a[1] - a[0]
r = -(a**2 - 1)**2
al = 0.1
t = np.exp(r / al); t /= t.sum() * da
Er = lambda p: (p * r).sum() * da
def tg(mu, s):
    p = np.exp(-(a - mu)**2 / (2 * s * s)); return p / (p.sum() * da)
def mix(m, s):
    return 0.5 * tg(m, s) + 0.5 * tg(-m, s)
eps = 1e-300
fkl = lambda p: (t * (np.log(t + eps) - np.log(p + eps))).sum() * da
rkl = lambda p: (p * (np.log(p + eps) - np.log(t + eps))).sum() * da
f = minimize(lambda x: fkl(tg(x[0], np.exp(x[1]))), [0.1, 0.0], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-10))
g = minimize(lambda x: rkl(tg(x[0], np.exp(x[1]))), [0.9, np.log(0.3)], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-10))
h = minimize(lambda x: fkl(mix(x[0], np.exp(x[1]))), [0.9, np.log(0.2)], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-10))
pf, pg = tg(f.x[0], np.exp(f.x[1])), tg(g.x[0], np.exp(g.x[1]))
ph = mix(h.x[0], np.exp(h.x[1]))
print('target E[r] %.4f' % Er(t))
print('forward  mu=%.3f sd=%.3f E[r]=%.3f' % (f.x[0], np.exp(f.x[1]), Er(pf)))
print('reverse  mu=%.3f sd=%.3f E[r]=%.3f' % (g.x[0], np.exp(g.x[1]), Er(pg)))
print('mixture  m=%.3f sd=%.3f E[r]=%.3f' % (h.x[0], np.exp(h.x[1]), Er(ph)))
mu_r = g.x[0]

ds = slice(None, None, 40)   # thin the grid for plotting (keeps the SVG small)
fig, axes = plt.subplots(1, 3, figsize=(FULL_W, 2.35), sharex=True, sharey=True)
panels = [(pf, BLUE, '(a)', 'target-to-actor (forward) KL,\none Gaussian', Er(pf)),
          (pg, ORANGE_D, '(b)', 'actor-to-target (reverse) KL,\none Gaussian', Er(pg)),
          (ph, AQUA_D, '(c)', 'target-to-actor (forward) KL,\ntwo components', Er(ph))]
for ax, (p, c, lab, name, e) in zip(axes, panels):
    ax.fill_between(a[ds], t[ds], color=FILL, lw=0)
    ax.plot(a[ds], p[ds], color=c, lw=1.6)
    ax.set_xlim(-2, 2); ax.set_ylim(0, 5.6)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_xlabel(r'action $a$')
    panel_label(ax, lab)
    ax.text(0.5, 0.99, name, transform=ax.transAxes, ha='center', va='top', fontsize=8, color=INK, linespacing=1.2)
    ax.text(0.5, 0.80, rf'$\mathbb{{E}}[r]={e:.2f}$' if abs(e) > 0.5 else rf'$\mathbb{{E}}[r]={e:.3f}$',
            transform=ax.transAxes, ha='center', va='top', fontsize=8, color=c)
axes[1].plot(a[ds], tg(-mu_r, np.exp(g.x[1]))[ds], color=ORANGE_D, lw=1.0, ls=(0, (3, 2)), alpha=0.5)
axes[0].set_ylabel('density')
axes[0].text(0.0, 2.35, rf'gray: target, $\mathbb{{E}}[r]={Er(t):.3f}$', ha='center', va='bottom', fontsize=8, color=INK2)
fig.tight_layout(w_pad=1.0)
save(fig, 'F9_kl_directions')
