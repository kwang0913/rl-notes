import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch

fig, ax = plt.subplots(figsize=(FULL_W * 0.92, 3.1))
ax.set_xlim(0, 12); ax.set_ylim(-3.6, 3.2); ax.set_aspect('equal'); ax.axis('off')

def box(x, y, w, h, title, sub, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.18', fc=fc, ec=INK, lw=1.1))
    ax.text(x + w / 2, y + h * 0.68, title, ha='center', va='center', fontsize=9, fontweight='bold')
    ax.text(x + w / 2, y + h * 0.30, sub, ha='center', va='center', fontsize=9)
box(0.4, 0.8, 3.6, 1.7, 'Agent', r'policy $\pi(a\mid s)$', '#e8f1fc')
box(8.0, 0.8, 3.6, 1.7, 'Environment', r'kernel $p(s^\prime,r\mid s,a)$', '#f2f2f2')
def arr(p, q, ls='-', rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=10, lw=1.2, color=INK, ls=ls,
                                 connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0))
arr((4.0, 2.1), (8.0, 2.1))
ax.text(6.0, 2.4, r'action $A_t$', ha='center', va='bottom', fontsize=9)
arr((8.0, 1.2), (4.0, 1.2), ls=(0, (4, 2)))
ax.text(6.0, 0.9, r'$S_{t+1},\ R_{t+1}$', ha='center', va='top', fontsize=9)
ax.text(6.0, 0.35, 'arrives one step later', ha='center', va='top', fontsize=8, color=INK2, style='italic')

# timeline
ys = -2.2
items = [('$S_0$', BLUE), ('$A_0$', INK), ('$R_1$', ORANGE_D), ('$S_1$', BLUE), ('$A_1$', INK), ('$R_2$', ORANGE_D), ('$S_2$', BLUE), ('$\\cdots$', INK)]
xs = np.linspace(1.0, 11.0, len(items))
ax.plot([0.4, 11.7], [ys, ys], color=INK2, lw=0.8, zorder=1)
ax.add_patch(FancyArrowPatch((11.4, ys), (11.9, ys), arrowstyle='-|>', mutation_scale=9, color=INK2, lw=0.8))
for x, (t, c) in zip(xs, items):
    ax.add_patch(plt.Circle((x, ys), 0.42, fc='white', ec=c, lw=1.1, zorder=2)) if t != '$\\cdots$' else None
    ax.text(x, ys, t, ha='center', va='center', fontsize=9, color=INK, zorder=3)
# brackets: step 0 = (S0, A0) -> (R1, S1)
def brace(x0, x1, y, txt, up=True):
    d = 0.22 if up else -0.22
    ax.plot([x0, x0, x1, x1], [y, y + d, y + d, y], color=INK2, lw=0.8)
    ax.text((x0 + x1) / 2, y + d + (0.12 if up else -0.12), txt, ha='center', va='bottom' if up else 'top', fontsize=8, color=INK2)
brace(xs[0] - 0.4, xs[1] + 0.4, ys + 0.6, r'choose $A_0$ at $S_0$')
brace(xs[2] - 0.4, xs[3] + 0.4, ys + 0.6, r'response to $A_0$')
brace(xs[3] - 0.4, xs[4] + 0.4, ys - 0.6, r'choose $A_1$ at $S_1$', up=False)
brace(xs[5] - 0.4, xs[6] + 0.4, ys - 0.6, r'response to $A_1$', up=False)
ax.text(0.0, -3.55, 'time ' r'$\rightarrow$', fontsize=8, color=INK2, ha='left', va='bottom')
save(fig, 'F5_agent_env_loop')
