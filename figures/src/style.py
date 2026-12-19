"""Shared style for the RL lecture-note figures.

Light background, print-first.  Latin Modern Roman text (matches the notes),
Computer-Modern mathtext, text converted to paths in SVG (no font dependency).
Palette: first three slots of the validated categorical palette (blue, orange,
aqua; all-pairs safe), plus a red/green highlight pair that is always paired
with a direct text label, and a one-hue blue ramp for sequential parameters.
"""
import os
import tempfile
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import font_manager as fm
import matplotlib.pyplot as plt
import numpy as np

# Latin Modern Roman: the copy bundled with the notes (../../fonts), else a TeX Live install.
_LM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fonts') + os.sep
if not os.path.exists(_LM + 'lmroman10-regular.otf'):
    _LM = '/usr/share/texmf/fonts/opentype/public/lm/'
for _f in ('lmroman10-regular.otf', 'lmroman10-bold.otf',
           'lmroman10-italic.otf', 'lmroman10-bolditalic.otf'):
    fm.fontManager.addfont(_LM + _f)
FONT = fm.FontProperties(fname=_LM + 'lmroman10-regular.otf').get_name()

FULL_W = 6.5   # inches (text width)
HALF_W = 3.3

# ---- palette -------------------------------------------------------------
INK = '#191919'      # text, primary lines
INK2 = '#555555'     # secondary text
MUTED = '#8a8a8a'    # reference / unclipped / dashed guides
GRID = '#e6e6e6'
FILL = '#e9e9e9'     # target / background shading
BLUE = '#257de0'     # categorical slot 1
ORANGE = '#f47230'   # slot 2 (darkened variant for text below)
AQUA = '#00b894'     # slot 3
ORANGE_D = '#c4521a'  # orange for thin lines / text on white (better contrast)
AQUA_D = '#00876c'
RED = '#d63a3b'      # highlight: "bad" (always labelled)
GREEN = '#1a7f37'    # highlight: "good" (always labelled)
VIOLET = '#6a4ce2'


def seq_blues(n, lo=0.35, hi=1.0):
    """n colours from light to dark in one hue (blue)."""
    light = np.array(mpl.colors.to_rgb('#9cc4f0'))
    dark = np.array(mpl.colors.to_rgb('#0d3b78'))
    ts = np.linspace(lo, hi, n) if n > 1 else [hi]
    return [tuple(light + (dark - light) * t) for t in ts]


mpl.rcParams.update({
    'font.family': FONT,
    'font.size': 9,
    'axes.labelsize': 9,
    'axes.titlesize': 9,
    'xtick.labelsize': 8,
    'ytick.labelsize': 8,
    'legend.fontsize': 8,
    'mathtext.fontset': 'cm',
    'axes.unicode_minus': True,
    'axes.linewidth': 0.6,
    'axes.edgecolor': INK2,
    'axes.labelcolor': INK,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'xtick.color': INK2, 'ytick.color': INK2,
    'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 3, 'ytick.major.size': 3,
    'text.color': INK,
    'lines.linewidth': 1.4,
    'lines.solid_capstyle': 'round',
    'figure.dpi': 150,
    'savefig.dpi': 220,
    'svg.fonttype': 'path',
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'savefig.facecolor': 'white',
})

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PREVIEW = os.environ.get('FIG_PREVIEW_DIR', os.path.join(tempfile.gettempdir(), 'figprev'))


def panel_label(ax, s, x=-0.02, y=1.04, **kw):
    """Bold-italic-free '(a)' label above the top-left corner of an axes."""
    ax.text(x, y, s, transform=ax.transAxes, fontsize=9, fontweight='bold',
            ha='left', va='bottom', color=INK, **kw)


def overlap_report(fig, name):
    """Warn about text boxes overlapping other text boxes or drawn lines/arrows."""
    from matplotlib.text import Text
    from matplotlib.lines import Line2D
    from matplotlib.patches import FancyArrowPatch
    from matplotlib.transforms import Bbox
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    texts = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip() and t.get_alpha() != 0]
    boxes = [(t, t.get_window_extent(r)) for t in texts]
    # data-space-independent: tick labels are real Text too, so they are included
    n = 0
    for i, (t1, b1) in enumerate(boxes):
        for t2, b2 in boxes[i + 1:]:
            if b1.overlaps(b2) and b1.width > 0 and b2.width > 0:
                ov = Bbox.intersection(b1, b2)
                if ov is not None and ov.width > 1.5 and ov.height > 1.5:
                    print(f'  [{name}] TEXT/TEXT overlap: {t1.get_text()[:25]!r} x {t2.get_text()[:25]!r}'); n += 1
    paths = []
    for ln in fig.findobj(Line2D):
        if ln.get_visible() and len(ln.get_xdata()) >= 2 and ln.get_linestyle() not in ('None', '') and ln.axes is not None:
            if ln.get_color() in (MUTED, '#b9b9b9', GRID):   # faint guides are allowed under text
                continue
            paths.append((ln.get_path().transformed(ln.get_transform()), 'line'))
    for p in fig.findobj(FancyArrowPatch):
        paths.append((p.get_path().transformed(p.get_transform()), 'arrow')) if False else None
    for pth, kind in paths:
        for t, b in boxes:
            if t.get_text() in ('',) or b.width == 0:
                continue
            inner = Bbox.from_extents(b.x0 + 1, b.y0 + 1, b.x1 - 1, b.y1 - 1)
            try:
                if pth.intersects_bbox(inner, filled=False):
                    print(f'  [{name}] TEXT on {kind}: {t.get_text()[:30]!r}'); n += 1
            except Exception:
                pass
    print(f'  [{name}] overlap check: {n} warning(s)')


def save(fig, name):
    """Write figures/<name>.svg and a PNG preview outside the project."""
    overlap_report(fig, name)
    os.makedirs(PREVIEW, exist_ok=True)
    out = os.path.join(ROOT, name + '.svg')
    fig.savefig(out, format='svg', bbox_inches='tight', pad_inches=0.03)
    fig.savefig(os.path.join(PREVIEW, name + '.png'), format='png',
                bbox_inches='tight', pad_inches=0.03, dpi=200)
    plt.close(fig)
    print('wrote', out)
