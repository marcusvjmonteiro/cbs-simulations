OSF form: Simulation Studies Preregistration (ADEMP). Each heading below is a field of the form; paste the text under it.

# Metadata

## Title
Does taking perspective act when a consequence arrives or when a person chooses? A simulation study of model recovery

## Description
This simulation study asks whether choice records can show where perspective taking acts on self-evaluative consequences: at entry (when the consequence is recorded), at exit (when the recorded weight controls choice), or at both, whether it weakens or strengthens them, and whether it can be told apart from rigidity, the reach of self-evaluative consequences into other contexts. Simulated data only; no participants.

## Contributors
Marcus Vinicius Jordão Monteiro (CESUPA, Belém, Brazil)

## License
CC-By Attribution 4.0 International

## Subject
Social and Behavioral Sciences > Psychology > Quantitative Psychology; Clinical Psychology

## Tags
perspective taking; self-as-context; contextual behavioral science; simulation study; ADEMP; model recovery

# Aims

## Research Questions or Hypothesis
Statistical task: model selection.

Question: does perspective act when the consequence arrives or when the person chooses, and can that be told apart from rigidity?

- H1 (confirmatory). With 60 people × 200 occasions, each of M3, M4, M5, M6 and M8 is recovered in at least 80% of data sets, both when perspective weakens consequences and when it strengthens them.
- H2 (confirmatory). In the same design, no wrong model is chosen in more than 10% of data sets for any of those five, in either direction.

Recovery shows that a design could tell the models apart if one of them held. It is not evidence that any of them holds in people.

# Data-Generating Mechanism

## Specification of Data-Generating Parameters
Parametric, values set by the author, not estimated from real data.

P people, T occasions each, two contexts and two options. On each occasion the context is 0 or 1 with probability .5. All weights start at 0. After each choice, decay comes first and the new increment second. Log-odds of option 1 in context c:

L(c) = b(c) + O(c) + g·O(c′) + exp(−τx·R2)·[A(c) + B(c′)]

O holds weights from ordinary consequences; A and B hold weights from self-evaluative ones (own context; reach into the other). After each choice of option 1, a consequence of size e·V + w is added, V being +1 with probability .6 and −1 otherwise. Half of the consequences are self-evaluative. For these the size a is multiplied by exp(−τe·R1); A(c) gains a and B(c) gains r·exp(−τr·R1)·a. A positive τ weakens the consequence; a negative one strengthens it. All weights decay by exp(−δ) per occasion. The perspective cue is randomized separately at the consequence (R1) and at the choice (R2), each with probability .5. It works on 80% of cued occasions, independently at each moment; the analysis sees the cue, not whether it worked.

## Factors in the Data-Generating Mechanism
1. Generating model (nine). 2. Direction of perspective (weakens, strengthens). 3. Design (people × occasions).

## Factor Values and Additional Simulation Settings
| Model | Self parameters |
|---|---|
| M0 | none (r = g) |
| M1 | one signed variable s: size × exp(s), reach logit(g) + s |
| M2 | rigidity r |
| M3 | entry τe (r = g) |
| M4 | exit τx (r = g) |
| M5 | r and τe |
| M6 | r and τx |
| M7 | r and τr (perspective cuts reach) |
| M8 | r, τe and τx |

Designs: 60 × 200 (primary), 100 × 100, 60 × 50, 1 × 200.

Drawn uniformly for each data set: b in [−.7, .7]; e [.5, 1.2]; w [−.2, .2]; g [.1, .35]; δ [.05, .2]; r [.65, .95]; τe and τx [.7, 2] when perspective weakens and [−.8, −.3] when it strengthens, the same direction for both in M8; τr always [.7, 2]; |s| [.7, 1.6] with random sign.

People differ by normal deviations: one per person for both bases (SD .4); log e (.3; w does not vary); logit r (.5); the log size of each τ (.3, independent in M8). The deviation of logit r applies in every model, so r = g, or logit g + s in M1, holds for the population values, not for each person. s itself does not vary.

## Factor Level Combinations and Number of Conditions
Fully factorial: 9 × 2 × 4 = 72 conditions. In M0, M1, M2 and M7 the direction has no effect; their two halves are replications.

