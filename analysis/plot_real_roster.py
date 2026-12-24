#!/usr/bin/env python3
"""Chart: did the stat screen point at the units that needed fixing?

Reads data/real_roster_gaps.csv, an anonymized export of the real roster.
gap_pct is each unit's score against the median of the OTHER units in its role,
where score = sqrt(effective health x damage per second) at max level.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 15  # flag limit from docs/analysis-plan.md
TEXT, MUTED, GRID, OTHER, FIXED = "#191919", "#666666", "#e6e6e6", "#a3a3a3", "#257de0"

with (ROOT / "data" / "real_roster_gaps.csv").open() as f:
    rows = list(csv.DictReader(f))
scored = [dict(r, gap=int(r["gap_pct"])) for r in rows if r["gap_pct"]]
fixed = [r for r in scored if r["fixed_in_audit"] == "yes"]
flagged = [r for r in scored if abs(r["gap"]) > LIMIT]
both = [r for r in fixed if r in flagged]
no_score = [r for r in rows if not r["gap_pct"]]
print("%d units, %d scored, %d flagged, %d of %d scored fixes flagged"
      % (len(rows), len(scored), len(flagged), len(both), len(fixed)))

roles = sorted({r["role"] for r in rows}, reverse=True)
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160)
fig.subplots_adjust(left=0.11, right=0.97, top=0.76, bottom=0.17)
ax.axvspan(-LIMIT, LIMIT, color="#f4f4f4", zorder=0)
ax.axvline(0, color=MUTED, lw=1, zorder=1)

for y, role in enumerate(roles):
    ax.axhline(y, color=GRID, lw=1, zorder=1)
    placed = []
    for r in sorted((r for r in scored if r["role"] == role), key=lambda r: r["gap"]):
        # Stack units that would overlap instead of hiding one behind another.
        level = sum(1 for g in placed if abs(g - r["gap"]) < 1.6)
        placed.append(r["gap"])
        is_fixed = r in fixed
        ax.scatter(r["gap"], y + 0.2 * level, s=95 if is_fixed else 70, zorder=3 + is_fixed,
                   marker="D" if is_fixed else "o", color=FIXED if is_fixed else OTHER,
                   edgecolor="white", linewidth=1.5)
        if is_fixed or r in flagged:
            ax.annotate("%+d%%" % r["gap"] if r["gap"] else "0%", (r["gap"], y), xytext=(0, -17),
                        textcoords="offset points", ha="center", fontsize=9,
                        color=TEXT if is_fixed else MUTED)

ax.set_yticks(range(len(roles)))
ax.set_yticklabels(roles, fontsize=11, color=TEXT)
ax.set_ylim(-0.85, len(roles) - 0.4)
edge = max(abs(r["gap"]) for r in scored) + 6
ax.set_xlim(-edge, edge)
ticks = [t for t in range(-45, 46, 15) if abs(t) <= edge]
ax.set_xticks(ticks)
ax.set_xticklabels(["%+d%%" % t if t else "Role median" for t in ticks], fontsize=9.5, color=MUTED)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)

title = ("The stat check flagged %d units. The audit fixes were all elsewhere." % len(flagged)
         if not both else "The stat check flagged %d units, %d of the %d scored audit fixes among them."
         % (len(flagged), len(both), len(fixed)))
fig.text(0.02, 0.945, title, fontsize=14.5, weight="bold", color=TEXT)
fig.text(0.02, 0.895, "Stat score of each unit against the other units in its role, at max level. "
         "Shaded area: within %d%%, not flagged." % LIMIT, fontsize=10, color=MUTED)
handles = [ax.scatter([], [], s=95, marker="D", color=FIXED, label="Kit fixed in the power audit"),
           ax.scatter([], [], s=70, marker="o", color=OTHER, label="Other units")]
fig.legend(handles=handles, loc=(0.01, 0.80), ncol=2, frameon=False,
           fontsize=10, handletextpad=0.3)
fig.text(0.02, 0.03, "Real roster of an unannounced auto-battler, anonymized. Design-time numbers, no player data. "
         "%d units; %d audited unit has no\nbasic attack damage, so it can't be scored. "
         "Base stats only: skills and area damage are not included." % (len(rows), len(no_score)),
         fontsize=8.5, color=MUTED)
fig.savefig(ROOT / "charts" / "real_roster_gaps.png", facecolor="white")
