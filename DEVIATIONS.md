# Deviations, additions and problems found after registration

The registered analyses are run and reported exactly as registered. What follows is reported beside them.

## Article 3
1. **Artifact in the registered test of ζ (found 23 December 2026, after registration and before the confirmatory results were seen).** The base of the null model is bounded at 4. When a person avoids on every free occasion, or nearly, the alternative model gets around that bound through H, and the test "finds" learning in a record that holds no information about it. `robustness/correction3.py` replaces the null with the exact one. Both answers are reported.
2. **The .05 level of the ζ test is only nominal**, as the registration says. With ζ = 0 and a real risk it rejected in 42% of simulated records; with the sign rule the final answer was "contingent" in 13% (500 records, `robustness/stress3_result.txt`).
3. **Practice looks like consequence.** If avoiding grows by mere repetition (ζ = 0) and the risk is real, the rule answers "contingent" in 81% of records. With weaker practice, 43%. The rule therefore does not show that the avoidance is maintained by that consequence. A comparison with a practice rival is in `robustness/practice3_result.txt`.
4. **The rule describes the recorded period as a whole.** If the risk vanishes halfway, it still answers "contingent" in 77% of records. It assumes constant risks, as registered.

## Article 4
Registered on 23 December 2026 (osf.io/uk9ya) and changed before any confirmatory run, after an internal audit (AI agents) that read only the protocol and code.
1. **Passage of time read as practice.** If adherence only drifts with time, the registered analysis chose "practice" in 96% of 24 test data sets (never a programmed consequence). Version 2 gives every fitted model a time trend and puts a trend in half of the data sets.
2. **Primary design of the network raised from 60 to 120 people** after a pilot recovered N5 in only 76% to 81% of data sets with 60. The 80% limit was not changed.
3. **False credit counted more strictly** in the network: choosing N6 now counts for N0, N1, N2, N3 and N7.

## Article 5
**Stopped on 26 December 2026, before any confirmatory run.** The control world of H3 halves the failures exactly where opening acts. With equal failures, the limits are the same whether or not the event signals them (.186 and .183 in version 0). H3 and H4 test nothing. The code of Study B also dropped a model whenever its likelihood overflowed (1.9% of the pilot). The registration says that a first version "wrongly" suggested that raising all six processes does harm; in the registered version it still does at rho = 1, in 74% to 100% of configurations.
1. The registration states that version 3 (wide ranges) had not been examined, which was true when it was submitted. On 24 December 2026, after submission, a test of the job scripts ran version 3 with 200 configurations and a test seed (900000), and its output was seen (H1 to H3 met). This is the version that decides H4, so H4 is no longer blind. Nothing was changed because of it, and test runs now skip this version.
2. `robustness/knockout5.py` examines each process on its own in version 0. Exploratory.
3. The question was replaced by a new one, with its own protocol (`article5/PROTOCOL_v2.md`) and its own registration.

## Article 6
Changed before any confirmatory run, after the same audit.
1. **A cue that only pushes the response was read as perspective** in 75% of 40 test data sets. Version 2 gives every fitted model a direct effect of the cue on the response and puts one in half of the data sets. A new hypothesis limits false perspective.
2. The first submission failed on the OSF side while archiving and was undone by OSF; the same draft was submitted again without changes.
3. **A cue that weakens every learned weight alike was read as perspective** in 23 of 24 data sets (second audit, 26 December 2026). Every fitted model now also has general effects of the cue at the consequence and at the choice.
4. **Primary design raised from 60 to 120 people** after a pilot recovered M4 in 78% and M5 in 80% with 60. The limits were not changed.

## All
`robustness/second_implementation.py` rewrites the models of Articles 4 to 6 in plain Python from the registered equations; the largest difference from the registered code was 1e-9 in the log-likelihood. For Article 3 the second implementation is in `robustness/stress3.py`.
