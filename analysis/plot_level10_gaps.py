#!/usr/bin/env python3
"""Chart for report 2: paper combat power of each unit against its role peers.

Reads data/level10_gaps.csv, an anonymized export. A gap is the unit's score
against the median of the OTHER units in its role, at floor, baseline and
ceiling assumptions. Method: docs/analysis-plan-2.md.
"""
import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent.parent
LINE = 10            # percent, from docs/analysis-plan-2.md
LOW, HIGH = -45, 68  # the axis; longer ranges end in an arrow
TEXT, MUTED, GRID, BAND = "#191919", "#666666", "#e4e4e4", "#f1f1f1"
STYLE = {  # decision: color, marker
    "review now": ("#f47230", "D"),
    "depends on assumptions": ("#257de0", "o"),
    "skills can't be priced": ("#00b894", "s"),
    "leave alone": ("#8a8a8a", "o"),
}
ROLES = ["Ranger", "Mage", "Warrior", "Support", "Tank", "Assassin"]

with (ROOT / "data" / "level10_gaps.csv").open() as f:
    units = list(csv.DictReader(f))
scored = [u for u in units if u["baseline_pct"]]
for u in scored:
    u["base"] = float(u["baseline_pct"])
    ends = [float(u[k]) for k in ("floor_pct", "baseline_pct", "ceiling_pct")]
    u["low"], u["high"] = min(ends), max(ends)
count = Counter(u["final_decision"] for u in units)
print(dict(count))
print("outside at baseline:", sum(abs(u["base"]) > LINE for u in scored), "of", len(scored))

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
fig, axes = plt.subplots(3, 2, figsize=(11, 11.4))
fig.subplots_adjust(left=.07, right=.98, top=.855, bottom=.055, hspace=.3, wspace=.16)
for ax, role in zip(axes.flat, ROLES):
    rows = sorted((u for u in scored if u["role"] == role), key=lambda u: u["base"])
    ax.axvspan(-LINE, LINE, color=BAND, lw=0, zorder=0)
    ax.axvline(0, color="#b5b5b5", lw=1, zorder=1)
    for y, u in enumerate(rows):
        color, marker = STYLE[u["final_decision"]]
        cut = u["high"] > HIGH
        ax.plot([u["low"], min(u["high"], HIGH - 2)], [y, y], color=color, lw=5, alpha=.35,
                solid_capstyle="round", zorder=2)
        if cut:
            ax.plot(HIGH - 2, y, marker=">", ms=8, color=color, zorder=3)
        ax.plot(u["base"], y, marker=marker, ms=9, color=color, mec="white", mew=1.5, zorder=4)
        label = "%+.0f%%" % u["base"] + (" (up to %+.0f%%)" % u["high"] if cut else "")
        ax.annotate(label, (HIGH if cut else u["base"], y), xytext=(0, 8), textcoords="offset points",
                    ha="right" if cut else "center", va="bottom", fontsize=9, color=TEXT)
    ax.set_title(role + "s", loc="left", fontsize=12, fontweight="bold", color=TEXT)
    ax.set_xlim(LOW, HIGH)
    ax.set_ylim(-.6, len(rows) - .3)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([u["id"] for u in rows], fontsize=10, color=TEXT)
    ax.set_xticks([-40, -20, 0, 20, 40, 60])
    ax.set_xticklabels(["-40%", "-20%", "Peers", "+20%", "+40%", "+60%"], fontsize=9, color=MUTED)
    ax.grid(axis="x", color=GRID, lw=.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)

fig.text(.02, .965, "Only H023 is clearly out of line. Most other gaps depend on assumptions",
         fontsize=17, fontweight="bold", color=TEXT)
fig.text(.02, .942, "Paper combat power at level 10, compared with the other units in the same role. "
         "Marker: baseline. Bar: floor to ceiling. Grey area: within 10%.", fontsize=10, color=MUTED)
handles = [Line2D([], [], color=c, marker=m, ls="", ms=9,
                  label="%s (%d)" % (d[0].upper() + d[1:], count[d])) for d, (c, m) in STYLE.items()]
fig.legend(handles=handles, loc=(.01, .9), ncol=4, frameon=False,
           fontsize=10.5, labelcolor=TEXT, handletextpad=.3)
fig.text(.02, .012, "H002, H012 and H018 depend on fight length or cast timing, not on the bar. H005 depends on a peer without priced skills. "
         "H025 (Support) has no attack, so no score.",
         fontsize=9, color=MUTED)
fig.savefig(str(ROOT / "charts" / "level10_gaps.png"), dpi=130, facecolor="white")
