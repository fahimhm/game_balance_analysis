#!/usr/bin/env python3
"""Step 5: repeat the comparison on 1,000 rosters and with other limits."""
import csv
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import model as m
from run_screens import kit_flag, rules_flag, stat_flag

ROSTERS = 1000
PROBLEMS = list(m.PLANTED)
DATA = Path(__file__).resolve().parent.parent / "data"


def one(i):
    return m.screen(m.make_roster(np.random.default_rng([7, i])))


def rates(rosters, flag):
    """Share of rosters where each problem is flagged, and share of healthy units flagged."""
    found = {p: np.mean([flag(r) for rows in rosters for r in rows if r["problem"] == p])
             for p in PROBLEMS}
    found["healthy"] = np.mean([flag(r) for rows in rosters for r in rows if not r["problem"]])
    return found


def right_reason(r):
    return {"P1": r["pair"] == "damage+damage" and r["pair_excess"] > m.PAIR_LIMIT,
            "P2": r["pair"] == "heal+copy" and r["pair_excess"] > m.PAIR_LIMIT,
            "P3": r["covering"] == "attack_cut" and r["coverage"] > m.COVERAGE_LIMIT}.get(r["problem"], False)


def main():
    with Pool(4) as pool:
        rosters = pool.map(one, range(ROSTERS), chunksize=50)
    table = []
    for limit in (0.10, 0.15, 0.20):
        table.append(("stat", "gap %d%%" % round(100 * limit),
                      rates(rosters, lambda r: stat_flag(r, limit))))
    for pair, cover in ((0.05, .75), (0.10, .75), (0.15, .75), (0.20, .75), (0.10, .60), (0.10, .90)):
        table.append(("kit", "pair %d%%, coverage %d%%" % (round(100 * pair), round(100 * cover)),
                      rates(rosters, lambda r: kit_flag(r, pair, cover))))
    table.append(("kit", "planned limits, right reason only", rates(rosters, right_reason)))
    table.append(("rules", "forms filled in truthfully", rates(rosters, rules_flag)))
    table.append(("kit or rules", "planned limits", rates(rosters, lambda r: kit_flag(r) or rules_flag(r))))

    with (DATA / "stress_summary.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["screen", "limits"] + PROBLEMS + ["healthy"])
        for name, limits, x in table:
            w.writerow([name, limits] + ["%.3f" % x[k] for k in PROBLEMS + ["healthy"]])
            print("%-14s%-36s" % (name, limits) + "  ".join("%s %3.0f%%" % (k, 100 * x[k]) for k in x))

    stat_found = [sum(stat_flag(r) for r in rows if r["problem"]) for rows in rosters]
    print("stat screen finds 0, 1, 2+ of 5:", *("%.0f%%" % (100 * np.mean(c)) for c in (
        np.equal(stat_found, 0), np.equal(stat_found, 1), np.greater(stat_found, 1))))
    three = [all(kit_flag(r) for r in rows if r["problem"] in ("P1", "P2", "P3")) for rows in rosters]
    print("kit screen finds P1, P2 and P3 together: %.0f%%" % (100 * np.mean(three)))
    pairs = [r["pair"] for rows in rosters for r in rows if not r["problem"] and r["pair_excess"] > m.PAIR_LIMIT]
    names, counts = np.unique(pairs, return_counts=True)
    print("false alarm pairs:", ", ".join("%s %.0f%%" % (names[i], 100 * counts[i] / len(pairs))
                                          for i in np.argsort(-counts)[:6]))


if __name__ == "__main__":
    main()
