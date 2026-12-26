OSF form: Simulation Studies Preregistration (ADEMP). Each heading below is a field of the form; paste the text under it.

# Metadata

## Title
Derived functions and rule-following: effect of programmed consequences, of practice or of context? A simulation study of model recovery

## Description
A function can appear in a stimulus that was never trained, and a person can follow a rule without having met its outcome. This simulation study asks when choice records can show that programmed consequences during the observed period changed deriving or rule-following, and when the change is due to practice or to the present context. Simulated data only; no participants.

## Contributors
Marcus Vinicius Jordão Monteiro (CESUPA, Belém, Brazil)

## License
CC-By Attribution 4.0 International

## Subject
Social and Behavioral Sciences > Psychology > Quantitative Psychology; Clinical Psychology

## Tags
relational frame theory; rule-governed behavior; contextual behavioral science; simulation study; ADEMP; model recovery

# Aims

## Research Questions or Hypothesis
Statistical task: model selection. Two studies: network (derived functions) and rule (rule-following).

- H1 (confirmatory). In the primary design (network: 120 people × 200 occasions; rule: 60 × 200), each of N2, N3, N4 and N5 (network) and each of L1 to L6, L8 and L9 (rule) is recovered in at least 80% of data sets, both without and with a time trend in the data.
- H2 (confirmatory). In the same design, programmed consequences are wrongly credited in at most 5% of data sets, both without and with a time trend. Network: for each of N0, N1, N2, N3 and N7, the chosen model is N4, N5 or N6; for N6, it is N4 or N5. Rule: for each of L0, L1, L2, L8 and L9, the chosen model is any of L3 to L7.

H1 and H2 are decided separately for the network and for the rule.

Recovery shows that a design could tell the models apart if one of them held. It is not evidence that any of them holds in people.

# Data-Generating Mechanism

## Specification of Data-Generating Parameters
Parametric, values set by the author, not estimated from real data. The outcome is a binary choice with log-odds x. All weights start at 0. After each occasion every weight decays by exp(−δ), and then the increment is added. Weights change only after a choice of option 1.

**Time trend.** A term c·(t/T − .5), with t the occasion from 0 to T − 1, is added to the log-odds wherever G acts: relational trials, rule trials, and, when G controls transfer, inside the logistic of the transfer gain. It stands for drift with the mere passage of time. In even-numbered replications c = 0 for everyone. In odd ones c has a random sign and a size drawn from [.8, 2]. In all of them c is a parameter of every fitted model.

**Network.** Each occasion is, with equal probability, a direct trial with stimulus A, a relational trial or a probe with stimulus B.
- Direct: x = b + H. After the choice, H gains e·V, with V = +1 or −1 (probability .5 each).
- Relational: x = br + G. After a correct response, G gains w + ε·K, with K = 1 if a programmed consequence followed (probability .5), otherwise 0.
- Probe: x = b + g·s·H. Nothing is gained. The cue says same (s = 1), opposite (s = −1) or more-than (s = k, k > 1), with equal probability. The transfer gain is g = logistic(γ + G) if deriving controls transfer, or logistic(γ) if not.

**Rule.** A rule is present on half of the occasions, at random. x = b + H without the rule and x = b + (1 − κ)·H + u + G with it. After the choice, H gains e·V, times (1 + λ·C) if the rule was present. If the rule was present, G gains w + εs·S + εc·C + εv·V, where V is the value of the outcome, S a socially mediated consequence for complying, and C whether the outcome matched what the rule said. V, S and C are independent, each +1 or −1 with probability .5.

w is change not attributable to programmed consequences. It may include automatic or coherence-based reinforcement and is not claimed to be free of consequences. εs and εc are two sources of consequence related to what has been called pliance and tracking; they are not offered as established functional units. Augmenting is not modeled.

Two models let the rule act without its following being selected. L8 (λ) is a simplified model inspired by the confirmation bias of Doll et al. (2009, doi:10.1016/j.brainres.2009.07.007), not a reimplementation. L9 (κ) is our own model: the rule reduces the weight of learned value at choice. It belongs to the "override" family discussed by Doll et al. but implements no published model. The additive decision bias of Tardiff et al. (2018, doi:10.3389/fnhum.2018.00472) is closer to L1.

A relation as a ratio s is a modeling assumption: the inverse 1/s stands for mutual entailment and the product for combinatorial entailment. The value −1 for opposite applies only to functions with two poles.

