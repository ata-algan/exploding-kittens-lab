# Cat Card stealing between personal turns 7 and 15

This expands the [original six-threshold sweep](steal_timing_turn_sweep.md) with every turn from 8 through 14.

## What did we control?

We kept the same five starting conditions, three-player rules, random opponent behavior, six-turn Defuse memory and target selection heuristic. The same seat used each strategy within a trial. In the three fully matched conditions, all 13 games within a trial shared the entire starting deal. In the separate-start conditions, the games shared either the starting hands or the pile order. The fixed-hands and fixed-pile conditions each use one seeded reference setup.

## What did we change?

The earliest **personal turn** on which the player whose strategy we are testing can steal. Turn 8 means the eighth time that player gets to act. Another player's turn leaves this counter unchanged. Separate turns taken consecutively because of an Attack each count once. A turn completed with a Skip counts as a turn.

Before the threshold, the strategy cannot spend a Cat Card pair. On or after the threshold, it immediately spends a matching pair currently in its hand if an opponent has a card to steal. It can use a pair held since the start or one formed later. Opponents can take a card from the held pair before it is spent. After a theft, the strategy can steal again on a subsequent eligible turn if it has another pair.

For example, the turn-8 strategy holds two matching Cat Cards during its own fifth turn. If it still has a pair on its eighth turn, it steals then. If it only forms a pair after drawing to end its eighth turn, it can steal on a subsequent turn. Eligibility depends on the turn count and the cards currently in hand.

## What did we observe?

We ran 10,000 trials per starting condition. Each trial contained 13 games, for 650,000 simulated games total. We measured the win rate and the share of all games in which the strategy stole at least once. Differences are in percentage points versus turn 1. Intervals are approximate, paired by trial, and unadjusted for multiple comparisons. The expanded run has fresh random sequences because it simulates more strategies in each trial. Use the command in the original report to recover the earlier six-strategy run.

In the fully matched setup, win rates were 34.72% from turn 1, 34.27% from turn 8, 32.92% from turn 12, 31.32% from turn 13, 29.46% from turn 14 and 29.45% from turn 15. Waiting until turn 12 lowered the win rate by 1.80 percentage points versus turn 1 (95% interval −3.11 to −0.49). By turn 13, the win rate was lower across all five setups, with differences between −3.78 and −1.48 percentage points and all five nominal intervals below zero. The percentage of fully matched games with at least one theft declined from 88.20% at turn 1 to 52.03% at turn 13 and 26.40% at turn 15. Those rates describe all games assigned to each policy, including games where the player does not reach the threshold or never has a pair on an eligible turn.

### Both matched

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.72% | 88.20% | Baseline | — |
| 2 | 35.30% | 88.21% | +0.58 pp | [-0.72, +1.88] pp |
| 3 | 35.05% | 87.62% | +0.33 pp | [-0.98, +1.64] pp |
| 6 | 33.44% | 84.71% | -1.28 pp | [-2.59, +0.03] pp |
| 7 | 34.82% | 82.65% | +0.10 pp | [-1.20, +1.40] pp |
| 8 | 34.27% | 80.66% | -0.45 pp | [-1.76, +0.86] pp |
| 9 | 34.16% | 77.45% | -0.56 pp | [-1.86, +0.74] pp |
| 10 | 33.75% | 73.24% | -0.97 pp | [-2.27, +0.33] pp |
| 11 | 33.81% | 68.53% | -0.91 pp | [-2.21, +0.39] pp |
| 12 | 32.92% | 61.56% | -1.80 pp | [-3.11, -0.49] pp |
| 13 | 31.32% | 52.03% | -3.40 pp | [-4.69, -2.11] pp |
| 14 | 29.46% | 39.56% | -5.26 pp | [-6.53, -3.99] pp |
| 15 | 29.45% | 26.40% | -5.27 pp | [-6.55, -3.99] pp |

### Fixed hands, shuffled pile

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 35.42% | 90.75% | Baseline | — |
| 2 | 35.09% | 90.54% | -0.33 pp | [-1.64, +0.98] pp |
| 3 | 35.01% | 90.16% | -0.41 pp | [-1.72, +0.90] pp |
| 6 | 34.55% | 87.29% | -0.87 pp | [-2.18, +0.44] pp |
| 7 | 35.38% | 85.82% | -0.04 pp | [-1.36, +1.28] pp |
| 8 | 34.39% | 83.36% | -1.03 pp | [-2.33, +0.27] pp |
| 9 | 34.20% | 79.76% | -1.22 pp | [-2.54, +0.10] pp |
| 10 | 34.14% | 76.24% | -1.28 pp | [-2.58, +0.02] pp |
| 11 | 34.35% | 70.34% | -1.07 pp | [-2.38, +0.24] pp |
| 12 | 33.53% | 63.45% | -1.89 pp | [-3.19, -0.59] pp |
| 13 | 31.88% | 54.23% | -3.54 pp | [-4.85, -2.23] pp |
| 14 | 30.96% | 40.66% | -4.46 pp | [-5.74, -3.18] pp |
| 15 | 29.81% | 27.52% | -5.61 pp | [-6.90, -4.32] pp |

