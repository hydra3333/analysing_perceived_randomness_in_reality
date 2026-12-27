/* Average vectors as a forecast: the whole walk-forward, on INVENTED draws only. Sizes the design of the proposal
   (exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_1_20261227.md, part 2).
   Build: gcc -O3 -march=native -o av average_vectors.c -lm
   Run:   ./av <numbers> <draws> <histories> <seed> <world> <q> [DUMP]
   world: 0 fair. 1 or 2: each number, with chance q, carries on by its own last arrow in the layout 7x5 or 7x7 (1: a
   number that leaves the chart comes back on the other side; 2: it stops at the edge), and is else drawn afresh.
   Every forecast is scored twice: 0 hits; 1 the owner's points by prize division (27 December 2026, 17:53): the lowest
   division 1 point, the next 2, and so on, Division 1 double; for Powerball the Powerball is taken as won.
   Prints one line a history, score and edge rule: the score; best mean; its combination; lowest mean; the leader's mean; the mean in
   the second half of the best of the first half. The first history's line begins with the counts of awkward landings. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define D 7
#define MAXT 512
#define MAXL 16
static uint64_t rs;
static double rnd(void) {                                       /* splitmix64 */
    uint64_t z = (rs += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return ((z ^ (z >> 31)) >> 11) * 0x1.0p-53;
}
static int N, T, NL, RR[MAXL], CC[MAXL], d[MAXT][D];
static double hold = 1e5;
static long tied[4], pairs[4];

/* which of draw a's numbers goes to each of draw b's: from[k of b] = i of a. rule 0 least distance, 1 least squares,
   2 drawn order, 3 greatest distance; a repeated number always stands still.
   For rules 0, 1 and 3 both draws are given in number order, and that settles the ties. */
static void pair(const int *a, const int *b, int C, int rule, int *from) {
    double cost[D][D];
    int out[D], used = 0;
    if (rule == 2) {
        for (int i = 0; i < D; i++) { out[i] = -1; for (int j = 0; j < D; j++) if (a[i] == b[j]) { out[i] = j; used |= 1 << j; } }
        int f = 0;
        for (int i = 0; i < D; i++) if (out[i] < 0) { while (used >> f & 1) f++; out[i] = f++; }
    } else {
        double best[1 << D];            /* the least cost of pairing the numbers not yet paired, b's taken being the set */
        for (int i = 0; i < D; i++) for (int j = 0; j < D; j++) {
            double x = a[i] % C - b[j] % C, y = a[i] / C - b[j] / C, s = x * x + y * y;
            cost[i][j] = a[i] == b[j] ? -hold : rule == 1 ? s : rule == 0 ? sqrt(s) : -sqrt(s);
        }
        best[(1 << D) - 1] = 0;
        for (int s = (1 << D) - 2; s >= 0; s--) {
            int i = __builtin_popcount(s);
            best[s] = 1e9;
            for (int j = 0; j < D; j++) if (!(s >> j & 1)) { double c = cost[i][j] + best[s | 1 << j]; if (c < best[s]) best[s] = c; }
        }
        int more = 0;                   /* ties: a's lowest number takes the lowest partner that is still best, and so on */
        for (int s = 0, i = 0; i < D; i++) {
            int found = -1;
            for (int j = 0; j < D; j++) if (!(s >> j & 1) && cost[i][j] + best[s | 1 << j] < best[s] + 1e-6) { if (found < 0) found = j; else more = 1; }
            out[i] = found; s |= 1 << found;
        }
        tied[rule] += more; pairs[rule]++;
    }
    for (int i = 0; i < D; i++) from[out[i]] = i;
}

