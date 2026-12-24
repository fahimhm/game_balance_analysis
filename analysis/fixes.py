#!/usr/bin/env python3
"""Step 4: options for each planted problem, with numbers before and after."""
import csv

import numpy as np

import model as m
from run_screens import DATA, START, kit_flag


def change(unit, *changes):
    """Copy of a unit with some effects changed: (effect index, {field: value})."""
    effects = list(unit.effects)
    for i, fields in changes:
        effects[i] = effects[i]._replace(**fields)
    return unit._replace(effects=tuple(effects))


def options(problem, u):
    first, second = u.effects[0], u.effects[1]
    return {
        "P1": [("Halve the smaller bonus", False, change(u, (1, dict(value=second.value / 2)))),
               ("Bonuses add instead of multiplying", True,
                change(u, (0, dict(multiplies=False)), (1, dict(multiplies=False))))],
        "P2": [("Make the heal 30% smaller", False, change(u, (0, dict(value=first.value * 0.7)))),
               ("Copy each heal once, not twice", True, change(u, (1, dict(count=1))))],
        "P3": [("Halve the effect, keep it permanent", False, change(u, (0, dict(value=first.value / 2)))),
               ("Hold 2 enemies at most, and let it be removed", True,
                change(u, (0, dict(count=2, counter="remove it"))))],
        "P4": [("Halve the damage of each object", False, change(u, (0, dict(value=first.value / 2)))),
               ("2 objects at most, and they can be attacked", True,
                change(u, (0, dict(count=2, counter="attack it"))))],
        "P5": [("Halve its duration", False, change(u, (0, dict(duration=first.duration / 2)))),
               ("Follow the shared limits, same strength", True, change(u, (0, dict(obeys_limits=True))))],
    }[problem]


def measure(unit):
    average, best = m.summary(m.fight(unit, unit.effects))
    excess, _, coverage, _ = m.kit_screen(unit)
    return dict(average=average, best=best, pair_excess=excess, coverage=coverage,
                rules="; ".join(m.rules_check(unit)))


def main():
    units = {u.problem: u for u in m.make_roster(np.random.default_rng(START)) if u.problem}
    rows = []
    for problem in m.PLANTED:
        u = units[problem]
        for name, chosen, version in [("Before", None, u)] + options(problem, u):
            x = measure(version)
            rows.append([problem, u.code, name, {None: "", True: "chosen", False: "rejected"}[chosen],
                         round(x["average"], 1), round(x["best"], 1), round(x["pair_excess"], 3),
                         round(x["coverage"], 3), x["rules"], int(kit_flag(x))])
    with (DATA / "fixes.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["problem", "unit", "option", "decision", "average_output", "best_5s_output",
                    "pair_excess", "coverage", "failed_rules", "kit_flag"])
        w.writerows(rows)
    for r in rows:
        print("%s %s %-46s %-9s avg %5.1f  best %5.1f  pair %3.0f%%  cover %3.0f%%  %s%s" % (
            *r[:6], 100 * r[6], 100 * r[7], r[8], "  KIT FLAG" if r[9] else ""))


if __name__ == "__main__":
    main()
