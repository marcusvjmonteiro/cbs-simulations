# Formal models of contextual behavioral science constructs: registered simulations

Code and results of four registered simulation studies. Simulated data only; no participants.

| Folder | Question | Registration | Status |
|---|---|---|---|
| `article3` | Can one person's record tell avoidance that still lowers a risk from avoidance that no longer does? | https://osf.io/yxsb8 | Run on 24 December 2026: H1 and H2 met |
| `article4` | When is a derived function, or following a rule, an effect of programmed consequences? | https://osf.io/uk9ya | Changed before running; see `DEVIATIONS.md` |
| `article5` | When does opening up to difficult private events help? | https://osf.io/cj9zn | **Stopped**: the design does not test its hypotheses; see `DEVIATIONS.md` |
| `article6` | Does perspective act when a consequence arrives or when a person chooses? | https://osf.io/pk6vh | Changed before running; see `DEVIATIONS.md` |

- `articleN/v2/`: the version that runs, for Articles 4 to 6.
- `articleN/registered/`: the files archived on OSF, untouched. Every run checks their SHA-256 sums and stops if one differs.
- `articleN/REGISTERED_PROTOCOL.md`: the registered text.
- `DEVIATIONS.md`: everything done outside the registrations, and problems found after them.
- `robustness/`: exploratory checks, never a substitute for the registered result.
- `scripts/`, `.github/workflows/`: split a study by seed, run it, join it and apply the registered decision.

## Run
On GitHub: Actions > Run a registered study > choose the article and `test`; then `confirmatory`, typing RUN. Nothing starts on push.

On one machine (Linux, gcc, Python 3.13): `pip install -r requirements.txt`, then
`python scripts/plan.py 4 confirmatory` lists the jobs, `python scripts/run_job.py 4 rede_60x200 1000000 200 out` runs one, and `python scripts/decide.py 4 confirmatory out result` decides after all are done.

License: CC-By 4.0. Author: Marcus Vinicius Jordão Monteiro (CESUPA). An AI assistant (Claude, Anthropic) helped build, test and audit the code; the author is responsible for the content.
