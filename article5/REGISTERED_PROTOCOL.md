OSF form: Simulation Studies Preregistration (ADEMP). Each heading below is a field of the form.

# Metadata

## Title
When does opening up to difficult private events help? Six processes of psychological flexibility in a simulation study

## Description
In Acceptance and Commitment Therapy, psychological flexibility is established through six processes. Here it is treated as an outcome of those processes, not as one more variable. The six enter a formal model of choice as inputs; adaptation and a two-part profile of behavior are the outcomes. The study asks whether loosening the control of difficult private events (defusion, acceptance, self-as-context) improves adaptation only when those events poorly predict what will happen, and whether tracking consequences (present-moment contact, values, committed action) moves that limit. Simulated data only; no participants.

## Contributors
Marcus Vinicius Jordão Monteiro (CESUPA, Belém, Brazil)

## License
CC-By Attribution 4.0 International

## Subject
Social and Behavioral Sciences > Psychology > Quantitative Psychology; Clinical Psychology

## Tags
psychological flexibility; hexaflex; Acceptance and Commitment Therapy; contextual behavioral science; simulation study; ADEMP

# Aims

## Research Questions or Hypothesis
Statistical tasks: Study A, comparison of outcomes between model settings; Study B, model selection.

Question: does reducing the control of behavior by private events improve adaptation only when those events poorly predict consequences, and does tracking consequences move that limit?

"Opening" means high defusion, acceptance and self-as-context against low. "Tracking" means high present-moment contact, values and committed action. ρ is the probability that acting fails when the private event is present in a period when it would otherwise work. The limit is the lowest ρ at which the mean effect of opening on adaptation becomes negative.

Study A (confirmatory):
- H1. With high tracking, opening improves adaptation at ρ = 0 and worsens it at ρ = 1, each in at least 80% of configurations.
- H2. The limit is higher with high than with low tracking, by at least .05.
- H3. With high tracking, the limit is higher in a control world, where the same expected number of failures is unrelated to the private event, than where the event signals them, by at least .05.
- H4. H1, H2 and H3 also hold in the wide-range version of the model.

Study B (confirmatory):
- H5. With 60 people × 200 occasions, each of F1, F2, F5 and F6 is recovered in at least 80% of data sets.

These are properties of a model. They are not evidence about people or about therapy.

# Data-Generating Mechanism

## Specification of Data-Generating Parameters
Parametric, values set by the author, not estimated from real data.

**Study A.** One simulated person, 300 occasions. A difficult private event is present (c = 1) on half of the occasions, at random. The person takes the valued action, declared beforehand, or moves away. Log-odds of the valued action:

x(c) = b + W + H(c) − c·[f·(1 − defusion) + a·(1 − self-as-context) + A]

f is the derived function of the event and a its self-evaluative part. The action works in alternating blocks of 25 occasions. When the event is present, acting fails with probability ρ even in a working block. In the control world, acting fails with probability ρ/2 on any occasion. After each occasion H, W and A decay by exp(−δ); then:
- after the valued action, H(c) gains ±e·present·(1 + values) and W gains ±w·commitment, + if it worked and − if not;
- after moving away with the event present, A gains z·(1 − acceptance), the relief of escape.

Present-moment contact and values scale learning from consequences; commitment grows with action that works. Low and high values of each process are drawn as below; the same random numbers serve all settings of a configuration.

**Study B.** 60 people. x = b − I·c − β·D + H. After the valued action H gains +e if it works, −e if not; each block of 20 occasions is working or not at random, with equal chance, for each person. H decays by exp(−δ). D is general distress, standard normal, drawn anew on each occasion and recorded; the event is present when .75·D plus independent noise is above zero.

## Factors in the Data-Generating Mechanism
Study A: opening (low, high), tracking (low, high), ρ (11 values), world (event signals failure, control), version of the model (four). Study B: generating model (seven).

## Factor Values and Additional Simulation Settings
Study A. ρ from 0 to 1 in steps of .1. Versions: 0, as above; 1, one memory shared by occasions with and without the event; 2, values as a constant push of 1.5·values toward the action instead of a scale on learning (kept only as a robustness check); 3, version 0 with wide ranges.

Drawn uniformly for each configuration (wide ranges in brackets): b −1 to 1 [−2 to 2]; f .3 to 2 [.1 to 4]; a .3 to 1.5 [.1 to 3]; z .1 to .6 [.05 to 1.2]; e .2 to .8 [.1 to 1.6]; δ .05 to .2 [.02 to .4]; w .02 to .15 [0 to .3]; each process low .05 to .35 [0 to .5] and high .65 to .95 [.5 to 1].

Study B.

| Model | What is present |
|---|---|
| F0 | nothing |
| F1 | single number: I = 1.6·(1 − q), e = .96·q |
| F2 | general distress only (β) |
| F3 | interference only (I) |
| F4 | sensitivity only (e) |
| F5 | I and e |
| F6 | I, e and β |

