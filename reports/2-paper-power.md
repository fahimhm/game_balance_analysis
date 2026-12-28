# On paper, only one of 33 units clearly needs a review

**A balance case study from an unannounced auto-battler I'm designing.** Reading time: about 8 minutes, or 1 minute for the summary.

**Situation.** My game has 33 draft units and no prototype yet. [Report 1](1-stat-check.md) showed that a clean stat sheet doesn't mean a fair unit.

**Complication.** A battle simulator would test the skills too, but a bug that takes hours to find on paper can take a week to find there. So I want to know what paper can settle first.

**Question.** At level 10 with no equipment, which units are more than 10% stronger or weaker than their role peers? Which should I review now, and which must wait for a prototype?

**Answer. Only H023 needs a review now. Six units can be left alone, and 26 must wait for the prototype.**

| What I do | Why |
|---|---|
| **1. Act on H023 now** | It is 28–35% above the other Rangers from the lowest to the highest assumptions, and I could price the skills of all its peers |
| **2. Test the biggest unknowns first** | H022 and H030 have the widest ranges, and two measurements would settle most of each. H031 comes next, because it affects all the other Mages |
| **3. Check stats and skills together** | Stats alone flagged 8 units. With skills it was 14, and only 3 were on both lists |

**Takeaway: paper is good at finding what to test, and rarely enough to decide what to change.** By a rule I wrote before scoring, it could not answer the question for 13 of the 14 units outside the line.

> All numbers are design-time models. There is no live player data yet. Units appear only as IDs.

---

## 1. H023 is too strong in every case I tested

> - **The gap is large and steady.** It is +32% at baseline, and +28% to +35% from floor to ceiling. Shorter fights and faster casting leave it between +28% and +37%.
> - **Its peers are reliable.** No Ranger has a skill I couldn't price.
> - **I never checked its two strengths together.** Its toughness came from the character concept, and its damage from wanting a different kind of Ranger. Each made sense alone.

**Proof 1: H023 is the only unit marked "review now"**

![Gap of each unit from its role peers, with the range from floor to ceiling. Only H023 is marked for review now.](../charts/level10_gaps.png)

**Proof 2: the gap comes mostly from one passive skill and from health**

| Part of H023 | Adds to the gap | Gap if only this part changes |
|---|---:|---:|
| Passive: lowers enemy armor | +19 points | +21% if halved |
| Passive: two extra damage effects | +12 points | +24% or +26% if one is halved |
| Health | +11 points | +19% with the typical Ranger's health |

No single change is enough. **The proposal I will test:** halve the armor effect, halve one of the damage effects and cut health by 11%. On paper that moves the gap from +32% to **+11%**, with a range of +8% to +15%. It stays slightly above its peers, and it still has the most health of any Ranger.

**Rejected:** giving the passive's big hit a 50% chance to happen. That only lowers the gap to +24%, makes fights depend more on luck, and takes away what makes the unit distinct.

**What could change this:** the gap depends on skill points. A build that ignores the passive is at -1%, and the strongest build is at +38%.

## 2. For 26 units, paper can only say what to measure

> - **18 units depend on assumptions,** such as how many enemies stand together.
> - **8 units have at least one active skill that paper can't price.** Their scores are too incomplete to act on.
> - **A few measurements answer a lot,** so the order of testing matters.

**Proof: what to measure first**

| Order | Unit | Gap, floor to ceiling | What to measure | Why first |
|---|---|---|---|---|
| 1 | H022 Support | +6% to +153% | How many allies its healing reaches, and how long it lasts | Range drops from 146 to 24 points |
| 1 | H030 Warrior | -24% to +109% | How many enemies its attacks hit, and how often its survival effect works | Range drops from 133 points to almost none |
| 2 | H031 Mage | No reliable score | What its skills are worth | Its score is part of the comparison for all four other Mages |

The drop in range assumes the prototype confirms my baseline values. If it does, both units are more than 40% above their peers. That would be a real problem, not just an uncertain one.

**H005 shows why H031 matters.** H005 is 17% above the other Mages, and my written rule said "review now". But H031, one of its four peers, counts as if its skills added nothing. If they add 9%, H005 falls below +15%. If they add 19%, it falls below +10%. So I wait, with a small cut to one skill ready.

## 3. Stats and skills have to be checked together

> - **Stats alone pointed at mostly the wrong units.** Five of its eight flags disappear once skills count, and 11 new ones appear.
> - **I had no rule linking the two.** Skills came from each unit's idea, and I never measured them against its stats.
> - **Some units ended up near their peers anyway, but not by design.** Across the roster, the link between strong stats and modest skills is weak.

**Proof: the two lists barely overlap**

| Outside the 10% line | Units |
|---|---:|
| On stats only | 5 |
| On both | 3 |
| Only when skills are added | 11 |

H023 is on both lists. Its stats are 14% above its peers, and its skills add 38% to its score. For the other Rangers, skills typically add 20%.

**The rule I will use for new units**

