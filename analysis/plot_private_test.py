#!/usr/bin/env python3
"""Chart: the checks on ten real kits. Only the totals are public."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
GROUPS = [("before_fix", "Broken kits, before the fix", "#f47230"),
          ("after_fix", "The same kits, after the fix", "#257de0"),
          ("untouched", "Kits the audit left alone", "#a3a3a3")]

with (ROOT / "data" / "private_test_totals.csv").open() as f:
    rows = list(csv.DictReader(f))

plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(9, 4.4), dpi=160)
fig.subplots_adjust(left=0.17, right=0.95, top=0.73, bottom=0.16)
for i, r in enumerate(rows):
    for (key, _, color), dy in zip(GROUPS, (0.26, 0, -0.26)):
        n = int(r[key])
        ax.barh(-i + dy, n, height=0.23, color=color, zorder=2)
        ax.text(n + 0.06, -i + dy, str(n), va="center", fontsize=10, color=TEXT)
ax.set_yticks([-i for i in range(len(rows))])
ax.set_yticklabels([r["test"] for r in rows], fontsize=11, color=TEXT)
ax.set_xlim(0, 5.2)
ax.set_xticks(range(6))
ax.set_xticklabels(["0"] + [str(n) for n in range(1, 5)] + ["5 of 5"], fontsize=9.5, color=MUTED)
ax.grid(axis="x", color=GRID, lw=1, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.02, 0.935, "On real kits, the pair test flagged good and broken units alike.", fontsize=14.5, color=TEXT)
fig.text(0.02, 0.875, "Units flagged by each test, 5 units per group.", fontsize=10, color=MUTED)
fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c, label=n) for _, n, c in GROUPS],
           loc=(0.01, 0.775), ncol=3, frameon=False, fontsize=10, handlelength=1, handleheight=1)
fig.text(0.02, 0.03, "Real kits of an unannounced auto-battler, simplified by hand. Design-time numbers, no player data. "
         "Ten units: a small test.", fontsize=8.5, color=MUTED)
fig.savefig(ROOT / "charts" / "private_test.png", facecolor="white")
