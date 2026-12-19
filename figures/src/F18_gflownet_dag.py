import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(FULL_W * 0.85, 3.5))
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-1.0, 7.6); ax.set_aspect('equal'); ax.axis('off')

def T(x, y, t, **kw):
    ax.text(x, y, t, fontsize=8, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
RN = 0.5
pos = {'root': (5.0, 7.0), 'u': (1.5, 3.8), 'v': (5.0, 3.8), 'w': (8.5, 3.8), 'x1': (3.25, 0.4), 'x2': (8.5, 0.4)}
def circ(k, lab):
    x, y = pos[k]
    ax.add_patch(Circle((x, y), RN, fc='white', ec=INK, lw=1.2, zorder=3))
    ax.text(x, y, lab, ha='center', va='center', fontsize=9, zorder=4)
circ('root', r'root'); circ('u', r'$u$'); circ('v', r'$v$'); circ('w', r'$w$')
for k, lab in (('x1', r'$x_1$'), ('x2', r'$x_2$')):
    x, y = pos[k]
    ax.add_patch(FancyBboxPatch((x - 0.55, y - 0.42), 1.1, 0.84, boxstyle='round,pad=0.02,rounding_size=0.15', fc='#eaf2fb', ec=INK, lw=1.2, zorder=3))
    ax.text(x, y, lab, ha='center', va='center', fontsize=9, zorder=4)

def arrow(a, b, off=0.0, dotted=False, shrink=(RN, RN)):
    a = np.array(pos[a], float); b = np.array(pos[b], float)
    d = b - a; u = d / np.hypot(*d); n = np.array([-u[1], u[0]])
    p0 = a + n * off + u * shrink[0]; p1 = b + n * off - u * shrink[1]
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=8, lw=1.0 if not dotted else 1.1,
                                 color=INK if not dotted else ORANGE_D, ls=(0, (1.5, 2)) if dotted else '-', zorder=2, shrinkA=0, shrinkB=0))
for k in ('u', 'v', 'w'):
    arrow('root', k)
arrow('u', 'x1', off=-0.17, shrink=(RN, 0.5)); arrow('v', 'x1', off=-0.17, shrink=(RN, 0.5)); arrow('w', 'x2', off=-0.17, shrink=(RN, 0.45))
arrow('x1', 'u', off=-0.17, dotted=True, shrink=(0.5, RN)); arrow('x1', 'v', off=-0.17, dotted=True, shrink=(0.5, RN)); arrow('x2', 'w', off=-0.17, dotted=True, shrink=(0.45, RN))

# backward probabilities (orange), forward probabilities on root edges (gray)
T(1.6, 2.1, r'$P_B=1/2$', color=ORANGE_D, ha='right')
T(4.55, 2.1, r'$P_B=1/2$', color=ORANGE_D, ha='left')
T(8.15, 2.1, r'$P_B=1$', color=ORANGE_D, ha='right')
T(2.7, 5.9, r'$P_F=1/6$', color=INK2, ha='right')
T(5.3, 4.95, r'$P_F=1/6$', color=INK2, ha='left')
T(7.6, 5.9, r'$P_F=2/3$', color=INK2, ha='left')
# flows
def F(k, txt, dx=0.75, dy=0.0, ha='left'):
    x, y = pos[k]; T(x + dx, y + dy, txt, color=BLUE, ha=ha)
F('root', r'$F=3$'); F('u', r'$F=1/2$', dx=-0.75, ha='right'); F('v', r'$F=1/2$'); F('w', r'$F=2$')
F('x1', r'$R=F=1$', dx=-0.7, ha='right'); F('x2', r'$R=F=2$', dx=0.7)
# key
ax.plot([0.0, 0.7], [7.2, 7.2], color=INK, lw=1.0); T(0.85, 7.2, 'forward edge', ha='left')
ax.plot([0.0, 0.7], [6.6, 6.6], color=ORANGE_D, lw=1.1, ls=(0, (1.5, 2))); T(0.85, 6.6, 'backward probability', ha='left', color=ORANGE_D)
T(0.0, 6.0, r'flow $F$', ha='left', color=BLUE)
save(fig, 'F18_gflownet_dag')
