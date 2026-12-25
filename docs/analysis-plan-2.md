# Analysis plan 2

Written before the analysis, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time models. No live player data.
**Status:** draft. The question is decided. The full scoring, with skills, has not started.

## Question
At level 10 with no equipment, which of my 33 draft units have a paper combat power more than 10% above or below the median of their role peers? Which should I review for adjustment now, and which must wait for a prototype because the answer depends on assumptions or unusual mechanics?

**Terms**
- **Paper combat power:** one score from stats and skills, calculated without simulating fights. The formula goes in the method section.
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

**Check done:** 165 calculated level 30 stats match the design documents.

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

## To write before the analysis starts
- Method and exact limits
- Known weaknesses
