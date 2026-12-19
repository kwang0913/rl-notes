import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

rng = np.random.default_rng(3)
fig, axes = plt.subplots(1, 2, figsize=(FULL_W, 2.9), sharey=True)
u = np.linspace(0, 1, 200)

# (a) conditional straight paths x_u = (1-u) x0 + u a, endpoints a = +-1
ax = axes[0]
n = 14
x0 = np.sort(np.clip(rng.standard_normal(n), -2.6, 2.6))
ends = np.where(np.arange(n) % 2 == 0, 1.0, -1.0)
for xi, ai in zip(x0, ends):
    ax.plot(u, (1 - u) * xi + u * ai, color=BLUE if ai > 0 else ORANGE_D, lw=0.9, alpha=0.85)
    ax.plot([0], [xi], 'o', color=MUTED, ms=2.2)
# base density at u=0 (left) and target at u=1 (right)
yy = np.linspace(-3, 3, 300)
base = np.exp(-yy**2 / 2) / np.sqrt(2 * np.pi)
ax.fill_betweenx(yy, 0, -0.16 * base / base.max(), color=FILL, lw=0)
for c, col in ((1, BLUE), (-1, ORANGE_D)):
    t = np.exp(-(yy - c)**2 / (2 * 0.12**2))
    ax.fill_betweenx(yy, 1, 1 + 0.14 * t, color=col, alpha=0.35, lw=0)
ax.set_xlim(-0.2, 1.2); ax.set_ylim(-3, 3)
ax.set_xticks([0, 0.5, 1]); ax.set_xlabel(r'flow time $u$')
ax.set_ylabel(r'action position $x_u$')
ax.text(-0.17, 2.85, r'noise $X_0$', fontsize=8, ha='left', va='center', color=INK2)
ax.text(1.17, 2.85, r'target $A$', fontsize=8, ha='right', va='center', color=INK2)
ax.text(0.5, -2.75, r'$X_u=(1-u)X_0+uA$', fontsize=8, ha='center', va='center', color=INK)
ax.set_yticks([-2, -1, 0, 1, 2])
panel_label(ax, '(a)')

# (b) learned (population-optimal) marginal flow vs regression to the mean
# target: equal mix of two points a=+-1; v*(u,x) = (E[A|x,u] - x)/(1-u), E[A|x,u] = tanh(u x/(1-u)^2)
ax = axes[1]
m = 60
x = rng.standard_normal(m)
us = np.linspace(0, 1 - 1e-3, 2000); du = us[1] - us[0]
traj = np.empty((len(us), m)); traj[0] = x
for k in range(1, len(us)):
    uk = us[k - 1]
    def v(uu, xx): return (np.tanh(uu * xx / (1 - uu)**2) - xx) / (1 - uu)
    h = du
    k1 = v(uk, traj[k - 1]); k2 = v(uk + h / 2, traj[k - 1] + h / 2 * k1)
    k3 = v(uk + h / 2, traj[k - 1] + h / 2 * k2); k4 = v(min(uk + h, 1 - 1e-4), traj[k - 1] + h * k3)
    traj[k] = traj[k - 1] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
fin = traj[-1]
print('final samples: frac near +1', np.mean(fin > 0), 'mean abs', np.abs(fin).mean().round(3), 'mean |a|-1 dev', np.abs(np.abs(fin) - 1).max().round(3))
for j in range(m):
    ax.plot(us, traj[:, j], color=BLUE if fin[j] > 0 else ORANGE_D, lw=0.7, alpha=0.7)
ax.plot([1.0], [0.0], marker='X', color=RED, ms=7, zorder=6, mec='white', mew=0.6)
ax.text(1.03, 0.0, r'squared-error' '\n' r'regression:' '\n' r'$\mathbb{E}[A]=0$', color=RED, fontsize=8, ha='left', va='center')
ax.set_xlim(-0.02, 1.45); ax.set_xticks([0, 0.5, 1]); ax.set_xlabel(r'flow time $u$')
ax.spines['bottom'].set_bounds(0, 1)
ax.set_ylim(-3, 3)
ax.text(0.5, -2.75, r'integrate $dY_u/du=v^*(u,Y_u)$', fontsize=8, ha='center', va='center')
panel_label(ax, '(b)')
fig.tight_layout(w_pad=1.0)
save(fig, 'F16_flow_matching')