Drawn uniformly for each data set: b −.5 to .8; δ .02 to .1; q .2 to .8; I .5 to 1.5; e .4 to 1; β .4 to 1. People differ by normal deviations: b (SD .4), I (.3, when present), log e (.3), log β (.3).

## Factor Level Combinations and Number of Conditions
Study A: 2 × 2 × 11 × 2 = 88 conditions in each of four versions, 352 in all, fully factorial. Study B: 7 conditions at 60 × 200 and the same 7 at 1 × 200 (descriptive).

# Estimands and Targets

## Estimands or Targets of Interest
Study A: the effect of opening on adaptation and its limit in ρ. Adaptation is the mean model probability of the response that fits the occasion (acting when it works, moving away when it does not) from occasion 51 on. It is computed from the model, not from sampled choices. Study B: the identity of the generating model.

Flexibility is read as a profile: interference I, the drop in log-odds of the declared action when the private event is present, at the same history; and sensitivity S, the change in those log-odds when consequences change (e in Study B). That opening lowers I follows from the equations and is not a finding.

## Included Methods and Extracted Quantities
Study A: high minus low opening, within configuration, at each level of tracking, ρ and world. The limit is found by linear interpolation of the mean effect; it is 0 if the mean is already negative at ρ = 0 and 1 if it never is. Study B: all seven models fitted by maximum likelihood with a normal person intercept (Gauss-Hermite, 7 points; L-BFGS-B, one start, bounds in the code), ignoring other person variation. The lowest BIC wins, with n = P × T.

# Performance

## Performance Measures
Study A: proportion of configurations in which opening improves or worsens adaptation; mean effect; limit. Study B: proportion of data sets in which the generating model is chosen, and the full confusion matrix.

## Handling Monte Carlo Uncertainty
Proportions: 95% Wilson intervals. Limits and their differences: 95% percentile intervals from 2,000 bootstrap samples of configurations.

## Number of Simulation Repetitions per Condition
Study A: 20,000 configurations per version. Study B: 10,000 data sets per model at 60 × 200 and 1,000 at 1 × 200. Set by precision.

## Handling of non-converged repetitions (untitled question in the form)
Study A has no estimation. In Study B, runs that fail to converge stay in with the value reached; their proportion is reported by model.

## Interpretation of Performance Measures
- H1: the lower Wilson limit is at or above 80% for both proportions, in versions 0, 1 and 2.
- H2 and H3: the lower bootstrap limit of the difference is at or above .05, in versions 0, 1 and 2.
- H4: the same rules in version 3.
- H5: the lower Wilson limit is at or above 80% for F1, F2, F5 and F6.
- Anything else counts as not met. If a hypothesis fails, it is reported as failed. No model, range or threshold will be changed to rescue it.

# Other

## Statistical Software and Packages
Python 3 with NumPy and SciPy; model in C (gcc). Exact versions will be reported with the results.

## Planned Computational Environment
Linux on cloud machines (GitHub-hosted runners or cloud sessions), with one process per version in Study A and the replications of Study B split into blocks by seed. Processor and versions will be reported.

## Reproducibility Measures
The code (`limite.py`, `limite.c`, `estudo5.py`, `perfil.c`), the decision script (`analise.py`; H1 to H4 are decided in `limite.py`), the Z3 checks (`prova5.py`), the pilots, including the rejected first version, and their SHA-256 sums are archived with this registration. Seeds: 1,000,000 in Study A; replication numbers from 1,000,000 in Study B.

## Additional Notes for Preregistration
**Already known.** No confirmatory run had been made when this was written.
- A first version of Study A was rejected in an audit: values and commitment pushed the action without tracking whether it worked, which contradicts the therapy. It wrongly suggested that raising all six processes harms adaptation (by more than .01) in 99% of configurations when the event signals danger.
- With 5,000 configurations (seed 0), H1, H2 and H3 held in versions 0, 1 and 2. In version 0 the limit was .06 with low and .19 with high tracking; in the control world, .11 and .37. These hypotheses are therefore expected to hold.
- Version 3 was **not** examined: only checked to run without error on three configurations, with no result shown. H4 is a real test.
- Study B, 100 data sets per model: F1 94%, F2 100%, F5 83%, F6 96% (F5 was read as F1 in 17%). H5 is uncertain because of F5. With one person, F5 was recovered in 15%; the profile is not meant for a single record.

**Limits fixed in advance.** Each process is reduced to one role, and overlap between processes is ignored. In interference, defusion and self-as-context are interchangeable: behavior alone does not tell which one acted. The location of the limit depends on the ranges chosen; only its direction is hypothesized. General distress leaves I and S unchanged only at the same history. Part of the effect of ρ is that acting fails more often; the control world separates it.

**Relation to earlier work.** The six processes follow Hayes, Luoma, Bond, Masuda and Lillis (2006, doi:10.1016/j.brat.2005.06.006). No claim is made that this is the first formal model of them.

**AI use.** An AI assistant (Claude, Anthropic) helped build the models, write and test the code, audit the design and draft this text. The author is responsible for the content.
