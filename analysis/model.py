"""Invented units, a small fight model, and the three checks.

All numbers are made up. The unit of output is health points per second:
damage dealt + healing done + damage prevented.
"""
from collections import namedtuple
from itertools import combinations

import numpy as np

STAT_LIMIT = 0.15
PAIR_LIMIT = 0.10
COVERAGE_LIMIT = 0.75
MAX_OBJECTS = 2

FIGHT, STEP, BEST = 60.0, 0.5, 5.0      # seconds
ENEMIES = 5
ENEMY_DPS = 110.0                       # one standard enemy
TIME = np.arange(0, FIGHT, STEP)

# Share of the 100 stat points: health, armor, attack, speed.
ROLES = {
    "Tank": (45, 30, 13, 12),
    "Warrior": (35, 20, 25, 20),
    "Ranger": (20, 15, 35, 30),
    "Assassin": (18, 15, 35, 32),
    "Mage": (25, 20, 35, 20),
    "Support": (30, 25, 25, 20),
}
SPREAD = 10.0   # higher = units in a role are more alike. Set so the stat screen flags 19% of units,
                # as on the first real roster chart (6 of 32, later corrected to 5).

POOL = {
    "Tank": ["attack_cut", "control", "heal", "damage"],
    "Warrior": ["damage", "damage", "speed", "heal", "area"],
    "Ranger": ["damage", "speed", "area", "attack_cut"],
    "Assassin": ["damage", "damage", "speed", "control"],
    "Mage": ["area", "attack_cut", "control", "summon", "damage"],
    "Support": ["heal", "copy", "attack_cut", "speed", "control"],
}
PLANTED = {"P1": "Warrior", "P2": "Support", "P3": "Support", "P4": "Mage", "P5": "Tank"}

# value: strength. count: targets, objects or times counted. ramp: seconds per
# extra target. multiplies: a damage bonus that multiplies instead of adding.
# counter, obeys_limits: the form each effect fills in. Only rules_check() reads it.
Effect = namedtuple("Effect", "kind value duration cooldown count ramp multiplies counter obeys_limits")
Unit = namedtuple("Unit", "code role health armor attack speed effects problem")


COUNTERS = {"attack_cut": "remove it", "control": "resist it", "summon": "attack it"}


def effect(kind, value, duration=1.0, cooldown=1.0, count=1, ramp=0.0, multiplies=False,
           counter=None, obeys_limits=True):
    if counter is None:
        counter = COUNTERS.get(kind, "not needed")
    return Effect(kind, round(float(value), 3), round(float(duration), 1), round(float(cooldown), 1),
                  int(count), round(float(ramp), 1), multiplies, counter, obeys_limits)


def ordinary(kind, rng):
    u = rng.uniform
    if kind in ("damage", "speed"):
        if rng.random() < 1 / 3:
            return effect(kind, u(0.05, 0.15))                      # always on
        return effect(kind, u(0.10, 0.30), u(4, 8), u(12, 20))
    if kind == "area":
        return effect(kind, u(0.20, 0.40), count=rng.integers(1, 3))
    if kind == "heal":
        return effect(kind, u(60, 120), u(4, 8), u(12, 20))
    if kind == "copy":
        return effect(kind, u(0.15, 0.30))
    if kind == "attack_cut":
        if rng.random() < 0.2:
            return effect(kind, u(0.10, 0.25), u(3, 5), u(16, 24), count=ENEMIES)
        return effect(kind, u(0.10, 0.25), u(4, 8), u(12, 20), count=rng.integers(1, 4))
    if kind == "summon":
        return effect(kind, u(0.08, 0.15), count=rng.integers(1, 3))
    if kind == "control":
        return effect(kind, 1.0, u(1, 2), u(12, 18))
    raise ValueError(kind)


def planted(problem, rng):
    """Problems of the same types and rough size as ones met in a real design."""
    u = rng.uniform
    if problem == "P1":
        d, c = u(4, 8), u(14, 20)
        return [effect("damage", u(0.40, 0.60), d, c, multiplies=True),
                effect("damage", u(0.20, 0.30), d, c, multiplies=True)]
    if problem == "P2":
        return [effect("heal", u(60, 120), u(4, 8), u(12, 20)),
                effect("copy", u(0.30, 0.50), count=2)]
    if problem == "P3":
        return [effect("attack_cut", u(0.25, 0.35), count=ENEMIES, ramp=u(2, 6), counter="none")]
    if problem == "P4":
        return [effect("summon", u(0.10, 0.18), count=4, counter="none")]
    if problem == "P5":
        return [effect("control", 1.0, u(2, 3), u(12, 18), obeys_limits=False)]
    raise ValueError(problem)


