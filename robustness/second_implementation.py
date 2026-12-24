"""Second implementation of the models of Articles 4, 5 and 6, written from the registered equations in plain Python, compared with the
registered C code: (1) likelihood of all models on random data and random parameters; (2) for Study A of Article 5, both outcomes.
Test seeds only. usage: python3 second_implementation.py REPO_ROOT"""
import ctypes, math, os, subprocess, sys, tempfile, numpy as np
R0 = os.path.abspath(sys.argv[1]); tmp = tempfile.mkdtemp(); pt = lambda a: a.ctypes.data_as(ctypes.c_void_p); D = ctypes.c_double
def lib(a, c, *fl):
    so = f'{tmp}/{c}.so'; subprocess.run(['gcc', '-O3', *fl, '-shared', '-fPIC', f'{R0}/article{a}/registered/{c}.c', '-o', so, '-lm'], check=True); return ctypes.CDLL(so)
sig = lambda x: 1/(1+math.exp(-x)); i8 = lambda x: np.asarray(x).astype(np.int8)
def gh(n): x, w = np.polynomial.hermite.hermgauss(n); return x*math.sqrt(2), w/math.sqrt(math.pi)   # normal nodes, computed, not copied
x7, w7 = gh(7); x5, w5 = gh(5)
bern = lambda x, y: -math.log1p(math.exp(-x if y else x))
def mix(lls, w): m = max(lls); return m+math.log(sum(a*math.exp(l-m) for a, l in zip(w, lls)))
R = np.random.default_rng(424242); U = R.uniform; P, T = 3, 60; n = P*T; worst = {}
def note(k, a, b): worst[k] = max(worst.get(k, 0), abs(a-b))
L4 = lib(4, 'l4', '-ffast-math'); L4.rede.restype = L4.regra.restype = D; L6 = lib(6, 'll'); L6.ll.restype = D; L5 = lib(5, 'perfil', '-ffast-math'); L5.perfil.restype = D; LA = lib(5, 'limite', '-ffast-math')
Z6 = np.zeros((P, 6)); un = np.zeros(n)
for it in range(60):
    # ---- Article 4, network: s = 1 same, -1 opposite, k more-than; g = logistic(gamma + G) or logistic(gamma)
    kind = i8(R.integers(0, 3, n)); cue = i8(R.integers(0, 3, n)); V = i8(2*R.integers(0, 2, n)-1); K = i8(R.integers(0, 2, n)); Y = i8(R.integers(0, 2, n))
    for typ in (0, 1, 2):
        for gate in (0, 1):
            b, e, d, br, ga, k, w, ep, s1, s2 = U(-1, 1), U(.2, 1.5), U(.02, .3), U(-1, 1), U(-1, 1), U(.5, 3), U(-.3, .5), U(-.5, 1), U(.1, 1), U(.1, 1)
            tot = 0
            for i in range(P):
                H = G = 0.; A = [0.]*7; B = [0.]*7
                for t in range(i*T, i*T+T):
                    if kind[t] == 1:
                        for j in range(7): B[j] += bern(br+s2*x7[j]+G, Y[t])
                    else:
                        if kind[t] == 0: x = b+H
                        elif typ == 0: x = b
                        else: s = 1 if typ == 1 else {0: 1, 1: -1, 2: k}[int(cue[t])]; x = b+sig(ga+(G if gate else 0))*s*H
                        for j in range(7): A[j] += bern(x+s1*x7[j], Y[t])
                    H *= math.exp(-d); G *= math.exp(-d)
                    if Y[t] and kind[t] == 0: H += e*V[t]
                    if Y[t] and kind[t] == 1: G += w+ep*K[t]
                tot += mix(A, w7)+mix(B, w7)
            th = np.array([b, e, d, br, ga, k, w, ep, typ, gate, s1, s2], float); note('4 network', tot, L4.rede(pt(th), P, T, pt(kind), pt(cue), pt(V), pt(K), pt(Y), pt(Z6), pt(un), 0))
    # ---- Article 4, rule
    pr = i8(R.integers(0, 2, n)); C, V, S = [i8(2*R.integers(0, 2, n)-1) for _ in range(3)]; b, e, d, u, w, es, ec, sb, su, ev, la, ka = U(-1, 1), U(.2, 1.5), U(.02, .3), U(-1, 1), U(-.3, .5), U(-1, 1), U(-1, 1), U(.1, 1), U(.1, 1), U(-1, 1), U(-1, 1), U(0, 1)
    tot = 0
    for i in range(P):
        H = G = 0.; A = [0.]*25
        for t in range(i*T, i*T+T):
            for a in range(5):
                for c in range(5):
                    x = b+sb*x5[a]+((1-ka)*H+u+su*x5[c]+G if pr[t] else H); A[5*a+c] += bern(x, Y[t])
            H *= math.exp(-d); G *= math.exp(-d)
            if Y[t]:
                H += e*V[t]*((1+la*C[t]) if pr[t] else 1)
                if pr[t]: G += w+es*S[t]+ec*C[t]+ev*V[t]
        tot += mix(A, [w5[a]*w5[c] for a in range(5) for c in range(5)])
    th = np.array([b, e, d, u, w, es, ec, sb, su, ev, la, ka]); note('4 rule', tot, L4.regra(pt(th), P, T, pt(pr), pt(C), pt(V), pt(S), pt(Y), pt(Z6), pt(un), 0))
    # ---- Article 5, Study B
    c = i8(R.integers(0, 2, n)); W = i8(2*R.integers(0, 2, n)-1); Ds = R.normal(size=n); b, I, e, d, be, sb = U(-1, 1), U(-1, 2), U(-.5, 1.5), U(.02, .3), U(-1, 1), U(.1, 1); tot = 0
    for i in range(P):
        H = 0.; A = [0.]*7
        for t in range(i*T, i*T+T):
            for j in range(7): A[j] += bern(b+sb*x7[j]-I*c[t]-be*Ds[t]+H, Y[t])
            H *= math.exp(-d); H += e*W[t] if Y[t] else 0
        tot += mix(A, w7)
    th = np.array([b, I, e, d, be, sb]); note('5 Study B', tot, L5.perfil(pt(th), P, T, pt(c), pt(W), pt(Ds), pt(Y), pt(np.zeros((P, 4))), pt(un), 0))
    # ---- Article 5, Study A (versions 0, 1, 2; both worlds)
    for ver in (0, 1, 2):
        for world in (0, 1):
            b, f, a_, z, e, d, w, rho = U(-1, 1), U(.3, 2), U(.3, 1.5), U(.1, .6), U(.2, .8), U(.05, .2), U(.02, .15), U(0, 1); q = R.random(6); defu, acc, sac, pre, val, com = q; TT = 300; u = R.random((TT, 4))
            H = {0: 0., 1: 0.}; Wc = A = 0.; si = ad = 0.; m = 0
            for t in range(TT):
                ev_ = int(u[t, 0] < .5); works = (t//25) % 2 == 0
                if (world and u[t, 3] < rho/2) or (not world and ev_ and u[t, 3] < rho): works = False
                push = 1.5*val if ver == 2 else 0; key = lambda c: 0 if ver == 1 else c
                x = lambda c: b+push+Wc+H[key(c)]-c*(f*(1-defu)+a_*(1-sac)+A); pa = sig(x(ev_))
                if t >= 50: ad += pa if works else 1-pa; si += x(0)-x(1); m += 1
                act = u[t, 1] < pa; H = {k_: v*math.exp(-d) for k_, v in H.items()}; Wc *= math.exp(-d); A *= math.exp(-d); sg = 1 if works else -1
                if act: H[key(ev_)] += e*pre*(1 if ver == 2 else 1+val)*sg; Wc += w*com*sg
                elif ev_: A += z*(1-acc)
            o = np.zeros(2); LA.limite(pt(np.array([b, f, a_, z, e, d, w, rho, world, ver], float)), pt(np.ascontiguousarray(q)), TT, pt(u), pt(o)); note('5 Study A interference', si/m, o[0]); note('5 Study A adaptation', ad/m, o[1])
    # ---- Article 6
    ctx, Q, R1, R2 = [i8(R.integers(0, 2, n)) for _ in range(4)]; b0, b1, e, w, g, d, sz, r, te, tx, tr = U(-1, 1), U(-1, 1), U(.3, 1.5), U(-.3, .3), U(0, 1), U(.02, .3), U(.5, 2), U(0, 1), U(-1, 2), U(-1, 2), U(-1, 2); tot = 0
    for i in range(P):
        O = [0., 0.]; A = [0., 0.]; B = [0., 0.]
        for t in range(i*T, i*T+T):
            c = int(ctx[t]); tot += bern((b1 if c else b0)+O[c]+g*O[1-c]+math.exp(-tx*R2[t])*(A[c]+B[1-c]), Y[t])
            for M in (O, A, B): M[0] *= math.exp(-d); M[1] *= math.exp(-d)
            if Y[t]:
                inc = e*V[t]+w
                if Q[t]: inc *= sz*math.exp(-te*R1[t]); A[c] += inc; B[c] += r*math.exp(-tr*R1[t])*inc
                else: O[c] += inc
    th = np.array([b0, b1, e, w, g, d, sz, r, te, tx, tr]); note('6', tot, L6.ll(pt(th), P, T, pt(ctx), pt(Y), pt(Q), pt(V), pt(R1), pt(R2), pt(np.zeros((P, 5))), pt(un), 0))
print('largest absolute difference between the two implementations'); [print(f'  Article {k:24s} {v:.2e}') for k, v in worst.items()]
