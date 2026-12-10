# Three-player probability model for the matching-pair timing experiment.
# Run with Rscript eksl_pilot.R [paired_deals]. Base R only.
# Rules reference: 2025 English Original Edition, LONS-202504-79.
# https://www.explodingkittens.com/pages/rules-kittens
# Standard setup uses eight starting cards and 29 cards in the draw pile.
# Scope: Attack, Skip, Defuse and Cat Card pairs. No Nope responses,
# deck peeking or shuffling, Favors, or special combos are simulated.

# A single turn remaining can also be the last turn from an Attack.
turns_after_attack <- function(turns_left, under_attack) {
  if (under_attack) turns_left + 2L else 2L
}

random_item <- function(items) {
  items[[sample.int(length(items), 1L)]]
}

make_deal <- function() {
  # Preserve the deck's composition. Other action cards can be held or stolen,
  # but this pilot only models Attack, Skip, Defuse and matching Cat Card pairs.
  deck <- sample(c(
    rep("Attack", 4L), rep("Skip", 4L), rep("Favor", 4L),
    rep("Nope", 5L), rep("Shuffle", 4L), rep("See the Future", 5L),
    rep(paste("Cat", 1:5), each = 4L)
  ))
  hands <- lapply(1:3, function(seat) {
    c("Defuse", deck[seq.int(7L * seat - 6L, 7L * seat)])
  })
  draw_pile <- sample(c(deck[-(1:21)], rep("Defuse", 2L), rep("Kitten", 2L)))
  list(hands = hands, draw_pile = draw_pile)
}

remember_defuse <- function(last_defuse, completed_turns, memory_turns) {
  # For this policy only the most recent public use per player matters.
  last_defuse > completed_turns - memory_turns
}

choose_target <- function(opponents, hand_sizes, defuse_seen) {
  # Heuristic weights for having a Defuse. Divide by public hand size because
  # stealing takes one uniformly random card. These weights are provisional.
  weights <- ifelse(defuse_seen[opponents], 0.2, 0.8)
  scores <- weights / hand_sizes[opponents]
  random_item(opponents[scores == max(scores)])
}

choose_action <- function(hand, pairs, can_steal, draw_probability) {
  actions <- intersect(c("Attack", "Skip"), hand)
  if (can_steal && length(pairs) > 0L) actions <- c(actions, "Steal")
  if (length(actions) == 0L || runif(1L) < draw_probability) return("Draw")
  random_item(actions)
}

play_game <- function(deal, focal_seat, hold_turns, memory_turns, draw_probability,
                      trace = FALSE) {
  hands <- deal$hands
  pile <- deal$draw_pile
  active <- rep(TRUE, 3L)
  personal_turns <- integer(3L)
  last_defuse <- rep(-Inf, 3L)
  completed_turns <- 0L
  player <- 1L
  turns_left <- 1L
  under_attack <- FALSE
  first_focal_steal <- NA_integer_
  history <- list()

  while (sum(active) > 1L) {
    opponents <- which(active & seq_along(active) != player)
    seat_order <- (player - 1L + seq_len(3L)) %% 3L + 1L
    next_player <- seat_order[active[seat_order]][1L]
    personal_turns[player] <- personal_turns[player] + 1L
    hand <- hands[[player]]
    pairs <- unique(hand[duplicated(hand) & startsWith(hand, "Cat ")])
    candidates <- opponents[lengths(hands)[opponents] > 0L]
    can_steal <- length(candidates) > 0L && length(pairs) > 0L
    focal_turn <- player == focal_seat
    if (focal_turn) {
      steal <- can_steal && personal_turns[player] > hold_turns
    } else {
      action <- choose_action(hand, pairs, can_steal, draw_probability)
      steal <- action == "Steal"
    }

    # Model assumption: each player can steal at most once on one turn.
    if (steal) {
      if (focal_turn) {
        defuse_seen <- remember_defuse(last_defuse, completed_turns, memory_turns)
        target <- choose_target(candidates, lengths(hands), defuse_seen)
        if (is.na(first_focal_steal)) first_focal_steal <- personal_turns[player]
      } else {
        target <- random_item(candidates)
      }
      pair <- random_item(pairs)
      pair_indices <- head(which(hand == pair), 2L)
      stolen_index <- sample.int(length(hands[[target]]), 1L)
      hand <- c(hand[-pair_indices], hands[[target]][stolen_index])
      hands[[target]] <- hands[[target]][-stolen_index]
    }
    if (focal_turn || steal) {
      action <- choose_action(hand, character(), FALSE, draw_probability)
    }

    # Model assumption: Defuse is always used when available, and the Kitten
    # is reinserted uniformly among all possible positions.
    drawn <- NA_character_
    defused <- FALSE
    remaining <- turns_left - 1L
    attacked <- action == "Attack"
    if (action == "Draw") {
      if (length(pile) == 0L) stop("Draw pile empty before the game ended.")
      drawn <- pile[1L]
      pile <- pile[-1L]
      if (drawn != "Kitten") {
        hand <- c(hand, drawn)
      } else if ("Defuse" %in% hand) {
        hand <- hand[-match("Defuse", hand)]
        pile <- append(pile, "Kitten", after = sample.int(length(pile) + 1L, 1L) - 1L)
        defused <- TRUE
      } else {
        active[player] <- FALSE
        hand <- character()
        remaining <- 0L
      }
    } else {
      hand <- hand[-match(action, hand)]
    }
    hands[[player]] <- hand
    completed_turns <- completed_turns + 1L
    if (defused) last_defuse[player] <- completed_turns

    upcoming_player <- player
    upcoming_turns <- remaining
    if (attacked) {
      upcoming_player <- next_player
      upcoming_turns <- turns_after_attack(turns_left, under_attack)
      under_attack <- TRUE
    } else if (remaining == 0L) {
      upcoming_player <- next_player
      upcoming_turns <- 1L
      under_attack <- FALSE
    }
    if (trace) {
      history[[completed_turns]] <- data.frame(
        player, action, drawn, next_player = upcoming_player,
        turns_left = upcoming_turns
      )
    }
    player <- upcoming_player
    turns_left <- upcoming_turns
  }

  list(winner = which(active), first_focal_steal = first_focal_steal,
       trace = if (trace) do.call(rbind, history) else NULL)
}