## Factors in the Data-Generating Mechanism
1. Generating model (eight in the network, ten in the rule). 2. Time trend (absent, present). 3. Design (people × occasions).

## Factor Values and Additional Simulation Settings
| Network | What is present |
|---|---|
| N0 | no transfer |
| N1 | similarity: transfer that ignores the cue (s = 1) |
| N2 | fixed relations (γ, k) |
| N3 | N2 + practice w, G controls transfer |
| N4 | N2 + consequence ε, G controls transfer |
| N5 | N2 + w and ε, G controls transfer |
| N6 | N2 + ε, changes relational accuracy but not transfer |
| N7 | N2 + w, changes relational accuracy but not transfer |

| Rule | What is present |
|---|---|
| L0 | no mean effect of the rule (u = 0); the person deviation of u remains, as in every rule model |
| L1 | context u |
| L2 | u and practice w |
| L3 | u and social consequence εs |
| L4 | u and correspondence εc |
| L5 | u, εs and εc |
| L6 | u and outcome value εv |
| L7 | u, w, εs, εc and εv (not λ or κ) |
| L8 | u and λ: the rule distorts learning |
| L9 | u and κ: the rule weakens learned value at choice |

Designs. Network: 120 × 200 (primary), 60 × 200, 30 × 200, 60 × 100. Rule: 60 × 200 (primary), 30 × 200, 60 × 100.

Drawn uniformly for each data set: b and br in [−.5, .5]; e [.5, 1.2]; δ [.02, .1]; γ [−1, .5]; k [1.5, 3]; w [.2, .5]; ε, εs, εc and εv [.4, 1]; u [.4, 1.2]; λ and κ [.4, .9].

People differ by normal deviations. Network: b (SD .4), log e (.3), br (.4), γ (.4), log w (.3), log ε (.3). Rule: b (.4), log e (.3), u (.25), log w (.3), log εs (.3), and one shared deviation for log εc and log εv (.3); logit λ and logit κ (.3). In both studies c varies between people (SD .3) when a trend is present.

## Factor Level Combinations and Number of Conditions
Fully factorial within each study: 8 × 2 × 4 = 64 conditions in the network and 10 × 2 × 3 = 60 in the rule, 124 in all.

# Estimands and Targets

## Estimands or Targets of Interest
Primary: the identity of the generating model (N2 to N5; L1 to L6, L8 and L9) and whether programmed consequences are credited. Secondary: the remaining models.

## Included Methods and Extracted Quantities
All models of a study are fitted to each data set by maximum likelihood, with normal person intercepts for b and br (network) or for b and u (rule), integrated by Gauss-Hermite quadrature (7 points per intercept; 5 × 5 points). Person variation in the other parameters is generated but ignored by the analysis. Optimizer: L-BFGS-B from a fixed start and, when a nested model exists, also from the solution of the best nested one; the better solution is kept. Bounds are in the code; those of λ and κ are wide, not limited to 0–1. The lowest BIC wins, with n = P × T (a non-finite value counts as not chosen). Extracted: the BIC and the convergence flag of each model.

# Performance

## Performance Measures
Recovery: proportion of data sets in which the generating model is chosen. False credit: proportion in which the chosen model credits programmed consequences that the generating model does not have, as listed in H2. The full confusion matrix is reported.

## Handling Monte Carlo Uncertainty
Proportions are reported with 95% Wilson intervals. The Monte Carlo standard error, sqrt(p(1 − p)/n), is at most 0.71 percentage points in the primary designs and 2.3 in the others, within one trend condition.

## Number of Simulation Repetitions per Condition
10,000 data sets per model in the primary designs and 1,000 in each of the others (224,000 in all), half without and half with a trend. The number was set by precision in the primary designs.

## Handling of non-converged repetitions (untitled question in the form)
Runs that fail to converge stay in, with the value reached; their proportion is reported by model. If a program error prevents a result, the data set is rerun once with the same seed and the failure reported.

## Interpretation of Performance Measures
- H1 is met only if the lower limit of the Wilson interval is at or above 80% for every primary model of the study, in both trend conditions.
- H2 is met only if the upper limit of the Wilson interval for false credit is at or below 5% for every model listed in H2, in both trend conditions.
- Anything else counts as not met. If H1 or H2 fails, the result is reported and that study stops. The registered secondary cells are still run and reported. No design, model or threshold will be changed to rescue it.
- Descriptive: the other models and designs, and the same choice with n = P in the BIC.

# Other

