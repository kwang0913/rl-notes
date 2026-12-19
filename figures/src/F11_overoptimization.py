import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

d = np.linspace(1e-3, 10, 1000)
fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.5), sharex=True)
xl = r'$d=\sqrt{D_{\mathrm{KL}}(\pi\,\|\,\pi_{\mathrm{ref}})}$'

# (a) RL form: gold = d (alpha - beta log d); proxy keeps rising
al, be = 2.0, 0.8
gold = d * (al - be * np.log(d)); proxy = d * (2.8 - 0.6 * np.log(d))
dstar = np.exp(al / be - 1)
# (b) best-of-n form: gold = d (alpha - beta d)
al2, be2 = 2.0, 0.2
gold2 = d * (al2 - be2 * d); proxy2 = d * (2.8 - 0.12 * d)
dstar2 = al2 / (2 * be2)
print('peaks', dstar, dstar2)
for ax, g, p, ds, lab, ttl, ft in [(axes[0], gold, proxy, dstar, '(a)', 'RL', r'gold $=d(\alpha_{\mathrm{RL}}-\beta_{\mathrm{RL}}\log d)$'),
                                  (axes[1], gold2, proxy2, dstar2, '(b)', 'best-of-$n$', r'gold $=d(\alpha_{\mathrm{bon}}-\beta_{\mathrm{bon}} d)$')]:
    ax.plot(d, p, color=ORANGE_D, lw=1.6)
    ax.plot(d, g, color=BLUE, lw=1.6)
    gs = ds * (al - be * np.log(ds)) if lab == '(a)' else ds * (al2 - be2 * ds)
    ax.plot([ds], [gs], 'o', color=BLUE, ms=4.5, zorder=5)
    ax.axvline(ds, color=MUTED, lw=0.6, ls=':', zorder=0)
    ax.set_xlim(0, 10); ax.set_ylim(0, 17)
    ax.set_xticks([0, 2, 4, 6, 8, 10]); ax.set_yticks([])
    ax.set_xlabel(xl)
    panel_label(ax, lab)
    ax.text(0.03, 0.98, ttl, transform=ax.transAxes, ha='left', va='top', fontsize=8, color=INK2)
    ax.text(ds + 0.3, gs - (1.7 if lab == '(a)' else 2.0), 'peak of gold', fontsize=8, color=BLUE, ha='left', va='top')
    ax.text(9.9, 4.0 if lab == '(a)' else 5.6, ft, fontsize=8, color=BLUE, ha='right', va='bottom')
    ax.text(9.9, p[-1] + 0.4, 'proxy reward', fontsize=8, color=ORANGE_D, ha='right', va='bottom')
axes[0].set_ylabel('reward (schematic)')
axes[1].text(0.99, 0.55, '', transform=axes[1].transAxes)
fig.text(0.5, -0.02, 'schematic after Gao et al. (2023): shapes only, no real data', ha='center', va='top', fontsize=8, color=INK2, style='italic')
fig.tight_layout(w_pad=1.5)
save(fig, 'F11_overoptimization')