run_pilot <- function(games = 5000L, seed = 20261210L, hold_turns = 2L,
                      memory_turns = 6L, draw_probability = 0.5) {
  stopifnot(
    length(games) == 1L, is.finite(games), games >= 2L, games == floor(games),
    length(hold_turns) == 1L, is.finite(hold_turns),
    hold_turns >= 1L, hold_turns == floor(hold_turns),
    length(memory_turns) == 1L, is.finite(memory_turns),
    memory_turns >= 0L, memory_turns == floor(memory_turns),
    length(draw_probability) == 1L, is.finite(draw_probability),
    draw_probability >= 0, draw_probability <= 1
  )
  set.seed(seed)
  focal_seats <- sample(rep_len(1:3, games))
  first_pair_wins <- logical(games)
  hold_wins <- logical(games)
  first_pair_turn <- rep(NA_integer_, games)
  hold_turn <- rep(NA_integer_, games)
  for (i in seq_len(games)) {
    deal <- make_deal()
    first <- play_game(deal, focal_seats[i], 0L, memory_turns, draw_probability)
    hold <- play_game(deal, focal_seats[i], hold_turns, memory_turns, draw_probability)
    first_pair_wins[i] <- first$winner == focal_seats[i]
    hold_wins[i] <- hold$winner == focal_seats[i]
    first_pair_turn[i] <- first$first_focal_steal
    hold_turn[i] <- hold$first_focal_steal
  }

  differences <- as.integer(first_pair_wins) - as.integer(hold_wins)
  margin <- qnorm(0.975) * sd(differences) / sqrt(games)
  list(
    assumptions = list(
      paired_deals = games, seed = seed, hold_personal_turns = hold_turns,
      defuse_memory_completed_turns = memory_turns, draw_probability = draw_probability,
      r_version = R.version.string
    ),
    outcomes = data.frame(
      strategy = c("Steal when available", "Hold then steal"),
      win_percent = 100 * c(mean(first_pair_wins), mean(hold_wins)),
      games_with_a_steal_percent = 100 * c(mean(!is.na(first_pair_turn)), mean(!is.na(hold_turn)))
    ),
    win_difference_percentage_points = 100 * mean(differences),
    approximate_paired_95_percent_ci = 100 * (mean(differences) + c(-margin, margin))
  )
}

if (sys.nframe() == 0L) {
  args <- commandArgs(trailingOnly = TRUE)
  games <- if (length(args)) as.numeric(args[1L]) else 5000L
  print(run_pilot(games))
}