## Statistical Software and Packages
Python 3 with NumPy and SciPy; likelihood in C (gcc). Exact versions will be reported with the results.

## Planned Computational Environment
Linux on cloud machines (GitHub-hosted runners or cloud sessions), with the replications split into blocks by seed. Processor and versions will be reported.

## Reproducibility Measures
The code (`estudo4.py`, `l4.c`), the decision script (`analise.py`) and their SHA-256 sums are archived with this registration (folder `v2`), as are the earlier version, its pilots and the Z3 proofs. All of it is also at github.com/marcusvjmonteiro/cbs-simulations. Seeds: replication numbers from 1,000,000.

## Additional Notes for Preregistration
**Already known.** No confirmatory data set (seeds from 1,000,000) had been generated when this was written. The criterion of 80% was written before any code. The versions piloted before any confirmatory run:

1. Version 1 **failed**. Its analysis ignored stable differences between people, which the practice term absorbed. With 24 data sets per model, recovery was as low as 25% (N2) and 4% (L1).
2. Version 2 added person intercepts to the analysis. In the rule study the person deviation of u was also changed from multiplicative to additive. With 100 data sets per model (seeds from 100,000), after a first check with 6 per model (seeds 0 to 5), recovery was 90% to 100% in the network and 98% to 100% in the rule study.
3. Version 3 followed an audit of version 2 and not its results: more-than became a ratio, because an added constant shrinks aversive functions; correspondence was separated from outcome value; social consequences may be positive or negative; a second optimizer start was added. With 100 data sets per model (seeds from 200,000), recovery was 90% (N3) to 100% in the network and 99% to 100% in the rule study. In the rule study, no data set generated by L0, L1 or L2 was credited with programmed consequences. In the network, false credit was 0% for N0, N1, N2, N3 and N7 and 4% for N6 (4 of 100, read as N4; 95% Wilson interval 1.6% to 9.8%). The most common error was N3 read as N7 (10%).
4. Version 4, the one first registered (osf.io/uk9ya), added L8 and L9 to the rule study after a literature search; the network is unchanged. With 100 data sets per model (seeds from 300,000), recovery in the rule study was 96% (L1) to 100%, and no data set generated by L0, L1, L2, L8 or L9 was credited with consequences for rule-following.

5. Version 5, described here, replaces version 4 before any confirmatory run. An audit showed that adherence that only drifts with time was read as practice (L2) in 96% of 24 test data sets, and never as a programmed consequence. Every fitted model therefore has a time trend, and half of the data sets contain one. False credit in the network is also counted more strictly (N6 counts). With 200 data sets per model in 60 × 200 (seeds from 800,000; 100 without and 100 with a trend), the lowest recovery in the rule study was 97% (L1), with at most 1 case of false credit in 100. In the network, N5 (practice and consequence together) was recovered in 76% without and 81% with a trend, most errors being N4 or N3; the others were at 88% or more, and false credit was at most 2 in 100.
6. Because of N5, the primary design of the network was raised from 60 to 120 people **after seeing that pilot**. The 80% limit was not changed. The 60 × 200 network is kept as a secondary design, so the reader sees what fewer people give. In a new pilot at 120 × 200 (200 data sets per model, same seeds but different data), N5 was recovered in 96% without and 94% with a trend, every other model in 97% or more, and false credit was at most 1 in 100.

H1 and H2 are expected to hold in the rule study. In the network the uncertain part is N5.

**Relation to earlier models.** Raemaekers, Finn and De Houwer (2026, doi:10.1016/j.jcbs.2026.101002) model derived sameness, difference and opposition with hardcoded derivation tables and reinforcement learning; they name the transformation of several stimulus functions as future work and report no model recovery. Edwards (2023, doi:10.3389/fpsyg.2023.1150743) already writes opposition with a negative sign and formalizes entailment. Neither the sign for opposite nor formal entailment is claimed as new here. What is tested is whether the effect of programmed consequences can be told apart from practice and context.

**Limits fixed in advance.** The trend also enters the gate of transfer, which adds information about it: it is a second condition, not only a stress test. The time trend is a straight line in log-odds; other shapes are not covered. Randomized trial types, cues and consequences; exponential decay; probes without consequence; and a true model always in the list. Recovery applies to λ and κ between .4 and .9; weaker effects may be missed. If every correct response is followed by a consequence, w and ε cannot be told apart.

**AI use.** An AI assistant (Claude, Anthropic) helped build the models, write and test the code, audit the design and draft this text. The author is responsible for the content.
