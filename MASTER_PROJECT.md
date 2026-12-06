# Master project document
Updated 2026-12-06. Status: research foundation established in GitHub; mathematical design in guided discussion.
## Confirmed scope
- Original Edition, three players initially, no expansions or personal house rules.
- Official rulebook is authoritative; distinguish documented rules from simulation assumptions.
- R is central for Bayesian inference and MCMC; Python for computational modeling.
- Guided development: explain important reasoning, code and methodological choices.
- GitHub is the source of truth. Keep private unless owner requests otherwise.
## Confirmed card valuation principle
Card values must be context-dependent throughout the research. The value of a card depends on available information, resources, game stage, and opponents, rather than an invariant point score. Simplified fixed-value comparators may be considered only as explicitly labeled research controls, not as the main model.
## Confirmed development sequence
A: rule-based decision policies; B: Bayesian information-aware policies; C: adaptive opponent-aware policies. Validate each stage before advancing. This sequence is agreed; precise policies and belief assumptions are still open.
## Research questions
First compare early resource expenditure against retaining resources for later, with all other policy choices held constant as far as feasible. Evaluate win probability, uncertainty, sensitivity to opponent behavior and seating.
## Milestones
1. Completed: connected repository and inspected initial files; research foundation documentation added.
2. Use the owner-supplied 2025 Original Edition rulebook as the authoritative source; document unresolved timing and information assumptions.
3. Define mathematical variables, probability baselines and experiment design.
4. Validate independent statistical models with analytic checks, seeded tests and symmetric controls.
5. Run Monte Carlo experiments; estimate strategy effects and uncertainty in R. Use MCMC only when warranted by the model.
6. Document results and reproducibility; consider cloud computation later.
## Open decisions
Standard versus faster official variant (standard recommended), experiment policy parameters, statistical model and cloud resource budget. No simulation results yet.
