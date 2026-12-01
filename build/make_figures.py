#!/usr/bin/env python3
"""
Figures for "Moon Slice: The Arithmetic of Lunar Resources and Who Gets Paid".

Ten figures. Every number in them is taken from a document the book cites
and reads in the original: NASA's Ignition fact sheet of 24 March 2026, the
Moon Base User's Guide of April 2026, NASA OIG memorandum ML-26-002 of
24 June 2026, NASA's Artemis Accords signatory list, the United Nations
compilation A/AC.105/C.2/2026/CRP.9, the COPUOS consolidated summary
CRP.10, the Artemis Accords text, Resolution 680 (WRC-23), the ITU
Constitution and Resolution 218, Bluefors's press release and Interlune's.

Output: vector PDF into ../figures/ at the book's text width.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BG = "#0C1016"
PANEL = "#151D27"
EDGE = "#27333F"
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
AMBER = "#E0A458"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "axes.edgecolor": EDGE,
    "grid.color": EDGE,
    "font.family": "DejaVu Sans",
    "font.size": 7.2,
    "axes.titlesize": 8.2,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
    "legend.frameon": False,
    "figure.subplot.bottom": 0.19,
    "figure.subplot.left": 0.17,
    "figure.subplot.top": 0.90,
    "figure.subplot.right": 0.97,
})

W = 4.6


def ground(fig):
    """Paint the page edge to edge.

    The PDF backend rounds the page height, and the figure's own
    background patch does not quite reach the rounded edge, which leaves
    a white hairline along the bottom of every plate.
    """
    fig.add_artist(Rectangle((-0.05, -0.05), 1.10, 1.10,
                             transform=fig.transFigure, facecolor=BG,
                             edgecolor="none", zorder=-10))


def save(fig, name):
    fig.savefig(FIG / (name + ".pdf"))
    plt.close(fig)
    print("wrote", name)


def canvas(w=W, h=2.4):
    fig, ax = plt.subplots(figsize=(w, h))
    ground(fig)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(EDGE)
        ax.spines[spine].set_linewidth(0.6)
    ax.tick_params(length=2, labelsize=6.8, colors=TXTDIM)
    return fig, ax


# ---------------------------------------------------------------- F1
def fig_lists():
    """The three lists: the Accords by region, and the two smaller ones."""
    regions = ["Europe", "Asia", "Africa", "South America",
               "North America", "Oceania"]
    counts = [35, 19, 9, 8, 5, 2]
    fig, ax = canvas(h=2.05)
    y = list(range(len(regions)))[::-1]
    ax.barh(y, counts, color=ACCENT, height=0.6, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(regions, fontsize=7)
    ax.set_xlim(0, 40)
    ax.set_xlabel("Artemis Accords signatories (of 78), by UN M49 region",
                  fontsize=6.6)
    for yy, c in zip(y, counts):
        ax.text(c + 0.8, yy, str(c), va="center", fontsize=7, color=TXT)
    ax.grid(axis="x", lw=0.4, alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title("The three lists, by size", loc="left", pad=8)

    # the two smaller lists, as a side panel
    fig2, ax2 = canvas(h=2.05)
    ax2.axis("off")
    rows = [
        ("Artemis Accords", "78", ACCENT, "non-binding, 28 Oct 2026"),
        ("Outer Space Treaty", "118", ACCENTDIM, "binding, 1 Jan 2026"),
        ("Moon Agreement", "17", AMBER, "binding, 1 Jan 2026"),
        ("ILRS membership", "13 / 17 / 15", AMBER, "three official counts"),
    ]
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.text(0.0, 0.99, "The same lists, side by side", fontsize=8.2,
             color=TXT, fontweight="bold", va="top")
    yy = 0.80
    for name, val, col, note in rows:
        ax2.add_patch(Rectangle((0.0, yy - 0.055), 0.012, 0.115,
                                 facecolor=col, edgecolor="none",
                                 transform=ax2.transAxes))
        # the name and its note on one line; the value on the line below
        ax2.text(0.035, yy + 0.045, name, fontsize=7.0, color=TXT, va="top")
        ax2.text(0.35, yy + 0.045, note, fontsize=6.0, color=TXTDIM, va="top")
        ax2.text(0.035, yy - 0.020, val, fontsize=10.0, color=col,
                 va="top", fontweight="bold")
        yy -= 0.235
    save(fig, "fig01-lists")
    save(fig2, "fig01b-lists")


# ---------------------------------------------------------------- F2
def fig_money():
    """Where the money is: the contract values that are actually committed."""
    items = [
        ("Moon Base 1-2\n(budget line)", 20.0, ACCENT, "$20B"),
        ("CLPS 2.0 ceiling\n(budget line)", 6.0, ACCENT, "$6B"),
        ("Blue Origin HLS\n(contract)", 3.4, ACCENTDIM, "$3.4B"),
        ("Artemis hardware\n(contract)", 5.9, AMBER, "$5.9B"),
        ("He-3 largest order\n(contract)", 0.3, AMBER, "$0.3B"),
    ]
    fig, ax = canvas(h=2.30)
    fig.subplots_adjust(left=0.28)
    y = list(range(len(items)))[::-1]
    vals = [v for _, v, _, _ in items]
    cols = [c for _, _, c, _ in items]
    ax.barh(y, vals, color=cols, height=0.52, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels([n for n, _, _, _ in items], fontsize=6.3)
    ax.set_xlim(0, 23)
    ax.set_xlabel("US$ billion", fontsize=6.6)
    for yy, v, lab in zip(y, vals, [i[3] for i in items]):
        ax.text(v + 0.5, yy, lab, va="center", fontsize=7.2, color=TXT)
    ax.grid(axis="x", lw=0.4, alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title("Every large dollar in the lunar economy", loc="left", pad=8)
    save(fig, "fig02-money")


# ---------------------------------------------------------------- F3
def fig_cadence():
    """The demand: landings and delivered mass by Moon Base phase.

    Two panels rather than one with a second axis: the mass figures and
    the landing counts land on top of each other in a single frame, and
    the twin axis produces a scale that does not read.
    """
    phases = ["Phase 1\n2026-2028", "Phase 2\n2029-2032", "Phase 3\n2033+"]
    launches = [25, 27, 29]
    landings = [21, 24, 28]
    mass = [4, 60, 150]
    fig, (axa, axb) = plt.subplots(
        2, 1, figsize=(W, 2.85), gridspec_kw={"height_ratios": [1.45, 1]})
    ground(fig)
    for ax in (axa, axb):
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
        for spine in ("left", "bottom"):
            ax.spines[spine].set_color(EDGE)
            ax.spines[spine].set_linewidth(0.6)
        ax.tick_params(length=2, labelsize=6.6, colors=TXTDIM)
        ax.set_axisbelow(True)

    x = list(range(3))
    w = 0.30
    axa.bar([i - w / 2 - 0.02 for i in x], launches, width=w, color=ACCENTDIM,
            label="launches", zorder=3)
    axa.bar([i + w / 2 + 0.02 for i in x], landings, width=w, color=ACCENT,
            label="landings", zorder=3)
    axa.set_xticks(x)
    axa.set_xticklabels(phases, fontsize=6.4)
    axa.set_ylim(0, 36)
    axa.set_ylabel("count", fontsize=6.6)
    axa.grid(axis="y", lw=0.4, alpha=0.5, zorder=0)
    axa.legend(fontsize=6.2, loc="upper left", ncol=2, labelcolor=TXTDIM)
    for i, v in enumerate(landings):
        axa.text(i + w / 2 + 0.02, v + 0.8, str(v), ha="center", fontsize=6.6,
                 color=TXT)
    for i, v in enumerate(launches):
        axa.text(i - w / 2 - 0.02, v + 0.8, str(v), ha="center", fontsize=6.6,
                 color=TXTDIM)
    axa.set_title("The cadence the demand depends on", loc="left", pad=6)

    axb.bar(x, mass, width=0.52, color=AMBER, zorder=3)
    axb.set_xticks(x)
    axb.set_xticklabels(phases, fontsize=6.4)
    axb.set_ylim(0, 190)
    axb.set_ylabel("tonnes", fontsize=6.6)
    axb.grid(axis="y", lw=0.4, alpha=0.5, zorder=0)
    for i, v in enumerate(mass):
        axb.text(i, v + 5, ("%d t" % v), ha="center", fontsize=6.8, color=AMBER)
    axb.set_title("Payload delivered to the surface", loc="left", pad=6,
                  fontsize=7.6, color=TXTDIM)
    fig.subplots_adjust(left=0.13, right=0.97, top=0.91, bottom=0.13,
                        hspace=0.62)
    save(fig, "fig03-cadence")


# ---------------------------------------------------------------- F4
def fig_helium():
    """The helium-3 order book: what is contracted and by whom."""
    fig, ax = canvas(h=2.15)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 0.99, "The one real transaction", fontsize=8.2, color=TXT,
            fontweight="bold", va="top")

    bars = [
        ("Bluefors", "up to 10,000 L/yr", "2028-2037", 1.00, ACCENT),
        ("Maybell Quantum", "thousands L/yr", "2029-2035", 0.55, ACCENTDIM),
        ("US Dept. of Energy", "3 litres", "by Apr 2029", 0.05, AMBER),
    ]
    yy = 0.72
    for name, vol, when, frac, col in bars:
        ax.add_patch(Rectangle((0.0, yy - 0.115), 0.62, 0.105,
                                facecolor=PANEL, edgecolor=EDGE,
                                linewidth=0.6, transform=ax.transAxes))
        ax.add_patch(Rectangle((0.0, yy - 0.115), 0.62 * frac, 0.105,
                                facecolor=col, edgecolor="none",
                                alpha=0.85, transform=ax.transAxes))
        ax.text(0.018, yy - 0.062, name, fontsize=7.4, color=TXT, va="center")
        ax.text(0.645, yy - 0.040, vol, fontsize=7.0, color=TXT, va="center")
        ax.text(0.645, yy - 0.085, when, fontsize=6.4, color=TXTDIM,
                va="center")
        yy -= 0.215

    ax.text(0.0, 0.16, "Seller's aggregate: ~$500M in legally binding orders "
            "(Interlune, 20 Jul 2026).", fontsize=6.6, color=AMBER, va="top")
    ax.text(0.0, 0.075, "Nothing delivered. The producer has not landed.",
            fontsize=6.6, color=TXTDIM, va="top")
    ax.text(0.0, -0.02, "Bar length is the order of magnitude of the "
            "committed volume, not a common currency.",
            fontsize=5.9, color=TXTDIM, va="top")
    save(fig, "fig04-helium")


# ---------------------------------------------------------------- F5
def fig_instruments():
    """What each instrument says about the proceeds."""
    rows = [
        ("Outer Space Treaty", "Art. I", "principle", 0.35),
        ("Benefits Declaration", "Res. 51/122", "principle", 0.35),
        ("Moon Agreement", "Art. 11(7)(d)", "binding clause", 1.00),
        ("Artemis Accords", "Sec. 10", "silent", 0.0),
        ("ILRS", "no public text", "silent", 0.0),
    ]
    fig, ax = canvas(h=2.75)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.02, "Who says anything about the proceeds?",
            fontsize=8.2, color=TXT, fontweight="bold", va="top")
    ax.text(0.34, 0.905, "says something / says nothing", fontsize=6.0,
            color=TXTDIM, va="top")
    yy = 0.80
    for name, where, kind, frac in rows:
        col = AMBER if frac == 1.0 else (ACCENTDIM if frac > 0 else EDGE)
        ax.add_patch(Rectangle((0.0, yy - 0.090), 0.010, 0.105,
                                facecolor=col, edgecolor="none",
                                transform=ax.transAxes))
        ax.text(0.022, yy + 0.005, name, fontsize=6.8, color=TXT, va="top")
        ax.text(0.022, yy - 0.048, where, fontsize=5.9, color=TXTDIM,
                va="top")
        ax.add_patch(Rectangle((0.34, yy - 0.078), 0.44, 0.050,
                                facecolor=PANEL, edgecolor=EDGE,
                                linewidth=0.5, transform=ax.transAxes))
        if frac > 0:
            ax.add_patch(Rectangle((0.34, yy - 0.078), 0.44 * frac, 0.050,
                                    facecolor=col, edgecolor="none",
                                    alpha=0.9, transform=ax.transAxes))
        ax.text(0.80, yy - 0.053, kind, fontsize=5.9, color=TXTDIM,
                va="top")
        yy -= 0.155
    ax.text(0.0, 0.055, "Only the Moon Agreement contains a binding "
            "benefit-sharing clause,", fontsize=6.1, color=AMBER, va="top")
    ax.text(0.0, 0.005, "and it has seventeen parties.", fontsize=6.1,
            color=AMBER, va="top")
    save(fig, "fig05-instruments")


# ---------------------------------------------------------------- F6
def fig_wgclock():
    """The working group's clock."""
    events = [
        ("2021", "working group established", ACCENT),
        ("2022", "renamed; workplan adopted", ACCENTDIM),
        ("Mar 2025", "initial draft set", ACCENTDIM),
        ("Apr 2026", "consolidated summary\nCRP.10", ACCENT),
        ("Jul 2026", "consolidated draft set\n(non-binding)", AMBER),
        ("2027", "finalise principles;\npossible GA adoption", AMBER),
    ]
    fig, ax = canvas(h=1.95)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.02, "The COPUOS working group's clock",
            fontsize=8.2, color=TXT, fontweight="bold", va="top")
    ax.plot([0.03, 0.97], [0.44, 0.44], color=EDGE, lw=1.2,
            transform=ax.transAxes)
    n = len(events)
    for i, (when, what, col) in enumerate(events):
        x = 0.05 + i * (0.90 / (n - 1))
        ax.add_patch(Circle((x, 0.44), 0.016, facecolor=col,
                            edgecolor=BG, linewidth=0.8,
                            transform=ax.transAxes))
        up = (i % 2 == 0)
        ytxt = 0.62 if up else 0.30
        ax.plot([x, x], [0.44, ytxt - 0.03 if up else ytxt + 0.10],
                color=EDGE, lw=0.6, transform=ax.transAxes)
        ax.text(x, 0.70 if up else 0.285, when, fontsize=6.6, color=col,
                ha="center", va="top", fontweight="bold")
        ax.text(x, 0.63 if up else 0.215, what, fontsize=5.7, color=TXTDIM,
                ha="center", va="top")
    ax.text(0.0, -0.005, "The output is 'initial recommended principles' "
            "for consensus,", fontsize=6.0, color=TXTDIM, va="top")
    ax.text(0.0, -0.070, "and 'possible' General Assembly adoption.",
            fontsize=6.0, color=TXTDIM, va="top")
    save(fig, "fig06-wgclock")


