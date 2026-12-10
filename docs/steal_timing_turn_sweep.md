# Cat Card stealing by earliest eligible turn

Follow-up to [the original two-strategy pilot](steal_timing_pilot_results.md).

## What did we control?

The same three-player rules, opponent policies, six-turn Defuse memory, and target selection heuristic applied to all strategies. Within a trial, the player whose strategy we varied had the same seat in all six games. Seats were balanced across trials. The original pilot's other card actions remain disabled.

| Starting condition | Within one six-game trial | Across trials |
|---|---|---|
| Both matched | All six games share the same starting hands and draw-pile order | Deal fresh hands and build a fresh pile |
| Fixed hands, shuffled pile | All six games share the same starting hands and draw-pile order | Keep each seat's reference hand and reshuffle the pile |
| Fixed pile, redealt hands | All six games share the same starting hands and draw-pile order | Keep the exact reference pile and redeal its complement among all three seats |
| Shared hands, independent piles | All six games share the same starting hands, and each gets a separate shuffle | Deal fresh hands |
| Shared pile, independent hands | All six games share the exact draw-pile order, and each gets a separate deal of its complement | Build a fresh pile |

The fixed-hands and fixed-pile results describe one seeded reference setup. The two separate-start conditions preserve the setup distribution and test how sharing only one part of a starting setup affects the comparison. Gameplay random choices can differ between games.

## What did we change?

The earliest personal turn on which stealing was allowed. For example, the turn-7 strategy holds pairs through its first six turns and steals at its first opportunity starting on its seventh. We tested turns 1, 2, 3, 6, 7 and 15. The experiment ran 10,000 trials per starting condition, six games per trial, for 300,000 games in total.

## What did we observe?

Win rate was the primary outcome. The share of games with at least one theft shows how often each strategy actually used a pair. Differences compare each strategy to turn 1 within the same starting condition. Intervals are approximate, paired by trial, and unadjusted for multiple comparisons. They describe Monte Carlo uncertainty under these model assumptions.

Across the five setups, waiting until personal turn 15 reduced win rates by 4.31–6.41 percentage points versus allowing steals from turn 1. It also reduced the share of games with a theft from 85.74–91.02% to 27.18–29.63%. In the fully matched baseline, turns 2, 3, 6 and 7 all had intervals overlapping zero. With the single reference set of fixed hands, turns 6 and 7 showed lower win rates at the nominal 95% level. The effect was specific to that setup in this run.

### Both matched

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.92% | 88.77% | Baseline | — |
| 2 | 34.09% | 88.04% | -0.83 pp | [-2.14, +0.48] pp |
| 3 | 34.35% | 87.95% | -0.57 pp | [-1.88, +0.74] pp |
| 6 | 34.69% | 84.10% | -0.23 pp | [-1.53, +1.07] pp |
| 7 | 34.33% | 82.46% | -0.59 pp | [-1.88, +0.70] pp |
| 15 | 29.87% | 27.57% | -5.05 pp | [-6.33, -3.77] pp |

### Fixed hands, shuffled pile

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 36.00% | 91.02% | Baseline | — |
| 2 | 35.11% | 90.18% | -0.89 pp | [-2.20, +0.42] pp |
| 3 | 35.47% | 90.69% | -0.53 pp | [-1.84, +0.78] pp |
| 6 | 34.42% | 88.00% | -1.58 pp | [-2.89, -0.27] pp |
| 7 | 34.36% | 86.00% | -1.64 pp | [-2.95, -0.33] pp |
| 15 | 29.59% | 27.18% | -6.41 pp | [-7.69, -5.13] pp |

### Fixed pile, redealt hands

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.30% | 85.74% | Baseline | — |
| 2 | 34.77% | 84.92% | +0.47 pp | [-0.84, +1.78] pp |
| 3 | 34.28% | 85.30% | -0.02 pp | [-1.34, +1.30] pp |
| 6 | 34.32% | 83.40% | +0.02 pp | [-1.28, +1.32] pp |
| 7 | 34.16% | 81.43% | -0.14 pp | [-1.45, +1.17] pp |
| 15 | 29.99% | 29.63% | -4.31 pp | [-5.60, -3.02] pp |

### Shared hands, independent piles

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.40% | 88.11% | Baseline | — |
| 2 | 33.68% | 87.83% | -0.72 pp | [-2.03, +0.59] pp |
| 3 | 35.34% | 87.66% | +0.94 pp | [-0.37, +2.25] pp |
| 6 | 34.02% | 84.57% | -0.38 pp | [-1.68, +0.92] pp |
| 7 | 33.51% | 82.25% | -0.89 pp | [-2.21, +0.43] pp |
| 15 | 29.57% | 27.58% | -4.83 pp | [-6.13, -3.53] pp |

### Shared pile, independent hands

| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |
|---:|---:|---:|---:|---:|
| 1 | 34.59% | 88.47% | Baseline | — |
| 2 | 34.44% | 88.22% | -0.15 pp | [-1.46, +1.16] pp |
| 3 | 33.67% | 87.47% | -0.92 pp | [-2.23, +0.39] pp |
| 6 | 34.64% | 84.72% | +0.05 pp | [-1.26, +1.36] pp |
| 7 | 34.47% | 82.83% | -0.12 pp | [-1.43, +1.19] pp |
| 15 | 29.46% | 28.32% | -5.13 pp | [-6.41, -3.85] pp |

## Reproduce and verify

Run `python eksl_turn_sweep.py --trials 10000 --seed 20261210 --turns 1 2 3 6 7 15` from the repository root. Python 3.12.16 generated these tables. The tests checked deck composition, what each setup shares or varies, the turn-1 reference, and seeded reproducibility. The original two-strategy program produced the same output byte for byte after generalizing its setup generator.
