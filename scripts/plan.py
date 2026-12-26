"""Splits a registered article into jobs. usage: python scripts/plan.py ARTICLE test|pilot|confirmatory  -> prints a JSON matrix for GitHub Actions."""
import json, sys
# study, script args before the seeds, datasets per generating model, replications per job
PLAN = {
 3: [('1x200', 'estudo3.py 1 200', 20000, 10000), ('1x100', 'estudo3.py 1 100', 20000, 20000), ('10x100', 'estudo3.py 10 100', 2000, 2000), ('60x50', 'estudo3.py 60 50', 2000, 2000)],
 4: [('rede_120x200', 'estudo4.py rede 120 200', 10000, 100), ('regra_60x200', 'estudo4.py regra 60 200', 10000, 200), ('rede_30x200', 'estudo4.py rede 30 200', 1000, 250),
     ('regra_30x200', 'estudo4.py regra 30 200', 1000, 250), ('rede_60x100', 'estudo4.py rede 60 100', 1000, 250), ('regra_60x100', 'estudo4.py regra 60 100', 1000, 250), ('rede_60x200', 'estudo4.py rede 60 200', 1000, 200)],
 5: [('60x200', 'estudo5.py perfil 60 200', 10000, 1000), ('1x200', 'estudo5.py perfil 1 200', 1000, 1000)] + [(f'flex{v}', f'flex.py {v}', 20000, 20000) for v in range(2)],
 6: [('120x200', 'estudo.py 120 200', 10000, 250), ('60x200', 'estudo.py 60 200', 10000, 250), ('100x100', 'estudo.py 100 100', 10000, 250), ('60x50', 'estudo.py 60 50', 10000, 1000), ('1x200', 'estudo.py 1 200', 10000, 2000)],
}
PRIMARY = {3: ('1x200',), 4: ('rede_120x200', 'regra_60x200'), 5: ('60x200',), 6: ('120x200',)}  # designs that decide the hypotheses
DIR = {3: 'registered', 4: 'v2', 5: 'v2', 6: 'v2'}  # the version that runs; 'registered' of 4, 5 and 6 was replaced before any confirmatory run
MODELS = {3: 10, 5: 8, 6: 9}  # rows per replication; article 4: 8 (rede) or 10 (regra)
SEED = {'confirmatory': 1_000_000, 'test': 900_000, 'pilot': 800_000}
PILOT = 200  # replications per model in the primary design
def rows(a, study): return (8 if study.startswith('rede') else 10) if a == 4 else MODELS[a]
def total(a, study, mode):
    n = next(p[2] for p in PLAN[a] if p[0] == study); return n if mode == 'confirmatory' else PILOT if mode == 'pilot' else (200 if study.startswith('flex') else 4)
def jobs(a, mode):
    out = []
    for study, cmd, n, step in PLAN[a]:
        if mode == 'pilot' and study not in PRIMARY[a]: continue
        if mode == 'test' and study == 'flex1': continue   # wide ranges, decides H4 of Article 5: kept unseen until the confirmatory run
        n = total(a, study, mode); step = min(step, n) if mode == 'confirmatory' else 20 if mode == 'pilot' else (n if study.startswith('flex') else 2)
        out += [dict(study=study, start=SEED[mode]+s, n=min(step, n-s)) for s in range(0, n, step)]
    return out
if __name__ == '__main__': print(json.dumps({'include': jobs(int(sys.argv[1]), sys.argv[2])}))
