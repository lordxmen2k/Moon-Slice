#!/usr/bin/env python3
"""
Cover plates for "Moon Slice: The Arithmetic of Lunar Resources and Who Gets
Paid".

Style: minimalist geometric. Drawn at random from the fixed fourteen-item
house pool with seed 14698482675561643644, the first draw. The style suits
the subject: a slice is a segment of a circle, and the book's argument is
about who is allotted which segment of a finite whole. The draw is recorded
in build/cover_draw.json and in research/COVER-DRAW.md.

The plate is the house's dark instrument panel: ink ground, one phosphor
accent, one amber rule, a fine construction grid. A large circle, a single
wedge cut from it and divided into three unequal parts, a row of small marks
for the states that are not in the wedge, and a horizon rule. The
typography is set in LaTeX over it, in the same ink.

Output: 300 DPI PNG at 6 x 9 inches.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

PAPER = "#0C1016"
GRID = "#1A222C"
INK = "#8FD6C0"
INK2 = "#4C7D70"
ACCENT = "#E0A458"

W_IN, H_IN = 6.0, 9.0
DPI = 300


def sheet():
    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI)
    fig.patch.set_facecolor(PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_IN)
    ax.set_ylim(0, H_IN)
    ax.axis("off")
    fig.add_artist(Rectangle((-0.05, -0.05), 1.10, 1.10,
                              transform=fig.transFigure, facecolor=PAPER,
                              edgecolor="none", zorder=-10))
    return fig, ax


def rule(ax, x0, y0, x1, y1, w=0.6, c=INK, ls="-"):
    ax.plot([x0, x1], [y0, y1], color=c, linewidth=w, linestyle=ls, zorder=3)


def label(ax, x, y, text, size=5.4, c=INK, ha="left", va="center",
          family="DejaVu Sans Mono", weight="normal", rot=0):
    ax.text(x, y, text, fontsize=size, color=c, ha=ha, va=va,
            family=family, zorder=5, fontweight=weight, rotation=rot)


def construction_grid(ax):
    """The house's fine construction grid."""
    for i in range(1, 24):
        rule(ax, i * 0.25, 0, i * 0.25, H_IN, 0.25, GRID)
    for j in range(1, 36):
        rule(ax, 0, j * 0.25, W_IN, j * 0.25, 0.25, GRID)


def crop_marks(ax):
    for x, sx in ((0.18, 1), (W_IN - 0.18, -1)):
        for y, sy in ((0.18, 1), (H_IN - 0.18, -1)):
            rule(ax, x, y, x + sx * 0.22, y, 0.6, INK2)
            rule(ax, x, y, x, y + sy * 0.22, 0.6, INK2)


def the_circle(ax, cx, cy, r, lw=1.0):
    ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor=INK,
                        linewidth=lw, zorder=3))


def the_slice(ax, cx, cy, r, a0, a1, fill=0.14):
    """One wedge cut from the circle: the part that has been allocated."""
    pts = [(cx, cy)]
    steps = 90
    for k in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * k / steps)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    ax.add_patch(Polygon(pts, closed=True, facecolor=ACCENT, alpha=fill,
                         edgecolor="none", zorder=2))
    for a in (a0, a1):
        ar = math.radians(a)
        rule(ax, cx, cy, cx + r * math.cos(ar), cy + r * math.sin(ar),
             1.1, ACCENT)
    ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor=INK,
                        linewidth=1.0, zorder=3))


def front():
    fig, ax = sheet()
    construction_grid(ax)

    # The plate is composed so that no element sits under any type: the
    # horizon rule, the drop ticks and the row of state marks all sit
    # above the overline, which the cover typography sets at 3.96 in.
    cx, cy, r = 3.05, 6.925, 1.975

    # the whole: a finite circle
    the_circle(ax, cx, cy, r)

    # the slice: one wedge, divided into three unequal parts
    a0, a1 = -34.0, 30.0
    the_slice(ax, cx, cy, r, a0, a1)
    for a in (a0 + 14.0, a0 + 26.0):
        ar = math.radians(a)
        rule(ax, cx + 0.34 * r * math.cos(ar), cy + 0.34 * r * math.sin(ar),
             cx + r * math.cos(ar), cy + r * math.sin(ar), 0.7, ACCENT)

    # the centre, marked
    ax.add_patch(Circle((cx, cy), 0.045, facecolor=ACCENT, edgecolor="none",
                        zorder=6))

    # a row of small marks: the states that are not in the slice
    for k in range(30):
        x = 0.62 + k * 0.163
        rule(ax, x, 4.72, x, 4.72 + (0.14 if k % 3 else 0.22), 0.9,
             INK if k % 7 == 0 else INK2)

    # the horizon: the lunar surface
    rule(ax, 0.0, 4.45, W_IN, 4.45, 0.7, INK2)
    for k in range(3):
        rule(ax, 0.60 + k * 1.80, 4.45, 0.60 + k * 1.80, 4.28, 0.5, INK2)

    crop_marks(ax)

    fig.savefig(FIG / "cover_front_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_front_art.png")


def back():
    fig, ax = sheet()
    construction_grid(ax)

    # The back plate is composed so that nothing overlaps the blurb, which
    # the cover typography sets from 1.00 in upward. Every element of the
    # plate therefore sits above 3.80 in.
    cx, cy, r = 3.00, 7.20, 1.38
    the_circle(ax, cx, cy, r, lw=0.9)

    # the slice, turned
    a0, a1 = 18.0, 74.0
    the_slice(ax, cx, cy, r, a0, a1, fill=0.16)
    for a in (a0 + 18.0, a0 + 32.0):
        ar = math.radians(a)
        rule(ax, cx + 0.34 * r * math.cos(ar), cy + 0.34 * r * math.sin(ar),
             cx + r * math.cos(ar), cy + r * math.sin(ar), 0.7, ACCENT)

    # the three instruments, by force of law
    axis = 4.10
    rule(ax, 0.95, axis, 5.05, axis, 0.8, INK)
    bars = [(1.30, 1.30, INK2, "NOT A TREATY"),
            (2.70, 0.92, INK, "A TREATY"),
            (4.10, 0.50, ACCENT, "NO PUBLIC TEXT")]
    for x, h, col, txt in bars:
        ax.add_patch(Rectangle((x, axis), 0.82, h, facecolor=col, alpha=0.82,
                               edgecolor="none", zorder=3))
        label(ax, x + 0.41, axis + h + 0.12, txt, size=4.7, c=col, ha="center")
    label(ax, 0.95, 3.86, "THE THREE INSTRUMENTS", size=5.0, c=INK2)

    crop_marks(ax)

    fig.savefig(FIG / "cover_back_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_back_art.png")


if __name__ == "__main__":
    front()
    back()
