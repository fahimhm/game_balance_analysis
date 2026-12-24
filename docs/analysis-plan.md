# Analysis plan

Written before the analysis, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time models. The analysis uses invented units, plus one anonymized chart of the real roster. No live player data.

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

## Additions
**1. Exact limits, set before the first run.** The method above says "much more" and "nearly all the time". In numbers:

| Rule | Limit |
|---|---|
| Stat screen: gap to the median of the other units in the role | more than 15% |
| Kit screen, pairs: gain of two effects together beyond the sum of their separate gains, in the whole fight or its best 5 seconds | more than 10% of the unit's output without a kit |
| Kit screen, coverage: average share of the enemy team held under one effect | more than 75% |

**2. The real roster was checked first.** The chart in `charts/real_roster_gaps.png` existed before the invented roster. It shaped the first expectation, so that expectation is not independent of it. The spread of the invented stats is set so that the stat screen flags about as many units as it did on the real roster (6 of 32).

**3. A third tool, the rules check.** Added after the first run, which confirmed that P4 and P5 slip past both screens.

**4. A private test on real kits.** Designed before it was run. See below.

**5. A review of the six flagged units.** The verdict rules were written before the review. See the last section.

**6. A correction (2026-12-24).** The first chart ignored one unit's reload pause. Its gap is +8%, not +29%. Three other units in its role moved by 2 points. The real roster now has 5 flagged units of 32 (16%), not 6. The text above and below keeps the old number, because the simulation was tuned to it.

## How the tools work
"Stat check" and "kit check" are the stat screen and the kit screen from the method.

### What the 1,000 rosters are for
They test the tools, not the game. It is like testing a smoke detector: light small fires on purpose and count how often the alarm rings.

- A script invents each roster: 24 units, 4 per role. Each unit gets 100 stat points, split at random with a lean towards its role, and 2 or 3 random effects that suit the role.
- Five units get one planted problem each, P1 to P5. The other 19 are healthy.
- One roster could give a good result by chance. With 1,000, "90%" means the tool caught that problem in 90% of the rosters.

They are only loosely related to the real roster:

| | Real roster | Invented rosters |
|---|---|---|
| Units flagged by the stat check | 6 of 32 (19%) | 19% on average, matched on purpose |
| Roles | 6 | The same 6 |
| Types of problem | 5 audit fixes | The same 5 types, roughly similar strength |
| Size | 33 units | 24 units |
| Stats and kits | Designed one by one | Random and much simpler |

So the 1,000 rosters say how the tools behave. They say nothing about whether the real roster is healthy.

### Stat check: is this score unusual for the role?
1. Effective health = health × (1 + armor ÷ 50)
2. Damage per second = attack × attacks per second
3. Score = √(effective health × damage per second)
4. Flag the unit if its score is more than 15% from the median of the other units in its role.

Example, U07 in `data/roster.csv`: effective health 2,328 and damage per second 112.5 give a score of 512. The other three units in its role have a median of 497. The gap is +3%, so it is not flagged, although its kit is broken.

### Kit check: do the effects do something unexpected?
It simulates a 60-second fight and runs two tests. Failing one is enough for a flag.

**Test A, pairs.** Do two effects give more together than their separate gains? U07 in its best 5 seconds:

| Effects on | Output per second | Gain |
|---|---|---|
| None | 112.5 | |
| Bonus 1 | 176.1 | +63.6 |
| Bonus 2 | 142.9 | +30.4 |
| Both, if they added | 206.5 | +94.0 |
| Both, simulated | 223.7 | +111.2 |

The extra 17.2 is 15% of 112.5. The limit is 10%, so U07 is flagged.

**Test B, coverage.** Does one effect hold most of the enemy team most of the time? U24 reaches one more enemy every 4.5 seconds and never ends. It covers 85% of the enemy team on average. The limit is 75%, so U24 is flagged.

### Rules check: is a required rule missing?
P4 and P5 have normal numbers. What is broken is a rule, so no limit on a number can find them. Every effect fills in a short form, and a script fails if an answer breaks a rule:

| Question | Rule |
|---|---|
| How many objects can exist at once? | At most 2 |
| What can the enemy do against it? | Every object and every effect on enemies needs an answer |
| Does it follow the shared control limits? | Every control effect must |

It checks what is written, not whether it is true. If the form says "can be attacked" but no unit ever targets the object, the check passes. A high score on invented units means little, because the script that plants the problem also fills in the form.

### The toolset
| Tool | Question | What it misses |
|---|---|---|
| Stat check | Is a number strange? | Ignores kits |
| Kit check | Do effects combine strangely? | Ignores rules, and flags some normal combinations |
| Rules check | Is a rule missing? | Believes what is written |
| Designer review and playtests | Does it work in play? | Takes time, and needs players |

## Private test on real kits
The invented problems were planted by the person who built the tools. This test uses problems nobody planted: the audited units of the real roster, with their kits as they were just before the audit.

**Units:** the 5 audited units, plus 5 units the audit left alone. Each comparison unit is drawn at random from the same role as an audited one.

**Method, fixed before running:**
- Max level, highest skill levels, no equipment. One branch of the kit per unit: the first, or the one the audit changed.
- Skills are used whenever ready. Resource costs are ignored. An area effect hits 2 enemies, a team effect reaches 4 allies.
- The limits stay the same: 10% for pairs, 75% for coverage.
- If a unit has no basic damage, the pair test uses the median of its role instead.
- Audited units are checked twice, before and after the fix.

**What I expect:** the kit check flags the 3 audited units with number problems before the fix and not after. The rules check flags the other 2. At most 1 of the 5 comparison units is flagged.

