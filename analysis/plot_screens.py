#!/usr/bin/env python3
"""Chart: how often each screen flags each planted problem, over 1,000 rosters."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
TEXT, MUTED, GRID, STAT, KIT = "#191919", "#666666", "#e6e6e6", "#f47230", "#257de0"
LABELS = [("P1", "Bonuses that multiply"), ("P2", "Heal counted twice"),
          ("P3", "Weakening that never ends"), ("P4", "Objects with no counter"),
          ("P5", "Effect that skips a rule"), ("healthy", "Healthy units (false alarms)")]

with (ROOT / "data" / "stress_summary.csv").open() as f:
    table = {(r["screen"], r["limits"]): r for r in csv.DictReader(f)}
stat = table["stat", "gap 15%"]
kit = table["kit", "pair 10%, coverage 75%"]

plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160)
fig.subplots_adjust(left=0.29, right=0.95, top=0.78, bottom=0.13)
for i, (key, _) in enumerate(LABELS):
    y = -i - (0.35 if key == "healthy" else 0)
    for row, color, dy in ((stat, STAT, 0.17), (kit, KIT, -0.17)):
        share = 100 * float(row[key])
        ax.barh(y + dy, share, height=0.29, color=color, zorder=2)
        ax.text(share + 1.2, y + dy, "%.0f%%" % share, va="center", fontsize=9.5, color=TEXT)
ax.axhline(-4.68, color=GRID, lw=1)
ax.set_yticks([-i - (0.35 if k == "healthy" else 0) for i, (k, _) in enumerate(LABELS)])
ax.set_yticklabels([name for _, name in LABELS], fontsize=10.5, color=TEXT)
ax.set_xlim(0, 108)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=9.5, color=MUTED)
ax.grid(axis="x", color=GRID, lw=1, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)

fig.text(0.02, 0.945, "The kit check catches three problem types. Two slip past both checks.",
         fontsize=14.5, color=TEXT)
fig.text(0.02, 0.895, "Share of units flagged, over 1,000 invented rosters with one planted problem of each type.",
         fontsize=10, color=MUTED)
handles = [plt.Rectangle((0, 0), 1, 1, color=STAT, label="Stat check"),
           plt.Rectangle((0, 0), 1, 1, color=KIT, label="Kit check")]
fig.legend(handles=handles, loc=(0.01, 0.815), ncol=2, frameon=False, fontsize=10,
           handlelength=1, handleheight=1)
fig.text(0.02, 0.03, "Simulated design-time numbers, no player data. The problems were planted by the same person who "
         "built the checks.", fontsize=8.5, color=MUTED)
fig.savefig(ROOT / "charts" / "screen_comparison.png", facecolor="white")
