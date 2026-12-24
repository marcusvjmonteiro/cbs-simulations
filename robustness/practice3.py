"""Article 3, EXPLORATORY: does adding practice (constant gain w) as a rival separate 'learned from consequences' from 'mere repetition'?
Compares H += w (practice only) with H += w + zeta*(Z-o) by BIC. usage: python3 practice3.py N"""
import numpy as np, sys, warnings
from numba import njit
from scipy.optimize import minimize
from stress3 import simulate
warnings.simplefilter('ignore')
@njit(cache=True)
def nllw(b, z, ld, lth, lZ, w, y, o, F, P, T):
    d = np.exp(-np.exp(ld)); th = 1/(1+np.exp(-lth)); Z0 = 1/(1+np.exp(-lZ)); L = 0.
    for i in range(P):
        Z = Z0; H = 0.
        for t in range(i*T, i*T+T):
            x = b+H
            if not F[t]: L += np.log1p(np.exp(-x if y[t] else x))
            H *= d
            if y[t]: H += z*(Z-o[t])+w
            else: Z += th*(o[t]-Z)
    return L
N = int(sys.argv[1]); print('share of records in which the consequence term is credited over practice alone (BIC)')
for P in (1, 20):
    for nm, z, w in (('truth: consequence', None, 0.), ('truth: practice', 0., .25), ('truth: both', None, .15)):
        h = []
        for k in range(N):
            R = np.random.default_rng([3004, P, int(100*w), k]); U = R.uniform; pe = U(.02, .15); p = U(.3, .8); T = 200
            par = (U(-.5, .5), U(.4, 1.2) if z is None else 0., U(.02, .15), U(.05, .3), U(.4, .9))
            S = [simulate(T, .1, par[0]+R.normal(0, .4), *par[1:], p, pe, w, 0., 0., 0, 0, R.random((T, 5))) for _ in range(P)]
            y, o, F = [np.concatenate([s[j] for s in S]) for j in range(3)]
            m1 = min((minimize(lambda v: nllw(v[0], 0., v[1], 0., 0., v[2], y, o, F, P, T), [0, -2.5, x], method='L-BFGS-B', bounds=[(-9, 9), (-6, 1), (-3, 3)]).fun for x in (.1, .4)))
            m2 = min((minimize(lambda v: nllw(*v, y, o, F, P, T), [0, a, -2.5, -1.5, .5, c], method='L-BFGS-B', bounds=[(-9, 9), (-3, 5), (-6, 1), (-5, 5), (-5, 5), (-3, 3)]) for a, c in ((.3, .1), (1., 0.))), key=lambda r: r.fun)
            h.append(2*m2.fun+6*np.log((F == 0).sum()) < 2*m1+3*np.log((F == 0).sum()) and m2.x[1] > 0)
        print(f'{P:2d} person(s) x {T} | {nm:20s} | {100*np.mean(h):.1f}%', flush=True)
