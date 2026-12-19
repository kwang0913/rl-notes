import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch

fig, ax = plt.subplots(figsize=(FULL_W, 3.1))
ax.set_xlim(0, 29); ax.set_ylim(-11.0, 2.7); ax.set_aspect('equal'); ax.axis('off')
RS, RA = 0.42, 0.17
DY = 1.0  # state -> action -> state spacing = 2*DY

def T(x, y, t, **kw):
    ax.text(x, y, t, fontsize=8, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

def state(x, y, boot=False):
    ax.add_patch(Circle((x, y), RS, fc='white', ec=BLUE if boot else INK, lw=1.8 if boot else 1.0, zorder=3))
def action(x, y):
    ax.add_patch(Circle((x, y), RA, fc=INK, ec=INK, zorder=3))
def term(x, y):
    ax.add_patch(Rectangle((x - 0.38, y - 0.38), 0.76, 0.76, fc=INK, ec=INK, zorder=3))
def link(x, y0, y1):
    ax.plot([x, x], [y0, y1], color=INK, lw=0.9, zorder=1)

def chain(x, n, end):
    """n transitions below the root state; end in {'boot','term'}; returns y of node k (k=0..n)."""
    ys = []
    for k in range(n + 1):
        y = -2 * DY * k
        ys.append(y)
        if k < n:
            action(x, y - DY)
            link(x, y, y - 2 * DY)
    for k in range(n + 1):
        if k == n and end == 'term':
            term(x, ys[k])
        else:
            state(x, ys[k], boot=(k == n and end == 'boot'))
    return ys

def ptitle(x, t, t2):
    T(x, -8.9, t, fontweight='bold')
    T(x, -8.9 - 0.0, '', )

# MC: complete return to the terminal state
ys = chain(2.0, 4, 'term'); T(2.0, 0.95, r'$S_t$')
# TD(0)
ys = chain(8.0, 1, 'boot'); T(8.0, 0.95, r'$S_t$'); T(8.85, ys[1], r'$\widehat V(S_{t+1})$', color=BLUE, ha='left')
# 3-step
ys = chain(14.0, 3, 'boot'); T(14.0, 0.95, r'$S_t$'); T(14.85, ys[3], r'$\widehat V(S_{t+3})$', color=BLUE, ha='left')
# TD(lambda)
x = 21.0
ys = chain(x, 4, 'term'); T(x, 0.95, r'$S_t$')
for k in (1, 2, 3):
    state(x, ys[k], boot=True)
lam = 0.8
labs = [r'$1-\lambda=0.2$', r'$(1-\lambda)\lambda=0.16$', r'$(1-\lambda)\lambda^{2}=0.128$']
for k in (1, 2, 3):
    T(x + 0.7, ys[k], labs[k - 1], ha='left', color=BLUE)
T(x + 0.7, ys[4], r'$\lambda^{3}=0.512$ (rest)', ha='left', color=BLUE)
for xc, t1, t2 in [(2.0, 'Monte Carlo', r'target $g_t$'),
                   (8.0, 'TD(0)', r'target $g_t^{(1)}$'),
                   (14.0, r'$n$-step TD, $n=3$', r'target $g_t^{(3)}$'),
                   (23.0, r'TD($\lambda$), $\lambda=0.8$', r'target $g_t^{\lambda}$')]:
    T(xc, -9.3, t1, fontweight='bold'); T(xc, -10.4, t2, color=INK2)
ky = 2.3
ax.add_patch(Circle((0.3, ky), 0.2, fc='white', ec=INK, lw=1)); T(0.65, ky, 'state', ha='left')
ax.add_patch(Circle((3.5, ky), 0.1, fc=INK, ec=INK)); T(3.8, ky, 'action', ha='left')
ax.add_patch(Rectangle((6.3, ky - 0.2), 0.4, 0.4, fc=INK, ec=INK)); T(6.9, ky, 'terminal', ha='left')
ax.add_patch(Circle((10.4, ky), 0.2, fc='white', ec=BLUE, lw=1.8)); T(10.75, ky, r'bootstrap: use $\widehat V$', ha='left', color=BLUE)
save(fig, 'F17_backup_diagrams')
