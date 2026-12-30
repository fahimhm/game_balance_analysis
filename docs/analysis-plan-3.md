# Analysis plan 3

Written before the simulator is built, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time simulation. No live player data.
**Status:** in progress. The question, the fight setup, the predictions and the data are written. The rest is listed under [Still open](#still-open).

## Question
**Main question:** In simulated 5v5 fights between teams that are identical except for one slot, which of H005, H022, H023 (current and fixed), H030 and H031 fall outside a 45-55% win rate against real peers of the same role? Should I edit, keep, adopt the fix, or wait for each one?

**Supporting question:** For which of them does the win rate move more than 8 percentage points when the fight, instead of my paper assumptions, decides things like how many enemies get hit?

### Why these five units
[Report 2](../reports/2-paper-power.md) could not settle them on paper.

| Unit | Role | What is still unknown |
|---|---|---|
| H022 | Support | How many allies its healing reaches, and for how long |
| H030 | Warrior | How many enemies its attacks hit, and how often it comes back after dying |
| H031 | Mage | What its skills are worth. Paper could not price them |
| H005 | Mage | Whether it is really too strong. Its paper gap depends on H031, one of its peers |
| H023 | Ranger | Whether the proposed fix works. The current and fixed versions are both tested |

### Two limits, two jobs
| Limit | What it judges | If a unit fails |
|---|---|---|
| Win rate outside 45-55% | The unit | Edit it, or adopt the fix |
| Win rate moves more than 8 points between the two runs | The paper method | Correct the paper assumption, not the unit |

**The two runs:** the first locks the paper assumptions, for example "an area attack always hits two enemies". The second lets the fight decide. Everything else stays the same, so a gap can come only from a wrong assumption, luck or a bug.

## Fight setup
Written on 2026-12-30, before any fight was simulated.

### Both teams are the same except for one slot
Example for H023, a Ranger:

| Slot | Team A | Team B |
|---|---|---|
| Teammate 1 | H004 | H004 |
| Teammate 2 | H010 | H010 |
| Teammate 3 | H007 | H007 |
| Teammate 4 | H013 | H013 |
| **Tested slot** | **H023** | **H008** |

Teammates have the same stats, skill levels and positions on both sides. If H023 wins more than half of these fights, beyond what luck explains, the reason is the tested slot.

### The opponent is a real peer, not an average unit
An average unit can have median stats, but talents and skills have no median. So the tested unit faces **two real peers of its role**, one at a time. The report shows each result and the average of the two.

### Many teams, the same list for every opponent
The four teammates change many times, because one team can suit a unit unusually well or badly. Both opponents are tested with **the same list of teams**. With different lists, a gap could come from the teams instead of the opponent.

| Team | Matchup 1 | Matchup 2 |
|---|---|---|
| 1 | H023 vs H008 | H023 vs H032 |
| 2 | H023 vs H008 | H023 vs H032 |
| ... | ... | ... |
| 210 | H023 vs H008 | H023 vs H032 |

**Where 210 comes from:** the simulator needs 17 units, the five tested ones and two others for each of the six roles. Those 12 others are also the teammates. In each test, the two opponents are left out, so no unit appears twice in a team. That leaves 10 teammates, and there are 210 ways to choose 4 of them.

### 2,100 fights per matchup
Each team fights 10 times, 5 on each side of the board, so the starting side can't help one team.

| Fights | Luck can move a win rate near 50% by about |
|---:|---:|
| 100 | ±10 points |
| 400 | ±5 points |
| **2,000** | **±2 points** |
| 10,000 | ±1 point |

The band is only 5 points wide on each side, so 400 fights are too few.

The number of teams matters as well. If the win rate typically varies by 10 points from team to team, the choice of teams moves the average by about:

| Teams | Error |
|---:|---:|
| 5 | ±9 points |
| 10 | ±6 points |
| 50 | ±3 points |
| 100 | ±2 points |
| 200 | ±1.4 points |

The 10 points is a guess. A small trial run will measure it.

### Check the simulator first
The same unit in the tested slot on both sides must win about 50%. If it doesn't, the simulator favors one side and no other result counts.

### Setups I rejected
| Setup | Why not |
|---|---|
| 1v1 | H022 would have no allies to heal |
| Random teams on both sides, with different teammates | One team is often much stronger, which hides the tested unit and pulls its win rate towards 50% |
| Five units against the game's enemies | 50% would no longer mean "as strong as its peers". This is a later analysis |

## What I expect, and what would prove me wrong
Written on 2026-12-30, before any fight was simulated.

### Prediction 1: all six versions are inside 45-55%
**Units:** H005, H022, H023 (current), H023 (fixed), H030 and H031.

**Why:** report 2 compared units one by one. A unit that stands out alone, like H023, may not stand out in a team, because its four teammates can even out the difference.

**Wrong if:** any of the six is outside the band when the fight decides.

### Prediction 2: only H022 and H030 move more than 8 points
Both win more than 55% with my paper assumptions locked, then drop inside the band when the fight decides.

**Why:** my paper assumptions were too generous for these two units.

**Wrong if:** either one moves 8 points or less, or moves up instead of down, or any other unit moves more than 8 points.

**Conflict to check:** on paper, H030 is 43% above its peers and H023 is 32% above. Together, the two predictions say that 43% is enough to leave the band in the locked run, but 32% is not.

## Data the simulator needs
Written on 2026-12-30, after the predictions. It comes from the game's private design documents, like the data in [plan 2](analysis-plan-2.md#data), at level 10 with no equipment.

| Data | In the documents? |
|---|---|
| Stats, skill costs, cooldowns and effects | Yes, checked in report 2 |
| Starting row, attack range, targeting rule | Yes, for all 33 units |
| Area shapes, and how units block each other | Yes |
| Movement speed | For 31 of 33 units, but not how far a unit moves per second |
| Cast time | Only for a few skills |
| When a unit uses a skill without a player | Only an example for heals |

### How I filled the gaps
| Gap | Rule | Why |
|---|---|---|
| Speed in tiles | 150 speed = 1 tile per second. A typical unit (300) closes the 2 tiles between two front rows in 1 second | Melee units should not be punished too much for walking |
| H001 and H005 have no speed | 300, the median of the other 31 | They have long range and rarely move |
| Skills without a cast time | They take effect at once, except for the flight time of shots | No other value is documented |

### When a unit casts a skill
There is one condition per type of skill, not per skill, so that no unit gets special treatment.

| Skill type | Cast when it is ready and |
|---|---|
| Damage or control on one target | The target is in range |
| Area damage or control | It would hit two or more enemies, or only one enemy is left |
| Heal or shield | An ally is under 50% health |
| Setup: buffs and placed objects | An enemy is in range, and the cast would not replace an object that is still standing |

If two skills are ready but there is mana for only one, the unit casts the one with the longer cooldown.

**Why not cast everything at once, as in report 2:** it would waste heals and area skills, which real players avoid.

**H022's healing object counts as setup.** It grows for 10 seconds before it reaches full strength, so waiting until an ally is hurt would be too late.

## Known weaknesses
- **It measures strength against peers, not the real game.** Players choose teams that work well together, and they fight the game's enemies, not a copy of their own team.
- **A peer can be off balance too.** Beating a weak peer doesn't make a unit too strong, which is why both results are shown.
- **The simulator has its own assumptions,** such as how units move and choose targets. Only a playable prototype can confirm them.
- **Random teams are not good teams.** Some have no Tank or no Support.

## Still open
1. **Can this test find a problem at all?** If a unit made clearly stronger on purpose still lands inside 45-55%, "inside the band" proves nothing.
2. Which two peers and teammates represent each role.
3. How to check that the data was copied correctly.
4. **The number of fights.** Basic attacks vary by only 5% and most units can't land critical hits without equipment. Repeating the same fight may give nearly the same result, so 2,100 fights could be worth far fewer. The error tables above are a draft until this is solved.
5. How a fight ends: the time limit, and who wins if both teams are still standing.
6. Whether the answer changes with other speeds, or when units cast everything as soon as it is ready.
7. When a result is too close to the edge of the band to call.
