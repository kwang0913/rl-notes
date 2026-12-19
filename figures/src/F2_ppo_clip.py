import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

eps = 0.2   # epsilon_clip
rho = np.linspace(0, 2, 401)
fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.5), sharex=True)

for ax, A, lab in zip(axes, (+1, -1), ('(a)', '(b)')):
    lin = rho * A
    clipv = np.clip(rho, 1 - eps, 1 + eps) * A
    ell = np.minimum(lin, clipv)
    lo, hi = (1 + eps, 2) if A > 0 else (0, 1 - eps)
    ax.axvspan(lo, hi, color=FILL, lw=0, zorder=0)
    ax.plot(rho, lin, ls=(0, (4, 2)), color=MUTED, lw=1.0, zorder=2)
    ax.plot(rho, ell, color=BLUE, lw=1.8, zorder=3)
    for x in (1 - eps, 1 + eps):
        ax.axvline(x, color=MUTED, lw=0.6, ls=':', zorder=1)
    ax.axvline(1, color=INK2, lw=0.5, zorder=1)
    ax.set_xlim(0, 2)
    ax.set_xticks([0, 1 - eps, 1, 1 + eps, 2])
    ax.set_xticklabels(['0', r'$1-\epsilon_{\mathrm{clip}}$', '1', r'$1+\epsilon_{\mathrm{clip}}$', '2'])
    ax.set_xlabel(r'ratio $\rho=\pi_\theta/\pi_{\theta_k}$')
    panel_label(ax, lab)
    ax.text(0.99, 1.04, r'$\widehat A>0$' if A > 0 else r'$\widehat A<0$',
            transform=ax.transAxes, ha='right', va='bottom', fontsize=9)

ax = axes[0]
ax.set_ylabel(r'per-sample objective $\ell(\rho,\widehat A)$')
ax.set_ylim(-0.1, 2.05)
ax.set_yticks([0, 0.5, 1, 1.5, 2])
ax.text(1.6, 0.55, 'clipped:\nzero gradient', ha='center', va='center', fontsize=8, color=INK2)
ax.text(1.22, 1.9, r'unclipped $\rho\widehat A$', ha='left', va='center', fontsize=8, color=MUTED)
ax.text(0.05, 1.5, r'$\min\{\rho\widehat A,\ \mathrm{clip}(\rho)\widehat A\}$', ha='left', va='center', fontsize=8, color=BLUE)
ax.text(0.12, 0.95, 'gradient kept', ha='left', va='center', fontsize=8, color=INK2)

ax = axes[1]
ax.set_ylim(-2.05, 0.1)
ax.set_yticks([-2, -1.5, -1, -0.5, 0])
ax.text(0.4, -1.45, 'clipped:\nzero gradient', ha='center', va='center', fontsize=8, color=INK2)
ax.text(1.05, -0.12, r'unclipped $\rho\widehat A$', ha='left', va='center', fontsize=8, color=MUTED, bbox=dict(fc='white', ec='none', pad=1.0))
ax.text(1.88, -0.66, 'gradient kept\n(also for $\\rho>1+\\epsilon_{\\mathrm{clip}}$:\nthe unfavorable side)', ha='right', va='center', fontsize=8, color=INK2)
fig.tight_layout(w_pad=2.0)
save(fig, 'F2_ppo_clip')