# ---------------------------------------------------------------- F7
def fig_gso():
    """The geostationary precedent: two mechanisms, side by side."""
    fig, ax = canvas(h=2.35)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.02, "How the geostationary orbit was allocated",
            fontsize=8.2, color=TXT, fontweight="bold", va="top")

    boxes = [
        (0.0, "THE PLANS", "Appendices 30, 30A, 30B",
         ["A predetermined orbital position",
          "and a band of spectrum for every",
          "member state, whether used or not.",
          "",
          "Equitable access, in the Constitution.",
          "Degradation of developing countries'",
          "allotments documented in Res. 218."], ACCENT),
        (0.52, "THE REMAINDER", "first come, first served",
         ["Every band not covered by a plan is",
          "allocated on speed.",
          "",
          "Coordination procedure, notification,",
          "bringing into use.",
          "",
          "This is where the capable states are."], AMBER),
    ]
    for x0, head, sub, lines, col in boxes:
        ax.add_patch(Rectangle((x0, 0.12), 0.46, 0.76, facecolor=PANEL,
                               edgecolor=EDGE, linewidth=0.7,
                               transform=ax.transAxes))
        ax.add_patch(Rectangle((x0, 0.855), 0.46, 0.025, facecolor=col,
                               edgecolor="none", transform=ax.transAxes))
        ax.text(x0 + 0.025, 0.925, head, fontsize=7.6, color=col, va="top",
                fontweight="bold")
        ax.text(x0 + 0.025, 0.825, sub, fontsize=6.0, color=TXTDIM, va="top")
        yy = 0.715
        for ln in lines:
            if ln:
                ax.text(x0 + 0.025, yy, ln, fontsize=6.2, color=TXT, va="top")
            yy -= 0.070
    ax.text(0.0, 0.045, "Frequencies and orbits are \"limited natural "
            "resources\" (ITU Constitution, Art. 44).",
            fontsize=6.0, color=TXTDIM, va="top")
    ax.text(0.0, -0.010, "A formula, a forum and an enforcement path --- "
            "and a documented failure.", fontsize=6.0, color=AMBER, va="top")
    save(fig, "fig07-gso")


