# Game balance analysis

**Balance case studies from an unannounced auto-battler I'm designing.** Each report starts with its answer, then the arguments, then the evidence.

| Report | Question | Answer | Status |
|---|---|---|---|
| [1. A clean stat sheet doesn't mean a fair unit](reports/1-stat-check.md) | If the stat sheet looks fine, is the unit fine? | No. It only shows that the base stats are in line. Effects and their limits need their own checks | Done |
| [2. On paper, only one of 33 units clearly needs a review](reports/2-paper-power.md) | At level 10 with no equipment, which units are more than 10% stronger or weaker than their role peers? Which should I review now, and which must wait for a prototype? | Review one now, leave six alone. The other 26 must wait for a prototype, because their answer depends on assumptions or on skills that paper can't price | Done |

> All numbers are design-time models. There is no live player data yet. Simulated rosters are invented, and real units are anonymized.

## What is in this repo

| Folder | Content |
|---|---|
| [reports/](reports/) | The case studies |
| [docs/](docs/) | The analysis plans, written before each analysis: [plan 1](docs/analysis-plan.md), [plan 2](docs/analysis-plan-2.md) |
| [analysis/](analysis/) | Scripts and the notebook that reproduce the numbers |
| [data/](data/) | Invented or anonymized data |
| [charts/](charts/) | The charts used in the reports |

How I worked with AI is described [in the first report](reports/1-stat-check.md#how-i-worked-with-ai).
