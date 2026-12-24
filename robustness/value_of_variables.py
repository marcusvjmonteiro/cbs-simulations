"""What each variable is worth, from the pilot files already archived (no new data). For each generating model that contains the variable,
median rise in BIC when the best model WITHOUT that variable replaces the true one. Above 10 is usually called very strong evidence."""
import numpy as np, sys, glob
def rows(f, M): r = np.loadtxt(f, delimiter=','); return r[:, 0].astype(int), r[:, 2:2+M]
S = {'4 network': ('article4/registered/pilots', 8, [[], ['gamma'], ['gamma', 'k'], ['gamma', 'k', 'w', 'gate'], ['gamma', 'k', 'eps', 'gate'], ['gamma', 'k', 'w', 'eps', 'gate'], ['gamma', 'k', 'eps'], ['gamma', 'k', 'w']]),
 '4 rule': ('', 10, [[], ['u'], ['u', 'w'], ['u', 'eps_s'], ['u', 'eps_c'], ['u', 'eps_s', 'eps_c'], ['u', 'eps_v'], ['u', 'w', 'eps_s', 'eps_c', 'eps_v'], ['u', 'lambda'], ['u', 'kappa']]),
 '5 profile': ('', 7, [[], ['single'], ['beta'], ['I'], ['S'], ['I', 'S'], ['I', 'S', 'beta']]),
 '6 weakens': ('', 9, [[], ['s'], ['r'], ['tau_e'], ['tau_x'], ['r', 'tau_e'], ['r', 'tau_x'], ['r', 'tau_r'], ['r', 'tau_e', 'tau_x']])}
S['6 strengthens'] = S['6 weakens']
F = dict(zip(S, sys.argv[1:5])); F['6 strengthens'] = F['6 weakens']
for s, (_, M, X) in S.items():
    raw = np.loadtxt(F[s], delimiter=','); 
    if s[0] == '6': raw = raw[raw[:, 1] % 2 == (s == '6 strengthens')]
    t, B = raw[:, 0].astype(int), raw[:, 2:2+M]; print('\nArticle', s, '| variable: generating model -> median rise in BIC without it (share of data sets with rise > 0)')
    for v in sorted({v for x in X for v in x}):
        out = []
        for m in range(M):
            if v in X[m]:
                wo = [q for q in range(M) if v not in X[q]]; d = B[t == m][:, wo].min(1)-B[t == m][:, m]; out.append(f'{m}: {np.median(d):.0f} ({100*(d > 0).mean():.0f}%)')
        print(f'  {v:8s}', '; '.join(out))