# Estimands and Targets

## Estimands or Targets of Interest
The identity of the generating model. M3, M4, M5, M6 and M8 are primary; M0, M1, M2 and M7 are secondary.

## Included Methods and Extracted Quantities
All nine models are fitted to each data set by maximum likelihood (L-BFGS-B, one starting point, bounds in the code), ignoring differences between people. The lowest BIC wins (a non-finite value counts as not chosen), with n = P × T. The analysis is therefore misspecified for person variation and for cue failure, on purpose. Extracted: the BIC and the convergence flag of each model.

# Performance

## Performance Measures
Primary: proportion of data sets in which the generating model is chosen. Also the full confusion matrix (generating model by chosen model).

## Handling Monte Carlo Uncertainty
Proportions are reported with 95% Wilson intervals. The Monte Carlo standard error, sqrt(p(1 − p)/n), is at most 0.71 percentage points within one direction.

## Number of Simulation Repetitions per Condition
10,000 data sets per model and design (360,000 in all), 5,000 in each direction: even seeds weaken, odd seeds strengthen. The number was set by precision: it makes the Monte Carlo error small against the 80% and 10% limits.

## Handling of non-converged repetitions (untitled question in the form)
Runs that fail to converge stay in, with the value reached; their proportion is reported by model. If a program error prevents a result, the data set is rerun once with the same seed and the failure reported.

## Interpretation of Performance Measures
- H1 is met only if the lower limit of the Wilson interval is at or above 80% for all five models in both directions. A model whose upper limit is below 80% fails; anything else is inconclusive, which counts as not met.
- H2 is met only if the upper limit of the Wilson interval for the most common wrong choice is at or below 10% for all five in both directions.
- If H1 or H2 fails, the result is reported and the study stops. The registered secondary cells are still run and reported. No design, model or threshold will be changed to rescue it.
- Secondary, descriptive: M0, M1, M2 and M7; the other three designs, including where recovery breaks down.

# Other

## Statistical Software and Packages
Python 3 with NumPy and SciPy; likelihood in C (gcc). Exact versions will be reported with the results.

## Planned Computational Environment
Linux on cloud machines (GitHub-hosted runners or cloud sessions), with the replications split into blocks by seed. Processor and versions will be reported.

## Reproducibility Measures
The code (`estudo.py`, `ll.c`), the decision script (`analise.py`), the pilot files and their SHA-256 sums are archived with this registration. Seeds: replication numbers 1,000,000 to 1,009,999 in every design.

## Additional Notes for Preregistration
**Already known.** No confirmatory data set (seeds from 1,000,000) had been generated when this was written.

1. In version 1 perspective could only weaken consequences. With 24 data sets per model in 60 × 200, recovery was 100% for eight models and 92% for M7. With earlier code, without the mixed model and with a perfect cue, the worst model reached 70% in 60 × 50 and 2.5% in 1 × 200 (40 data sets per model). An earlier nine-model pilot with the 80% cue gave a lowest recovery of 88% in 60 × 200 and 93% in 100 × 100 (both M7).
2. Version 2, registered here, lets perspective also strengthen consequences. It also replaced the multiplier 1 − τ (τ in [.5, .95], person SD .5 on the logit) with exp(−τ), using the ranges and SD given above. The change came from the literature, not from results: in a randomized study, cognitive distancing raised learning from losses (Dercon et al., 2023, doi:10.1017/S0033291723001587). With 100 data sets per model and direction in 60 × 200 (seeds from 100,000), recovery was 97% to 100% when it weakens and 94% (M7) to 100% when it strengthens; among the five primary models the lowest was 96%, and the most common wrong choice was 2%.

H1 and H2 are therefore expected to hold; their value is precision and a fixed rule, not surprise.

**Limits fixed in advance.** Exponential decay, two contexts, consequences recorded without error, randomized cue, and a true model always in the list. If the cue were always on, entry and exit with the same strength would give identical records. Recovery applies to the strengths simulated; weaker effects may be missed.

**AI use.** An AI assistant (Claude, Anthropic) helped build the models, write and test the code, audit the design and draft this text. The author is responsible for the content.
