#!/usr/bin/env python3
"""Check the fight model against cases worked out by hand. Run: python3 analysis/test_model.py"""
import numpy as np

import model as m

E = m.effect


def unit(*effects):
    return m.Unit("T", "Tank", 1000, 10.0, 100, 1.0, effects, "")   # 100 output without a kit


def near(a, b):
    assert abs(a - b) < 1e-6, (a, b)


def test_adding_bonuses_have_no_excess():
    near(m.kit_screen(unit(E("damage", .5, 5, 15), E("damage", .25, 5, 15)))[0], 0)


def test_multiplying_bonuses():
    # 1.5 x 1.25 = 1.875, against 1.75 if they added: 0.125 extra in the best 5 seconds
    u = unit(E("damage", .5, 5, 15, multiplies=True), E("damage", .25, 5, 15, multiplies=True))
    near(m.summary(m.fight(u, u.effects))[1], 187.5)
    near(m.kit_screen(u)[0], .125)


def test_copied_heal():
    # 80 healing copied twice at 50% = 80 extra on a base of 100
    near(m.kit_screen(unit(E("heal", 80, 5, 15), E("copy", .5, count=2)))[0], .8)


def test_separate_effects_have_no_excess():
    near(m.kit_screen(unit(E("attack_cut", .2, 5, 15, count=3), E("control", 1, 2, 12)))[0], 0)


def test_rules():
    fine = unit(E("summon", .1, count=2), E("control", 1, 2, 12), E("attack_cut", .2, 5, 15, count=3))
    assert m.rules_check(fine) == []
    broken = unit(E("summon", .1, count=4, counter="none"), E("control", 1, 2, 12, obeys_limits=False))
    assert m.rules_check(broken) == ["too many objects", "no counter", "skips the shared limits"]


def test_coverage():
    near(m.kit_screen(unit(E("attack_cut", .3, count=5)))[2], 1)
    # one more target every 5 s: 1, 2, 3, 4 targets for 5 s each, then 5 for 40 s
    near(m.kit_screen(unit(E("attack_cut", .3, count=5, ramp=5)))[2], (5 * 10 + 5 * 40) / 300)


def test_timing():
    # first use at half the cooldown (6 s), then every 12 s: 5 uses of 2 s in 60 s
    near(m.active(E("control", 1, 2, 12)).sum() * m.STEP, 10)


def test_stat_gap_ignores_itself():
    team = [u for u in m.make_roster(np.random.default_rng(1)) if u.role == "Tank"]
    scores = sorted(m.score(u) for u in team[1:])
    near(m.stat_gaps(team)[team[0].code], m.score(team[0]) / scores[1] - 1)


def test_roster_has_each_problem_once():
    units = m.make_roster(np.random.default_rng(1))
    assert len(units) == 24
    assert sorted(u.problem for u in units if u.problem) == sorted(m.PLANTED)


if __name__ == "__main__":
    tests = [f for name, f in sorted(globals().items()) if name.startswith("test_")]
    for t in tests:
        t()
    print("%d checks passed" % len(tests))
