OSF form: Simulation Studies Preregistration (ADEMP). Each heading below is a field of the form; paste the text under it.

# Metadata

## Title
Avoidance kept by a present risk or left over from the past: can one person's record tell? A simulation study

## Description
When avoiding works, nothing happens, so a diary of successful avoidance looks the same whether the danger is still real or not. This simulation study asks whether adding a few occasions on which the person does not avoid lets one person's record separate avoidance that still lowers a risk (contingent) from avoidance that no longer does (residual). Simulated data only; no participants.

## Contributors
Marcus Vinicius Jordão Monteiro (CESUPA, Belém, Brazil)

## License
CC-By Attribution 4.0 International

## Subject
Social and Behavioral Sciences > Psychology > Quantitative Psychology; Clinical Psychology

## Tags
avoidance; contextual behavioral science; simulation study; ADEMP; single case; selection by consequences

# Aims

## Research Questions or Hypothesis
Statistical task: hypothesis testing (classification of one record as contingent or residual).

Question: does one person's record show whether avoidance still lowers a real risk?

- H1 (confirmatory), 1 person × 200 occasions, f = .10: sensitivity and specificity are both at least 80%.
- H2 (confirmatory), 1 × 200: sensitivity at f = .10 exceeds sensitivity at f = 0 by at least 5 percentage points.

f is the fraction of occasions on which not avoiding is imposed.

# Data-Generating Mechanism

## Specification of Data-Generating Parameters
Parametric, values set by the author, not estimated from real data.

On each occasion the person avoids or not: logit P(avoid) = b + H. The aversive event follows with probability p without avoidance and pe with it. H starts at 0 and decays by exp(−δ) before each increment. After avoiding, H gains ζ·(Z − o), where Z is the learned threat and o = 1 if the event occurred. After not avoiding, Z moves toward o at rate θ. On a fraction f of occasions, chosen at random, not avoiding is imposed; those occasions do not enter the choice likelihood.

## Factors in the Data-Generating Mechanism
1. Truth: contingent or residual. 2. Imposed fraction f. 3. Design (people × occasions).

## Factor Values and Additional Simulation Settings
- Truth: contingent, p in [.3, .8]; residual, p = pe. In both, pe in [.02, .15].
- f: 0, .05, .10, .20, .30.
- Design: 1 × 200 (primary), 1 × 100, 10 × 100, 60 × 50.
- Drawn uniformly for each data set: b in [−.5, .5]; ζ [.4, 1.2]; δ [.02, .15]; θ [.05, .3]; starting threat [.4, .9].
- In every design, including one person, b receives a normal deviation (SD .4) that the analysis ignores. All other parameters, including p and pe, are shared by the people of a data set.

## Factor Level Combinations and Number of Conditions
Fully factorial: 2 × 5 × 4 = 40 conditions.

# Estimands and Targets

## Estimands or Targets of Interest
Primary: whether the contingent contribution G = ζ·(p − pe) is positive (contingent) or zero (residual). Secondary: the value of G.

## Included Methods and Extracted Quantities
- Proposed rule: answer "contingent" if a likelihood-ratio test rejects p = pe, another rejects ζ = 0 (both at .05), and the estimate of G is positive. The tests use the chi-square distribution with 1 degree of freedom. ζ comes from maximum likelihood (L-BFGS-B, starts at ζ = .3 and 1, ζ bounded to [−3, 5]; other bounds in the code). The .05 level of the ζ test is nominal: under ζ = 0 the other learning parameters are not identified, and ζ = 0 is never simulated.
- Descriptive rule, for comparison: answer "contingent" if the event follows fewer than half of the avoidances. Its specificity is expected to be near zero by construction, so it is not a test.
- Extracted: the answer of each rule, the estimate of G, both test decisions, convergence, and whether ζ reached a bound.

# Performance

## Performance Measures
Sensitivity: proportion answered "contingent" when the truth is contingent. Specificity: proportion answered "residual" when the truth is residual. Secondary: mean and median bias of G (estimate minus true value), proportion of ζ estimates at a bound, non-convergence.

## Handling Monte Carlo Uncertainty
Proportions are reported with 95% Wilson intervals; the difference in H2 with a 95% Newcombe interval for independent samples. The Monte Carlo standard error of a proportion, sqrt(p(1 − p)/n), is at most 0.36 percentage points in the one-person designs.

## Number of Simulation Repetitions per Condition
20,000 data sets per condition in the one-person designs and 2,000 in the group designs. The number was set by precision: it makes the Monte Carlo error small against the 80% and 5-point margins.

## Handling of non-converged repetitions (untitled question in the form)
All data sets stay in, with the value reached by the optimizer; the proportion that did not converge is reported. Data sets with no occasion without avoidance count as "residual", because the rule cannot be applied.

## Interpretation of Performance Measures
- H1 is met only if the lower limit of the Wilson interval is at or above 80% for both measures.
- H2 is met only if the lower limit of the Newcombe interval is at or above 5 percentage points.
- If H1 or H2 fails, the result is reported and the study stops. The registered secondary cells are still run and reported. No rule, design or threshold will be changed to rescue it.
- All other cells are descriptive.

# Other

## Statistical Software and Packages
Python 3 with NumPy and SciPy; likelihood in C (gcc). Exact versions will be reported with the results.

## Planned Computational Environment
Linux on cloud machines (GitHub-hosted runners or cloud sessions), with the replications split into blocks by seed. Processor and versions will be reported.

## Reproducibility Measures
The code (`estudo3.py`, `l3.c`), the decision script (`analise.py`), the pilot files for seeds 0–99 (the other pilots can be regenerated from the code and seeds) and their SHA-256 sums are archived with this registration. Seeds: replication numbers from 1,000,000.

## Additional Notes for Preregistration
**Already known.** Pilots used the same generator and estimator. No confirmatory data set (seeds from 1,000,000) had been generated when this was written. Correct answers in 1 × 200:

| Seeds (data sets per cell) | Sensitivity, f = 0 | Sensitivity, f = .10 | Specificity, f = 0 | Specificity, f = .10 |
|---|---|---|---|---|
| 0–99 (100) | 78% | 97% | 98% | 99% |
| 50,000–50,099 (100) | 76% | 93% | 95% | 97% |
| 700,000–700,399 (400, sensitivity only noted) | 73.5% | 95.5% | — | — |

In 1 × 100, sensitivity was 70% to 83%. In the group designs both were 95% or more at every f. G was overestimated with one person, partly because ζ reached a bound in 17% to 26% of contingent data sets at f = 0 and f = .10 (1 × 200). H1 and H2 are therefore expected to hold. The gain in H2 is close to mechanical: at f = 0 the median record has about 6 occasions without avoidance, too few to compare the two risks. The study measures how large the gain is and how few imposed occasions are enough.

**Limits fixed in advance.** Events are recorded without error, risks are constant, and imposed occasions are random. Not avoiding a real danger has a cost; the study says nothing about when imposing it is safe or ethical.

**AI use.** An AI assistant (Claude, Anthropic) helped build the model, write and test the code, audit the design and draft this text. The author is responsible for the content.
