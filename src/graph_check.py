"""Builds the graph of PROOF.md (section 3) for small (d, S, m, w) from its definition and tests
Lemma 1, Lemma 2 and the blow-up of Proposition 3 on it. Standard library only.
usage: python3 graph_check.py [table-file]     exit code 1 on any failure"""
import math, sys, time

T0 = time.time(); LIMIT = 900
bad = 0
def report(name, ok):
    global bad
    print(('ok    ' if ok else 'FAIL  ') + name, flush=True)
    if not ok: bad += 1
    if time.time() - T0 > LIMIT:
        print('FAIL  time limit'); sys.exit(1)

def ball(d, R):
    """all integer points e of Z^d with |e|^2 <= R"""
    out = [((), 0)]; r = math.isqrt(int(R))
    for _ in range(d):
        out = [(p + (k,), q + k * k) for p, q in out for k in range(-r, r + 1) if q + k * k <= R]
    return [p for p, q in out]
def dot(x, y): return sum(p * q for p, q in zip(x, y))
def sub(x, y): return tuple(p - q for p, q in zip(x, y))
def add(x, y): return tuple(p + q for p, q in zip(x, y))

def build(d, norms, m, w, allsums=False):
    """adjacency sets; vertices ('a',x), ('b',x), ('c',x). The construction has norms = {S}, allsums False."""
    A = [p for p in ball(d, max(norms)) if dot(p, p) in norms and max(map(abs, p)) <= m]
    As = set(A); G = {(s, a): set() for a in A for s in 'ab'}; C = set(); nab = 0
    for a in A:
        for b in A:
            edge = abs(dot(a, b)) <= w
            if edge: G['a', a].add(('b', b)); G['b', b].add(('a', a)); nab += 1
            if edge or allsums: C.add(add(a, b))
    for c in C:
        G['c', c] = set()
        for x in A:
            if sub(c, x) in As:
                for s in 'ab': G['c', c].add((s, x)); G[s, x].add(('c', c))
    return A, C, nab, G

def books(G):
    """(smallest, largest) number of triangles on an edge, by intersecting neighbourhoods"""
    lo, hi = 10 ** 9, 0
    for u in G:
        for v in G[u]:
            if u < v:
                k = len(G[u] & G[v]); lo = min(lo, k); hi = max(hi, k)
    return lo, hi

def blow(G, t):
    def cop(v): return [v] if v[0] == 'c' else [(v[0], v[1], i) for i in range(t)]
    H = {}
    for u in G:
        N = set()
        for v in G[u]: N.update(cop(v))
        for x in cop(u): H[x] = N
    return H

# (d, S, m, w); every case has at least one A-B edge
cases = [(2, 25, 5, 7), (3, 9, 3, 0), (3, 14, 3, 2), (3, 14, 3, 5), (3, 26, 5, 4), (3, 26, 4, 4), (4, 10, 3, 0),
         (4, 10, 3, 1), (4, 10, 3, 2), (4, 10, 2, 2), (4, 18, 4, 3), (5, 5, 2, 0), (5, 5, 2, 1), (5, 8, 2, 2)]
table = []
for d, S, m, w in cases:
    A, C, nab, G = build(d, {S}, m, w)
    L = len(ball(d, 4 * w)); K = len(ball(d, 2 * S + 2 * w)); lo, hi = books(G)
    report(f'd={d} S={S} m={m} w={w}: |A|={len(A)} |C|={len(C)} K={K} L={L} A-B edges {nab}; books {lo}..{hi}, 1 <= book <= L', nab > 0 and 1 <= lo and hi <= L)
    report('   |A| <= K and |C| <= K', len(A) <= K and len(C) <= K)
    ok = True; tri = 0
    for c in C:
        Na = [v[1] for v in G['c', c] if v[0] == 'a']; Nb = [v[1] for v in G['c', c] if v[0] == 'b']
        for a in Na:
            if abs(dot(a, sub(c, a))) > w: ok = False
            for b in Nb:
                if ('b', b) in G['a', a]:
                    e = sub(sub(c, a), b); q = dot(e, e); tri += 1
                    if q != 2 * (dot(a, b) - dot(a, sub(c, a))) or q > 4 * w: ok = False
    report(f'   |<a,c-a>| <= w and |e|^2 = 2<a,b> - 2<a,c-a> <= 4w on all {tri} triangles', ok)
    miss = 1 - nab / len(A) ** 2
    report(f'   missing fraction of A-B pairs {miss:.4f} <= 2 exp(-w^2/(2 m^2 S))', miss <= 2 * math.exp(-w * w / (2 * m * m * S)))
    if len(A) <= 150:
        t = 3; H = blow(G, t); l2, h2 = books(H); eab = sum(1 for u in H if u[0] == 'a' for v in H[u] if v[0] == 'b')
        report(f'   blow-up t=3: {len(H)} vertices, {eab} A-B edges, books {l2}..{h2} <= 3L', l2 >= 1 and h2 <= t * L and eab == t * t * nab and len(H) == 2 * t * len(A) + len(C))
    table.append(f'{d} {S} {m} {w} {len(A)} {len(C)} {nab} {tri} {lo} {hi} {K} {L}')

# controls: the same tests must reject graphs that violate a hypothesis
A, C, nab, G = build(4, {10}, 3, 0, allsums=True); lo, hi = books(G)
report(f'control: w=0 with C = all sums a+b is rejected (L=1, books {lo}..{hi})', lo < 1 or hi > 1)
A, C, nab, G = build(4, {9, 10, 11}, 3, 0); lo, hi = books(G)
report(f'control: w=0 with three norms instead of one sphere is rejected (L=1, books {lo}..{hi})', lo < 1 or hi > 1)
A, C, nab, G = build(4, {10}, 3, 0); c = ('c', min(C))
for v in G.pop(c): G[v].discard(c)
report(f'control: after deleting one vertex of C some edge has no triangle (books {books(G)})', books(G)[0] == 0)
if len(sys.argv) > 1: open(sys.argv[1], 'w').write('\n'.join(table) + '\n')
print('ALL PASS' if not bad else f'{bad} FAILURES'); sys.exit(1 if bad else 0)
