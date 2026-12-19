import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

a = np.linspace(-1, 1, 801)
qtrue = -a**2
data = np.array([-0.6, -0.5, -0.38, -0.25, -0.12, 0.0, 0.08, 0.2])
lo, hi = data.min(), data.max()
qhat = -a**2 + 1.45 * np.exp(-((a - 0.86) / 0.27)**2)
ia = np.argmax(qhat); a_hat = a[ia]
print('argmax Qhat at', a_hat, 'Qhat', qhat[ia].round(3), 'true Q there', qtrue[ia].round(3))
dist = np.maximum(0, np.maximum(lo - a, a - hi))
qcql = qhat - 4.0 * dist**2
ic = np.argmax(qcql)
print('CQL-style argmax', a[ic], 'true Q', qtrue[ic].round(3))

fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.6), sharey=True)
ax = axes[0]
for (x0, x1) in ((-1, lo - 0.1), (hi + 0.1, 1)):
    ax.axvspan(x0, x1, color=FILL, lw=0, zorder=0)
ax.plot(a, qtrue, color=INK, lw=1.5, zorder=3)
ax.plot(a, qhat, color=BLUE, lw=1.5, ls=(0, (4, 2)), zorder=3)
ax.plot(data, -data**2, '|', color=INK, ms=9, mew=1.2, zorder=4)
ax.plot([0], [0], 'D', color=GREEN, ms=5, zorder=5)
ax.plot([a_hat], [qhat[ia]], 'o', color=RED, ms=5, zorder=5)
ax.plot([a_hat], [qtrue[ia]], 's', mfc='white', mec=RED, ms=5, zorder=5)
ax.plot([a_hat, a_hat], [qtrue[ia], qhat[ia]], color=RED, lw=0.8, ls=':')
ax.text(0.65, 0.95, r'$\mathrm{argmax}\ \widehat Q$', color=RED, fontsize=8, ha='right', va='center')
ax.text(a_hat - 0.04, qtrue[ia] - 0.38, 'true value\nat that action', color=RED, fontsize=8, ha='right', va='center')
ax.text(-0.02, 0.17, 'best in-data action', color=GREEN, fontsize=8, ha='center', va='bottom')
ax.text(-0.42, -0.78, r'true $Q(a)$', color=INK, fontsize=8, ha='center', va='center')
ax.text(0.56, 0.55, r'critic $\widehat Q$ (illustrative)', color=BLUE, fontsize=8, ha='right', va='center')
ax.text(0.92, -1.6, 'no data: critic\nunconstrained', color=INK2, fontsize=8, ha='right', va='center')
ax.text(-0.2, -1.6, 'data support', color=INK2, fontsize=8, ha='center', va='center')
ax.set_xlim(-1, 1); ax.set_ylim(-1.95, 1.2)
ax.set_xlabel(r'action $a$'); ax.set_ylabel('value')
panel_label(ax, '(a)')

ax = axes[1]
ax.axvspan(lo - 0.1, hi + 0.1, color='#e3f1e6', lw=0, zorder=0)
ax.plot(a, qhat, color=BLUE, lw=1.0, ls=(0, (4, 2)), alpha=0.55, zorder=2)
ax.plot(a, qcql, color=ORANGE_D, lw=1.6, zorder=3)
ax.plot([a[ic]], [qcql[ic]], 'D', color=GREEN, ms=5, zorder=5)
ax.plot(data, -data**2, '|', color=INK, ms=9, mew=1.2, zorder=4)
ax.text((lo + hi) / 2, -1.6, 'support constraint:\nsearch only here', color=GREEN, fontsize=8, ha='center', va='center')
ax.text(-0.97, 1.12, 'CQL: off-support\nvalues pushed down', color=ORANGE_D, fontsize=8, ha='left', va='top')
ax.text(-0.97, 0.52, 'IQL: never queries\noff support', color=INK2, fontsize=8, ha='left', va='top')
ax.text(0.30, 1.05, r'illustrative $\widehat Q$', color=BLUE, fontsize=8, ha='left', va='center')
ax.set_xlim(-1, 1)
ax.set_xlabel(r'action $a$')
panel_label(ax, '(b)')
fig.tight_layout(w_pad=1.5)
save(fig, 'F7_offline_extrapolation')
