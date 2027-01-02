# Analysis plan 3

Written before the simulator is built, so the results can prove it wrong.

**Project:** an unannounced auto-battler I'm designing.
**Evidence level:** design-time simulation. No live player data.
**Status:** in progress. The plan is complete for the small and medium stages, and nothing has been simulated yet. The rest is listed under [Still open](#still-open).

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
Written from 2026-12-30 to 2027-01-01, before any fight was simulated. Some rules were added after the predictions below.

### Both teams are the same except for one slot
Example for H023, a Ranger:

| Slot | Team A | Team B |
|---|---|---|
| Teammate 1 | H004 | H004 |
| Teammate 2 | H017 | H017 |
| Teammate 3 | H007 | H007 |
| Teammate 4 | H013 | H013 |
| **Tested slot** | **H023** | **H008** |

Teammates have the same stats, skill levels and positions on both sides. If H023 wins more than half of these fights, beyond what luck explains, the reason is the tested slot.

### The opponent is a real peer, not an average unit
An average unit can have median stats, but talents and skills have no median. So the tested unit faces **real peers of its role**, one at a time. The report shows each result and their average.

### Many teams, the same list for every opponent
The four teammates change many times, because one team can suit a unit unusually well or badly. All opponents of a tested unit are met with **the same list of teams**. With different lists, a gap could come from the teams instead of the opponent.

| Team | Matchup 1 | Matchup 2 |
|---|---|---|
| 1 | H023 vs H008 | H023 vs H032 |
| 2 | H023 vs H008 | H023 vs H032 |
| ... | ... | ... |
| 210 | H023 vs H008 | H023 vs H032 |

The teammates are drawn from the units below. The tested units and the current opponents are left out, so no unit appears twice in a team. That leaves 10 teammates for H022, and there are 210 ways to choose 4 of them. The other tested units have 11 teammates and 330 possible teams, so 210 are drawn at random.

### Which units are built
Every unit's skills must be turned into exact rules and checked, so the units are built in three stages. The method stays the same.

| Stage | Units | What it includes |
|---|---:|---|
| Small | 18 | The five tested units and the 13 below |
| Medium | 26 | Also every other unit without an audit tag in report 2 |
| All | 33 | Also the units with an audit tag. H025 can't attack, so it needs its own rule |

**The 13 opponents and teammates of the small stage,** with their paper gaps from report 2:

| Role | Units | Average gap |
|---|---|---:|
| Tank | H004 (+11%), H021 (-9%) | +1% |
| Warrior | H006 (+3%), H017 (-2%) | 0% |
| Ranger | H008 (-3%), H032 (-5%) | -4% |
| Assassin | H003 (+8%), H007 (-6%) | +1% |
| Mage | H015 (+13%), H028 (-8%) | +2% |
| Support | H001 (+23%), H013 (-7%), H016 (-14%) | +1% |

They were chosen before any fight. Each group averages close to 0%, so the opponents as a group are neither weak nor strong on paper. Support has three units because their gaps are the widest: the best pair averages +5%, and all three together +1%.

**If the stages disagree:** the small stage gives the verdict, and the later stages check it. If a later stage puts a unit on the other side of the band, its verdict becomes "wait" until I know why.

| Same matchup in both stages | Likely cause |
|---|---|
| Its win rate changed | The new teammates, or a bug in one of them |
| Its win rate stayed the same | The new opponents |

**The stages are not independent evidence.** The later stages include the units of the small stage, so some agreement is expected.

### Different starting positions
Fights have almost no luck: basic attacks vary by only 5%, and most units can't land critical hits without equipment. Repeating the same fight would give nearly the same result, so the starting positions change instead.

- **Row:** every unit starts in the row its design recommends: front, middle or back. If the design allows two rows, one is picked at random.
- **Lane:** random.
- **Same for both teams:** the four teammates mirror each other, and the tested unit and its opponent use the same lane.

**What this hides:** how a unit performs when a player puts it in an unusual row.

### 2,100 fights per matchup
Each of the 210 teams plays from 5 formations. Each formation is played twice with the sides swapped, so the starting side can't help one team.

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

**The first table is the best case,** because it treats every fight as independent. The error in the report will come from how much results vary between teams, not from the number of fights.

### Check the simulator first
I expect every unit to land inside the band, and a simulator that can't notice a strong unit would show the same thing. So the first test is one where I already know the answer.

**The test:** H008 fights a copy of itself whose health and attack are both changed by the same percentage: -20, -10, 0, +10, +20, +30 and +50%. Raising both by 10% raises the paper score by roughly 10%. The test is repeated with H006, a melee unit.

**The simulator works if** the changed copy wins about 50% at 0%, wins more at every step up, and wins less than 50% when it is weaker.

| Result | Meaning | Action |
|---|---|---|
| Flat, or jumping around | Probably a bug, or too few fights | Fix the simulator |
| Rises smoothly, but slowly | One unit in five may matter little | Report it as a limit of this test |

**Two rules**
- Every fix happens before the five units are tested.
- **The 45-55% band does not move,** whatever this test shows. The report will say which paper gap the band equals, and whether the 10% and 15% lines from report 2 were too loose or too strict.

### How a fight ends
A fight ends when one team is down, or after **60 seconds**. If both teams are still standing, the team with the higher share of its health left wins. In the last 15 seconds, damage rises and healing is halved, so few fights should need this rule.

**Why 60 seconds, when report 2 used 90:** these are the game's own rules for team against team. The 90 seconds belong to a room of three enemy waves, which is a later analysis.

### Inside, outside or wait
Every win rate is the average over a unit's opponents, with a 95% error range. The whole range decides, not only its center.

| The whole range is | Verdict | Example |
|---|---|---|
| Between 45% and 55% | Inside | 51%, range 49-53% |
| Below 45% or above 55% | Outside | 60%, range 58-62% |
| Across an edge | Wait | 54%, range 52-56%, and 56%, range 54-58% |

**Why 56% is not "outside":** "outside" can lead to editing a unit, so it needs at least as much proof as "inside".

**One extra round:** a unit that gets "wait" plays 5 more formations per team, 10 in total, and all fights are combined. If the range still crosses the edge, the verdict stays "wait". There is no third round, because adding fights until the answer looks right would prove nothing.

**The 8-point limit works the same way:** the whole range of the difference between the two runs must be above or below 8 points.

**For my predictions,** a final "wait" counts as not settled: neither right nor wrong.

### Does the verdict depend on my choices?
Three rules are my own choices, not facts from the design. The small stage is run again with other values, changing one at a time.

| Choice | Main run | Also tested |
|---|---|---|
| Time for a typical unit to close 2 tiles | 1 second | 0.5 and 2 seconds |
| When skills are cast | On a simple condition | As soon as they are ready |
| When an ally counts as hurt, for heals and shields | Under 50% health | Under 70% |

**If a unit's verdict changes in any of these runs, its verdict becomes "wait".** Then I look for the value where it changes. The real value is not known until the prototype, so the report will name it as something the prototype has to settle.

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

### How the data and rules are checked
1. A script compares every stat, cost, cooldown and effect number with the design documents.
2. Each skill has a small test with an answer that can be calculated by hand.
3. I read the rule written for each skill and confirm that it matches the design. A script can't check what I meant.

## Known weaknesses
- **It measures strength against peers, not the real game.** Players choose teams that work well together, and they fight the game's enemies, not a copy of their own team.
- **A peer can be off balance too.** Beating a weak peer doesn't make a unit too strong, which is why both results are shown.
- **The simulator has its own assumptions,** such as how units move and choose targets. Only a playable prototype can confirm them.
- **Random teams are not good teams.** Some have no Tank or no Support.

## Still open
How H025 is tested in the last stage, because it can't attack.
