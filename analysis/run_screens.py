#!/usr/bin/env python3
"""Steps 1-3: build one invented roster, run all three checks, write the tables.

START is the date the script was written. It was not chosen for its result:
stress_test.py repeats everything on 1,000 other rosters.
"""
import csv
from pathlib import Path

import numpy as np

import model as m

START = 20261224
DATA = Path(__file__).resolve().parent.parent / "data"


def write(name, header, rows):
    with (DATA / name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    units = m.make_roster(np.random.default_rng(START))
    rows = m.screen(units)
    write("roster.csv", ["unit", "role", "health", "armor", "attack", "speed", "planted_problem"],
          [[u.code, u.role, u.health, u.armor, u.attack, u.speed, u.problem] for u in units])
    write("kits.csv", ["unit"] + list(m.Effect._fields),
          [[u.code] + list(e) for u in units for e in u.effects])
    write("screen_results.csv",
          ["unit", "role", "planted_problem", "stat_gap", "pair_excess", "pair", "coverage",
           "covering", "failed_rules", "stat_flag", "kit_flag", "rules_flag"],
          [[r["unit"], r["role"], r["problem"], round(r["stat_gap"], 3), round(r["pair_excess"], 3),
            r["pair"], round(r["coverage"], 3), r["covering"], r["rules"], int(stat_flag(r)),
            int(kit_flag(r)), int(rules_flag(r))]
           for r in rows])
    print("unit role      problem  stat gap  pair excess          coverage  flags")
    for r in rows:
        if r["problem"] or stat_flag(r) or kit_flag(r) or rules_flag(r):
            print("%s  %-9s %-7s %+7.0f%% %8.0f%% %-14s %6.0f%%  %s%s%s" % (
                r["unit"], r["role"], r["problem"] or "-", 100 * r["stat_gap"], 100 * r["pair_excess"],
                r["pair"], 100 * r["coverage"], "STAT " if stat_flag(r) else "",
                "KIT " if kit_flag(r) else "", "RULES: " + r["rules"] if rules_flag(r) else ""))


def stat_flag(r, limit=m.STAT_LIMIT):
    return abs(r["stat_gap"]) > limit


def kit_flag(r, pair=m.PAIR_LIMIT, coverage=m.COVERAGE_LIMIT):
    return r["pair_excess"] > pair or r["coverage"] > coverage


def rules_flag(r):
    return bool(r["rules"])


if __name__ == "__main__":
    main()