def make_roster(rng, spread=SPREAD):
    units = []
    problems = {}
    for problem, role in PLANTED.items():
        problems.setdefault(role, []).append(problem)
    for role, shares in ROLES.items():
        marks = (problems.get(role, []) + [""] * 4)[:4]
        for problem in rng.permutation(marks):
            points = 100 * rng.dirichlet(np.array(shares) / 100 * spread)
            kit = planted(problem, rng) if problem else []
            kinds = [k for k in rng.permutation(POOL[role]) if k not in {e.kind for e in kit}]
            size = max(len(kit), rng.integers(2, 4))
            kit = kit + [ordinary(k, rng) for k in kinds[: size - len(kit)]]
            units.append(Unit("U%02d" % (len(units) + 1), role,
                              round(500 + 40 * points[0]), round(0.8 * points[1], 1),
                              round(40 + 2.2 * points[2]), round(0.6 + 0.02 * points[3], 2),
                              tuple(kit), str(problem)))
    return units


def base_dps(unit):
    return unit.attack * unit.speed


def score(unit):
    return np.sqrt(unit.health * (1 + unit.armor / 50) * base_dps(unit))


def stat_gaps(units):
    """Gap of each unit to the median of the other units in its role."""
    values = {u.code: score(u) for u in units}
    return {u.code: values[u.code] / np.median(
        [values[o.code] for o in units if o.role == u.role and o.code != u.code]) - 1
        for u in units}


def active(e):
    """1 while the effect runs. Skills start half charged; always-on has duration = cooldown."""
    if e.duration >= e.cooldown:
        return np.ones_like(TIME)
    since = TIME - e.cooldown / 2
    return ((since >= 0) & (since % e.cooldown < e.duration)).astype(float)


def targets(e):
    reach = np.full_like(TIME, float(e.count))
    if e.ramp:
        reach = np.minimum(reach, 1 + TIME // e.ramp)
    return reach


def fight(unit, effects):
    """Output per second at each time step with only the given effects on."""
    base = base_dps(unit)
    added, product, speed, area = 1.0, 1.0, 1.0, 1.0
    other, healing, copied = 0.0, 0.0, 1.0
    for e in effects:
        on = active(e)
        if e.kind == "damage" and e.multiplies:
            product = product * (1 + e.value * on)
        elif e.kind == "damage":
            added = added + e.value * on
        elif e.kind == "speed":
            speed = speed + e.value * on
        elif e.kind == "area":
            area = area + e.value * e.count
        elif e.kind == "summon":
            other = other + base * e.value * e.count
        elif e.kind == "heal":
            healing = healing + e.value * on
        elif e.kind == "copy":
            copied = copied + e.value * e.count
        elif e.kind == "attack_cut":
            other = other + ENEMY_DPS * e.value * targets(e) * on
        elif e.kind == "control":
            other = other + ENEMY_DPS * on
    return base * added * product * speed * area + healing * copied + other + np.zeros_like(TIME)


def summary(output):
    """Average output of the whole fight, and of its best few seconds."""
    n = int(BEST / STEP)
    total = np.concatenate(([0.0], np.cumsum(output)))
    return np.array([output.mean(), ((total[n:] - total[:-n]) / n).max()])


def kit_screen(unit):
    """(largest pair excess, that pair, largest coverage, that effect)."""
    base = base_dps(unit)
    alone = [summary(fight(unit, [e])) for e in unit.effects]
    excess, pair = 0.0, None
    for i, j in combinations(range(len(unit.effects)), 2):
        both = summary(fight(unit, [unit.effects[i], unit.effects[j]]))
        extra = float(((both - alone[i] - alone[j] + base) / base).max())
        if extra > excess:
            excess, pair = extra, (i, j)
    covers = [float((targets(e) * active(e)).mean() / ENEMIES)
              if e.kind in ("attack_cut", "control") else 0.0 for e in unit.effects]
    top = int(np.argmax(covers))
    return excess, pair, covers[top], top


def rules_check(unit):
    """List every rule the unit's forms break."""
    failed = []
    for e in unit.effects:
        if e.kind == "summon" and e.count > MAX_OBJECTS:
            failed.append("too many objects")
        if e.kind in COUNTERS and e.counter == "none":
            failed.append("no counter")
        if e.kind == "control" and not e.obeys_limits:
            failed.append("skips the shared limits")
    return failed


def screen(units):
    gaps = stat_gaps(units)
    rows = []
    for u in units:
        excess, pair, coverage, top = kit_screen(u)
        rows.append(dict(unit=u.code, role=u.role, problem=u.problem, stat_gap=gaps[u.code],
                         pair_excess=excess, coverage=coverage,
                         pair="+".join(u.effects[i].kind for i in pair) if pair else "",
                         covering=u.effects[top].kind if coverage else "",
                         rules="; ".join(rules_check(u))))
    return rows
