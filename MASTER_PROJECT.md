# Master project document
Updated 2026-12-06. Status: research foundation established in GitHub; mathematical design and source pin remain provisional.
## Confirmed scope
- Original Edition, three players initially, no expansions or personal house rules.
- Official rulebook is authoritative; distinguish documented rules from simulation assumptions.
- R is central for Bayesian inference and MCMC; Python for computational modeling.
- Guided development: explain important reasoning, code and methodological choices.
- GitHub is the source of truth. Keep private unless owner requests otherwise.
## Research questions
First compare early resource expenditure against retaining resources for later, with all other policy choices held constant as far as feasible. Evaluate win probability, uncertainty, sensitivity to opponent behavior and seating.
## Milestones
1. Completed: connected repository and inspected initial files; research foundation documentation added.
2. Pin a rulebook revision and document unresolved timing and information assumptions.
3. Define mathematical variables, probability baselines and experiment design.
4. Validate independent statistical models with analytic checks, seeded tests and symmetric controls.
5. Run Monte Carlo experiments; estimate strategy effects and uncertainty in R. Use MCMC only when warranted by the model.
6. Document results and reproducibility; consider cloud computation later.
## Open decisions
Exact rulebook revision to freeze, experiment policy parameters, statistical model and cloud resource budget. No simulation results yet.