/* seven different boxes, least total distance from the seven places (Hungarian, 7 rows by N); ties: the lower numbers */
static uint64_t settle(const double *px, const double *py, int C) {
    double u[D + 1] = {0}, v[64] = {0}; int p[64] = {0}, way[64];
    for (int i = 1; i <= D; i++) {
        double minv[64]; char seen[64] = {0}; int j0 = 0; p[0] = i;
        for (int j = 0; j <= N; j++) minv[j] = 1e18;
        do {
            seen[j0] = 1; int i0 = p[j0], j1 = 0; double delta = 1e18;
            for (int j = 1; j <= N; j++) if (!seen[j]) {
                double x = px[i0 - 1] - (j - 1) % C, y = py[i0 - 1] - (j - 1) / C, c = sqrt(x * x + y * y) + 1e-7 * j - u[i0] - v[j];
                if (c < minv[j]) { minv[j] = c; way[j] = j0; }
                if (minv[j] < delta) { delta = minv[j]; j1 = j; }
            }
            for (int j = 0; j <= N; j++) if (seen[j]) { u[p[j]] += delta; v[j] -= delta; } else minv[j] -= delta;
            j0 = j1;
        } while (p[j0]);
        do { int j1 = way[j0]; p[j0] = p[j1]; j0 = j1; } while (j0);
    }
    uint64_t m = 0;
    for (int j = 1; j <= N; j++) if (p[j]) m |= 1ull << (j - 1);
    return m;
}
static long places, off, between, same, empty, sets, awkward;
static uint64_t land(const int *now, const double *sx, const double *sy, int R, int C, int edge, int count) {
    double px[D], py[D]; uint64_t m = 0; int bad = 0;
    for (int k = 0; k < D; k++) {
        double x = now[k] % C + sx[k] * 1.001, y = now[k] / C + sy[k] * 1.001;     /* a hair onward: never between boxes */
        int out = x < -.5 || x > C - .5 || y < -.5 || y > R - .5;
        if (count) { places++; off += out; double fx = fabs(fmod(sx[k] * 2, 2)), fy = fabs(fmod(sy[k] * 2, 2));
                     between += fabs(fx - 1) < 1e-9 || fabs(fy - 1) < 1e-9; }
        if (edge == 0) { x = x + .5 - C * floor((x + .5) / C) - .5; y = y + .5 - R * floor((y + .5) / R) - .5; }
        else { x = x < 0 ? 0 : x > C - 1 ? C - 1 : x; y = y < 0 ? 0 : y > R - 1 ? R - 1 : y; }
        px[k] = x; py[k] = y;
        int c = (int)floor(x + .5), r = (int)floor(y + .5);
        if (c > C - 1) c = C - 1;
        if (r > R - 1) r = R - 1;
        int b = r * C + c;
        if (b >= N) { bad = 1; if (count) empty++; }
        else if (m >> b & 1) { bad = 1; if (count) same++; }
        else m |= 1ull << b;
    }
    if (count) { sets++; awkward += bad; }
    return bad ? settle(px, py, C) : m;
}
/* points for m main numbers and, in Oz Lotto, s supplementaries */
static int points(int m, int s) {
    static const int pb[8] = {0, 0, 1, 2, 4, 5, 7, 18};
    if (N == 35) return pb[m];
    if (m == 3) return s > 0;
    if (m == 5 || m == 6) return (m == 5 ? 3 : 5) + (s > 0);
    return m == 7 ? 14 : m == 4 ? 2 : 0;
}
static void fresh(int *a, int n, const int *keep, int kept) {
    for (int i = 0; i < kept; i++) a[i] = keep[i];
    for (int i = kept; i < n; i++) { int v, ok; do { v = (int)(rnd() * N); ok = 1; for (int j = 0; j < i; j++) ok &= a[j] != v; } while (!ok); a[i] = v; }
}
static void world(int kind, double q) {
    int R = 7, C = N == 35 ? 5 : 7, vx[D], vy[D];
    fresh(d[0], D, NULL, 0);
    for (int k = 0; k < D; k++) vx[k] = vy[k] = 0;
    for (int t = 1; t < T; t++) {
        int now[D];
        uint64_t used = 0; int set[D];
        for (int k = 0; k < D; k++) {
            set[k] = 0;
            if (kind && t > 1 && rnd() < q) {
                int c = d[t - 1][k] % C + vx[k], r = d[t - 1][k] / C + vy[k];
                if (kind == 1) { c = ((c % C) + C) % C; r = ((r % R) + R) % R; }
                else { c = c < 0 ? 0 : c > C - 1 ? C - 1 : c; r = r < 0 ? 0 : r > R - 1 ? R - 1 : r; }
                int b = r * C + c;
                if (b < N && !(used >> b & 1)) { now[k] = b; used |= 1ull << b; set[k] = 1; }
            }
        }
        for (int k = 0; k < D; k++) if (!set[k]) {
            int v; do v = (int)(rnd() * N); while (used >> v & 1);
            now[k] = v; used |= 1ull << v;
            vx[k] = v % C - d[t - 1][k] % C; vy[k] = v / C - d[t - 1][k] / C;
        }
        memcpy(d[t], now, sizeof now);
    }
    for (int t = 0; t < T; t++) for (int i = D - 1; i > 0; i--) { int j = (int)(rnd() * (i + 1)), x = d[t][i]; d[t][i] = d[t][j]; d[t][j] = x; }
}
int main(int argc, char **argv) {
    N = atoi(argv[1]); T = atoi(argv[2]);
    int H = atoi(argv[3]), kind = atoi(argv[5]), dump = argc > 7; double q = atof(argv[6]);
    rs = strtoull(argv[4], NULL, 10) * 1000003ull;
    for (int r = 1; r < N; r++) { int c = (N + r - 1) / r; if ((N + c - 1) / c == r) { RR[NL] = r; CC[NL++] = c; } }  /* N x 1 is 1 x N */
    static int score[2][2][MAXL][5][5][MAXT];
    for (int h = 0; h < H; h++) {
        world(kind, q);
        uint64_t drawn[MAXT];
        for (int t = 0; t < T; t++) { drawn[t] = 0; for (int k = 0; k < D; k++) drawn[t] |= 1ull << d[t][k]; }
        uint64_t extra[MAXT], kept = rs;       /* three supplementaries a draw, from a stream of their own */
        rs = kept ^ 0x5851F42D4C957F2Dull;
        for (int t = 0; t < T; t++) for (extra[t] = 0; N == 47 && __builtin_popcountll(extra[t]) < 3;) {
            uint64_t bit = 1ull << (int)(rnd() * N);
            if (!(drawn[t] & bit)) extra[t] |= bit;
        }
        rs = kept;
        static int up[MAXT][D];
        for (int t = 0; t < T; t++) { int k = 0; for (int n = 0; n < N; n++) if (drawn[t] >> n & 1) up[t][k++] = n; }
        for (int L = 0; L < NL; L++) for (int P = 0; P < 5; P++) {
            int R = RR[L], C = CC[L]; static int from[MAXT][D];
            int (*g)[D] = P == 2 ? d : up;
            if (P < 4) for (int t = 1; t < T; t++) pair(g[t - 1], g[t], C, P, from[t]);
            for (int t = 5; t < T - 1; t++) {
                int at[D]; double cx = 0, cy = 0;
                for (int k = 0; k < D; k++) { at[k] = k; cx += g[t][k] % C; cy += g[t][k] / C; }
                for (int x = 1; x <= 5; x++) {
                    double sx[D], sy[D];
                    if (P < 4) for (int k = 0; k < D; k++) {
                        at[k] = from[t - x + 1][at[k]];
                        int old = g[t - x][at[k]];
                        sx[k] = (double)(g[t][k] % C - old % C) / x; sy[k] = (double)(g[t][k] / C - old / C) / x;
                    } else {
                        double ox = 0, oy = 0;
                        for (int k = 0; k < D; k++) { ox += g[t - x][k] % C; oy += g[t - x][k] / C; }
                        for (int k = 0; k < D; k++) { sx[k] = (cx - ox) / D / x; sy[k] = (cy - oy) / D / x; }
                    }
                    for (int e = 0; e < 2; e++) {
                        uint64_t f = land(g[t], sx, sy, R, C, e, e == 0 && P < 4);
                        int m = __builtin_popcountll(f & drawn[t + 1]);
                        score[0][e][L][P][x - 1][t + 1] = m;
                        score[1][e][L][P][x - 1][t + 1] = points(m, __builtin_popcountll(f & extra[t + 1]));
                    }
                }
            }
        }
        if (dump) {
            for (int t = 0; t < T; t++) { for (int k = 0; k < D; k++) printf("%d ", d[t][k]); printf("\n"); }
            for (int t = 0; t < T; t++) { printf("EXTRA"); for (int n = 0; n < N; n++) if (extra[t] >> n & 1) printf(" %d", n); printf("\n"); }
            for (int e = 0; e < 2; e++) for (int L = 0; L < NL; L++) for (int P = 0; P < 5; P++) for (int x = 0; x < 5; x++) {
                int s[2] = {0};
                for (int t = 6; t < T; t++) for (int k = 0; k < 2; k++) s[k] += score[k][e][L][P][x][t];
                printf("SUM %d %d %d %d %d %d\n", e, L, P, x, s[0], s[1]);
            }
            return 0;
        }
        int n = T - 6, mid = 6 + n / 2;
        for (int k = 0; k < 2; k++) for (int e = 0; e < 2; e++) {
            int M = NL * 25, *all = &score[k][e][0][0][0][0], sum[MAXL * 25] = {0}, first[MAXL * 25] = {0}, lead = 0, led = 0;
            for (int t = 6; t < T; t++) {
                if (t >= 56) { int b = 0; for (int m = 1; m < M; m++) if (sum[m] > sum[b]) b = m; lead += all[b * MAXT + t]; led++; }
                for (int m = 0; m < M; m++) { int z = all[m * MAXT + t]; sum[m] += z; if (t < mid) first[m] += z; }
            }
            int b = 0, w = 0, f = 0; double mean = 0;
            for (int m = 0; m < M; m++) { if (sum[m] > sum[b]) b = m; if (sum[m] < sum[w]) w = m; if (first[m] > first[f]) f = m; mean += sum[m]; }
            printf("%d %d %.4f %d %.4f %.4f %.4f %.4f\n", k, e, (double)sum[b] / n, b, (double)sum[w] / n, (double)lead / led,
                   (double)(sum[f] - first[f]) / (T - mid), mean / M / n);
        }
    }
    fprintf(stderr, "LANDINGS off %.1f between %.1f same %.1f empty %.1f; sets needing the joint rule %.1f (in 100)\n",
            100. * off / places, 100. * between / places, 100. * same / places, 100. * empty / places, 100. * awkward / sets);
    fprintf(stderr, "TIES more than one best pairing: least distance %.0f, least squares %.0f, greatest %.0f (in 100)\n",
            100. * tied[0] / pairs[0], 100. * tied[1] / pairs[1], 100. * tied[3] / pairs[3]);
    return 0;
}