### Fixed pile, redealt hands

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.64% | 84.31% | Baseline | — |
| 2 | 34.23% | 84.98% | -0.41 pp | [-1.71, +0.89] pp |
| 3 | 34.58% | 85.22% | -0.06 pp | [-1.38, +1.26] pp |
| 6 | 35.01% | 84.43% | +0.37 pp | [-0.96, +1.70] pp |
| 7 | 34.50% | 81.01% | -0.14 pp | [-1.45, +1.17] pp |
| 8 | 33.89% | 77.04% | -0.75 pp | [-2.05, +0.55] pp |
| 9 | 34.19% | 72.50% | -0.45 pp | [-1.75, +0.85] pp |
| 10 | 34.52% | 68.27% | -0.12 pp | [-1.42, +1.18] pp |
| 11 | 33.36% | 63.97% | -1.28 pp | [-2.59, +0.03] pp |
| 12 | 32.70% | 57.25% | -1.94 pp | [-3.24, -0.64] pp |
| 13 | 30.86% | 49.02% | -3.78 pp | [-5.07, -2.49] pp |
| 14 | 30.99% | 40.01% | -3.65 pp | [-4.94, -2.36] pp |
| 15 | 30.68% | 30.00% | -3.96 pp | [-5.26, -2.66] pp |

### Shared hands, independent piles

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 33.98% | 88.65% | Baseline | — |
| 2 | 34.46% | 88.06% | +0.48 pp | [-0.84, +1.80] pp |
| 3 | 35.25% | 87.27% | +1.27 pp | [-0.04, +2.58] pp |
| 6 | 33.79% | 84.33% | -0.19 pp | [-1.50, +1.12] pp |
| 7 | 34.69% | 82.89% | +0.71 pp | [-0.60, +2.02] pp |
| 8 | 34.40% | 80.01% | +0.42 pp | [-0.88, +1.72] pp |
| 9 | 34.21% | 76.43% | +0.23 pp | [-1.08, +1.54] pp |
| 10 | 33.17% | 73.41% | -0.81 pp | [-2.11, +0.49] pp |
| 11 | 32.79% | 67.94% | -1.19 pp | [-2.50, +0.12] pp |
| 12 | 33.12% | 62.04% | -0.86 pp | [-2.17, +0.45] pp |
| 13 | 32.24% | 52.19% | -1.74 pp | [-3.04, -0.44] pp |
| 14 | 30.97% | 41.34% | -3.01 pp | [-4.31, -1.71] pp |
| 15 | 28.84% | 26.56% | -5.14 pp | [-6.42, -3.86] pp |

### Shared pile, independent hands

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 33.51% | 88.62% | Baseline | — |
| 2 | 33.93% | 88.13% | +0.42 pp | [-0.88, +1.72] pp |
| 3 | 35.11% | 88.01% | +1.60 pp | [+0.28, +2.92] pp |
| 6 | 34.57% | 84.80% | +1.06 pp | [-0.26, +2.38] pp |
| 7 | 34.04% | 81.99% | +0.53 pp | [-0.78, +1.84] pp |
| 8 | 33.63% | 80.14% | +0.12 pp | [-1.18, +1.42] pp |
| 9 | 34.25% | 77.64% | +0.74 pp | [-0.57, +2.05] pp |
| 10 | 33.44% | 73.66% | -0.07 pp | [-1.36, +1.22] pp |
| 11 | 34.21% | 68.63% | +0.70 pp | [-0.61, +2.01] pp |
| 12 | 32.34% | 62.06% | -1.17 pp | [-2.47, +0.13] pp |
| 13 | 32.03% | 52.57% | -1.48 pp | [-2.78, -0.18] pp |
| 14 | 29.90% | 39.56% | -3.61 pp | [-4.88, -2.34] pp |
| 15 | 29.08% | 27.22% | -4.43 pp | [-5.71, -3.15] pp |

## Reproduce and verify

Run `python eksl_turn_sweep.py --trials 10000 --seed 20261210` from the repository root. Python 3.12.16 generated these tables. Checks exercised the expanded threshold list, the use of a pair formed after the threshold, how consecutive turns count after an Attack and Skip, and byte-for-byte reproducibility of the earlier six-threshold output with `--turns 1 2 3 6 7 15`.
