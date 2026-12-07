# Master project document
Updated 2026-12-07. Status: research foundation established in GitHub; mathematical design in guided discussion.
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
## Long-term research goal: adaptive play with unfamiliar opponents
Develop and evaluate a strong three-player policy that does not need advance knowledge of its opponents to play well. With familiar opponents it may start from tentative beliefs about tendencies such as aggressive card spending or defensive play; with strangers it starts without a player-specific read. In both cases it updates from information legally available to the focal player and never uses hidden opponent cards or deck state it has not observed. Treat tendencies as uncertain and context-dependent, not fixed labels inferred from a single move.

Proposed Stage C evaluation: use matched starting deals and seats to compare a strong non-adaptive policy, an adaptive policy without player-specific prior information, and the same adaptive policy with tentative player-specific priors. Test on opponent styles and combinations held out from development, including misleading priors. Report win-rate differences with uncertainty and identify weak matchups, not just average performance. The goal is robust play and useful adaptation, not guaranteed wins. This extends the roadmap; it does not replace the Stage A steal-now versus hold experiment or imply results.

## Initial experiment decisions
- Confirmed: use random opponents initially, not hand-designed strategic opponents. The exact randomization distribution is not yet fixed; specify it reproducibly and keep it constant across conditions. Random play is a baseline, not a claim about human behavior.
- Confirmed 2026-12-06 (supersedes earlier selective-first preference): start with option B, limited memory using a fixed observation-history window measured in turns; subsequently introduce option C, selective memory with event-dependent retention. Keep objective state, observations, remembered information and inferred beliefs separate. Window length, turn definition, selective-memory salience and retention parameters remain open. Perfect recall may serve as a comparison condition.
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
