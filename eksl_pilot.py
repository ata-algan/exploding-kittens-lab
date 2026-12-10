"""Headless three-player pilot for Cat Card steal timing. Standard library only.

Rules reference: 2025 English Original Edition, LONS-202504-79.
https://www.explodingkittens.com/pages/rules-kittens
The pilot enables Attack, Skip, Defuse and Cat Card pairs. The other standard
cards remain in the deck and can be stolen, with their actions disabled.
"""

import argparse
from collections import Counter, deque
from dataclasses import dataclass, field
from math import sqrt
import platform
from random import Random
from statistics import NormalDist, mean, stdev

CAT_CARDS = ("Cat 1", "Cat 2", "Cat 3", "Cat 4", "Cat 5")
DEALABLE_CARDS = (
    ("Attack",) * 4
    + ("Skip",) * 4
    + ("Favor",) * 4
    + ("Nope",) * 5
    + ("Shuffle",) * 4
    + ("See the Future",) * 5
    + tuple(card for card in CAT_CARDS for _ in range(4))
)
PILE_EXTRAS = ("Defuse", "Defuse", "Kitten", "Kitten")


@dataclass(frozen=True)
class Setup:
    hands: tuple[tuple[str, ...], ...]
    pile: tuple[str, ...]


@dataclass(frozen=True)
class Settings:
    hold_turns: int = 2
    memory_turns: int = 6
    draw_probability: float = 0.5


SCENARIOS = (
    "Both matched",
    "Fixed hands, shuffled pile",
    "Fixed pile, redealt hands",
    "Shared hands, independent piles",
    "Shared pile, independent hands",
)


def make_hands(dealt_cards):
    return tuple(
        ("Defuse", *dealt_cards[start : start + 7])
        for start in (0, 7, 14)
    )


def random_setup(rng):
    cards = rng.sample(DEALABLE_CARDS, len(DEALABLE_CARDS))
    return Setup(make_hands(cards[:21]), shuffled((*cards[21:], *PILE_EXTRAS), rng))


def shuffled(cards, rng):
    return tuple(rng.sample(cards, len(cards)))


def redeal_hands(hands, rng):
    # With the full draw pile fixed, only the cards outside it can be redealt.
    dealt_cards = tuple(card for hand in hands for card in hand[1:])
    return make_hands(shuffled(dealt_cards, rng))


def scenario_setups(scenario, reference, rng, count):
    if scenario == "Fixed hands, shuffled pile":
        setup = Setup(reference.hands, shuffled(reference.pile, rng))
        return (setup,) * count
    if scenario == "Fixed pile, redealt hands":
        setup = Setup(redeal_hands(reference.hands, rng), reference.pile)
        return (setup,) * count

    setup = random_setup(rng)
    if scenario == "Shared hands, independent piles":
        return (setup,) + tuple(
            Setup(setup.hands, shuffled(setup.pile, rng)) for _ in range(count - 1)
        )
    if scenario == "Shared pile, independent hands":
        return (setup,) + tuple(
            Setup(redeal_hands(setup.hands, rng), setup.pile) for _ in range(count - 1)
        )
    if scenario == "Both matched":
        return (setup,) * count
    raise ValueError(f"Unknown scenario: {scenario}")


def setup_pair(scenario, reference, rng):
    return scenario_setups(scenario, reference, rng, count=2)


def choose_target(candidates, hand_sizes, last_defuse, turn_count, memory_turns, rng):
    # Public hand size and remembered Defuse use feed the same heuristic in
    # both strategies. The weights are assumptions, not calibrated beliefs.
    scores = {
        seat: (0.2 if last_defuse[seat] > turn_count - memory_turns else 0.8)
        / hand_sizes[seat]
        for seat in candidates
    }
    best = max(scores.values())
    return rng.choice([seat for seat in candidates if scores[seat] == best])


def choose_action(hand, can_steal, draw_probability, rng):
    actions = [card for card in ("Attack", "Skip") if card in hand]
    if can_steal:
        actions.append("Steal")
    if not actions or rng.random() < draw_probability:
        return "Draw"
    return rng.choice(actions)


@dataclass
class GameState:
    hands: list[list[str]]
    pile: deque[str]
    active: set[int] = field(default_factory=lambda: {0, 1, 2})
    personal_turns: list[int] = field(default_factory=lambda: [0, 0, 0])
    last_defuse: list[float] = field(default_factory=lambda: [float("-inf")] * 3)
    completed_turns: int = 0
    seat: int = 0
    turns_left: int = 1
    under_attack: bool = False

    @classmethod
    def from_setup(cls, setup):
        return cls([list(hand) for hand in setup.hands], deque(setup.pile))

    def fork(self):
        return GameState(
            [hand.copy() for hand in self.hands], self.pile.copy(), self.active.copy(),
            self.personal_turns.copy(), self.last_defuse.copy(), self.completed_turns,
            self.seat, self.turns_left, self.under_attack,
        )


def play_game(setup, focal_seat, hold_turns, settings, rng, trace=None):
    return play_from_state(GameState.from_setup(setup), focal_seat, hold_turns, settings, rng, trace)


