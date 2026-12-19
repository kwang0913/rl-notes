import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

gamma = 0.99
lams = [0, 0.5, 0.9, 0.95, 1.0]
cols = seq_blues(len(lams), 0.15, 1.0)
l = np.arange(0, 31)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(FULL_W, 2.45), gridspec_kw=dict(width_ratios=[1.25, 1]))
for lam, c in zip(lams, cols):
    w = (gamma * lam) ** l
    ax.plot(l, w, color=c, lw=1.4, marker='o', ms=2.2, mfc=c, mec=c, zorder=3)
ax.set_xlim(-0.5, 31)
ax.set_ylim(-0.03, 1.05)
ax.set_xticks([0, 10, 20, 30]); ax.spines['bottom'].set_bounds(0, 30)
ax.set_xlabel(r'lag $\ell$ (steps ahead)')
ax.set_ylabel(r'weight $(\gamma\lambda)^{\ell}$ on $\delta_{t+\ell}$')
leg_lab = {1.0: r'$\lambda=1$ (Monte Carlo)', 0.95: r'$\lambda=0.95$', 0.9: r'$\lambda=0.9$', 0.5: r'$\lambda=0.5$', 0.0: r'$\lambda=0$ (TD(0))'}
handles = [plt.Line2D([], [], color=c, lw=1.4, marker='o', ms=2.2) for lam, c in zip(lams, cols)][::-1]
ax.legend(handles, [leg_lab[l] for l in lams][::-1], loc='center left', bbox_to_anchor=(1.0, 0.5), frameon=False, handlelength=1.6, labelspacing=0.6, borderaxespad=0.3)
ax.text(0.98, 0.50, r'$\gamma=0.99$', transform=ax.transAxes, ha='right', va='center', fontsize=8, color=INK2)
panel_label(ax, '(a)')

lam = np.linspace(0, 1, 200)
bias = (1 - lam) ** 2
var = lam ** 2 * 0.9 + 0.05 * lam
tot = bias + var
bx.plot(lam, bias, color=ORANGE_D, lw=1.5)
bx.plot(lam, var, color=BLUE, lw=1.5)
bx.plot(lam, tot, color=INK, lw=1.2, ls=(0, (4, 2)))
bx.text(0.17, 0.40, r'bias$^2$', color=ORANGE_D, fontsize=8, ha='left', va='center')
bx.text(0.74, 0.80, 'variance', color=BLUE, fontsize=8, ha='right', va='center')
imin = np.argmin(tot)
bx.text(lam[imin], tot[imin] + 0.07, 'sum', color=INK, fontsize=8, ha='center', va='bottom')
bx.set_xlim(0, 1); bx.set_ylim(-0.05, 1.12)
bx.set_xticks([0, 1]); bx.set_xticklabels([r'$0$' '\nTD(0)', r'$1$' '\nMC'])
bx.set_yticks([])
bx.set_xlabel(r'$\lambda$', labelpad=2)
bx.set_ylabel('estimator error')
bx.text(0.5, 0.98, 'schematic', transform=bx.transAxes, ha='center', va='top', fontsize=8, color=INK2, style='italic')
panel_label(bx, '(b)')
fig.tight_layout(w_pad=2.0)
save(fig, 'F3_gae')
