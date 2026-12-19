import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

a = np.linspace(-2, 2, 8001); da = a[1] - a[0]
r = -(a**2 - 1)**2
alphas = [1.0, 0.3, 0.1, 0.03]
cols = seq_blues(4, 0.25, 1.0)

# best-case tanh-Gaussian actor: a = 2 tanh(x), x ~ N(0, sigma^2), sigma^2 = (1/2) ln 3
s2 = 0.5 * np.log(3)
aa = np.linspace(-1.9995, 1.9995, 8001)
x = np.arctanh(aa / 2)
pa = np.exp(-x**2 / (2 * s2)) / np.sqrt(2 * np.pi * s2) / (2 / np.cosh(x)**2)
print('tanh-Gauss: mass', np.trapezoid(pa, aa), 'ratio mode/centre', pa[np.argmax(pa)] / pa[len(pa) // 2],
      'modes at', aa[np.argmax(pa)])

fig, ax = plt.subplots(figsize=(FULL_W, 2.7))
ax.axvspan(-2, 2, color='white', lw=0)
for al, c in zip(alphas, cols):
    t = np.exp(r / al); t /= t.sum() * da
    ratio = t.max() / t[len(a) // 2]
    print('alpha', al, 'peak', t.max().round(2), 'peak/valley', ratio.round(1))
    ax.plot(a, t, color=c, lw=1.6)
    ax.text(*((1.6, 0.5) if al == 1.0 else (1.32, 1.0) if al == 0.3 else (1.0 + (0.13 if al > 0.05 else 0.09), t.max())), rf'$\alpha_{{\mathrm{{ent}}}}={al:g}$', color=INK, fontsize=8, ha='left', va='center')
ax.plot(aa, pa, color=INK, lw=1.3, ls=(0, (1, 2)))
ax.text(0.0, pa[len(pa) // 2] + 0.35, r'tanh-Gaussian actor, $\sigma^2=(\ln 3)/2$', color=INK, fontsize=8, ha='center', va='bottom')
for v in (-1, 1):
    ax.axvline(v, color=MUTED, lw=0.5, ls=':', zorder=0)
ax.set_xlim(-2, 2.9); ax.set_ylim(0, 3.7)
ax.set_xticks([-2, -1, 0, 1, 2])
ax.spines['bottom'].set_bounds(-2, 2)
ax.set_xlabel(r'action $a$')
ax.set_ylabel(r'density of $\pi_{\mathrm{soft}}(a)$')
fig.tight_layout()
save(fig, 'F8_soft_target')
