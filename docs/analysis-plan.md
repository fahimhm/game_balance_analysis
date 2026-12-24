# Analysis plan

Written before the analysis, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time models on invented units. No live player data.

## Big question
**Which balance problems does a stat-sheet outlier check miss, and what check catches them?**

A common first check compares each unit's damage and survivability with others in its role. It is quick and easy to explain, but it only sees a unit's base numbers. It can't see what happens when two effects multiply each other.

## Data
- An invented roster of 24 units, 4 in each of 6 roles, identified by code (U01 to U24).
- Every unit follows the same stat budget, so no unit is stronger just because it was given more points.
- Each unit has base stats and two or three kit effects, such as a damage bonus, a heal or a weakening effect.
- Five units carry a planted problem, listed below. The rest carry ordinary kits.

| Planted problem | Type |
|---|---|
| P1 | Two damage bonuses multiply when they should not stack |
| P2 | A heal is counted twice through a copying effect |
| P3 | A weakening effect covers the whole enemy team and never ends |
| P4 | A summoned object has no real counter and too many can exist |
| P5 | An effect skips the rules that limit similar effects |

## Method
1. **Stat screen.** Score = √(effective health × damage per second) at max level. Flag a unit more than 15% away from the median of the other units in its role.
2. **Kit screen.** Simulate a 60-second fight for every unit. Switch each effect off alone, then in pairs. If two effects together give much more than their separate gains predict, flag the pair. Also flag effects that are active nearly all the time.
3. **Compare.** For both screens, count the planted problems found and the healthy units flagged by mistake.
4. **Fix.** For each problem: options considered, choice, reason, and numbers before and after.
5. **Stress test.** Repeat on 1,000 generated rosters and with different flag limits, so the answer doesn't depend on a single roster.

## What I expect
| Expectation | What would prove it wrong |
|---|---|
| The stat screen finds at most 1 of the 5 problems | It finds 2 or more |
| The stat screen flags some healthy units that are unusual on purpose | It flags none |
| The kit screen finds P1, P2 and P3 | It misses any of them |
| Neither screen reliably finds P4 and P5, which need a rules review | Either screen finds them on most rosters |
| Fixes bring units back in line without making them ordinary | A fixed unit is still flagged, or loses what made it special |

## Known weakness
I plant the problems and I also build the check that looks for them, so a good score alone proves little. Three things limit this:
- the flag limits are set here, before the roster exists
- P4 and P5 are included even though I expect to miss them
- the stress test reports false alarms as well as finds

## What playtest data would add
The case study ends with a short measurement plan: which events to record, which metric tests each fix, and how many matches are needed. For scale, telling a 55% win rate from 50% takes about 780 matches (5% significance, 80% power).

## Planned structure
| Path | Content |
|---|---|
| `README.md` | The case study, about 5 minutes to read, including how I worked with AI |
| `analysis/` | Scripts and one notebook that reproduce every number and chart |
| `data/` | The invented roster |
| `docs/` | This plan and the CV summary |
| `tools/` | The secrecy check |
