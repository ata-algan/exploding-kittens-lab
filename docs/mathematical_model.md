# Mathematical research design — draft
## Probability baseline
For a uniformly shuffled population of N unseen items with K hazard items, P(next hazard)=K/N. The first-draw unconditional baseline suggested by the owner-supplied 2025 source (standard setup) is 2/29. The formula is not valid as a conditional belief when players have position information or nonrandom rearrangement.
For m draws without replacement from that population, the probability of at least one hazard is 1 - choose(N-K,m)/choose(N,m), when 0 <= m <= N.
## Decision-making under uncertainty
Use a latent state X, observation history O_i, and policy pi_i(a | O_i). Keeping latent state separate from each player's information prevents strategically impossible knowledge leakage. Future models should distinguish random events from discretionary actions and order effects.
## Experimental design
Define observable early/late thresholds before analysis. Compare resource-use policies with matched nuisance parameters, balanced seats and reproducible seeds. The focal estimand is delta = p_early - p_late under specified opponent conditions, not a universal claim about optimal play.
Use independent Monte Carlo replicates for point estimates and Monte Carlo standard errors. A symmetric exchangeable three-player baseline implies expected win probability 1/3. When simulations are paired or blocked, account for that design in uncertainty estimation.
In R, start with transparent binomial or paired summaries; consider hierarchical logistic models across opponent configurations and MCMC when posterior computation requires it. Check convergence, posterior predictive behavior and prior sensitivity. Avoid interpreting simulated outcomes as empirical evidence about human behavior.
## Agreed staged research design
A: predefined rule-based policies, establishing a transparent comparator. B: policies that use posterior beliefs based on legitimate observations. C: adaptive policies with uncertain opponent behavior. Each stage must be evaluated independently; no privileged access to hidden states.
## Candidate statistical models (not finalized)
For independent identically configured focal-player outcomes, Y_g ~ Bernoulli(p), and aggregate wins W ~ Binomial(n,p). With p ~ Beta(a,b), the posterior is Beta(a+W,b+n-W); integration over p yields a beta-binomial marginal. Direct posterior draws suffice. Conditional probabilities p_g can instead be modeled by Bayesian logistic regression, including opponent strategy interactions and seating covariates; use hierarchical effects when justified. For all three mutually exclusive winners, a categorical likelihood and simplex-valued probabilities are natural. Paired or clustered experiments require dependence-aware analysis. These models concern researcher inference, distinct from player beliefs. McElreath, Statistical Rethinking, 2nd ed. (2020), chapters 2–3, 8–9, 11, 13 and 16, provides the learning reference.
## Validation
Verify algebra against enumeration in small abstract examples. Record model assumptions, parameter values, random seeds, dependency versions and uncertainty. No results or implementation claimed in this draft.
