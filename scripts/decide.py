"""Joins the jobs, checks that nothing is missing or repeated, and applies the registered decision script. usage: python scripts/decide.py ARTICLE MODE INDIR OUTDIR"""
import gzip, pathlib, platform, re, subprocess, sys
import numpy, scipy
from plan import PLAN, SEED, rows, total
from check import check
a, mode, ind, out = int(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3]), pathlib.Path(sys.argv[4]); out.mkdir(parents=True, exist_ok=True); root = pathlib.Path(__file__).resolve().parents[1]
check(root/f'article{a}'/'registered'); S = SEED[mode]; rep = [f'Article {a} | {mode} | Python {platform.python_version()} numpy {numpy.__version__} scipy {scipy.__version__} | {platform.platform()}', subprocess.run(['gcc', '--version'], capture_output=True, text=True).stdout.splitlines()[0]]
for study, *_ in PLAN[a]:
    if mode == 'test' and study == 'limite3': continue
    rep.append(f'\n===== {study} ====='); n = total(a, study, mode)
    if study.startswith('limite'): rep.append(next(ind.rglob(f'{study}_s{S}.txt')).read_text()); continue
    pre = {3: 'res3_', 4: 'res4_', 5: 'res5_', 6: 'res_'}[a]+study+'_s'; L = [l for f in ind.rglob(pre+'*.csv') if re.fullmatch(re.escape(pre)+r'\d+\.csv', f.name) for l in f.read_text().splitlines()]
    k = 3 if a == 3 else 2; key = [tuple(l.split(',')[:k]) for l in L]; seeds = {int(x[-1]) for x in key}; exp = n*rows(a, study)
    if len(key) != exp or len(set(key)) != exp or seeds != set(range(S, S+n)): sys.exit(f'STOP {study}: {len(key)} rows, {len(set(key))} unique, {exp} expected')
    order = sorted(range(len(L)), key=lambda i: (int(key[i][-1]), key[i])); f = out/f'{pre}{S}.csv'; f.write_text('\n'.join(L[i] for i in order)+'\n')
    arg = {3: '3', 4: '4'+study.split('_')[0], 5: '5', 6: '6'}[a]
    primary = study in ('1x200',) if a == 3 else '60x200' in study
    r = subprocess.run([sys.executable, str(root/f'article{a}/registered/analise.py'), arg, f.name], cwd=out, capture_output=True, text=True)
    rep.append(f'{exp} rows, none missing, none repeated. '+('PRIMARY DESIGN: the H lines below are the registered decision.' if primary else 'Secondary design: descriptive; ignore the H lines below.')); rep.append(r.stdout if r.returncode == 0 else 'decision script failed:\n'+r.stderr)
    if r.returncode and mode == 'confirmatory': print('\n'.join(rep)); sys.exit(1)
    with gzip.open(str(f)+'.gz', 'wb') as g: g.write(f.read_bytes())
    f.unlink()
(out/'DECISION.txt').write_text('\n'.join(rep)+'\n'); print('\n'.join(rep))
