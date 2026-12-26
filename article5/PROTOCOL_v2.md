OSF form: Simulation Studies Preregistration (ADEMP). Each heading below is a field of the form.

# Metadata

## Title
Is psychological flexibility one number or a profile that depends on context? A simulation study with six processes

## Description
In Acceptance and Commitment Therapy, psychological flexibility is established through six processes. Here it is an outcome of those processes, not one more variable. Six processes enter a formal model of choice as inputs, and flexibility is measured in the resulting behavior as a profile of two measures: how much difficult private events interfere with a chosen action, and how much that action follows its consequences. The study asks whether the value of interference changes sign with context, how much is lost when the profile is reduced to one fixed weighted sum, and whether simplified forms of the two measures can be told apart in choice records. Simulated data only; no participants.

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
Statistical tasks: Study A, prediction of an outcome across contexts; Study B, model selection.

The profile has two measures. Interference (I) is the drop in the log-odds of the chosen action when the difficult private event is present, at the same history. Sensitivity (S) is how much those log-odds follow whether the action currently works. ρ is the probability that acting fails when the event is present in a period when it would otherwise work. A context is a value of ρ and a share of periods in which acting works (1/4, 2/4 or 3/4).

Study A (confirmatory). I and S are measured in a reference context (ρ = 0, share 2/4) and predict adaptation in 15 test contexts. One of the 15 has the settings of the reference, with new random numbers. Coefficients are standardized, from a linear regression of adaptation on I and S in each context.
- H1 (check of the model). The coefficient of S is at least +.05 in all 15 contexts.
- H2. The coefficient of I is at most −.05 where the event signals no failure and acting works half of the time or more (ρ = 0, shares 2/4 and 3/4), and at least +.05 where the event signals failure in half of the cases or more (ρ = .5, .75 and 1, all shares).
- H3. Averaged over the 15 contexts, the profile explains at least .05 more variance (R²) than the best single number, here a weighted sum of I and S with the same weights in every context. The profile contains this rival as a special case, so the difference cannot be negative; the question is whether it reaches .05.
- H4. H1, H2 and H3 also hold with wide parameter ranges.

Study B (confirmatory). 60 people × 200 occasions.
- H5. Each of eight models, all combinations of I, S and general distress, is recovered in at least 80% of data sets.
- H6. I is wrongly credited in at most 5% of data sets for each model without I, and S in at most 5% for each model without S.

These are properties of a model. They are not evidence about people or about therapy.

# Data-Generating Mechanism

## Specification of Data-Generating Parameters
Parametric, values set by the author, not estimated from real data.

**Study A.** One simulated person, 400 occasions. A difficult private event is present (c = 1) on half of the occasions, at random. The person takes the action, declared beforehand, or moves away. Log-odds of the action:

x(c) = b + W + H(c) − c·[f·(1 − defusion) + a·(1 − self-as-context) + A]

f is the derived function of the event and a its self-evaluative part. The occasions form blocks of 25. The action works in 1, 2 or 3 of every 4 blocks: the first of each four, the first and third, or the first three. When the event is present, acting fails with probability ρ even in a working block. After each occasion H, W and A decay by exp(−δ); then:
- after acting, H(c) gains ±e·present·(1 + values) and W gains ±w·commitment, + if it worked and − if not;
- after moving away with the event present, A gains z·(1 − acceptance), the relief of escape.

Occasions 1 to 50 are not counted, so the working share of the counted blocks is 3/14, 7/14 and 10/14. I is the mean of x(0) − x(1). S is the mean of [x(0) + x(1)]/2 over the last 10 occasions of blocks that work, minus the same mean over blocks that do not. Adaptation is the mean probability of the response that fits the occasion: acting if it would work, moving away if not. All three are computed from the model's log-odds, not estimated from sampled choices. The reference context and the 15 test contexts use different random numbers; the 15 share theirs.

**Study B.** 60 people. x = b − I·c − β·D + H. After acting, H gains +e if it works and −e if not; each block of 20 occasions works or not at random, with equal chance, for each person. H decays by exp(−δ). D is general distress, standard normal, drawn on each occasion and recorded; the event is present when .75·D + sqrt(1 − .75²)·noise is above zero. S is represented by e.

## Factors in the Data-Generating Mechanism
Study A: ρ (5 values), share of working blocks (3), parameter ranges (main, wide). Study B: generating model (8), design (2).

## Factor Values and Additional Simulation Settings
Study A. ρ: 0, .25, .5, .75, 1. Share: 1/4, 2/4, 3/4. Each of the six processes is drawn uniformly from 0 to 1, independently. Drawn uniformly for each configuration (wide ranges in brackets): b −1 to 1 [−2 to 2]; f .3 to 2 [.1 to 4]; a .3 to 1.5 [.1 to 3]; z .1 to .6 [.05 to 1.2]; e .2 to .8 [.1 to 1.6]; δ .05 to .2 [.02 to .4]; w .02 to .15 [0 to .3].

Study B. Models: none; I; S; I and S; and the same four with general distress. Drawn uniformly for each data set: b −.5 to .8; δ .02 to .1; I .5 to 1.5; e .4 to 1; β .4 to 1. People differ by normal deviations: b (SD .4), I (.3), log e (.3), log β (.3), each when present.

## Factor Level Combinations and Number of Conditions
Study A: 5 × 3 = 15 contexts in each of two sets of ranges. Study B: 8 conditions at 60 × 200 and the same 8 at 1 × 200 (descriptive).

# Estimands and Targets

## Estimands or Targets of Interest
Study A: standardized coefficients of I and S and explained variance, by context. Study B: the identity of the generating model.

