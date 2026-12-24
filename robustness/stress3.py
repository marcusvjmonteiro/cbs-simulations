"""Article 3: independent check and stress tests. EXPLORATORY, not registered. Never uses seeds >= 1,000,000.
Second implementation written from the registered equations (numba), not from l3.c. The null model of the zeta test
is exact here; in the registered code its base is bounded at 4 (see DEVIATIONS.md).
usage: python3 stress3.py N_PER_CELL"""
import numpy as np, sys
from numba import njit
from scipy.optimize import minimize
from scipy.stats import chi2
C1 = chi2.ppf(.95, 1)

@njit(cache=True)
def simulate(T, f, b, z, d, th, Z0, p, pe, w, r, flip, drift, picky, u):
    # w: constant gain per avoidance (practice); r: gain per avoidance scaled by arousal on that day (context, not consequence)
    # flip: chance that an occurrence is recorded wrong; drift=1: the risk vanishes halfway; picky=1: imposed only when threat is low
    y = np.zeros(T, np.int64); o = np.zeros(T, np.int64); F = np.zeros(T, np.int64); rec = np.zeros(T, np.int64); H = 0.; Z = Z0
    for t in range(T):
        F[t] = u[t, 0] < (f if not picky else (min(1., 2*f) if Z < Z0 else 0.))
        y[t] = 0 if F[t] else int(u[t, 1] < 1/(1+np.exp(-(b+H+r*(u[t, 4]-.5)))))
        pp = pe if (drift and t >= T//2) else p
        o[t] = int(u[t, 2] < (pe if y[t] else pp)); rec[t] = 1-o[t] if u[t, 3] < flip else o[t]
        H *= np.exp(-d)
        if y[t]: H += z*(Z-o[t]) + w
        else: Z += th*(o[t]-Z)
    return y, rec, F

@njit(cache=True)
def nll(b, z, ld, lth, lZ, y, o, F):
    d = np.exp(-np.exp(ld)); th = 1/(1+np.exp(-lth)); Z = 1/(1+np.exp(-lZ)); H = 0.; L = 0.
    for t in range(len(y)):
        x = b+H
        if not F[t]: L += np.log1p(np.exp(-x if y[t] else x))
        H *= d
        if y[t]: H += z*(Z-o[t])
        else: Z += th*(o[t]-Z)
    return L

def ll2(k, n): return 0. if k in (0, n) else k*np.log(k/n)+(n-k)*np.log(1-k/n)
BD = [(-4, 4), (-3, 5), (-6, 1), (-5, 5), (-5, 5)]
def rule(y, o, F):
    n1 = y.sum(); n0 = len(y)-n1
    if n0 == 0: return 0, 0, 0
    k1, k0 = o[y == 1].sum(), o[y == 0].sum()
    lp = 2*(ll2(k1, n1)+ll2(k0, n0)-ll2(k1+k0, len(y))) if n1 else 0.
    g = lambda v: nll(*v, y, o, F)
    best = min((minimize(g, [b0, s, -2.5, -1.5, .5], method='L-BFGS-B', bounds=BD) for b0 in (0., 1.5) for s in (.3, 1.)), key=lambda r: r.fun)
    free = F == 0; F0 = -ll2(y[free].sum(), free.sum())  # exact null (constant chance of avoiding): no bound on b
    lz = 2*(F0-best.fun); risk = lp > C1; learn = lz > C1
    return int(risk and learn and best.x[1]*(k0/n0-(k1/n1 if n1 else 0)) > 0), int(risk), int(learn)

BASE = dict(f=.1, w=0., r=0., flip=0., drift=0, picky=0)
CELLS = [ # name, live?, changes
 ('A registered model, f=0', 1, dict(f=0.)), ('A registered model, f=.10', 1, {}), ('A registered model, f=0', 0, dict(f=0.)), ('A registered model, f=.10', 0, {}),
 ('B small risk reduction, p-pe=.10', 1, dict(dp=.10)), ('B small risk reduction, p-pe=.20', 1, dict(dp=.20)),
 ('C record error 5%', 1, dict(flip=.05)), ('C record error 5%', 0, dict(flip=.05)), ('C record error 15%', 1, dict(flip=.15)), ('C record error 15%', 0, dict(flip=.15)),
 ('D risk vanishes halfway', 1, dict(drift=1)),
 ('E imposed only when threat is low', 1, dict(picky=1)), ('E imposed only when threat is low', 0, dict(picky=1)),
 ('F zeta=0: risk real, avoidance not learned', 1, dict(z=0.)),
 ('F zeta=0, driven by daily context', 1, dict(z=0., r=4.)),
 ('F zeta=0, driven by practice only', 1, dict(z=0., w=.25)),
 ('F2 zeta=0, weaker practice', 1, dict(z=0., w=.08)), ('F2 zeta=0, practice, no risk', 0, dict(z=0., w=.25)),
 ('G no decay', 1, dict(d=0.)), ('G threat never updates', 1, dict(th=0.)), ('G threat never updates', 0, dict(th=0.)), ('G avoidance fully effective, pe=0', 1, dict(pe=0.)),
 ('H strong daily context added', 1, dict(r=4.)), ('H strong daily context added', 0, dict(r=4.)),
]
if __name__ == '__main__':
    N = int(sys.argv[1]); T = 200; print(f'1 x {T}, {N} data sets per cell; share answered "contingent" | share finding a risk difference | share finding zeta')
    for ci, (nm, live, ch) in enumerate(CELLS):
        q = {**BASE, **ch}; res = []
        for k in range(N):
            R = np.random.default_rng([3003, ci, k]); U = R.uniform; pe = q.get('pe', U(.02, .15)); p = (pe+q['dp'] if 'dp' in q else U(.3, .8)) if live else pe
            a = simulate(T, q['f'], U(-.5, .5)+R.normal(0, .4), q.get('z', U(.4, 1.2)), q.get('d', U(.02, .15)), q.get('th', U(.05, .3)), U(.4, .9), p, pe, q['w'], q['r'], q['flip'], q['drift'], q['picky'], R.random((T, 5)))
            res.append(rule(*a))
        m = 100*np.mean(res, 0); print(f'{nm:45s} | truth: {"risk real" if live else "no risk  "} | {m[0]:5.1f}% | {m[1]:5.1f}% | {m[2]:5.1f}%', flush=True)
