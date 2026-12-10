# Cat Card steal timing pilot

## Results

The Python pilot ran 5,000 pairs in each of five scenarios, for 50,000 simulated games. The focal player used a matching pair at the first opportunity in **Steal now**. In **Hold**, the player kept matching pairs through their first two personal turns and stole at the first opportunity from turn three onward. The rest of the policy was the same.

| Starting conditions | Steal now win % | Hold win % | Hold minus now (pp) | Paired 95% CI (pp) | Steal now used % | Hold used % |
|---|---:|---:|---:|---:|---:|---:|
| Both matched | 34.06 | 34.10 | +0.04 | [-1.81, +1.89] | 89.24 | 89.08 |
| Fixed hands, shuffled pile | 34.08 | 34.64 | +0.56 | [-1.30, +2.42] | 90.90 | 89.62 |
| Fixed pile, redealt hands | 34.74 | 33.84 | -0.90 | [-2.76, +0.96] | 86.30 | 85.38 |
| Shared hands, independent piles | 34.00 | 33.38 | -0.62 | [-2.49, +1.25] | 88.80 | 87.62 |
| Shared pile, independent hands | 34.22 | 34.52 | +0.30 | [-1.52, +2.12] | 88.00 | 87.78 |

Positive differences favor holding. The paired 95% confidence intervals are normal approximations based on the win/no-win difference within each pair. They describe Monte Carlo uncertainty under each setup. Every interval includes zero. An earlier R run of the fully matched design estimated a +0.96 percentage-point difference for holding. The Python run uses new random sequences and estimates +0.04 points for that design.

## Starting conditions

| Scenario | Across pairs | Within a pair |
|---|---|---|
| Both matched | New hands and draw pile | Both strategies share all starting hands and the pile order |
| Fixed hands, shuffled pile | Each seat keeps its reference hand. The pile is shuffled again. | Both strategies share all starting hands and the new pile order |
| Fixed pile, redealt hands | The reference pile order stays fixed. Cards outside the pile are redealt among the seats. | Both strategies share the new starting hands and the fixed pile |
| Shared hands, independent piles | New hands and piles | Both strategies share each seat's hand. Each gets its own shuffle of the remaining pile. |
| Shared pile, independent hands | New hands and piles | Both strategies share the pile order. Each gets its own deal from the cards outside that pile. |

The focal seat is balanced across pairs and matched within each pair. Each simulated game has its own gameplay draws from the pseudorandom stream. The fixed-hands and fixed-pile scenarios use one seeded reference setup. Their intervals are conditional on that setup. The two independent-start scenarios compare the same policy difference under the same distribution of starting setups as the fully matched scenario. They vary which starting conditions the two runs share.

## Model and validation

The pilot uses the standard three-player setup from the 2025 English Original Edition rules (LONS-202504-79). It models Attack, Skip, Defuse and matching Cat Card pairs. Other standard cards remain in the simulation with their actions disabled. Matching triples and other special combos are outside the pilot. The model limits players to one steal per turn and uses uniform draws for theft and Kitten reinsertion after Defuse.

Baseline opponents always draw when they have no modeled action available. When they have one or more actions available, they draw with 50% probability and otherwise sample uniformly among the available action types. Both focal strategies use the same target heuristic, which divides a provisional Defuse weight by the opponent's public hand size. The weight is 0.2 if a Defuse use was observed in the last six completed turns, and 0.8 otherwise.

Verified the five setup invariants, deck and hand composition, Attack/Skip transitions including stacking after a Skip, the six-turn Defuse memory boundary, and seeded reproducibility. An additional draw-only control with balanced seats gave the focal player 1,000 wins in 3,000 games, matching its expected one-third win rate in that control.

Reproduce with `python eksl_pilot.py --pairs 5000 --seed 20261210` from the repository root. Python 3.12.16 generated the results above. The code uses the standard library.

[Original Edition rulebook](https://www.explodingkittens.com/pages/rules-kittens)