# ---------------------------------------------------------------- F8
def fig_spectrum():
    """The lunar spectrum allocation: the bands under study."""
    bands = [
        ("390-406.1 MHz", "outside the SZM only"),
        ("420-430 MHz", "outside the SZM only"),
        ("440-450 MHz", "outside the SZM only"),
        ("2 400-2 690 MHz", "space research service"),
        ("3 500-3 800 MHz", "space research service"),
        ("5 150-5 570 MHz", "space research service"),
        ("5 570-5 725 MHz", "space research service"),
        ("5 775-5 925 MHz", "space research service"),
        ("7 190-7 235 MHz", "space research service"),
        ("8 450-8 500 MHz", "space research service"),
        ("25.25-28.35 GHz", "space research service"),
    ]
    fig, ax = canvas(h=2.55)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.0, "The bands WRC-27 will allocate for the Moon",
            fontsize=8.2, color=TXT, fontweight="bold", va="top")
    yy = 0.855
    for band, note in bands:
        szm = "SZM" in note
        col = AMBER if szm else ACCENT
        ax.add_patch(Rectangle((0.0, yy - 0.052), 0.008, 0.058,
                                facecolor=col, edgecolor="none",
                                transform=ax.transAxes))
        ax.text(0.022, yy - 0.024, band, fontsize=6.8, color=TXT,
                va="center")
        ax.text(0.60, yy - 0.024, note, fontsize=5.9, color=TXTDIM,
                va="center")
        yy -= 0.074
    ax.text(0.0, 0.015, "Resolution 680 (WRC-23) study ranges; agenda item "
            "1.15 at WRC-27.", fontsize=5.9, color=TXTDIM, va="top")
    save(fig, "fig08-spectrum")


