import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Ellipse

FS = 9.5
fig, ax = plt.subplots(figsize=(FULL_W + 0.4, 2.55))
ax.set_xlim(0, 6.9); ax.set_ylim(0, 2.55); ax.set_aspect('equal'); ax.axis('off')

def T(x, y, t, **kw):
    ax.text(x, y, t, fontsize=kw.pop('fontsize', FS), ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

W, H = 1.35, 0.55
cx = [1.35, 3.6, 5.85]; yt, yb = 2.0, 0.9
def box(x, y, title, fc, ec=INK):
    ax.add_patch(FancyBboxPatch((x - W / 2, y - H / 2), W, H, boxstyle='round,pad=0.0,rounding_size=0.08', fc=fc, ec=ec, lw=1.1, zorder=3))
    ax.text(x, y, title, ha='center', va='center', fontsize=FS, zorder=4, linespacing=1.1)
def cylinder(x, y, title, fc):
    ax.add_patch(Rectangle((x - W / 2, y - H / 2 + 0.07), W, H - 0.14, fc=fc, ec='none', zorder=3))
    for xx in (x - W / 2, x + W / 2):
        ax.plot([xx, xx], [y - H / 2 + 0.07, y + H / 2 - 0.07], color=INK, lw=1.1, zorder=4)
    for yy, z in ((y + H / 2 - 0.07, 5), (y - H / 2 + 0.07, 2)):
        ax.add_patch(Ellipse((x, yy), W, 0.14, fc=fc, ec=INK, lw=1.1, zorder=z))
    ax.text(x, y - 0.02, title, ha='center', va='center', fontsize=FS, zorder=6)

box(cx[0], yt, r'online $Q_\phi$', '#e8f1fc')
box(cx[1], yt, 'environment', '#f2f2f2')
cylinder(cx[2], yt, r'replay $\mathcal{D}$', '#fdf0e6')
box(cx[0], yb, 'squared\nTD error', '#f2f2f2')
box(cx[1], yb, r'target $Q_{\bar\phi}$', '#e8f1fc')

def arr(p, q, ls='-', color=INK, path=None, lw=1.1):
    if path is None:
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=10, lw=lw, color=color, ls=ls, shrinkA=0, shrinkB=0, zorder=2))
    else:
        xs, ys = zip(*path)
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=2, solid_capstyle='butt')
        ax.add_patch(FancyArrowPatch(path[-2], path[-1], arrowstyle='-|>', mutation_scale=10, lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=2))
gx = lambda i: (cx[i] + cx[i + 1]) / 2
arr((cx[0] + W / 2, yt), (cx[1] - W / 2, yt)); T(gx(0), yt + 0.45, 'act\n' r'($\epsilon$-greedy)', linespacing=1.1)
arr((cx[1] + W / 2, yt), (cx[2] - W / 2, yt)); T(gx(1), yt + 0.45, 'store\n' r'$(s,a,r,s^\prime,d)$', linespacing=1.1)
arr((cx[0], yb + H / 2), (cx[0], yt - H / 2)); T(cx[0] - 0.1, (yt + yb) / 2, 'semi-gradient\nstep', ha='right', linespacing=1.1)
arr((cx[1] - W / 2, yb), (cx[0] + W / 2, yb)); T(gx(0), yb - 0.2, r"$\mathrm{max}_{a'}$" '\n' r"$Q_{\bar\phi}(s',a')$", linespacing=1.1)
arr((cx[0] + 0.5, yt - H / 2), (cx[1] - 0.35, yb + H / 2), ls=(0, (1.5, 2)), color=ORANGE_D)
T(3.3, 1.52, 'copy / Polyak', color=ORANGE_D)
arr((cx[2] - 0.35, yt - H / 2), (cx[1] + 0.35, yb + H / 2), ls=(0, (4, 2)))
T(5.0, 1.12, r'next states $s^\prime$', ha='left')
ylow = 0.2
arr(None, None, path=[(cx[2] + 0.4, yt - H / 2), (cx[2] + 0.4, ylow), (cx[0] - 0.4, ylow), (cx[0] - 0.4, yb - H / 2)])
T(cx[1], ylow + 0.15, r'minibatch $(s,a,r,d)$')
save(fig, 'F19_dqn_flow')
