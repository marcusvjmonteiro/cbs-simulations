"""Article 3, sensitivity analysis (NOT registered; reported beside the registered result, never instead of it).
Problem: in the registered zeta test the null model is fitted with the base bounded at 4. When a person avoids on (almost) every free
occasion, the alternative gets around the bound through H and the test 'finds' learning in a record that carries no information on it.
Here the null is exact (a constant chance of avoiding). Only records whose null base falls beyond the bound can change; they are refitted.
usage, inside article3/registered after building l3.so: python3 ../../robustness/correction3.py res3_1x200_s1000000.csv CORES   (1-person designs)"""
import sys, numpy as np, functools, os
from multiprocessing import Pool
sys.path.insert(0, os.getcwd())
import estudo3 as e
from scipy.optimize import minimize
C1 = 3.841458820694124
def fix(a, T):
    live, f, k, old = a; R = np.random.default_rng([live, int(100*f), k, 1, T]); U = R.uniform
    pe = U(.02, .15); p = U(.3, .8) if live else pe; th = np.array([U(-.5, .5), U(.4, 1.2), U(.02, .15), U(.05, .3), U(.4, .9)])
    F = (R.random(T) < f).astype(np.int8); Y = np.zeros(T, np.int8); O = np.zeros(T, np.int8); bi = R.normal(0, .4, 1); u1, u2 = R.random(T), R.random(T); pp = np.array([p, pe])
    D = [e.pt(z) for z in (F, Y, O, bi, u1, u2, pp)]; e.lib.l3(e.pt(th), 1, T, *D, 1)
    y = Y[F == 0]; n, s = len(y), int(y.sum())
    if not old or 1/(1+np.exp(-4)) >= s/n >= 1/(1+np.exp(4)): return old, 0, s == n   # bound not active, or answer already "residual"
    g = lambda z: -e.lib.l3(e.pt(np.array([z[0], z[1], np.exp(z[2]), e.lo(z[3]), e.lo(z[4])])), 1, T, *D, 0)
    o = min((minimize(g, [0, q, -2.5, -1.5, .5], method='L-BFGS-B', bounds=[(-4, 4), (-3, 5), (-6, 1), (-5, 5), (-5, 5)]) for q in (.3, 1.)), key=lambda r: r.fun)
    null = -sum(c*np.log(c/n) for c in (s, n-s) if c)
    return int(2*(null-o.fun) > C1), 1, s == n
if __name__ == '__main__':
    fn, W = sys.argv[1], int(sys.argv[2]); T = int(fn.split('x')[1].split('_')[0]); assert '_1x' in fn
    r = np.loadtxt(fn, delimiter=','); J = [(int(x[0]), float(x[1]), int(x[2]), int(x[3])) for x in r]
    with Pool(W) as q: out = np.array(q.map(functools.partial(fix, T=T), J, chunksize=200))
    from math import sqrt
    def wil(k, n, z=1.959963984540054): p = k/n; d = 1+z*z/n; c = (p+z*z/2/n)/d; h = z*sqrt(p*(1-p)/n+z*z/4/n/n)/d; return p, c-h, c+h
    C = {}
    print('truth f | registered correct | corrected correct [95% Wilson] | records with avoidance on every free occasion')
    for f in np.unique(r[:, 1]):
        for L in (1, 0):
            m = (r[:, 0] == L) & (r[:, 1] == f); n = m.sum(); C[L, f] = wil(int((out[m, 0] == L).sum()), n)
            print('contingent' if L else 'residual  ', f, '| %.4f | %.4f [%.4f, %.4f] | %.4f' % ((r[m, 3] == L).mean(), *C[L, f], out[m, 2].mean()))
    a, b = C[1, .1], C[1, 0.]; low = a[0]-b[0]-sqrt((a[0]-a[1])**2+(b[2]-b[0])**2)
    print('registered rules applied to the corrected answers: H1', 'met' if a[1] >= .8 and C[0, .1][1] >= .8 else 'NOT met', '| H2 difference %.4f, lower limit %.4f' % (a[0]-b[0], low), 'met' if low >= .05 else 'NOT met')
