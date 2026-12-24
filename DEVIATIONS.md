# Deviations, additions and problems found after registration

The registered analyses are run and reported exactly as registered. What follows is reported beside them.

## Article 3
1. **Artifact in the registered test of ζ (found 23 December 2026, after registration and before the confirmatory results were seen).** The base of the null model is bounded at 4. When a person avoids on every free occasion, or nearly, the alternative model gets around that bound through H, and the test "finds" learning in a record that holds no information about it. `robustness/correction3.py` replaces the null with the exact one. Both answers are reported.
2. **The .05 level of the ζ test is only nominal**, as the registration says. With ζ = 0 and a real risk it rejected in 42% of simulated records; with the sign rule the final answer was "contingent" in 13% (500 records, `robustness/stress3_result.txt`).
3. **Practice looks like consequence.** If avoiding grows by mere repetition (ζ = 0) and the risk is real, the rule answers "contingent" in 81% of records. With weaker practice, 43%. The rule therefore does not show that the avoidance is maintained by that consequence. A comparison with a practice rival is in `robustness/practice3_result.txt`.
4. **The rule describes the recorded period as a whole.** If the risk vanishes halfway, it still answers "contingent" in 77% of records. It assumes constant risks, as registered.

## Article 4
None. Not run.

## Article 5
1. The registration states that version 3 (wide ranges) had not been examined, which was true when it was submitted. On 24 December 2026, after submission, a test of the job scripts ran version 3 with 200 configurations and a test seed (900000), and its output was seen (H1 to H3 met). This is the version that decides H4, so H4 is no longer blind. Nothing was changed because of it, and test runs now skip this version.
2. `robustness/knockout5.py` examines each process on its own in version 0. Exploratory.

## Article 6
None. Not run. The first submission failed on the OSF side while archiving and was undone by OSF; the same draft was submitted again without changes.

## All
`robustness/second_implementation.py` rewrites the models of Articles 4 to 6 in plain Python from the registered equations; the largest difference from the registered code was 1e-9 in the log-likelihood. For Article 3 the second implementation is in `robustness/stress3.py`.
