# A clean stat sheet doesn't mean a fair unit

**A balance case study from an unannounced auto-battler I'm designing.** Reading time: about 7 minutes, or 1 minute for the summary.

**Situation.** My game has 33 units. A common first balance check compares each unit's damage and survivability with others in its role.

**Complication.** I reviewed the units by hand and fixed five of them. None of those I could score stood out on the stat sheet.

**Question.** If the stat sheet looks fine, is the unit fine? And if not, what should I check?

**Answer. No. A clean stat sheet only tells me the base stats are in line.** Problems also come from how a unit's effects combine, and from single effects with no limit. So I need three checks, one for each part of a unit:

| Part of the unit | What I found | How I plan to use it |
|---|---|---|
| **1. Base stats** | The stat check covers these, and nothing else | A quick first look |
| **2. Effects together** | My automated test failed on real units | A designer reviews; the test only suggests the order |
| **3. Each effect alone** | Simple limits look promising on a small test | Must pass before a unit is approved |

**Takeaway: a check that scores well in simulation still has to prove itself on real units.** My best-looking one did not.

> All numbers are design-time models. There is no live player data yet. Simulated rosters are invented, and real units are anonymized.

---

## 1. Base stats: the stat check clears these and nothing else

> - **Most base stats are in line.** 27 of the 32 units I could score are within 15% of their role, including all four scorable units I had fixed.
> - **That says nothing about the kit.** Over 1,000 simulated rosters, the check flagged broken units 10–22% of the time and healthy ones 19%.
> - **A flag is a reason to look, not a verdict.** I reviewed six flagged units. Two were real problems, and one was flagged only because of my own mistake.

**Proof 1: the check flags five units, and none of them is one I had fixed**

![Stat score of each unit against its role. Five units are flagged, and none of them is an audited one.](../charts/real_roster_gaps.png)

With only four scorable fixes, missing them all could be chance (about 49%). That is why I also ran the simulation.

**Proof 2: of six reviewed units, only two were real problems**

