# Does a search get better when each generation inherits how it searches? Not here: it got worse
30 December 2026. A planned test: plan, programs and rule of decision were locked before the run. One run, 120 lines, nothing left out.

**A line that inherited its rule and its own step size ended with 0.52 percentage points more waste than five searches that inherited nothing (95% interval 0.30 to 0.74), at the same number of measurements.** We had called 0.3 points useful beforehand. It was not shown better than trying rules at random either. This speaks about one way of adjusting the steps in one small made-up task, not about second-order improvement in general.

## What was compared
A rule with eight numbers decides which box an item goes into. Waste is the share of boxes used above the lowest possible number. Each line had five generations with 60 measurements each. In every generation a program changes the rule at random and keeps what is better on training tasks. The final rules were examined on 40 fresh sets of items, by which nothing was ever chosen.

| Line | Hands on to the next generation | Waste at the end |
|---|---|---|
| no search: best fit, the textbook rule | | 9.50% |
| random rules | | 8.91% |
| **nothing**: five new searches, the best one is kept | nothing | **8.40%** |
| first order | the rule | 8.67% |
| **second order** | the rule and the adjusted size of the search steps | **8.92%** |
| third order | also how strongly the steps are adjusted | 8.86% |

## Planned tests
Plus means that the first one leaves less waste. Percentage points, 95% intervals; the verdict counts all ten tests together.

| | Difference | Verdict |
|---|---|---|
| **second order against inheriting nothing (main test)** | -0.52 (-0.74 to -0.30) | **contradicted** |
| **second order against first order (main test)** | -0.25 (-0.51 to +0.01) | **not shown** |
| second order against random rules | -0.01 (-0.28 to +0.25) | not shown |
| second order against no search | +0.58 (+0.39 to +0.77) | supported |
| third order against second order | +0.06 (-0.18 to +0.30) | not shown |
| first order against no search | +0.83 (+0.65 to +1.01) | supported |
| in a new world: start with the inherited rule, against starting from the textbook rule | -0.04 (-0.32 to +0.24) | not shown |
| in a new world: start with the inherited step size | +0.06 (-0.22 to +0.33) | not shown |
| in a new world: start with both | -0.43 (-0.72 to -0.15) | contradicted |

The tenth test asked whether rule and step size help each other more than their sum: not shown. Its numbers are in [result.json](result.json).

**No compounding.** Gain of the second-order line in generations 1 to 5: +0.56, +0.02, -0.02, +0.02, -0.00. Only the first is above zero: one step, then stuck. Handing on the rule alone was also worse than starting anew, by 0.27 points (0.04 to 0.49); that comparison was not planned.

## A likely reason, found afterwards
Among the lines that start anew each time, adjusting the step size alone cost 0.52 points (0.31 to 0.73). The step is adjusted by a well-known textbook rule, which makes it smaller when few tries succeed. Small steps may leave the search stuck. We did not plan this comparison, and the explanation itself is untested.

## Limits
- One made-up task, one small rule, one way of adjusting the steps. Another way of adjusting might do better.
- Equal number of measurements, not equal processor time: 0.51 seconds per line for second order, 0.57 for inheriting nothing.
- The world was chosen after pilots on other seeds; [the last pilot](pilot.txt), 24 lines, already pointed the same way on the main test. The fingerprint of the plan was not public before the run.
- Written, run and counted by AI sessions of one owner. A second session wrote its own count from the plan and the raw rows before it looked at ours: [all ten tests agree](second_count.txt). That is an internal check. No language model and no CAIN-42 engine took part, and no person approved single generations.

Independent replications: 0. Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it, or repeat it
`python3 -I check.py` counts again from [the raw rows](result_rows.jsonl); its output is in [check.txt](check.txt). `python3 compounding_benchmark.py run PLAN.json new.json` repeats the whole run (about 8 minutes on 4 processors); only the processor times should differ. Python 3 only.
[PLAN.json](PLAN.json) is as locked.
