"""Article 5, EXPLORATORY: what each of the six processes does on its own (version 0 of the registered model; seeds far from the confirmatory ones;
the wide-range version 3 is not touched). Run inside article5/registered after building limite.so. usage: python3 ../../robustness/knockout5.py N"""
import numpy as np, ctypes, sys, os
l = ctypes.CDLL(os.path.abspath('limite.so')); pt = lambda a: a.ctypes.data_as(ctypes.c_void_p); N = int(sys.argv[1]); T = 300
nm = ['defusion', 'acceptance', 'self-as-context', 'present moment', 'values', 'commitment']; o = np.zeros(2); rh = (0., .25, .5, 1.)
D = np.zeros((2, 6, len(rh), N, 2))
for i in range(N):
    R = np.random.default_rng([5005, i]); U = R.uniform
    p = np.array([U(-1, 1), U(.3, 2), U(.3, 1.5), U(.1, .6), U(.2, .8), U(.05, .2), U(.02, .15), 0, 0, 0]); a = U(.05, .35, 6); h = U(.65, .95, 6); u = R.random((T, 4))
    def run(x): l.limite(pt(p), pt(np.ascontiguousarray(x)), T, pt(u), pt(o)); return o.copy()
    for j, r in enumerate(rh):
        p[7] = r; lo, hi = run(a), run(h)
        for q in range(6):
            x = a.copy(); x[q] = h[q]; D[0, q, j, i] = run(x)-lo      # added alone
            x = h.copy(); x[q] = a[q]; D[1, q, j, i] = hi-run(x)      # removed from the full set
print('change in adaptation (percentage points) and share of configurations where it helps; rho = chance that acting fails when the event is present')
for k, t in enumerate(('raised ALONE, other five low', 'its own part when the other five are HIGH')):
    print('\n'+t+'\n'+' '*17+' | '.join(f'rho {r:<4}        ' for r in rh)+' | change in interference I at rho 0')
    for q in range(6): print(f'{nm[q]:16s}', ' | '.join(f'{100*D[k, q, j, :, 1].mean():+5.2f} ({100*(D[k, q, j, :, 1] > 0).mean():3.0f}%)' for j in range(len(rh))), f'| {D[k, q, 0, :, 0].mean():+.2f}')
