# My balance check looked great in simulation. Then it failed on real units.

**A balance case study from an unannounced auto-battler I'm designing.** Reading time: about 5 minutes.

I reviewed the power of my 33 units and fixed five of them. None of those I could score stood out on the stat sheet. So I built checks to find such problems earlier, tested them on 1,000 simulated rosters, and then tested them on real units. The most promising check did not survive that last step. This is what I learned.

> All numbers are design-time models. There is no live player data yet. Unit codes and the simulated rosters are invented, and the real units are anonymized.

## 1. The problem: the stat sheet looked fine

A common first balance check compares each unit's damage and survivability with others in its role. I scored every unit at max level:

**score = √(effective health × damage per second)**

A unit more than 15% away from its role median gets flagged.

![Stat score of each unit against its role. Six units are flagged, and none of them is an audited one.](charts/real_roster_gaps.png)

The check flagged six units. The audit fixes were elsewhere, in the kits (one of the five has no basic attack damage, so it can't be scored). The problems were things like effects that multiplied each other, a heal counted twice, a weakening effect that never ended.

With only four scorable fixes, missing them all could be chance (about 42%). So this raised a question rather than settling it:

**Which balance problems does a stat check miss, and what catches them?**

## 2. The method: plant problems, then look for them

I wrote the [analysis plan](docs/analysis-plan.md) with fixed limits and expected results before the first run.

A script invents a roster of 24 units and plants five problems, modelled on the types from my audit. Three checks then look for them:

| Check | Question | How |
|---|---|---|
| **Stat check** | Is a number strange for the role? | The score above |
| **Kit check** | Do effects combine strangely? | Simulates a 60-second fight. The *pair test* switches effects on alone and together. The *coverage test* measures how much of the enemy team one effect holds |
| **Rules check** | Is a rule missing? | Each effect declares its maximum count, its counter and whether it follows the shared limits. A script fails if an answer breaks a rule |

I added the rules check after the first run, because two of the problems have normal numbers but a missing rule.

Each planted problem has a test that should catch it:

| Planted problem | Test that should catch it |
|---|---|
| Bonuses multiply each other | Pair test |
| A heal is counted twice | Pair test |
| A weakening effect never ends | Coverage test (and rules check) |
| Objects with no counter | Rules check |
| An effect skips a shared rule | Rules check |

## 3. The first result: it looked great

I repeated this on 1,000 rosters.

![The kit check finds three planted problem types in 90 to 100% of rosters. The stat check flags them about as often as healthy units.](charts/screen_comparison.png)

- **The stat check was no better than chance.** It flagged broken units 10–22% of the time, and healthy ones 19%.
- **The kit check found three problem types** in 90–100% of rosters, with 8% false alarms. The pair test is there for the multiplying bonuses and the double heal, the coverage test for the endless weakening.
- **The rules check found the other two**, the objects with no counter and the skipped rule, but the script that planted them also filled in the forms, so that proves little.

I could have stopped here. But I had planted the problems *and* built the tools that look for them. What did these rosters say about my real units? Very little.

## 4. The failure: real kits proved me wrong

So I ran the checks on ten real units: the five I had fixed, before and after, and five the audit left alone, drawn at random from the same roles. I expected at most one false alarm.

The question changes here. In the simulation I knew which problem I had planted, so I could count how often each *problem* was found. A real kit has no such label, and one kit can have several problems. So the next chart counts how many units each *test* flags. The kit check appears as its two parts, pair and coverage. A useful test flags the broken units and stays quiet on the fixed and untouched ones.

![On real kits the pair test flags 4 of 5 units in every group: broken, fixed and untouched.](charts/private_test.png)

**The pair test, which had looked so good at finding multiplying bonuses and double heals, flagged 4 of 5 units in every group.** Broken, fixed or untouched, it made no difference.

Why it failed:

1. **Real skills are designed to work together.** One skill often does nothing without another. The test read good design as a problem.
2. **My simulated kits were too simple.** They had few of these links, so 8% false alarms was far too hopeful.
3. **One real problem needed three effects at once.** Testing pairs can't see that.

The other two did better. Every coverage and rules flag disappeared after its fix, with one false alarm. That is weak evidence: ten units, simplified by hand by someone who knew which were broken.

## 5. What I decided

**The pair test is not an alarm any more.** It only suggests which kits to review first. The four broken kits it flagged had pair effects of 101–292%, against 0–57% for the untouched ones. But three of the four stayed above 100% after their fix, and I noticed the pattern only afterwards, so it needs a test on other units.

| Layer | How I plan to use it |
|---|---|
| Stat check | Quick look for strange base numbers |
| Rules check | Must pass before a unit is approved |
| Coverage test | Alarm for effects that hold a whole team |
| Pair test | Decides which kits get reviewed first |
| Designer review, then playtests | Decide whether it is really a problem |

**Fix the cause, not the number.** I compared options for each planted problem, following the same reasoning as in my audit:

| Problem | Rejected | Chosen | Result |
|---|---|---|---|
| Bonuses multiply | Halve one bonus | Bonuses add | Best 5 seconds: 224 → 207 output per second |
| Heal counted twice | 30% smaller heal | Copy each heal once | Average output: 201 → 184 |
| Weakening never ends | Halve it, keep it permanent | At most 2 enemies, removable | Enemy team covered: 85% → 38% |
| Objects with no counter | Halve their damage | At most 2, can be attacked | Average output: 176 → 155 |
| Effect skips a rule | Halve its duration | Follow the shared limits | Rule repaired, strength unchanged |

The fourth row shows why. Both options give exactly the same output, 155. Only one gives the enemy an answer.

## 6. Conclusion: was the stat sheet really fine?

**Mostly, but only for what it measures.** 26 of the 32 units I could score sit within 15% of their role, including all four scorable units I had fixed. Their base stats were in line. Their problems were in the kits, which the stat sheet doesn't show.

- **What it can't tell me:** whether a unit is fair to play against. In the simulation, the stat check flagged broken units no more often than healthy ones.
- **What is still open:** six units are 21–30% away from their role, and I haven't reviewed them here. The gap may be a deliberate trade for a stronger or weaker kit, or a real problem.
- **What catches the rest:** the rules and coverage checks look promising, but the evidence is weak. The pair test can't separate broken from healthy. For now, kit problems still need a designer's review.

So I keep the stat check as a first look. **"The stat sheet looks fine" means the base stats are in line, not that the unit is.**

## 7. What I learned

- **A simulation tests your assumptions.** If you write both the problem and the test, a high score mostly shows that you agree with yourself.
- **Test on real cases early.** Ten real units taught me more than 1,000 simulated rosters.
- **Write expectations down first.** Without the plan, I could have quietly moved the limit until the failure disappeared.
- **A flag is a question for a designer, not a verdict.**

## 8. Next: what playtest data would tell me

| Question | Record | I was wrong if |
|---|---|---|
| Are the fixed units fair? | Result, team and unit level per match | Win rate is clearly outside 45–55% at equal level |
| Do counters work in play? | Objects placed, and who destroyed them | Players rarely destroy them |
| Does an effect still hold a whole team? | Seconds each enemy is affected | Coverage is far above the model |

Telling a 55% win rate from 50% takes about **780 matches** with that unit (5% significance, 80% power). Checking all 33 units at once needs a stricter limit, about **1,600 matches each**. In a small playtest I would start with the units the checks rank highest.

## How I worked with AI

I used Claude, an AI assistant, throughout. **I set the rules and made the decisions. Claude proposed options, drafted the text and wrote the code.**

- **My rules:** a written plan before the analysis, one topic per branch, and nothing that reveals the game. A script checks every file for private names before each commit.
- **My decisions:** the topic, publishing the anonymized chart, adding the rules check, and building this page around the failure. In my game's design, notable balance decisions are recorded with their reason and the rejected alternatives.
- **Where questioning helped:** I asked how 1,000 simulated rosters related to my 33 real units. The answer was "only loosely", and that led to the test that changed the conclusion.

## Reproduce it

```bash
pip install -r requirements.txt
python3 analysis/test_model.py        # checks against hand-calculated cases
python3 analysis/run_screens.py       # one roster, all three checks
python3 analysis/stress_test.py       # 1,000 rosters, a few seconds
python3 analysis/fixes.py             # options before and after
```

Or open [the notebook](analysis/case_study.ipynb), which runs all of it. Two inputs can't be reproduced from this repo, because they come from the private game: `data/real_roster_gaps.csv` and `data/private_test_totals.csv`.
