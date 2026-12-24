"""Are the weights hidden entities? Here each choice probability is written directly from the recorded history (contexts, acts, consequences),
with no weight updated or stored, and compared with the registered recursion. Equality means that, given the parameters
and starting values, the weights add no information to the history. Any linear recursion passes this test, so it does not by itself answer the
charge of mechanism; parameters and person intercepts remain. The rule study of Article 4 and Study B of Article 5 are not included. Test data only. usage: python3 no_hidden_state.py"""
import math, numpy as np
R = np.random.default_rng(31415); U = R.uniform; T = 80; sig = lambda x: 1/(1+math.exp(-x)); worst = {}
def note(k, a, b): worst[k] = max(worst.get(k, 0), abs(a-b))
for _ in range(100):
    d = U(.02, .3); y = R.integers(0, 2, T); past = lambda t, s: math.exp(-d*(t-s))   # weight at t of what happened at s < t
    # Article 3: threat Z is itself a weighted average of the outcomes met when not avoiding
    b, z, th, Z0 = U(-1, 1), U(.4, 1.2), U(.05, .3), U(.4, .9); o = R.integers(0, 2, T); H, Z = 0., Z0
    def threat(s): q = [k for k in range(s) if not y[k]]; m = len(q); return Z0*(1-th)**m+sum(th*(1-th)**(m-1-i)*o[k] for i, k in enumerate(q))
    TH = [threat(s) for s in range(T)]
    for t in range(T):
        note('3 avoidance', sig(b+H), sig(b+sum(z*(TH[s]-o[s])*past(t-1, s) for s in range(t) if y[s])))
        H *= math.exp(-d)
        if y[t]: H += z*(Z-o[t])
        else: Z += th*(o[t]-Z)
    # Article 4 network: probe with a cue s; the function of B is computed from the history of A and of relational trials
    kind = R.integers(0, 3, T); V = R.choice([-1, 1], T); K = R.integers(0, 2, T); s_ = R.choice([1., -1., U(1.5, 3)], T); e, ga, w, ep = U(.5, 1.2), U(-1, .5), U(.2, .5), U(.4, 1); H = G = 0.
    for t in range(T):
        if kind[t] == 2:
            h = sum(e*V[s]*past(t-1, s) for s in range(t) if y[s] and kind[s] == 0); g = sum((w+ep*K[s])*past(t-1, s) for s in range(t) if y[s] and kind[s] == 1)
            note('4 network', sig(b+sig(ga+G)*s_[t]*H), sig(b+sig(ga+g)*s_[t]*h))
        H *= math.exp(-d); G *= math.exp(-d)
        if y[t] and kind[t] == 0: H += e*V[t]
        if y[t] and kind[t] == 1: G += w+ep*K[t]
    # Article 5 Study A: accumulated push to move away (A), general gain of acting (W) and learned value (H)
    c = R.integers(0, 2, T); works = R.choice([-1, 1], T); f, a, zz, wc = U(.3, 2), U(.3, 1.5), U(.1, .6), U(.02, .15); H = [0., 0.]; W = A = 0.
    for t in range(T):
        p1 = b+W+H[c[t]]-c[t]*(f+a+A)
        p2 = b+sum(wc*works[s]*past(t-1, s) for s in range(t) if y[s])+sum(e*works[s]*past(t-1, s) for s in range(t) if y[s] and c[s] == c[t])-c[t]*(f+a+sum(zz*past(t-1, s) for s in range(t) if not y[s] and c[s]))
        note('5 Study A', sig(p1), sig(p2)); H = [h*math.exp(-d) for h in H]; W *= math.exp(-d); A *= math.exp(-d)
        if y[t]: H[c[t]] += e*works[t]; W += wc*works[t]
        elif c[t]: A += zz
    # Article 6: perspective at the consequence (R1) and at the choice (R2)
    ctx, Q, R1, R2 = [R.integers(0, 2, T) for _ in range(4)]; g, r, te, tx = U(.1, .35), U(.65, .95), U(-1, 2), U(-1, 2); O = [0., 0.]; A2 = [0., 0.]; B = [0., 0.]
    for t in range(T):
        k = ctx[t]; p1 = b+O[k]+g*O[1-k]+math.exp(-tx*R2[t])*(A2[k]+B[1-k])
        p2 = b+sum((1 if ctx[s] == k else (r if Q[s] else g))*e*V[s]*(math.exp(-te*R1[s]-tx*R2[t]) if Q[s] else 1)*past(t-1, s) for s in range(t) if y[s])
        note('6 perspective', sig(p1), sig(p2))
        for M in (O, A2, B): M[0] *= math.exp(-d); M[1] *= math.exp(-d)
        if y[t]:
            if Q[t]: A2[k] += e*V[t]*math.exp(-te*R1[t]); B[k] += r*e*V[t]*math.exp(-te*R1[t])
            else: O[k] += e*V[t]
print('largest difference in the probability of the act: with weights vs. written only from recorded history'); [print(f'  Article {k:15s} {v:.1e}') for k, v in worst.items()]
