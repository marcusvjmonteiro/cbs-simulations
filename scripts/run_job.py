"""Runs one job of the plan with the registered code, untouched. usage: python scripts/run_job.py ARTICLE STUDY START N OUTDIR
Refuses to run if any registered file differs from the archive on OSF."""
import os, pathlib, shutil, subprocess, sys
from plan import PLAN
from check import check
a, study, start, n, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), pathlib.Path(sys.argv[5]).resolve()
src = pathlib.Path(__file__).resolve().parents[1]/f'article{a}'/'registered'
check(src); out.mkdir(parents=True, exist_ok=True); w = out/f'work_{study}_{start}'; shutil.rmtree(w, ignore_errors=True); w.mkdir()
for f in src.iterdir():
    if f.is_file(): shutil.copy(f, w)
cc = lambda c, so, *fl: subprocess.run(['gcc', '-O3', *fl, '-shared', '-fPIC', c, '-o', so, '-lm'], cwd=w, check=True)
{3: lambda: cc('l3.c', 'l3.so'), 4: lambda: cc('l4.c', 'l4.so', '-ffast-math'), 5: lambda: (cc('perfil.c', 'perfil.so', '-ffast-math'), cc('limite.c', 'limite.so', '-ffast-math')), 6: lambda: cc('ll.c', 'll.so')}[a]()
cmd = next(p[1] for p in PLAN[a] if p[0] == study).split(); cores = str(os.cpu_count())
if study.startswith('limite'):
    r = subprocess.run([sys.executable, 'limite.py', str(n), str(start), cmd[1]], cwd=w, check=True, capture_output=True, text=True); (out/f'{study}_s{start}.txt').write_text(r.stdout)
else:
    subprocess.run([sys.executable, *cmd, str(n), str(start), cores], cwd=w, check=True)
    for f in w.glob('res*.csv'): shutil.move(f, out/f.name)
shutil.rmtree(w)
