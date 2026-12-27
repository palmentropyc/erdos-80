/* Second program, written separately: recomputes the table of graph_check.py by plain loops over
   triples of vectors, with no graph structure and no shared code.
   input lines: d S m w |A| |C| nab triangles minbook maxbook K L ; exit code 1 on any difference */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#define MA 400
#define MC 6000
static int A[MA][8], C[MC][8], na, nc, d;
static int cntAC[MA][MC], cntBC[MA][MC];
static long count_ball(int dim, long R) { /* number of integer points with |e|^2 <= R, recursion on one coordinate */
    if (R < 0) return 0;
    if (dim == 0) return 1;
    long s = count_ball(dim - 1, R);
    for (long k = 1; k * k <= R; k++) s += 2 * count_ball(dim - 1, R - k * k);
    return s;
}
static void gen(int pos, int left, int m, int *v) {
    if (pos == d) { if (left == 0) { if (na == MA) exit(2); memcpy(A[na++], v, sizeof(int) * 8); } return; }
    for (int k = -m; k <= m; k++) if (k * k <= left) { v[pos] = k; gen(pos + 1, left - k * k, m, v); }
}
static int ip(const int *x, const int *y) { int s = 0; for (int i = 0; i < d; i++) s += x[i] * y[i]; return s; }
static int cmp(const void *p, const void *q) { return memcmp(p, q, sizeof(int) * 8); }
int main(void) {
    int S, m, w, rows = 0, bad = 0; long f[8];
    alarm(600); /* time limit */
    while (scanf("%d %d %d %d %ld %ld %ld %ld %ld %ld %ld %ld", &d, &S, &m, &w, f, f+1, f+2, f+3, f+4, f+5, f+6, f+7) == 12) {
        int v[8] = {0}; na = nc = 0; gen(0, S, m, v);
        long nab = 0, tri = 0, lo = 1L << 40, hi = 0;
        static int tmp[MA * MA][8]; int nt = 0;
        for (int i = 0; i < na; i++) for (int j = 0; j < na; j++) if (abs(ip(A[i], A[j])) <= w) {
            nab++; memset(tmp[nt], 0, sizeof tmp[nt]); for (int k = 0; k < d; k++) tmp[nt][k] = A[i][k] + A[j][k]; nt++; }
        qsort(tmp, nt, sizeof tmp[0], cmp);
        for (int i = 0; i < nt; i++) if (!i || memcmp(tmp[i], tmp[i-1], sizeof tmp[0])) { if (nc == MC) exit(2); memcpy(C[nc++], tmp[i], sizeof tmp[0]); }
        memset(cntAC, -1, sizeof cntAC); memset(cntBC, -1, sizeof cntBC);
        for (int i = 0; i < na; i++) for (int c = 0; c < nc; c++) { /* c - a in A : same norm and small coordinates */
            int q = 0, big = 0; for (int k = 0; k < d; k++) { int x = C[c][k] - A[i][k]; q += x * x; if (abs(x) > m) big = 1; }
            if (q == S && !big) cntAC[i][c] = cntBC[i][c] = 0; }
        for (int i = 0; i < na; i++) for (int j = 0; j < na; j++) if (abs(ip(A[i], A[j])) <= w) {
            long k = 0; for (int c = 0; c < nc; c++) if (cntAC[i][c] >= 0 && cntBC[j][c] >= 0) { k++; cntAC[i][c]++; cntBC[j][c]++; }
            tri += k; if (k < lo) lo = k; if (k > hi) hi = k; }
        for (int i = 0; i < na; i++) for (int c = 0; c < nc; c++) for (int s = 0; s < 2; s++) { long k = s ? cntBC[i][c] : cntAC[i][c]; if (k >= 0) { if (k < lo) lo = k; if (k > hi) hi = k; } }
        long g[8] = {na, nc, nab, tri, lo, hi, count_ball(d, 2 * S + 2 * w), count_ball(d, 4 * w)};
        int same = !memcmp(f, g, sizeof f);
        printf("%s d=%d S=%d m=%d w=%d: %ld %ld %ld %ld %ld %ld %ld %ld\n", same ? "ok   " : "FAIL ", d, S, m, w, g[0], g[1], g[2], g[3], g[4], g[5], g[6], g[7]);
        rows++; bad += !same;
    }
    printf("%d rows, %d differences\n", rows, bad);
    return bad || rows != 14;
}
