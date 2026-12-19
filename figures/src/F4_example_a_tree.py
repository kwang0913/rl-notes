import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch

fig, ax = plt.subplots(figsize=(FULL_W, 3.2))
ax.set_xlim(0, 15.2); ax.set_ylim(-4.3, 3.3); ax.set_aspect('equal'); ax.axis('off')
R = 0.32

def dec(x, y, lab):
    ax.add_patch(Circle((x, y), R, fc='white', ec=INK, lw=1.2, zorder=3))
    ax.text(x, y, lab, ha='center', va='center', fontsize=9, zorder=4)
def term(x, y, s=0.24):
    ax.add_patch(Rectangle((x - s, y - s), 2 * s, 2 * s, fc=INK, ec=INK, zorder=3))
def chance(x, y, s=0.24):
    ax.add_patch(Polygon([(x, y + s), (x + s, y), (x, y - s), (x - s, y)], fc=MUTED, ec=INK, lw=0.8, zorder=3))
def edge(p, q, sp=R, sq=0.3):
    d = np.array(q) - np.array(p); u = d / np.hypot(*d)
    ax.add_patch(FancyArrowPatch(np.array(p) + u * sp, np.array(q) - u * sq, arrowstyle='-|>',
                                 mutation_scale=8, lw=1.0, color=INK, zorder=2, shrinkA=0, shrinkB=0))
def T(x, y, t, **kw):
    ax.text(x, y, t, fontsize=8, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

s0 = (2.6, 0); s1 = (7.0, -1.8); T1 = (7.0, 2.3); T2 = (11.2, 0.1); ch = (11.2, -2.8)
Ta = (14.6, -1.6); Tb = (14.6, -4.0)
edge(s0, T1); edge(s0, s1); edge(s1, T2); edge(s1, ch, sq=0.28); edge(ch, Ta); edge(ch, Tb)
dec(*s0, r'$s_0$'); dec(*s1, r'$s_1$')
for t in (T1, T2, Ta, Tb): term(*t)
chance(*ch)

T(3.9, 2.2, r'stop, $r=1$')
T(3.9, 1.7, r'$Q^\pi=1,\ Q^*=1$', color=BLUE)
T(3.6, -1.3, r'go, $r=0$')
T(3.6, -1.8, r'$Q^\pi=0.9,\ Q^*=1.8$', color=BLUE)
T(7.7, -0.2, r'pass, $r=0$')
T(7.7, -0.7, r'$Q^\pi=0,\ Q^*=0$', color=BLUE)
T(8.6, -3.0, r'try')
T(8.7, -3.5, r'$Q^\pi=2,\ Q^*=2$', color=BLUE)
T(12.7, -1.75, r'$r=0$ w.p. $1/2$')
T(12.3, -3.95, r'$r=4$ w.p. $1/2$')

# state values
T(2.1, 0, r'$V^\pi(s_0)=0.95$' '\n' r'$V^*(s_0)=1.8$', ha='right', color=ORANGE_D, linespacing=1.5)
T(6.5, -2.25, r'$V^\pi(s_1)=1$' '\n' r'$V^*(s_1)=2$', ha='right', va='top', color=ORANGE_D, linespacing=1.5)

T(0.0, 3.25, r'$\gamma=0.9$; $\pi$ uniform at each decision', ha='left', va='top', color=INK2)
# key
ax.add_patch(Circle((10.6, 2.75), 0.2, fc='white', ec=INK, lw=1)); T(11.0, 2.75, 'decision state', ha='left')
chance(10.6, 2.05, 0.2); T(11.0, 2.05, 'chance (reward draw)', ha='left')
term(10.6, 1.35, 0.17); T(11.0, 1.35, 'terminal', ha='left')
save(fig, 'F4_example_a_tree')
