"""Tests the inequalities (4)-(8) of PROOF.md. Standard library only. Exit code 1 on failure.
Part 1: exact big-integer counts of |A|, K, L (generating functions) against the bounds of the proof.
Part 2: floating-point evaluation of the same explicit bounds for large d (illustration, not proof)."""
import math, sys, time
T0 = time.time(); LIMIT = 900; bad = 0
def report(name, ok):
    global bad
    print(('ok    ' if ok else 'FAIL  ') + name, flush=True)
    if not ok: bad += 1
    if time.time() - T0 > LIMIT: print('FAIL  time limit'); sys.exit(1)

def power(base, d, N):
    """coefficients 0..N of base(q)^d, exact, by packing polynomials into integers"""
    bits = 8 * ((int(d * math.log2(sum(base)) + 2 * math.log2(N + 2)) + 16) // 8 + 1)
    mask = (1 << (bits * (N + 1))) - 1
    pack = lambda p: int.from_bytes(b''.join(x.to_bytes(bits // 8, 'little') for x in p), 'little')
    r, b, e = 1, pack(base), d
    while e:
        if e & 1: r = (r * b) & mask
        e >>= 1
        if e: b = (b * b) & mask
    raw = r.to_bytes(bits // 8 * (N + 1), 'little'); s = bits // 8
    return [int.from_bytes(raw[i * s:(i + 1) * s], 'little') for i in range(N + 1)]
def squares(N, m=None):
    p = [0] * (N + 1); p[0] = 1; k = 1
    while k * k <= N and (m is None or k <= m): p[k * k] = 2; k += 1
    return p
def lnint(x):
    s = max(0, x.bit_length() - 60); return math.log(x >> s) + s * math.log(2)
def moments(sig, m):
    k = range(1, int(m) + 1); g = [math.exp(-i * i / (2 * sig * sig)) for i in k]
    th = 1 + 2 * math.fsum(g); return th, 2 * math.fsum(i * i * x for i, x in zip(k, g)) / th

print('Part 1: exact counts')
for d, sig, m, w in [(20, 1.5, 4, 5), (40, 2.0, 6, 12), (60, 2.5, 8, 20), (100, 3.0, 9, 30), (150, 2.0, 7, 50), (200, 4.0, 13, 60)]:
    th, V = moments(sig, m); D = 2 * m * math.sqrt(d * V)
    lo, hi = max(1, math.ceil(d * V - D)), math.floor(d * V + D)
    a = power(squares(hi, m), d, hi)
    lnA = lambda S: lnint(a[S]) if a[S] else -math.inf
    good = [S for S in range(lo, hi + 1) if lnA(S) >= d * math.log(th) + S / (2 * sig * sig) + math.log(3 / (4 * (2 * D + 1)))]
    report(f'd={d} sigma={sig} m={m}: (6) holds for {len(good)} values of S in [{lo},{hi}]', len(good) > 0)
    S = max(good, key=lnA); N = 2 * S + 2 * w
    K = sum(power(squares(N), d, N)); bK = d / 2 + w * d / (2 * S) + d * math.log(math.sqrt(4 * math.pi * S / d) + 1)
    report(f'   S={S}: ln K = {lnint(K):.2f} <= {bK:.2f} (7)', lnint(K) <= bK)
    report(f'   ln|A| = {lnA(S):.2f} <= ln K', lnA(S) <= lnint(K))
    L = sum(power(squares(4 * w), d, 4 * w)); bL = 4 * w * (math.log(d / w) + 1)
    report(f'   w={w}: ln L = {lnint(L):.2f} <= {bL:.2f} (8)', w <= d / math.e and lnint(L) <= bL)
report('control: (8) without the factor 4 is violated for d=200, w=60', lnint(sum(power(squares(240), 200, 240))) > 60 * (math.log(200 / 60) + 1))
for sig in (1.0, 2.3, 7.7, 31.0, 400.0):
    th = 1 + 2 * math.fsum(math.exp(-k * k / (2 * sig * sig)) for k in range(1, int(12 * sig) + 2))
    x = 2 * math.fsum(k * k * math.exp(-k * k / (2 * sig * sig)) for k in range(1, int(12 * sig) + 2))
    c = math.sqrt(2 * math.pi)
    report(f'sigma={sig}: sums against integrals (4), (5)', abs(th - c * sig) <= 1 and abs(x - c * sig ** 3) <= 8 * sig ** 2 / math.e)

print('Part 2: constant R = ln(book) lnln n / ln n from the explicit bounds, n = e^lambda K, best sigma and m of a grid')
def R(d, sig, m, lam):
    th, V = moments(sig, m); D = 2 * m * math.sqrt(d * V); lo, hi = d * V - D, d * V + D
    if lo <= 0: return None
    lnA = d * math.log(th) + lo / (2 * sig * sig) + math.log(3 / (4 * (2 * D + 1)))
    w = m * math.sqrt(2 * lam * hi)
    if w > d / math.e: return None
    lnK = d / 2 + w * d / (2 * lo) + d * math.log(math.sqrt(4 * math.pi * hi / d) + 1)
    lnn = lam + lnK; lnB = lnn - math.log(2) - lnA + 4 * w * (math.log(d / w) + 1)
    return lnB * math.log(lnn) / lnn, lnn
prev = {}; dec = []
for p in (8, 10, 12, 14, 16, 18):
    d = 10.0 ** p; row = []
    for name, lam in (('lambda = 5', 5.0), ('lambda = d^(1/6) ln d', d ** (1 / 6) * math.log(d))):
        best = None
        for j in range(5, 5 * p // 4 + 3 + 5):
            sig = 10 ** (j / 10)
            if sig > 4000: break
            for ell in (2, 3, 4):
                r = R(d, sig, ell * sig, lam)
                if r and (best is None or r < best): best = r
        row.append(f'{name}: R = {best[0]:.3f} at ln n = {best[1]:.3g}' if best else f'{name}: none')
        if best and name in prev: dec.append(best[0] < prev[name])
        if best: prev[name] = best[0]
    print(f'd=10^{p}  ' + '   '.join(row))
report('R decreases along both columns', len(dec) == 10 and all(dec))
print(f'limits: 2 ln 2 = {2*math.log(2):.4f}, (12/5) ln 2 = {2.4*math.log(2):.4f}')
print('ALL PASS' if not bad else f'{bad} FAILURES'); sys.exit(1 if bad else 0)
