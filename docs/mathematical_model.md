# Mathematical research design — draft
## Probability baseline
For a uniformly shuffled population of N unseen items with K hazard items, P(next hazard)=K/N. The first-draw unconditional baseline suggested by the 2022 source is 2/29. The formula is not valid as a conditional belief when players have position information or nonrandom rearrangement.
For m draws without replacement from that population, the probability of at least one hazard is 1 - choose(N-K,m)/choose(N,m), when 0 <= m <= N.
## Decision-making under uncertainty
Use a latent state X, observation history O_i, and policy pi_i(a | O_i). Keeping latent state separate from each player's information prevents strategically impossible knowledge leakage. Future models should distinguish random events from discretionary actions and order effects.
## Experimental design
Define observable early/late thresholds before analysis. Compare resource-use policies with matched nuisance parameters, balanced seats and reproducible seeds. The focal estimand is delta = p_early - p_late under specified opponent conditions, not a universal claim about optimal play.
Use independent Monte Carlo replicates for point estimates and Monte Carlo standard errors. A symmetric exchangeable three-player baseline implies expected win probability 1/3. When simulations are paired or blocked, account for that design in uncertainty estimation.
In R, start with transparent binomial or paired summaries; consider hierarchical logistic models across opponent configurations and MCMC when posterior computation requires it. Check convergence, posterior predictive behavior and prior sensitivity. Avoid interpreting simulated outcomes as empirical evidence about human behavior.
## Validation
Verify algebra against enumeration in small abstract examples. Record model assumptions, parameter values, random seeds, dependency versions and uncertainty. No results or implementation claimed in this draft.
