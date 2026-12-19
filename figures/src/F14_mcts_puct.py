import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import Circle, FancyArrowPatch

# worked numbers for the root (c_puct = 1.5, 20 simulations so far)
c = 1.5
N = np.array([12, 6, 2]); Q = np.array([0.30, 0.45, 0.10]); P = np.array([0.5, 0.3, 0.2])
score = Q + c * P * np.sqrt(N.sum()) / (1 + N)
print('PUCT scores', np.round(score, 3), 'argmax', score.argmax())

fig, ax = plt.subplots(figsize=(FULL_W, 3.9))
ax.set_xlim(0, 28.5); ax.set_ylim(-7.0, 11.6); ax.set_aspect('equal'); ax.axis('off')
RN = 0.5
def T(x, y, t, **kw):
    ax.text(x, y, t, fontsize=kw.pop('fontsize', 8), ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def node(x, y, fc='white', ec=INK, ls='-', lw=1.1, z=3):
    ax.add_patch(Circle((x, y), RN, fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
def edge(p, q, color=INK, lw=0.9, ls='-', z=2):
    p = np.array(p, float); q = np.array(q, float); u = (q - p) / np.hypot(*(q - p))
    ax.plot([p[0] + u[0] * RN, q[0] - u[0] * RN], [p[1] + u[1] * RN, q[1] - u[1] * RN], color=color, lw=lw, ls=ls, zorder=z, solid_capstyle='butt')
def badge(x, y, n, col):
    ax.add_patch(Circle((x, y), 0.6, fc=col, ec='none', zorder=6))
    ax.text(x, y, str(n), color='white', fontsize=8, fontweight='bold', ha='center', va='center', zorder=7)

root = (14.25, 10.5)
ch = [(5.25, 4.9), (14.25, 4.9), (23.25, 4.9)]
gc = {0: [(3.0, 1.0), (7.5, 1.0)], 1: [(12.0, 1.0), (16.5, 1.0)], 2: [(23.25, 1.0)]}
GREY = '#b9b9b9'
for i, c_ in enumerate(ch):
    sel = (i == 1)
    edge(root, c_, color=BLUE if sel else INK, lw=2.4 if sel else 0.9)
    for g in gc[i]:
        on = sel and g == gc[1][1]
        edge(c_, g, color=BLUE if on else GREY, lw=2.4 if on else 0.9)
node(*root); ax.text(root[0], root[1], r'$s$', ha='center', va='center', fontsize=9, zorder=4)
for i, c_ in enumerate(ch):
    node(*c_, ec=BLUE if i == 1 else INK, lw=2.0 if i == 1 else 1.1)
leaf = gc[1][1]
for i in gc:
    for g in gc[i]:
        if (i, g) == (1, leaf):
            node(*g, ec=ORANGE_D, ls=(0, (2, 1.5)), lw=1.8)
        else:
            node(*g, ec=GREY)

stat = lambda i: rf'$a_{i+1}$: $N={N[i]}$' '\n' rf'$\bar Q={Q[i]:.2f}$' '\n' rf'$P={P[i]:.1f}$'
T(6.5, 7.2, stat(0), ha='right', linespacing=1.4)
T(13.4, 5.8, stat(1), ha='right', linespacing=1.4, color=BLUE)
T(22.0, 7.2, stat(2), ha='left', linespacing=1.4)
badge(15.3, 8.0, 1, BLUE)
badge(leaf[0] + 1.6, leaf[1] - 0.1, 2, ORANGE_D)
T(leaf[0] - 0.7, leaf[1] - 1.2, r'$V_\theta(\mathrm{leaf})$', color=AQUA_D, ha='left')
badge(leaf[0] - 1.6, leaf[1] - 1.2, 3, AQUA_D)
for a, b in [(leaf, ch[1]), (ch[1], root)]:
    a = np.array(a, float); b = np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    p0 = a + u * 0.8 - n * 0.5; p1 = b - u * 0.8 - n * 0.5
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=9, color=VIOLET, lw=1.3, zorder=5, shrinkA=0, shrinkB=0))
badge(16.6, 3.0, 4, VIOLET)

# phase captions (second row)
cols = [(BLUE, 1, 'Selection', [r'descend by', r'the PUCT rule']),
        (ORANGE_D, 2, 'Expansion', [r'add the new', r'node to the tree']),
        (AQUA_D, 3, 'Evaluation', [r'network value', r'$V_\theta(\mathrm{leaf})$']),
        (VIOLET, 4, 'Backup', [r'update $N$, $\bar Q$', r'along the path'])]
xs = [0.3, 7.4, 14.5, 21.6]
for (col, n, name, lines), x in zip(cols, xs):
    badge(x + 0.6, -1.5, n, col)
    ax.text(x + 1.5, -1.5, name, fontsize=9, fontweight='bold', va='center')
    for j, ln in enumerate(lines):
        ax.text(x + 0.0, -3.0 - 0.95 * j, ln, fontsize=8, va='center', color=INK2)
T(14.25, -5.9, r'backup negates the value at each ply (two-player); after $N_{\mathrm{sim}}$ simulations $\pi_{\mathrm{search}}(a\mid s)\propto N(s,a)^{1/\tau_{\mathrm{visit}}}$', color=INK2)
T(0.3, 10.8, r'root scores ($c_{\mathrm{puct}}=1.5$):' '\n' r'$a_1$: 0.56, $a_2$: 0.74, $a_3$: 0.55' '\n' r'$\Rightarrow$ select $a_2$', color=BLUE, ha='left', va='center', linespacing=1.4)
save(fig, 'F14_mcts_puct')
