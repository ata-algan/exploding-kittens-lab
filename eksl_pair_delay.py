"""Estimate the effect of delaying the use of an already-playable Cat Card pair."""

import argparse
from collections import Counter
from dataclasses import dataclass
from math import sqrt
import platform
from random import Random
from statistics import NormalDist, mean, stdev

from eksl_pilot import CAT_CARDS, GameState, Settings, Setup, play_from_state, random_setup

DELAYS = (0, 1, 2)


class CatCard(str):
    """Keep type equality for the pilot rules and identity for individual cards."""

    __slots__ = ()


def tagged_setup(rng):
    return tag_setup(random_setup(rng))


def tag_setup(setup):
    def tag(cards):
        return tuple(CatCard(card) if card in CAT_CARDS else card for card in cards)

    return Setup(tuple(tag(hand) for hand in setup.hands), tag(setup.pile))


def pause_at_first_pair(state, pairs, candidates):
    return None if pairs and candidates else False


def select_original_pair(hand, rng):
    counts = Counter(card for card in hand if card in CAT_CARDS)
    kind = rng.choice([card for card, count in counts.items() if count >= 2])
    return tuple(card for card in hand if card == kind)[:2]


@dataclass
class ScheduledSteal:
    original: tuple[CatCard, CatCard]
    turns_at_anchor: int
    delay: int
    status: str = "scheduled turn not reached"

    def __call__(self, state, pairs, candidates):
        elapsed = state.personal_turns[state.seat] - self.turns_at_anchor
        if elapsed > max(DELAYS):
            return bool(pairs and candidates)
        if elapsed != self.delay:
            return False

        # Test identity. A newly acquired match cannot replace either tracked card.
        indices = tuple(
            index for index, card in enumerate(state.hands[state.seat])
            if any(card is original for original in self.original)
        )
        if len(indices) != 2:
            self.status = "original pair unavailable"
            return False
        if not candidates:
            self.status = "no eligible opponent"
            return False
        self.status = "original pair used as scheduled"
        return indices


def eligible_trials(trials, seed, settings, make_setup=tagged_setup):
    if trials < 2:
        raise ValueError("Use at least two eligible states.")
    seeds = Random(seed)
    source_rng = Random(seeds.getrandbits(64))
    pair_rng = Random(seeds.getrandbits(64))
    continuation_rng = Random(seeds.getrandbits(64))
    seats = [index % 3 for index in range(trials)]
    source_rng.shuffle(seats)
    source_paths = 0
    for seat in seats:
        while True:
            source_paths += 1
            state = GameState.from_setup(make_setup(source_rng))
            finished = play_from_state(
                state, seat, 0, settings, source_rng, focal_policy=pause_at_first_pair,
            )
            if finished is None:
                break
        original = select_original_pair(state.hands[seat], pair_rng)
        yield source_paths, seat, state, original, continuation_rng.getrandbits(64)


def play_scheduled_attempt(state, seat, original, delay, continuation_seed, settings):
    policy = ScheduledSteal(original, state.personal_turns[seat], delay)
    won, _ = play_from_state(
        state, seat, 0, settings, Random(continuation_seed), focal_policy=policy,
    )
    return int(won), policy.status


def run_study(trials=10_000, seed=20261211):
    settings = Settings()
    by_turn = Counter()
    outcomes = {delay: [] for delay in DELAYS}
    statuses = {delay: Counter() for delay in DELAYS}
    anchor_turns = []
    for source_paths, seat, state, original, continuation_seed in eligible_trials(trials, seed, settings):
        anchor_turn = state.personal_turns[seat] + 1
        by_turn[anchor_turn] += 1
        anchor_turns.append(anchor_turn)
        for delay in DELAYS:
            won, status = play_scheduled_attempt(
                state.fork(), seat, original, delay, continuation_seed, settings,
            )
            outcomes[delay].append(won)
            statuses[delay][status] += 1
    return source_paths, by_turn, anchor_turns, outcomes, statuses


def summary(anchor_turns, outcomes, statuses):
    count = len(anchor_turns)
    critical = NormalDist().inv_cdf(0.975)
    turn_two = [index for index, own_turn in enumerate(anchor_turns) if own_turn == 2]
    rows = []
    for delay in DELAYS:
        won = outcomes[delay]
        diffs = [later - immediate for later, immediate in zip(won, outcomes[0], strict=True)]
        difference = 100 * mean(diffs)
        margin = 100 * critical * stdev(diffs) / sqrt(count)
        rows.append({
            "delay": delay,
            "win_percent": 100 * mean(won),
            "used_as_scheduled_percent": 100 * statuses[delay]["original pair used as scheduled"] / count,
            "paired_difference_pp": difference,
            "paired_ci_pp": [difference - margin, difference + margin],
            "turn_two_win_percent": 100 * mean(won[index] for index in turn_two) if turn_two else None,
            "statuses": dict(statuses[delay]),
        })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=10_000, help="eligible starting states")
    parser.add_argument("--seed", type=int, default=20261211)
    args = parser.parse_args()
    source_paths, by_turn, anchor_turns, outcomes, statuses = run_study(args.trials, args.seed)
    rows = summary(anchor_turns, outcomes, statuses)
    print(f"Python {platform.python_version()} | seed {args.seed} | {source_paths:,} source paths | "
          f"{args.trials:,} eligible states | {args.trials * len(DELAYS):,} continuations")
    print("Anchor turns:", sorted(by_turn.items()))
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