# ---------------------------------------------------------------- F9
def fig_blindspot():
    """The legal blind spot: what the national laws actually say."""
    cats = [
        ("Resource activity named in\nnational space policy", "0 of 70",
         ACCENTDIM),
        ("Signatory law mentions\nsafety zones", "0 of 70", AMBER),
        ("Signatory law permits\nprivate property rights", "5 of 70", ACCENT),
        ("Accords signatories that are\nOuter Space Treaty parties",
         "65 of 78", ACCENT),
    ]
    fig, ax = canvas(h=2.90)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.01, "The national-law blind spot", fontsize=8.2,
            color=TXT, fontweight="bold", va="top")
    ax.text(0.0, 0.905, "McGill IASL survey, 70 signatories at its "
            "31 July 2026 cut-off.", fontsize=6.0, color=TXTDIM, va="top")
    yy = 0.790
    for label, shown, col in cats:
        ax.add_patch(Rectangle((0.0, yy - 0.075), 0.010, 0.150,
                                facecolor=col, edgecolor="none",
                                transform=ax.transAxes))
        ax.text(0.022, yy + 0.055, label, fontsize=6.6, color=TXT, va="top")
        ax.text(0.022, yy - 0.078, shown, fontsize=8.2, color=col,
                va="top", fontweight="bold")
        yy -= 0.195
    ax.text(0.0, 0.030, "Nothing in the African signatories' published space "
            "policies mentions resource activity.", fontsize=6.1,
            color=AMBER, va="top")
    save(fig, "fig09-blindspot")


