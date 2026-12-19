import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from style import *

p = np.linspace(0.5, 0.995, 400)
plain = 0.9 * p * (1 - p)
nat = np.full_like(p, 20.0)

fig, ax = plt.subplots(figsize=(HALF_W + 0.9, 2.5))
ax.semilogy(p, nat, color=BLUE, lw=1.8)
ax.semilogy(p, plain, color=ORANGE_D, lw=1.8)
ax.set_xlim(0.5, 1.0)
ax.set_ylim(3e-3, 5e1)
ax.set_xlabel(r'$p_{\mathrm{try}}$ at $s_1$')
ax.set_ylabel(r'change of logit $z$ per unit step')
ax.text(0.76, 28, r'natural direction $F^{-1}\nabla J=20$', color=BLUE, fontsize=8, ha='center', va='bottom')
ax.text(0.78, 0.2, r'plain gradient $\partial J/\partial z=0.9\,p(1-p)$', color=ORANGE_D, fontsize=8, ha='left', va='bottom')
for x, y, dy, tx in [(0.5, 0.225, 0.04, '0.225'), (0.99, 0.00891, 0.0023, '0.00891')]:
    ax.plot([x], [y], 'o', color=ORANGE_D, ms=4, zorder=4)
ax.annotate('0.225', (0.5, 0.225), xytext=(0.54, 0.075), fontsize=8, color=INK,
            arrowprops=dict(arrowstyle='-', lw=0.5, color=INK2), ha='left', va='center')
ax.annotate('0.00891', (0.99, 0.00891), xytext=(0.90, 0.0045), fontsize=8, color=INK,
            arrowprops=dict(arrowstyle='-', lw=0.5, color=INK2), ha='center', va='center')
ax.set_yticks([0.01, 0.1, 1, 10])
ax.set_yticklabels(['0.01', '0.1', '1', '10'])
ax.yaxis.set_minor_locator(mpl.ticker.NullLocator())
fig.tight_layout()
save(fig, 'F6_natural_gradient')