def play_from_state(state, focal_seat, hold_turns, settings, rng, trace=None, focal_policy=None):
    """Mutate a state until game over or a focal policy pauses before acting.

    A focal policy returns None to pause, False to pass on stealing, True to
    choose a pair normally, or two hand indices to spend a specified pair.
    """
    hands, pile, active = state.hands, state.pile, state.active
    personal_turns, last_defuse = state.personal_turns, state.last_defuse
    focal_stole = False

    while len(active) > 1:
        seat, turns_left = state.seat, state.turns_left
        clockwise = [(seat + offset) % 3 for offset in (1, 2)]
        opponents = [other for other in clockwise if other in active]
        next_seat = opponents[0]
        hand = hands[seat]
        pairs = [card for card, count in Counter(hand).items() if card in CAT_CARDS and count >= 2]
        candidates = [other for other in opponents if hands[other]]
        can_steal = bool(pairs and candidates)
        focal_turn = seat == focal_seat
        if focal_turn and focal_policy is not None:
            steal = focal_policy(state, pairs, candidates)
            if steal is None:
                return None
        elif focal_turn:
            steal = can_steal and personal_turns[seat] + 1 > hold_turns
        else:
            action = choose_action(hand, can_steal, settings.draw_probability, rng)
            steal = action == "Steal"
        personal_turns[seat] += 1

        # The pilot permits at most one theft per turn.
        if steal:
            if focal_turn:
                target = choose_target(
                    candidates, list(map(len, hands)), last_defuse,
                    state.completed_turns, settings.memory_turns, rng,
                )
                focal_stole = True
            else:
                target = rng.choice(candidates)
            if isinstance(steal, tuple):
                for index in sorted(steal, reverse=True):
                    hand.pop(index)
            else:
                pair = rng.choice(pairs)
                hand.remove(pair)
                hand.remove(pair)
            other_hand = hands[target]
            hand.append(other_hand.pop(rng.randrange(len(other_hand))))
        if focal_turn or steal:
            action = choose_action(hand, False, settings.draw_probability, rng)

        remaining = turns_left - 1
        drawn = None
        if action == "Draw":
            drawn = pile.popleft()
            if drawn != "Kitten":
                hand.append(drawn)
            elif "Defuse" in hand:
                hand.remove("Defuse")
                # An available Defuse is always used, with uniform reinsertion.
                pile.insert(rng.randrange(len(pile) + 1), "Kitten")
                last_defuse[seat] = state.completed_turns + 1
            else:
                active.remove(seat)
                hand.clear()
                remaining = 0
        else:
            hand.remove(action)

        state.completed_turns += 1
        upcoming_seat = seat
        if action == "Attack":
            remaining = turns_left + 2 if state.under_attack else 2
            upcoming_seat = next_seat
            state.under_attack = True
        elif remaining == 0:
            upcoming_seat = next_seat
            remaining = 1
            state.under_attack = False
        if trace is not None:
            trace.append((seat, action, drawn, upcoming_seat, remaining))
        state.seat, state.turns_left = upcoming_seat, remaining

    return focal_seat in active, focal_stole


def run_experiment(pairs=5000, seed=20261210, settings=Settings()):
    if pairs < 2:
        raise ValueError("Use at least two pairs to estimate uncertainty.")
    if settings.hold_turns < 1 or settings.memory_turns < 0:
        raise ValueError("Use a positive hold period and nonnegative memory.")
    if not 0 <= settings.draw_probability <= 1:
        raise ValueError("Draw probability must be between zero and one.")

    seeds = Random(seed)
    reference = random_setup(Random(seeds.getrandbits(64)))
    critical_value = NormalDist().inv_cdf(0.975)
    results = []
    for scenario in SCENARIOS:
        setup_rng = Random(seeds.getrandbits(64))
        play_rng = Random(seeds.getrandbits(64))
        seats = [i % 3 for i in range(pairs)]
        setup_rng.shuffle(seats)
        immediate_wins = hold_wins = 0
        immediate_steals = hold_steals = 0
        differences = []
        for seat in seats:
            immediate_setup, hold_setup = setup_pair(scenario, reference, setup_rng)
            immediate_win, immediate_stole = play_game(
                immediate_setup, seat, 0, settings, play_rng,
            )
            hold_win, hold_stole = play_game(
                hold_setup, seat, settings.hold_turns, settings, play_rng,
            )
            immediate_wins += immediate_win
            hold_wins += hold_win
            immediate_steals += immediate_stole
            hold_steals += hold_stole
            differences.append(int(hold_win) - int(immediate_win))

        gap = 100 * mean(differences)
        margin = 100 * critical_value * stdev(differences) / sqrt(pairs)
        results.append({
            "scenario": scenario,
            "immediate_win_pct": 100 * immediate_wins / pairs,
            "hold_win_pct": 100 * hold_wins / pairs,
            "immediate_steal_pct": 100 * immediate_steals / pairs,
            "hold_steal_pct": 100 * hold_steals / pairs,
            "hold_minus_immediate_pp": gap,
            "paired_ci_pp": (gap - margin, gap + margin),
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=5000, help="paired trials per scenario")
    parser.add_argument("--seed", type=int, default=20261210)
    args = parser.parse_args()
    settings = Settings()
    results = run_experiment(args.pairs, args.seed, settings)
    print(f"Python {platform.python_version()} | seed {args.seed} | {args.pairs:,} pairs per scenario")
    print(f"Hold turns {settings.hold_turns} | memory turns {settings.memory_turns} "
          f"| draw probability {settings.draw_probability:.0%}")
    print("| Starting conditions | Steal now win % | Hold win % | Hold minus now (pp) | "
          "Paired 95% CI (pp) | Steal now used % | Hold used % |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for row in results:
        low, high = row["paired_ci_pp"]
        print(
            f"| {row['scenario']} | {row['immediate_win_pct']:.2f} | {row['hold_win_pct']:.2f} | "
            f"{row['hold_minus_immediate_pp']:+.2f} | [{low:+.2f}, {high:+.2f}] | "
            f"{row['immediate_steal_pct']:.2f} | {row['hold_steal_pct']:.2f} |"
        )


if __name__ == "__main__":
    main()