# ---------------------------------------------------------------- F10
def fig_mechanism():
    """The mechanism test: forum, formula, enforcement."""
    mechs = [
        ("Technical allocation\n(ITU model)", 1, 1, 1, ACCENT),
        ("Revenue fund\n(Moon Agreement Art. 11)", 0, 0, 1, AMBER),
        ("Services route\n(procurement)", 0, 0, 1, ACCENTDIM),
    ]
    fig, ax = canvas(h=2.45)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(0.0, 1.01, "The mechanism, tested", fontsize=8.2, color=TXT,
            fontweight="bold", va="top")
    hdr = ["forum", "formula", "enforcement"]
    hx = [0.62, 0.755, 0.90]
    for h, x in zip(hdr, hx):
        ax.text(x, 0.885, h, fontsize=6.2, color=TXTDIM, ha="center",
                va="top")
    yy = 0.740
    for name, f, fo, e, col in mechs:
        ax.add_patch(Rectangle((0.0, yy - 0.090), 0.58, 0.150,
                                facecolor=PANEL, edgecolor=EDGE,
                                linewidth=0.6, transform=ax.transAxes))
        ax.text(0.018, yy - 0.002, name, fontsize=6.9, color=TXT, va="top")
        for x, ok in zip(hx, (f, fo, e)):
            ax.add_patch(Circle((x, yy - 0.030), 0.020,
                                facecolor=(ACCENT if ok else EDGE),
                                edgecolor="none", transform=ax.transAxes))
            if not ok:
                ax.text(x, yy - 0.038, "x", fontsize=6.5, color=BG,
                        ha="center", va="center", fontweight="bold")
        yy -= 0.205
    ax.text(0.0, 0.105, "The technical route passes all three, but only "
            "over the radio layer,", fontsize=6.2, color=TXT, va="top")
    ax.text(0.0, 0.030, "which is not the layer that produces revenue.",
            fontsize=6.2, color=AMBER, va="top")
    save(fig, "fig10-mechanism")


if __name__ == "__main__":
    fig_lists()
    fig_money()
    fig_cadence()
    fig_helium()
    fig_instruments()
    fig_wgclock()
    fig_gso()
    fig_spectrum()
    fig_blindspot()
    fig_mechanism()
