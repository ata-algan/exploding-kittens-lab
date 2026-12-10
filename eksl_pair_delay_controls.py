"""Vary draw-pile order and opening deals in the already-playable-pair study."""

import argparse
from collections import Counter
from dataclasses import dataclass, field
from math import sqrt
import platform
from random import Random
from statistics import NormalDist, mean, stdev

from eksl_pair_delay import (
    DELAYS, eligible_trials, play_scheduled_attempt, summary, tag_setup, tagged_setup,
)
from eksl_pilot import Settings, random_setup, scenario_setups, shuffled

BASELINE = "As played"
SHARED = "Reshuffle at decision, shared"
SEPARATE = "Reshuffle at decision, separate"
OPENINGS = ("Fixed hands, shuffled pile", "Fixed pile, redealt hands")
CRITICAL = NormalDist().inv_cdf(0.975)


@dataclass
class Results:
    source_paths: int = 0
    anchor_turns: list[int] = field(default_factory=list)
    outcomes: dict[int, list[int]] = field(default_factory=lambda: {delay: [] for delay in DELAYS})
    statuses: dict[int, Counter] = field(default_factory=lambda: {delay: Counter() for delay in DELAYS})

    def record(self, trial, orders, settings):
        self.source_paths, seat, state, original, continuation_seed = trial
        self.anchor_turns.append(state.personal_turns[seat] + 1)
        for delay, order in zip(DELAYS, orders, strict=True):
            branch = state.fork()
            branch.pile.clear()
            branch.pile.extend(order)
            won, status = play_scheduled_attempt(
                branch, seat, original, delay, continuation_seed, settings,
            )
            self.outcomes[delay].append(won)
            self.statuses[delay][status] += 1


def anchored_orders(pile, rng):
    cards = tuple(pile)
    return {
        BASELINE: (cards,) * len(DELAYS),
        SHARED: (shuffled(cards, rng),) * len(DELAYS),
        SEPARATE: tuple(shuffled(cards, rng) for _ in DELAYS),
    }


def run_controls(trials=10_000, seed=20261211):
    settings = Settings()
    shuffle_rng = Random(seed ^ 0x454B534C)
    reference = random_setup(Random(Random(20261210).getrandbits(64)))
    results = {name: Results() for name in (BASELINE, SHARED, SEPARATE, *OPENINGS)}
    for trial in eligible_trials(trials, seed, settings, make_setup=tagged_setup):
        for name, orders in anchored_orders(trial[2].pile, shuffle_rng).items():
            results[name].record(trial, orders, settings)

    for name in OPENINGS:
        def opening_setup(rng):
            setup, = scenario_setups(name, reference, rng, count=1)
            return tag_setup(setup)

        for trial in eligible_trials(trials, seed, settings, make_setup=opening_setup):
            orders = (tuple(trial[2].pile),) * len(DELAYS)
            results[name].record(trial, orders, settings)
    return results


def interaction(reshuffled, baseline, delay):
    shifts = [
        (later - immediate) - (base_later - base_immediate)
        for later, immediate, base_later, base_immediate in zip(
            reshuffled.outcomes[delay], reshuffled.outcomes[0],
            baseline.outcomes[delay], baseline.outcomes[0], strict=True,
        )
    ]
    gap = mean(shifts) * 100
    margin = CRITICAL * stdev(shifts) * 100 / sqrt(len(shifts))
    return gap, [gap - margin, gap + margin]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=10_000, help="eligible states per condition")
    parser.add_argument("--seed", type=int, default=20261211)
    args = parser.parse_args()
    results = run_controls(args.trials, args.seed)
    print(f"Python {platform.python_version()} | seed {args.seed} | "
          f"{args.trials * len(results) * len(DELAYS):,} continuations")
    for name, result in results.items():
        print(name, result.source_paths, "source paths", Counter(result.anchor_turns)[1], "first-turn states")
        for row in summary(result.anchor_turns, result.outcomes, result.statuses):
            print(row)
        if name in (SHARED, SEPARATE):
            for delay in DELAYS[1:]:
                print("Shift versus as played", delay, *interaction(result, results[BASELINE], delay))


if __name__ == "__main__":
    main()