I wrote the [verdict rules](../docs/analysis-plan.md#review-of-the-six-flagged-units) before the review. A gap was "deliberate" only if an older design note already explained it.

| Unit | Gap in base stats | Gap with the kit | Verdict | Reason |
|---|---|---|---|---|
| R01 Assassin | -23% | -35% | **Real problem** | Output is about half that of its peers |
| R18 Support | +22% | +34% | **Real problem** | Much tougher than its peers |
| R27 Tank | -24% | -29% | Deliberate | Gives up armor to protect others |
| R30 Warrior | -30% | +53% | Deliberate | Weak against one target, strong against groups |
| R15 Ranger | +29%, corrected to +8% | +17% | Deliberate | Sturdy, but pauses to reload |
| R16 Ranger | -21%, corrected to -19% | +3% | Score is unfair to it | Its attacks hit an area |

- **The two real problems are not fixed yet.** They are next on my list.
- **I was wrong again.** I expected at least four gaps to close once the kit was counted. Only one did.
- **The review found a mistake in my score.** It ignored R15's reload pause. The chart above is corrected, so R15 is no longer flagged.
- **Watch R30 in playtests.** Its +53% assumes nobody interrupts its survival skill. Without that skill, the gap is -3%.
- **R18 is the least certain verdict.** Its gap depends on which kit branch and which peers I compare. Each unit was compared with only two others.

## 2. Effects together: the automated test failed, so a designer has to review

The *pair test* simulates a fight with two effects on alone and then together. It flags a unit when the pair gives much more than the two parts.

> - **In simulation it looked great.** The kit check, which includes this test, flagged multiplying bonuses in 90% of rosters and double heals in 100%, with 8% false alarms.
> - **On real units it could not tell good from broken.** It flagged 4 of 5 units in every group: broken, fixed and untouched.
> - **The cause was my simulation.** Real skills are designed to work together, and my invented kits had few such links. One real problem also needed three effects at once, which a pair can't show.

**Proof 1: in simulation, the kit check beat the stat check on three problem types**

![The kit check finds three planted problem types in 90 to 100% of rosters. The stat check flags them about as often as healthy units.](../charts/screen_comparison.png)

**Proof 2: on real units, the pair test flagged everyone alike**

![On real kits the pair test flags 4 of 5 units in every group: broken, fixed and untouched.](../charts/private_test.png)

The first chart counts how often each *problem* was found, because I planted them and knew the answer. Real units have no such label, so the second counts how many units each *test* flags.

## 3. Each effect alone: simple limits look promising

Two checks look at one effect at a time. The *coverage test* asks if it holds most of the enemy team. The *rules check* asks if it has a maximum count, a counter, and follows the shared limits.

> - **They reacted to the fixes.** Every flag on a broken unit disappeared after its fix.
> - **They were mostly quiet on untouched units,** with one false alarm in five.
> - **The evidence is weak.** It is ten units, simplified by hand by someone who knew which were broken.

**Proof: flags disappeared after the fix**

| Units flagged | Broken, before the fix | Same units, after | Untouched |
|---|---|---|---|
| Coverage test | 1 of 5 | 0 of 5 | 0 of 5 |
| Rules check | 3 of 5 | 0 of 5 | 1 of 5 |

These checks also show why I fix the cause and not the number. For objects with no counter, halving their damage and capping them at two that can be attacked both give 155 output per second. Only the second gives the enemy an answer.

---

# Evidence and data

## How I tested

I wrote the [analysis plan](../docs/analysis-plan.md), with fixed limits and expected results, before the first run. I added the rules check later, when two problems turned out to have normal numbers but a missing rule.

1. **Simulation:** 1,000 invented rosters of 24 units, each with five planted problems modelled on my audit.
2. **Real units:** the five I had fixed, before and after, and five untouched ones drawn at random from the same roles. I expected at most one false alarm.

| Check | How it works | Flags when |
|---|---|---|
| Stat check | √(effective health × damage per second) | More than 15% from the role median |
| Pair test | 60-second simulated fight, effects alone and together | The pair adds more than 10% extra |
| Coverage test | Same fight, share of enemies under one effect | More than 75% of the enemy team |
| Rules check | Form filled in for each effect | An answer breaks a rule |

The pair and coverage tests together are the "kit check".

## Planted problems and fixes

| Problem | Caught by | Rejected fix | Chosen fix | Result |
|---|---|---|---|---|
| Bonuses multiply | Pair test | Halve one bonus | Bonuses add | Best 5 seconds: 224 → 207 output per second |
| Heal counted twice | Pair test | 30% smaller heal | Copy each heal once | Average output: 201 → 184 |
| Weakening never ends | Coverage, rules | Halve it, keep it permanent | At most 2 enemies, removable | Enemy team covered: 85% → 38% |
| Objects with no counter | Rules | Halve their damage | At most 2, can be attacked | Average output: 176 → 155 |
| Effect skips a rule | Rules | Halve its duration | Follow the shared limits | Rule repaired, strength unchanged |

## Limits of this evidence

- **The simulation was tuned to the uncorrected chart.** It flags 19% of healthy units, to match six flagged of 32. After the correction it is five of 32 (16%).
- **I planted the problems and built the checks.** A high score in simulation partly shows that I agree with myself. The rules check scored 100% there, but the same script filled in its forms.
- **The pair test may still help to order reviews.** The four broken units it flagged had pair effects of 101–292%, against 0–57% for untouched ones. But three of the four stayed above 100% after their fix. I noticed this only afterwards, so it needs a test on other units.

## Next: what playtest data would tell me

| Question | Record | I was wrong if |
|---|---|---|
| Are the fixed units fair? | Result, team and unit level per match | Win rate is clearly outside 45–55% at equal level |
| Do counters work in play? | Objects placed, and who destroyed them | Players rarely destroy them |
| Does an effect still hold a whole team? | Seconds each enemy is affected | Coverage is far above the model |

Telling a 55% win rate from 50% takes about **780 matches** with that unit (5% significance, 80% power). Checking all 33 units at once needs a stricter limit, about **1,600 matches each**. In a small playtest I would start with the units the checks rank highest.

## How I worked with AI

I used Claude, an AI assistant, throughout. **I set the rules and made the decisions. Claude proposed options, drafted the text and wrote the code.**

- **My rules:** a written plan before the analysis, one topic per branch, and nothing that reveals the game. A script checks every file for private names before each commit.
- **My decisions:** the topic, publishing the anonymized chart, adding the rules check, the verdict on each flagged unit, and building this page around the failure. In my game's design, notable balance decisions are recorded with their reason and the rejected alternatives.
- **Where questioning helped:** I asked how 1,000 simulated rosters related to my 33 real units. The answer was "only loosely", and that led to the test that changed the conclusion.

## Reproduce it

Run these from the main folder of the repo:

```bash
pip install -r requirements.txt
python3 analysis/test_model.py        # checks against hand-calculated cases
python3 analysis/run_screens.py       # one roster, all three checks
python3 analysis/stress_test.py       # 1,000 rosters, a few seconds
python3 analysis/fixes.py             # options before and after
```

Or open [the notebook](../analysis/case_study.ipynb), which runs all of it. Three inputs can't be reproduced from this repo, because they come from the private game: `data/real_roster_gaps.csv`, `data/flagged_review.csv` and `data/private_test_totals.csv`.