That defusion, acceptance and self-as-context lower I follows from the equations and is not a finding. The correlation of each process with I and S is reported as a description of the model.

## Included Methods and Extracted Quantities
Study A: ordinary least squares in each context. The best single number is found over 180 directions of (I, S), 1 degree apart; its slope and sign are free in each context, which favors it. Study B: all eight models fitted by maximum likelihood with a normal person intercept (Gauss-Hermite, 7 points; L-BFGS-B, two starts, bounds in the code), ignoring other person variation. The decay δ is a parameter only in models with S. The lowest BIC wins, with n = P × T.

# Performance

## Performance Measures
Study A: coefficients, R² and their difference. Study B: proportion of data sets in which the generating model is chosen, false credit of I and of S, and the full confusion matrix.

## Handling Monte Carlo Uncertainty
Study A: 95% percentile intervals from 2,000 bootstrap samples of configurations; the best single number is searched again in each sample. Study B: 95% Wilson intervals.

## Number of Simulation Repetitions per Condition
Study A: 20,000 configurations for each set of ranges. Study B: 10,000 data sets per model at 60 × 200 and 1,000 at 1 × 200. Set by precision.

## Handling of non-converged repetitions (untitled question in the form)
Study A has no iterative estimation. In Study B, runs that fail to converge stay in with the value reached; their proportion is reported by model.

## Interpretation of Performance Measures
- H1 and H2: the bootstrap limit nearest zero is at or beyond the stated value in every context listed.
- H3: the lower bootstrap limit of the difference is at or above .05.
- H4: the three rules above, with the wide ranges.
- H5: the lower Wilson limit is at or above 80% for all eight models.
- H6: the upper Wilson limit is at or below 5% for every model listed.
- H1 to H3 are not independent: if S always helps and I changes sign, some gap in H3 follows.
- Contexts in Study A not listed in H2 are descriptive for I.
- Anything else counts as not met. If a hypothesis fails, it is reported as failed. No model, range or threshold will be changed to rescue it.

# Other

## Statistical Software and Packages
Python 3 with NumPy and SciPy; model in C (gcc). Exact versions will be reported with the results.

## Planned Computational Environment
Linux on cloud machines (GitHub-hosted runners or cloud sessions). Processor and versions will be reported.

## Reproducibility Measures
The code (`flex.py`, `flex.c`, `estudo5.py`, `perfil.c`), the decision script of Study B (`analise.py`; Study A is decided in `flex.py`) and their SHA-256 sums are archived with this registration and at github.com/marcusvjmonteiro/cbs-simulations. Seeds: 1,000,000 in Study A; replication numbers from 1,000,000 in Study B.

## Additional Notes for Preregistration
**This study replaces osf.io/cj9zn, which was stopped before any confirmatory run.** That study asked when opening up to private events stops helping. Its control condition halved the failures exactly where opening acts; with equal failures the result was the same whether or not the event signaled them, so two of its hypotheses tested nothing. Its Study B also dropped a model whenever its likelihood overflowed. The question, hypotheses and analysis here are new.

**Already known.** No confirmatory run had been made when this was written.
- Exploration with 4,000 configurations (seed 810,000) led to H1 to H3. The limits of .05 were set after seeing it.
- A check of the final code with 5,000 configurations (seed 820,000, main ranges): H1 to H3 met. Coefficient of S from .16 to .84. Coefficient of I −.18 and −.24 in the two favorable contexts, and from .37 to .69 in the nine unfavorable ones. Mean R² .498 for the profile and .353 for the best single number, a difference of .145.
- H1 is close to circular. With ρ = 0 and share 2/4, adaptation is nearly the same contrast as S, on the probability scale (r = .84 within the same run). It checks that the model behaves, no more.
- The sign of I is mostly set by the payoffs. In all nine unfavorable contexts acting works on at most 37.5% of the occasions with the event. With learning removed (e = z = w = 0), the coefficient of I is still positive in all nine and −.36 at ρ = 0, share 3/4. Learning is needed only for the negative sign at ρ = 0, share 2/4 (.02 without it, −.20 with it). H2 therefore says that interference is not harmful in itself, whatever the learning; it does not say that learning causes this.
- H1 to H3 are therefore expected to hold. With the wide ranges (H4) this code had not been run, not even in tests. The same ranges were seen once with the earlier model and other outcomes (200 configurations), so H4 is blind for this model but not a surprise test of the ranges.
- Study B, 200 data sets per model (seeds from 800,000): recovery from 99% to 100%; false credit at most 1 in 200; no overflow. H5 and H6 are expected to hold.

**Limits fixed in advance.** Study B tests simplified measures: a constant I and a learning step e, with one shared history and no escape or commitment. It does not show that I and S as measured in Study A can be recovered from choices. Each process is reduced to one role, and overlap between processes is ignored. Behavior alone does not tell which process lowered interference. Acting that persists for the sake of a value when it does not work counts here as error; a theory that prizes such persistence would need another outcome. The size of the effects depends on the ranges chosen. The regression is linear.

**Relation to earlier work.** The six processes follow Hayes, Luoma, Bond, Masuda and Lillis (2006, doi:10.1016/j.brat.2005.06.006). That flexibility depends on context is an old idea (Kashdan & Rottenberg, 2010, doi:10.1016/j.cpr.2010.03.001); it is not claimed as new here. No claim is made that this is the first formal model of the six processes.

**AI use.** An AI assistant (Claude, Anthropic) helped build the models, write and test the code, audit the design and draft this text. The author is responsible for the content.
