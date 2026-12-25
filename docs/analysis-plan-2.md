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

## To write before the analysis starts
- Method and exact limits
- What I expect, and what would prove me wrong
- Known weaknesses
