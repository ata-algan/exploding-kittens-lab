"""Compare earliest stealing turns under the five original pilot setups."""

import argparse
from math import sqrt
import platform
from random import Random
from statistics import NormalDist, mean, stdev

from eksl_pilot import SCENARIOS, Settings, play_game, random_setup, scenario_setups

TURNS = (1, 2, 3, 6, *range(7, 16))


def run_turn_sweep(trials=10_000, seed=20261210, turns=TURNS):
    if trials < 2:
        raise ValueError("Use at least two trials to estimate uncertainty.")
    turns = tuple(turns)
    if len(turns) < 2 or turns[0] != 1 or any(a >= b for a, b in zip(turns, turns[1:])):
        raise ValueError("Choose increasing turn numbers starting at turn 1.")

    settings = Settings()
    seeds = Random(seed)
    reference = random_setup(Random(seeds.getrandbits(64)))
    critical_value = NormalDist().inv_cdf(0.975)
    summaries = {}
    for scenario in SCENARIOS:
        setup_rng = Random(seeds.getrandbits(64))
        play_rng = Random(seeds.getrandbits(64))
        seats = [index % 3 for index in range(trials)]
        setup_rng.shuffle(seats)
        outcomes = {turn: [] for turn in turns}
        steals = {turn: 0 for turn in turns}
        for seat in seats:
            setups = scenario_setups(scenario, reference, setup_rng, count=len(turns))
            for turn, setup in zip(turns, setups, strict=True):
                won, stole = play_game(setup, seat, turn - 1, settings, play_rng)
                outcomes[turn].append(int(won))
                steals[turn] += stole

        rows = []
        for turn in turns:
            differences = [won - baseline for won, baseline in zip(outcomes[turn], outcomes[1])]
            gap = 100 * mean(differences)
            margin = 100 * critical_value * stdev(differences) / sqrt(trials)
            rows.append((turn, 100 * mean(outcomes[turn]), 100 * steals[turn] / trials,
                         gap, gap - margin, gap + margin))
        summaries[scenario] = rows
    return summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=10_000, help="trials per starting setup")
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--turns", type=int, nargs="+", default=TURNS,
                        help="increasing earliest turns to test, starting with 1")
    args = parser.parse_args()
    results = run_turn_sweep(args.trials, args.seed, args.turns)
    print(f"Python {platform.python_version()} | seed {args.seed} | {args.trials:,} trials per setup")
    for scenario, rows in results.items():
        print(f"\n### {scenario}\n")
        print("| First eligible turn | Won | Stole at least once | Difference vs turn 1 | 95% interval |")
        print("|---:|---:|---:|---:|---:|")
        for turn, win, stole, gap, low, high in rows:
            comparison = "Baseline | —" if turn == 1 else f"{gap:+.2f} pp | [{low:+.2f}, {high:+.2f}] pp"
            print(f"| {turn} | {win:.2f}% | {stole:.2f}% | {comparison} |")


if __name__ == "__main__":
    main()
