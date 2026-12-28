# Analysis plan 2

Written before the analysis, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time models. No live player data.
**Status:** done. The results are in [report 2](../reports/2-paper-power.md). Everything below is unchanged since before the scoring. Later changes are listed [in the report](../reports/2-paper-power.md#what-i-changed-after-seeing-the-results).

## Question
At level 10 with no equipment, which of my 33 draft units have a paper combat power more than 10% above or below the median of their role peers? Which should I review for adjustment now, and which must wait for a prototype because the answer depends on assumptions or unusual mechanics?

**Terms**
- **Paper combat power:** one score from stats and skills, calculated without simulating fights. The formula is in the method section.
- **Role peers:** the other units with the same intended role. The unit being tested is left out of its own median.
- **No equipment:** no weapons, gear or items.

**Seen before this plan was finished:** a quick preview on stats only, without skills. It left out one unit with no attack. At the 10% line, 8 of the other 32 units were outside.

## Data
The input is a private export from the game's design documents. It stays outside this repo.

| Content | Amount | Detail |
|---|---|---|
| Units | 33 | Main and secondary stats at level 10 and level 30, innate talents |
| Skills | 353 | Cost, cooldown, target and effect at each skill level |
| Gear | 119 | Stats, power band, level needed, skills |
| Items | 131 | Stats, effect, level needed |

**This analysis uses level 10 only.** Level 30, gear and items are kept for later analyses.
- **Level 10:** core skills only, before the unit chooses a branch. It has 10 skill points.
- **Level 30:** core skills and one full branch. It has 30 skill points.

### Effects table
Skills are written as free text, so the core skills were turned into a table with **one row per effect**. A skill that deals damage and also stops the enemy from acting gets two rows. An AI assistant entered the rows, and a script compared every number with the source. Its cost and cooldown are counted once per cast.

Each row holds the kind of effect, its amount at skill levels 1 to 5, the unit of that amount, who it affects, the number of targets, the duration, the trigger and the source text.

### How many targets an effect hits
| Effect | Floor | Baseline | Ceiling |
|---|---|---|---|
| Single target | 1 | 1 | 1 |
| Cone or line | 1 | 1.5 | 2 |
| Area | 1 | 2 | 3 |
| Every ally or every enemy | 5 | 5 | 5 |

The area ceiling is 3 because enemies rarely all stand together. The same table applies to basic attacks that hit an area.

**Found after the predictions were written:** the basic attack of H030 hits an area, but the stats-only preview counted one target. On stats alone, its gap from its peers is -29% with one target, +1% with two and +24% with three. The predictions were not changed.

### Checks done
| Check | Result |
|---|---|
| Level 10 stats | 33 units, no blanks, no duplicate IDs |
| Damage reduction and attack rate, recalculated | All 33 match |
| Level 30 stats, recalculated | All 165 match |
| Core skills in the effects table | 101 of 101, giving 203 effects |
| Numbers in the table that don't match the source | 0 |
| Active skills without a plain cost and cooldown | 1, which uses charges. It needs its own rule |

These checks show that the numbers were copied correctly. They don't show that each effect was put in the right category.

## Mechanic audit rule
**A unit gets the audit tag when at least one whole active skill can't be priced on paper.** At level 10 a unit has only two active skills. If one can't be priced, half of its active kit is missing from the score.

- **Tagged units still get a score**, but the score can't lead to "adjust now". They wait for the simulator.
- **An effect with a known range is not tagged.** It uses the floor, baseline and ceiling.
- **A passive that can't be priced** doesn't trigger the tag. It counts as zero on the floor and as a stated best case on the ceiling.

**Tagged:** 8 of 33 units: H009, H011, H014, H019, H025, H029, H031, H033.

**How the rule was chosen:** after the predictions and before any scoring. The first list had ten units. Two were removed because their effects have a known range.

## Method
Written on 2026-12-27, before the full scoring.

### The score
**Paper combat power = √(effective health × damage per second)**, over one fight of 90 seconds.

- **Effective health** is the raw damage a unit can absorb: health, regeneration, healing and shields, adjusted for its damage reduction. Incoming damage is 60% physical and 40% magic. Damage that control effects stop the enemy from dealing is added here.
- **Damage per second** is basic attacks plus skills, after the reference enemy's damage reduction.
- **Why multiply:** adding the two needs an exchange rate between health and damage. Multiplying doesn't.
- **Why 90 seconds:** health, mana and cooldowns carry over through a room of three waves, and 90 seconds is its time limit.

**Reference enemy and typical ally:** the median unit at level 10, with 56 damage per second, 8.1 physical defense and 6.5 magic defense.

### Rules
| Part | Rule |
|---|---|
| Mana | Both skills are cast in proportion to their cooldowns, scaled down to the mana available. Units start with 50% mana and half-charged skills |
| Skill points | All 21 ways to spend 10 points on three core skills. The median build is used for flags, and the range is shown |
| Buffs and debuffs | The changed stat × the share of the fight it is active × the number of targets |
| Effects on allies | Counted for the unit that casts them, using the typical ally |
| Effects that only reduce movement | Count as zero |
| H015 | Chooses 2 of 4 active skills. All 6 pairs are scored and the median is used |
| H026 | One skill uses charges: one every 6 seconds. Its five modes are averaged, with the worst as floor and the best as ceiling |
| H025 | Not scored, because it has no attack |

### Assumptions with a floor, baseline and ceiling
| Assumption | Floor | Baseline | Ceiling | Moves for |
|---|---|---|---|---|
| Healing, shields and regeneration that are not wasted | 60% | 70% | 80% | Everyone |
| Enemy damage prevented when it can't use skills | 10% | 25% | 50% | Everyone |
| Enemy damage prevented when it must attack the caster | 10% | 25% | 50% | Everyone |
| Number of targets | See the table above | | | One unit |
| Conditional passives, as a share of their full value | 0% | 50% | 100% | One unit |
| Useful effects without a number, as a bonus to the score | 0% | 2.5% | 5% | One unit |

**Fixed control values,** as the share of enemy damage prevented: can't act 100%, can't use basic attacks 90%, attacks random units 75%, interrupted and slowed 25%, can't move 25%.

**Everyone or one unit:** a shared assumption moves for all units together. A personal assumption moves for the tested unit, while its peers stay at the baseline.

### Flags and decisions
A unit is compared with the median of its role peers, leaving itself out. The main line is 10%. Results at 5%, 15%, 20% and 25% are also shown.

| Result | Decision |
|---|---|
| Outside on the same side at floor, baseline and ceiling, no audit tag | Review for adjustment now. An older design note that explains the gap makes it deliberate |
| Outside at only some of the three, or on different sides | Depends on assumptions: wait for the simulator |
| Audit tag | Wait for the simulator |
| Inside all three times | Leave alone |

### Checks on the result
1. Fight length of 60 and 30 seconds instead of 90.
2. Skills cast as soon as they are ready, instead of scaled equally.

A unit whose flag changes in either check counts as "depends on assumptions".

## Known weaknesses
- **The results can't prove these rules right.** They only show whether the answer changes when a rule changes. The simulator has to test the rules themselves.
- **Some values are judgment, not data:** the 50% baseline for conditional passives, the bonus for effects without a number, and most control values.
- **Healing counts for the healer**, so a support unit can look tough when its team is what gets tougher.
- **Skill combinations, positions and teamwork are missing.**
- **Role groups are small:** five or six units each, so the median can move with one unit.
- **The reference enemy is my own typical unit.** Real enemies in the game may be built differently.
- **About 93% of damage at level 10 comes from basic attacks** in a rough estimate, because mana allows few casts. Skills may therefore change the scores less than expected.

## What is published
Units, gear and items appear only as IDs. Skill texts, names and full stat tables stay private.

## What I expect, and what would prove me wrong
Written on 2026-12-26, before the full scoring.

**What I had already seen:** the stats-only preview above, and a rough damage or healing estimate for five units (H001, H002, H005, H020, H028). So I did not make these predictions without any numbers.

### Prediction 1: ten units are outside the 10% line
| Direction | Units | Why |
|---|---|---|
| Below | H008, H011, H014, H030 | Already below on stats, and I expect skills not to close the gap |
| Above | H010, H013, H023, H032 | Already above on stats, and I expect skills not to close the gap |
| Above, new | H002 | Inside on stats, but has two strong damage skills |
| Above, new | H001 | Inside on stats, but has strong healing and removes harmful effects |

**Wrong if:** one of these ten is inside the line or on the other side, or another unit crosses it. The report will say how many of the ten were right.

**Not counted:** H009, because its skills depend on items, and H025, because it has no attack and the score would be zero. Both are marked for a mechanic audit from the start.

### Prediction 2: only two of the ten need adjusting now
- **Adjust now:** H001 and H002.
- **The other eight:** deliberate, or dependent on assumptions.

**Wrong if:** H001 or H002 turns out to be deliberate or dependent on assumptions, or any of the other eight needs adjusting now.

**Conflict to check:** report 1 called two of the other eight real problems. This prediction expects a different result for them.

### Prediction 3: what each result would mean
- The 10% line does not move after I see the results.
- **Fewer than 5 units outside** (half of what I predicted): the roster looks reasonably tight on paper.
- **More than half of the outside units depend on assumptions or unusual mechanics:** paper scoring can't answer the question, and those units wait for the simulator.