**Limits:** ten units is a small test. The kits are simplified by hand, knowing which units were broken. Only totals are published. Kits, codes and names stay private.

## Results so far

### Invented rosters (1,000)
| Tool | P1 | P2 | P3 | P4 | P5 | Healthy units flagged |
|---|---|---|---|---|---|---|
| Stat check | 10% | 14% | 17% | 17% | 22% | 19% |
| Kit check | 90% | 100% | 100% | 2% | 0% | 8% |
| Rules check | 0% | 0% | 100% | 100% | 100% | 0% |

The rules check also finds P3, because an effect nobody can remove has no counter. Its scores of 100% and 0% come from forms filled in by the same script that plants the problems.

### Private test on real kits
| Test | Audited, before the fix | Audited, after the fix | Comparison units |
|---|---|---|---|
| Kit check, pairs | 4 of 5 flagged | 4 of 5 flagged | 4 of 5 flagged |
| Kit check, coverage | 1 of 5 flagged | 0 of 5 flagged | 0 of 5 flagged |
| Rules check | 3 of 5 flagged | 0 of 5 flagged | 1 of 5 flagged |

**The expectation was wrong for the pair test.** It flags real kits whether or not they are broken, and a fix does not clear the flag. Reasons:
- Real kits are built so that skills support each other. One skill often does nothing without another. The invented kits hardly ever work that way, so 8% false alarms was far too hopeful.
- In one audited unit the problem needed three effects at once. Testing pairs can't see that.

**The coverage test and the rules check behaved as hoped.** Each flagged problem disappeared after its fix. The rules forms were filled in by someone who knew which units were broken, so this is weak evidence.

**A hint, found after looking:** the size of the pair excess may still be useful. Before the fix, the 4 flagged audited units had a largest excess of 101% to 292%. The comparison units had 0% to 57%. Three of the four stayed above 100% after the fix, so a large excess means "look here first", not "this is broken". This was not planned and needs a test on other units.

**What changes:** the pair test is no longer presented as an alarm. It is a way to decide which kits a designer reviews first.
"""

## Review of the six flagged units
**Status: rules written and committed on 2026-12-24, before the review. Results are at the end of this section.**

The stat check flagged six real units, and the case study leaves them open. This review asks: **is each gap a real balance problem?**

| Unit | Role | Gap to role |
|---|---|---|
| R01 | Assassin | -23% |
| R15 | Ranger | +29% |
| R16 | Ranger | -21% |
| R18 | Support | +22% |
| R27 | Tank | -24% |
| R30 | Warrior | -30% |

**What was known before:** their base stats, which made the chart. None of the six was in the private test.

### Verdict rules
Ask the questions in this order. The first "yes" decides, so each unit gets exactly one verdict.

| Step | Question | Evidence needed | Verdict |
|---|---|---|---|
| 1 | Does the gap close when the kit is counted? | The gap with the kit is 15% or less | **The score is unfair to it** |
| 2 | Is the gap a trade I chose earlier? | A design note, written before 2026-12-24, names this trade, and it fits the direction of the gap | **Deliberate** |
| 3 | Neither? | None | **Real problem:** change the stats or the kit |

**How the gap with the kit is measured:**
- Same formula as the stat check, but damage from skills, healing and shields count as output. Effects that protect the unit count as effective health.
- Same fight assumptions as the private test: 60 seconds, max level, highest skill levels, no equipment, an area effect hits 2 enemies, a team effect reaches 4 allies.
- Each unit is compared with the average of two units in its role, counted the same way. These are the two closest to the role median in the stat check. On a tie, the lower code is used.

**What does not count as evidence:**
- A reason thought of during the review.
- A general role description, such as "tanks deal little damage".
- A strength the model can't measure, such as holding enemies in place. It is written next to the verdict, but does not change it.

The 15% limit stays the same, whatever the result.

### What I expect
| Expectation | I am wrong if |
|---|---|
| Most gaps close when the kit is counted | Fewer than 4 of 6 close |
| At least one unit is a real problem | None is |

### Limits
- Two comparison units per role is a small base, and their kits are simplified by hand.
- The person who encodes the kits knows which units were flagged.
- Claude proposes each verdict with its evidence. I make the final decision. If I overrule the rules, both the rule's verdict and mine are shown.
- Only the verdict, the gap with the kit and a general reason are published. Kits and names stay private.

### Results
| Unit | Gap in the first chart | Corrected gap | Gap with the kit | Verdict |
|---|---|---|---|---|
| R01 | -23% | -23% | -35% | Real problem |
| R15 | +29% | +8% | +17% | Deliberate |
| R16 | -21% | -19% | +3% | The score is unfair to it |
| R18 | +22% | +22% | +34% | Real problem |
| R27 | -24% | -24% | -29% | Deliberate |
| R30 | -30% | -30% | +53% | Deliberate |

Claude proposed the verdicts and I accepted all six.

| Expectation | Result |
|---|---|
| Most gaps close when the kit is counted | **Wrong:** 1 of 6 closed |
| At least one unit is a real problem | Right: 2 of 6 |

**What to keep in mind:**
- **R15** follows the rules to "deliberate", but the flag itself came from a mistake in the score.
- **R30** is at +53% only if nobody interrupts its survival skill. Without that skill it is at -3%.
- **R01** depends on enemy equipment, and the model has none. Against enemies with three items it is still at about -27%, before counting everything its kit gains from them.
- **R18** is at +34% with the first branch of its kit and +28% with another one. Against only the stronger of its two peers, that other branch is at +11%. This is the weakest verdict.
- The two real problems are not fixed yet.