| Check | Result | Action |
|---|---|---|
| Stats only | Outside ±10% | Warning: the skills must make up for it |
| Stats and skills | Within ±10% | Fine |
| | 10–15% | Accept it with a written reason |
| | More than 15% | Review or simulate |
| Floor to ceiling | Wider than 30 points | Test first in the prototype |

I set these limits after seeing the results, so they are a starting point and not a proven rule. They were not used for the decisions in this report, except that H005's small distance from 15% helped me decide to wait.

---

# Evidence and data

## How I scored the units

**Paper combat power = √(effective health × damage per second)**, over one 90-second fight. Skills count through their damage, healing, protection and control. Each uncertain assumption has a floor, a baseline and a ceiling. A unit is compared with the median of the other units in its role.

| Result | Decision |
|---|---|
| Outside 10% on the same side at floor, baseline and ceiling | Review now |
| Outside only sometimes, or the flag changes with fight length or cast timing | Wait for the prototype |
| At least one whole active skill can't be priced | Wait for the prototype |
| Always inside | Leave alone |

The full method, assumptions and predictions are in the [plan](../docs/analysis-plan-2.md), written before the scoring.

## My predictions: 4 of 10 were right

| Prediction | Result |
|---|---|
| **1. Ten named units are outside the line** | **Mostly wrong.** Right: H001, H011, H014, H023. On the opposite side: H002, H030. Inside the line: H008, H010, H013, H032. Eight more units were outside, including H009, which I had set aside in advance |
| **2. Only H001 and H002 need adjusting now** | **Wrong.** Both depend on assumptions. H023 needs it instead |
| **3. If more than half of the outside units depend on assumptions or unusual mechanics, paper can't answer the question** | **This happened: 13 of 14** |

**What the misses taught me:** I predicted mostly from stats, and skills changed the picture. H030 surprised me most. I expected it to be weak, but at baseline its area attacks and survival effect put it 43% above its peers.

**Some verdicts differ from [report 1](1-stat-check.md), in both directions.** The two units it called real problems are not marked "review now" here. Report 1 used the maximum level and a simpler view of skills, so I will check those two again in the prototype.

## What I changed after seeing the results

- **H005 moved from "review now" to "wait".** By the written rule, two units needed a review. I then asked how much each result depends on peers I couldn't price.
- **I ran the same check on every unit with such a peer.** No other decision changed, but H013 gets a warning: it moves from -7% to -17% if its unpriced peer is left out.
- **I filled gaps in the written method.** H030's survival effect counts for at most 151% extra health. H022's healing lasts 10 seconds, half the time between casts, or all of it. Effects that need a temporary state count only while the unit's own skill keeps it active.

## Does the answer depend on my choices?

| Choice | What changes |
|---|---|
| Line at 5 / 10 / 15 / 20 / 25% | 25 / 14 / 7 / 5 / 4 units outside at baseline. H023 is outside at every line |
| One median per role, without leaving the unit out | 10 units outside instead of 14. H023 is at +31% |
| Fight of 60 or 30 seconds, or skills cast as soon as they are ready | The flag of 9 units changes. None is marked "review now" or "leave alone" |
| Adding innate talents, which the main score leaves out | The flag of 5 units changes. One of the six "leave alone" units, H010, would then depend on assumptions |

## Limits of this evidence

- **No fight was simulated.** Positions, teamwork and skill combinations are missing.
- **About 90% of damage comes from basic attacks,** because mana allows few casts at level 10. If fights in the prototype look different, the scores will too.
- **Several values are my judgment,** such as how much control effects are worth. The results show whether the answer changes with them, not whether they are right.
- **Healing counts for the healer.** That may make some Supports look stronger than they are.
- **Role groups are small.** With five or six units, one unit can move the median.
- **An AI assistant entered the skill effects.** A script confirmed that the numbers match the source, but not that each effect is in the right category.

## Next: what the prototype has to show

| Question | Record | I was wrong if |
|---|---|---|
| Is H023 fair after the change? | Damage dealt and time survived, next to other Rangers | It is still more than 15% above them, or now below them |
| How strong are H022 and H030 really? | Allies healed, enemies hit, and how long or how often the effects work | The numbers are far from my baseline |
| Are H031's skills worth more than nothing? | Its results with and without its skills | They add less than 9%, so H005 needs its cut |

## How I worked with AI

I used Claude, an AI assistant. For this analysis I limited its role to critic, coach and coder, because I want to be able to defend every step myself.

- **What I did:** the question, the predictions, the assumptions, the limits and the final decisions.
- **What Claude did:** entered the skill data, wrote the scoring code and charts, challenged my reasoning, and drafted this page.
- **Claude's ideas that I accepted:** the numbers in the H023 proposal, and waiting with H005 because of its unpriced peer.
- **Where questioning helped:** I asked how H023 gets its score. Claude's first answer compared its bare stats with peers that had skills, and blamed one skill only. Comparing like with like showed that its stats are part of the problem too.

## Reproduce it

```bash
pip install -r requirements.txt
python3 analysis/plot_level10_gaps.py    # the chart, from data/level10_gaps.csv
```

The scores themselves can't be reproduced from this repo, because the skill data and the scoring script contain private game content. The file holds the anonymized results, with the decision by the written rule and the final decision.
