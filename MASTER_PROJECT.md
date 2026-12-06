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
## Initial experiment decisions
- Confirmed: use random opponents initially, not hand-designed strategic opponents. The exact randomization distribution is not yet fixed; specify it reproducibly and keep it constant across conditions. Random play is a baseline, not a claim about human behavior.
- Confirmed 2026-12-06: owner favors selective memory (option C) for the initial model. Strategically salient observed events, e.g. opponent Defuse use, may be retained more reliably than ordinary card use; forgetting can depend on elapsed turns and event type. Distinguish observed events, remembered information, hidden state, and inferred beliefs. Numerical retention parameters, event salience categories and sensitivity conditions remain open; no human memory data are assumed. Perfect recall may serve as a comparator, not the preferred model.
- Proposed: measure game progression continuously as draw-pile depletion (1 - N/29 under standard three-player setup); keep remaining Exploding Kittens and survivors separate. No hard early/late boundaries selected.
- Proposed: compare immediate, contextual and probabilistic stealing policies; repeated opportunities are part of the research question, not a predetermined optimal behavior. Owner clarified that draw-pile size alone is insufficient as a stealing trigger; use opponent hand size, remembered public Defuse uses, own resources and other context. Draw-pile size remains a progression variable or deliberately simple benchmark. Observed Defuse use is not proof of current absence. Preserve official triples as a legal rule while considering a restricted initial policy class.
- Initial hypotheses H1, H2 and H8 are drafted in docs/initial_hypotheses.md. Next: specify policy comparisons, randomization and controls, then validate and analyze. No computational results yet.
## Research questions
First compare early resource expenditure against retaining resources for later, with all other policy choices held constant as far as feasible. Evaluate win probability, uncertainty, sensitivity to opponent behavior and seating.
## Milestones
1. Completed: connected repository and inspected initial files; research foundation documentation added.
2. Use the owner-supplied 2025 Original Edition rulebook as the authoritative source; document unresolved timing and information assumptions.
3. Define mathematical variables, probability baselines and experiment design.
4. Validate independent statistical models with analytic checks, seeded tests and symmetric controls.
5. Run Monte Carlo experiments; estimate strategy effects and uncertainty in R. Use MCMC only when warranted by the model.
6. Document results and reproducibility; consider cloud computation later.
## Companion research journal
The [living research journal](https://chatgpt.com/space/page_1a4422960fa48191929793e54e208034) documents discussion, reasoning and next steps, with a proposed daily update protocol for Bookie. GitHub remains authoritative for technical definitions.
## Open decisions
Standard versus faster official variant (standard recommended), experiment policy parameters, statistical model and cloud resource budget. No simulation results yet.
