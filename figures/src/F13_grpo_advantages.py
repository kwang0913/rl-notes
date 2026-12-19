import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

def rel(u, eps=1e-6):
    u = np.asarray(u, float)
    m = u.mean(); s = np.sqrt(((u - m)**2).mean())   # population std (1/M), as in Definition E3.6
    return (u - m) / (s + eps), m, s

u1 = np.array([1, 0, 0, 1, 0, 0])
z1, m1, s1 = rel(u1)
u2 = np.array([1, 1, 1, 1, 1, 1]); z2, m2, s2 = rel(u2)
print('mean', m1, 'std(1/M)', s1, 'scores', np.round(z1, 3), 'all-equal scores', np.round(z2, 3))

fig, axes = plt.subplots(1, 3, figsize=(FULL_W, 2.5), gridspec_kw=dict(width_ratios=[0.85, 1.35, 0.85]))
x = np.arange(1, 7)
# (a) rewards
ax = axes[0]
ax.bar(x, u1, color=MUTED, width=0.62)
ax.axhline(m1, color=INK, lw=0.8, ls=(0, (4, 2)))
ax.text(6.55, m1 + 0.04, r'$\bar u=1/3$', ha='right', va='bottom', fontsize=8)
ax.text(3.5, 1.14, r'std $s_u=0.47$', ha='center', va='center', fontsize=8, color=INK2)
ax.set_ylim(0, 1.25); ax.set_yticks([0, 1])
ax.set_ylabel(r'reward $u_g$')
panel_label(ax, '(a)')
# (b) standardized
ax = axes[1]
cols = [BLUE if v > 0 else ORANGE_D for v in z1]
ax.bar(x, z1, color=cols, width=0.62)
ax.axhline(0, color=INK2, lw=0.6)
for xi, v in zip(x, z1):
    ax.text(xi, v + (0.06 if v > 0 else -0.06), f'{v:+.2f}'.replace('-', '\u2212'), ha='center', va='bottom' if v > 0 else 'top', fontsize=8)
ax.set_ylim(-1.2, 1.9); ax.set_yticks([-1, 0, 1])
ax.set_ylabel(r'relative score $\widehat u^{\mathrm{rel}}_g$')
panel_label(ax, '(b)')
# (c) all equal
ax = axes[2]
ax.bar(x, u2, color=MUTED, width=0.62, alpha=0.5)
ax.plot(x, np.zeros(6), 'o', color=BLUE, ms=4, zorder=5)
ax.axhline(0, color=INK2, lw=0.6)
ax.set_ylim(-0.2, 1.25); ax.set_yticks([0, 1])
ax.text(3.5, 0.5, 'all equal:\nscores all 0,\nno signal', ha='center', va='center', fontsize=8, color=INK)
panel_label(ax, '(c)')
for ax in axes:
    ax.set_xticks(x); ax.set_xlabel(r'output $g$')
    ax.set_xlim(0.4, 6.6)
fig.tight_layout(w_pad=1.2)
save(fig, 'F13_grpo_advantages')
