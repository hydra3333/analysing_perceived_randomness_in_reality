/* WORST, A TRIAL on INVENTED draws only: av_walk.c with the two WORST rules the owner asked for, to see what they cost and
   whether they differ. Not the final program. The seven of the forecast (TOP) are first in the ranking; every other box
   follows by a rule; the last seven are WORST. Rule 0, assignment cost: what the least total distance would grow by if one
   of the seven had to take that box (the reviewer's chains of switches). Rule 1, density: the sum over the seven adjusted
   goals of exp(-distance squared / 2), compared by its logarithm. Equal costs are settled by density;
   of equals still, the higher number is the later.
   Each history has a stream of its own, from its number (the reviewer's R3).
   Mode WORST. A line a history: LOWEST hits and points of TOP; then for each rule the lowest and the highest total of
   WORST hits; at the end the shares. Mode NONE: the walk alone, for its time.
   Build: gcc -O3 -march=native -o av_walk av_walk.c -lm
   Run:   ./av_walk <numbers> <draws> <histories> <seed> <world> <q> [MASKS | ROWS | SPACE]
   world: 0 fair. 1 or 2: each number, with chance q, carries on by its own last arrow in the layout 7x5 or 7x7 (1: one
   that leaves the chart comes back on the other side; 2: it stops at the edge), and is else drawn afresh.
   One line a history: BEST hits, BEST points (totals), then of the follower of hits its hits and points, of the follower
   of points its hits and points, then LAST's hits and points, and on how many draws the two followers' choices differed.
   SPACE: where the forecasts fall, added up over the histories: SPACE <combination> <stage> <box> <times> <sum over histories
   of times squared>; stages 0 the draw's own number, 1 the box wanted (box 0: none, an empty one), 2 the box given, 3 given and
   drawn; and OFF <combination> <left> <right> <above> <below>, the goals off the chart. MASKS: every forecast of one history, to be checked. ROWS: every link, landing and forecast, to size the database.
   Places are exact: whole numbers of 1/(2 x den) of a box, den being x, or 7x when the seven move together. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define D 7
#define MAXT 1024
#define MAXL 16
#define TINY 1e-10                      /* two sums of distances nearer than this are equal */
static uint64_t rs;
static double rnd(void) {                                       /* splitmix64 */
    uint64_t z = (rs += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return ((z ^ (z >> 31)) >> 11) * 0x1.0p-53;
}
static int N, T, NL, RR[MAXL], CC[MAXL], d[MAXT][D], up[MAXT][D], rows;
static long tied[4], pairs[4];

/* Which of draw a's numbers goes to each of draw b's: from[k of b] = i of a. rule 0 least distance, 1 least squares,
   2 drawn order, 3 greatest distance; a number drawn twice running stands still. For 0, 1 and 3 both draws are in number
   order: of equal pairings, a's lowest number takes the lowest partner that is still best, then the next. */
static int pair(const int *a, const int *b, int C, int rule, int *from) {
    double cost[D][D], best[1 << D];
    int out[D], used = 0, more = 0;
    if (rule == 2) {
        for (int i = 0; i < D; i++) { out[i] = -1; for (int j = 0; j < D; j++) if (a[i] == b[j]) { out[i] = j; used |= 1 << j; } }
        for (int i = 0, f = 0; i < D; i++) if (out[i] < 0) { while (used >> f & 1) f++; out[i] = f++; }
    } else {
        for (int i = 0; i < D; i++) for (int j = 0; j < D; j++) {
            double x = a[i] % C - b[j] % C, y = a[i] / C - b[j] / C, s = x * x + y * y;
            cost[i][j] = a[i] == b[j] ? (rule == 1 ? -32768 : -1024) : rule == 1 ? s : rule == 0 ? sqrt(s) : -sqrt(s);
        }
        best[(1 << D) - 1] = 0;
        for (int s = (1 << D) - 2; s >= 0; s--) {
            int i = __builtin_popcount(s);
            best[s] = 1e9;
            for (int j = 0; j < D; j++) if (!(s >> j & 1)) { double c = cost[i][j] + best[s | 1 << j]; if (c < best[s]) best[s] = c; }
        }
        for (int s = 0, i = 0; i < D; i++) {
            int found = -1;
            for (int j = 0; j < D; j++) if (!(s >> j & 1) && cost[i][j] + best[s | 1 << j] < best[s] + TINY) { if (found < 0) found = j; else more = 1; }
            out[i] = found; s |= 1 << found;
        }
        tied[rule] += more; pairs[rule]++;
    }
    for (int i = 0; i < D; i++) from[out[i]] = i;
    return more;
}

/* Seven different boxes with the least total distance from the seven goals; of equals, the one with the most goals in the
   box they were rounded onward to; of equals, the lowest box for the lowest number, then the next. */
static int tl[D][64], tn[D], bestpref, prefer[D], chosen[D], trial[D], restpref[D + 1];
static double tc[D][64], least;
static void look(int i, uint64_t used, double cost, int pref) {
    if (pref + restpref[i] <= bestpref) return;
    if (i == D) { if (cost < least + TINY) { bestpref = pref; memcpy(chosen, trial, sizeof chosen); } return; }
    for (int k = 0; k < tn[i]; k++) if (!(used >> tl[i][k] & 1)) {
        trial[i] = tl[i][k];
        look(i + 1, used | 1ull << tl[i][k], cost + tc[i][k], pref + (tl[i][k] == prefer[i]));
    }
}
static void settle(const double *px, const double *py, const int *want, const int *order, int C, int *final) {
    double u[D + 1] = {0}, v[64] = {0}, c[D][64]; int p[64] = {0}, way[64];
    for (int i = 0; i < D; i++) { prefer[i] = want[order[i]]; for (int j = 0; j < N; j++) { double x = px[order[i]] - j % C, y = py[order[i]] - j / C; c[i][j] = sqrt(x * x + y * y); } }
    for (int i = 1; i <= D; i++) {
        double minv[64]; char seen[64] = {0}; int j0 = 0; p[0] = i;
        for (int j = 0; j <= N; j++) minv[j] = 1e18;
        do {
            seen[j0] = 1; int i0 = p[j0], j1 = 0; double delta = 1e18;
            for (int j = 1; j <= N; j++) if (!seen[j]) {
                double z = c[i0 - 1][j - 1] - u[i0] - v[j];
                if (z < minv[j]) { minv[j] = z; way[j] = j0; }
                if (minv[j] < delta) { delta = minv[j]; j1 = j; }
            }
            for (int j = 0; j <= N; j++) if (seen[j]) { u[p[j]] += delta; v[j] -= delta; } else minv[j] -= delta;
            j0 = j1;
        } while (p[j0]);
        do { int j1 = way[j0]; p[j0] = p[j1]; j0 = j1; } while (j0);
    }
    least = 0;
    for (int j = 1; j <= N; j++) if (p[j]) least += c[p[j] - 1][j - 1];
    restpref[D] = 0;
    for (int i = D - 1; i >= 0; i--) {
        int can = 0; tn[i] = 0;
        for (int j = 0; j < N; j++) if (c[i][j] - u[i + 1] - v[j + 1] < TINY) { tl[i][tn[i]] = j; tc[i][tn[i]++] = c[i][j]; can |= j == prefer[i]; }
        restpref[i] = restpref[i + 1] + can;
    }
    bestpref = -1;                      /* boxes are tried lowest first, so the first with a count is the one to keep */
    look(0, 0, 0, 0);
    for (int i = 0; i < D; i++) final[order[i]] = chosen[i];
}

static long places, off, half, same, empty, sets, repaired, still[6], sized[6];
static uint64_t land(const int *now, const int *ax, const int *ay, int den, int R, int C, int edge, int *want, int *final, double *px, double *py, int *flag) {
    uint64_t m = 0; int bad = 0;
    for (int k = 0; k < D; k++) {
        int g[2], at[2] = {now[k] % C, now[k] / C}, go[2] = {ax[k], ay[k]}, L[2] = {C, R}, box[2], f = 0;
        for (int z = 0; z < 2; z++) {
            int one = 2 * den, p = one * at[z] + 2 * go[z], w = p + den;              /* w: from the strip's left end */
            if (((w % one) + one) % one == 0 && go[z]) f |= 2;
            if (w < 0 || w > one * L[z] || (w == 0 && go[z] < 0) || (w == one * L[z] && go[z] > 0)) f |= 1;
            if (edge == 0) { w = ((w % (one * L[z])) + one * L[z]) % (one * L[z]); if (w == 0 && go[z] < 0) w = one * L[z]; p = w - den; }
            else p = p < 0 ? 0 : p > one * (L[z] - 1) ? one * (L[z] - 1) : p;
            w = p + den;
            box[z] = w / one - (w % one == 0 && go[z] < 0);
            g[z] = p;
        }
        px[k] = g[0] / (2.0 * den); py[k] = g[1] / (2.0 * den);
        int b = box[1] * C + box[0];
        want[k] = b < N ? b : -1;
        if (b >= N) { bad = 1; f |= 4; } else if (m >> b & 1) { bad = 1; f |= 8; } else m |= 1ull << b;
        flag[k] = f; places++; off += f & 1; half += f >> 1 & 1; empty += f >> 2 & 1; same += f >> 3 & 1;
    }
    sets++; repaired += bad;
    if (!bad) { memcpy(final, want, D * sizeof *final); return m; }
    int order[D] = {0, 1, 2, 3, 4, 5, 6};
    for (int i = 1; i < D; i++) for (int j = i; j && now[order[j]] < now[order[j - 1]]; j--) { int z = order[j]; order[j] = order[j - 1]; order[j - 1] = z; }
    settle(px, py, want, order, C, final);
    m = 0;
    for (int k = 0; k < D; k++) m |= 1ull << final[k];
    return m;
}
static double lay[2][64];               /* the two rules' values for every box; larger is later in the ranking */
static uint64_t last7(const double *v, uint64_t top, int *cut) {
    uint64_t w = 0; double edge = 0;
    for (int n = 0; n < D; n++) {
        int b = -1;
        for (int j = N - 1; j >= 0; j--) if (!((top | w) >> j & 1) && (b < 0 || v[j] > v[b] + TINY)) b = j;
        w |= 1ull << b; edge = v[b];
    }
    *cut = 0;
    for (int j = 0; j < N; j++) if (!((top | w) >> j & 1) && fabs(v[j] - edge) < TINY) *cut = 1;
    return w;
}
static long left_tied;                  /* sets by cost whose edge is still a tie when equal costs are settled by density */
static uint64_t cost7(uint64_t top) {
    uint64_t w = 0; int b = -1;
    for (int n = 0; n < D; n++) {
        b = -1;
        for (int j = N - 1; j >= 0; j--) if (!((top | w) >> j & 1) && (b < 0 || lay[0][j] > lay[0][b] + TINY ||
            (lay[0][j] > lay[0][b] - TINY && lay[1][j] > lay[1][b] + TINY))) b = j;
        w |= 1ull << b;
    }
    for (int j = 0; j < N; j++) if (!((top | w) >> j & 1) && fabs(lay[0][j] - lay[0][b]) < TINY && fabs(lay[1][j] - lay[1][b]) < TINY) { left_tied++; break; }
    return w;
}
static int DO = 3;
static void worst(const double *px, const double *py, const int *a, uint64_t top, int C, uint64_t *w, int *cut) {
    double sq[D][64], ds[D][64], sw[D][D], b[D] = {0};
    for (int i = 0; i < D; i++) for (int j = 0; j < N; j++) { double x = px[i] - j % C, y = py[i] - j / C; sq[i][j] = x * x + y * y; }
    if (DO & 1) {
        for (int i = 0; i < D; i++) for (int j = 0; j < N; j++) ds[i][j] = sqrt(sq[i][j]);
        for (int i = 0; i < D; i++) { double c = ds[i][a[i]]; for (int j = 0; j < N; j++) ds[i][j] -= c; }
        for (int k = 0; k < D; k++) for (int i = 0; i < D; i++) sw[k][i] = ds[k][a[i]];
        for (int r = 0; r < D - 1; r++) { double c[D]; for (int i = 0; i < D; i++) { c[i] = b[i]; for (int k = 0; k < D; k++) if (sw[k][i] + b[k] < c[i]) c[i] = sw[k][i] + b[k]; } memcpy(b, c, sizeof b); }
        for (int j = 0; j < N; j++) { double m = 1e18; for (int i = 0; i < D; i++) if (ds[i][j] + b[i] < m) m = ds[i][j] + b[i]; lay[0][j] = m; }
        w[0] = last7(lay[0], top, &cut[0]);
    }
    if (DO & 2) {
        for (int j = 0; j < N; j++) { double m = 1e18, z = 0; for (int i = 0; i < D; i++) if (sq[i][j] < m) m = sq[i][j]; for (int i = 0; i < D; i++) z += exp(-.5 * (sq[i][j] - m)); lay[1][j] = .5 * m - log(z); }
        w[1] = last7(lay[1], top, &cut[1]);
        if (DO == 3) w[0] = cost7(top);
    }
}
static double check_cost(const double *px, const double *py, int C, int must) {   /* by trying: the least total with one of the seven made to take box must */
    static double best[1 << D]; static int full = (1 << D) - 1;                    /* boxes one by one, each to one of the seven or to none */
    for (int s = 0; s <= full; s++) best[s] = 1e18;
    best[0] = 0;
    for (int j = 0; j < N; j++) for (int s = full; s >= 0; s--) {
        double b = j == must ? 1e18 : best[s];
        for (int i = 0; i < D; i++) if (s >> i & 1) { double x = px[i] - j % C, y = py[i] - j / C, c = best[s ^ 1 << i] + sqrt(x * x + y * y); if (c < b) b = c; }
        best[s] = b;
    }
    return best[full];
}
static long checked, overlap, cuts[2], wn, wk[2][3], bk[3]; static double worse;
static int kind_of(int b, int R, int C) { int e = (C > 1 && (b % C == 0 || b % C == C - 1)) + (R > 1 && (b / C == 0 || b / C == R - 1)); return e; }
static int points(int m, int s) {       /* m main numbers and, in Oz Lotto, s supplementaries; the highest division only */
    static const int pb[8] = {0, 0, 1, 2, 4, 5, 7, 18};
    if (N == 35) return pb[m];
    if (m == 3) return s > 0;
    if (m == 5 || m == 6) return (m == 5 ? 3 : 5) + (s > 0);
    return m == 7 ? 14 : m == 4 ? 2 : 0;
}
static void world(int kind, double q) {
    int R = 7, C = N == 35 ? 5 : 7, vx[D] = {0}, vy[D] = {0};
    for (int t = 0; t < T; t++) {
        int now[D], set[D] = {0}; uint64_t used = 0;
        for (int k = 0; kind && t > 1 && k < D; k++) if (rnd() < q) {
            int c = d[t - 1][k] % C + vx[k], r = d[t - 1][k] / C + vy[k];
            if (kind == 1) { c = ((c % C) + C) % C; r = ((r % R) + R) % R; }
            else { c = c < 0 ? 0 : c > C - 1 ? C - 1 : c; r = r < 0 ? 0 : r > R - 1 ? R - 1 : r; }
            int b = r * C + c;
            if (b < N && !(used >> b & 1)) { now[k] = b; used |= 1ull << b; set[k] = 1; }
        }
        for (int k = 0; k < D; k++) if (!set[k]) {
            int v; do v = (int)(rnd() * N); while (used >> v & 1);
            now[k] = v; used |= 1ull << v;
            if (t) { vx[k] = v % C - d[t - 1][k] % C; vy[k] = v / C - d[t - 1][k] / C; }
        }
        memcpy(d[t], now, sizeof now);
    }
    for (int t = 0; t < T; t++) for (int i = D - 1; i > 0; i--) { int j = (int)(rnd() * (i + 1)), x = d[t][i]; d[t][i] = d[t][j]; d[t][j] = x; }
}
static uint64_t mask[MAXL * 50][MAXT];
static long long times[MAXL * 50][4][64], squares[MAXL * 50][4][64], beyond[MAXL * 50][4];
static int once[MAXL * 50][4][64];
static unsigned char hit[MAXL * 50][MAXT], pt[MAXL * 50][MAXT];
int main(int argc, char **argv) {
    N = atoi(argv[1]); T = atoi(argv[2]);
    int H = atoi(argv[3]), kind = atoi(argv[5]), masks = 0, WR = argc > 7 && argv[7][0] == 'W', space = argc > 7 && argv[7][0] == 'S'; double q = atof(argv[6]);
    rows = argc > 7 && argv[7][0] == 'R';
    uint64_t first = strtoull(argv[4], NULL, 10); if (argc > 8) DO = atoi(argv[8]);
    static int low[2][MAXL * 50];
    for (int r = 1; r < N; r++) { int c = (N + r - 1) / r; if ((N + c - 1) / c == r) { RR[NL] = r; CC[NL++] = c; } }  /* N x 1 is 1 x N */
    int M = NL * 50;                    /* the published order: layout, way, x, then comes back before stops */
    for (int h = 0; h < H; h++) {
        uint64_t drawn[MAXT], extra[MAXT];
        rs = ((first + h) * 2 + (N == 47)) * 0xD1342543DE82EF95ull; rnd(); rs ^= rs >> 29; memset(low, 0, sizeof low);
        world(kind, q);
        for (int t = 0; t < T; t++) {
            drawn[t] = extra[t] = 0;
            for (int k = 0; k < D; k++) drawn[t] |= 1ull << d[t][k];
            for (int n = 0, k = 0; n < N; n++) if (drawn[t] >> n & 1) up[t][k++] = n;
        }
        uint64_t kept = rs;             /* the three supplementaries are from a stream of their own */
        rs = kept ^ 0x5851F42D4C957F2Dull;
        for (int t = 0; t < T; t++) while (N == 47 && __builtin_popcountll(extra[t]) < 3) { uint64_t bit = 1ull << (int)(rnd() * N); if (!(drawn[t] & bit)) extra[t] |= bit; }
        rs = kept;
        if (masks || rows) for (int t = 0; t < T; t++) {
            printf("DRAW %d", t); for (int k = 0; k < D; k++) printf(" %d", d[t][k] + 1);
            for (int n = 0; n < N; n++) if (extra[t] >> n & 1) printf(" %d", n + 1);
            printf("\n");
        }
        for (int L = 0; L < NL; L++) for (int P = 0; P < 5; P++) {
            int R = RR[L], C = CC[L], (*g)[D] = P == 2 ? d : up; static int from[MAXT][D];
            if (P < 4) for (int t = 1; t < T; t++) {
                int tie = pair(g[t - 1], g[t], C, P, from[t]);
                if (rows) for (int k = 0; k < D; k++) printf("LINK %d %d %d %d %d %d\n", L, P, t, g[t][k] + 1, g[t - 1][from[t][k]] + 1, tie);
            }
            for (int t = 5; t < T; t++) {
                int back[D], cx = 0, cy = 0;
                for (int k = 0; k < D; k++) { back[k] = k; cx += g[t][k] % C; cy += g[t][k] / C; }
                for (int x = 1; x <= 5; x++) {
                    int ax[D], ay[D], ox = 0, oy = 0, old[D];
                    for (int k = 0; k < D; k++) {
                        if (P < 4) back[k] = from[t - x + 1][back[k]];
                        old[k] = g[t - x][P < 4 ? back[k] : k];
                        ax[k] = g[t][k] % C - old[k] % C; ay[k] = g[t][k] / C - old[k] / C;
                        ox += old[k] % C; oy += old[k] / C;
                    }
                    if (P == 4) for (int k = 0; k < D; k++) { ax[k] = cx - ox; ay[k] = cy - oy; }
                    for (int e = 0; e < 2; e++) {
                        int want[D], final[D], flag[D], m = ((L * 5 + P) * 5 + x - 1) * 2 + e; double px[D], py[D];
                        uint64_t f = land(g[t], ax, ay, P == 4 ? 7 * x : x, R, C, e, want, final, px, py, flag);
                        mask[m][t + 1] = f; sized[x]++; still[x] += f == drawn[t];
                        if (t + 1 < T) { hit[m][t + 1] = __builtin_popcountll(f & drawn[t + 1]); pt[m][t + 1] = points(hit[m][t + 1], __builtin_popcountll(f & extra[t + 1])); }
                        if (WR && t + 1 < T) {
                            uint64_t w[2] = {0}; int cut[2] = {0};
                            worst(px, py, final, f, C, w, cut);
                            for (int z = 0; z < 2; z++) if (DO >> z & 1) { low[z][m] += __builtin_popcountll(w[z] & drawn[t + 1]); cuts[z] += cut[z]; if ((w[z] & f) || __builtin_popcountll(w[z]) != D) { fprintf(stderr, "FAULT\n"); return 1; } }
                            if (DO == 3) { overlap += __builtin_popcountll(w[0] & w[1]); wn++; }
                            if (R == 7 && C == (N == 35 ? 5 : 7)) for (int j = 0; j < N; j++) { bk[kind_of(j, R, C)]++; for (int z = 0; z < 2; z++) if (w[z] >> j & 1) wk[z][kind_of(j, R, C)]++; }
                            if ((DO & 1) && h == 0 && t % 97 == 6) { double base = check_cost(px, py, C, -1); for (int j = 0; j < N; j++) if (!(f >> j & 1)) { double z = fabs(check_cost(px, py, C, j) - base - lay[0][j]); if (z > worse) worse = z; checked++; } }
                        }
                        if (space && t + 1 < T) for (int k = 0; k < D; k++) {
                            int den = P == 4 ? 7 * x : x, gx = 2 * (g[t][k] % C * den + ax[k]), gy = 2 * (g[t][k] / C * den + ay[k]);
                            once[m][0][g[t][k] + 1]++; once[m][1][want[k] + 1]++; once[m][2][final[k] + 1]++;
                            if (drawn[t + 1] >> final[k] & 1) once[m][3][final[k] + 1]++;
                            beyond[m][0] += gx <= -den; beyond[m][1] += gx >= 2 * den * C - den; beyond[m][2] += gy <= -den; beyond[m][3] += gy >= 2 * den * R - den;
                        }
                        if (masks) printf("MASK %d %d %llu\n", m, t + 1, (unsigned long long)f);
                        if (rows) for (int k = 0; k < D; k++)
                            printf("LAND %d %d %d %d %d %d %.17g %.17g %d %d %d\n", m, t + 1, g[t][k] + 1, P < 4 ? old[k] + 1 : 0, ax[k], ay[k], px[k], py[k], want[k] + 1, final[k] + 1, flag[k]);
                    }
                }
            }
        }
        if (space) for (int m = 0; m < M; m++) for (int s = 0; s < 4; s++) for (int b = 0; b <= N; b++) {
            long long z = once[m][s][b]; times[m][s][b] += z; squares[m][s][b] += z * z; once[m][s][b] = 0;
        }
        int sh[MAXL * 50] = {0}, sp[MAXL * 50] = {0}, got[4] = {0}, last[2] = {0}, bh = 0, bp = 0, differ = 0;
        for (int t = 6; t < T; t++) {
            if (t >= 56) {              /* the first 50 forecasts are only scored; every choice uses draws before t alone */
                int a = 0, b = 0;
                for (int m = 1; m < M; m++) {
                    if (sh[m] > sh[a] || (sh[m] == sh[a] && sp[m] > sp[a])) a = m;
                    if (sp[m] > sp[b] || (sp[m] == sp[b] && sh[m] > sh[b])) b = m;
                }
                got[0] += hit[a][t]; got[1] += pt[a][t]; got[2] += hit[b][t]; got[3] += pt[b][t]; differ += a != b;
                if (masks) printf("FOLLOW %d %d %d\n", t, a, b);
            }
            for (int m = 0; m < M; m++) { sh[m] += hit[m][t]; sp[m] += pt[m][t]; }
            int m = __builtin_popcountll(drawn[t - 1] & drawn[t]);
            last[0] += m; last[1] += points(m, __builtin_popcountll(drawn[t - 1] & extra[t]));
        }
        for (int m = 0; m < M; m++) { if (sh[m] > bh) bh = sh[m]; if (sp[m] > bp) bp = sp[m]; }
        if (masks) for (int m = 0; m < M; m++) printf("TOTAL %d %d %d\n", m, sh[m], sp[m]);
        if (WR) { int a = 1 << 30, b = 1 << 30, l[2] = {1 << 30, 1 << 30}, g[2] = {0};
            for (int m = 0; m < M; m++) { if (sh[m] < a) a = sh[m]; if (sp[m] < b) b = sp[m]; for (int z = 0; z < 2; z++) { if (low[z][m] < l[z]) l[z] = low[z][m]; if (low[z][m] > g[z]) g[z] = low[z][m]; } }
            printf("%d %d %d %d %d %d\n", a, b, l[0], g[0], l[1], g[1]); }
    }
    if (space) for (int m = 0; m < M; m++) {
        printf("OFF %d %lld %lld %lld %lld\n", m, beyond[m][0], beyond[m][1], beyond[m][2], beyond[m][3]);
        for (int s = 0; s < 4; s++) for (int b = 0; b <= N; b++) if (b || times[m][s][b]) printf("SPACE %d %d %d %lld %lld\n", m, s, b, times[m][s][b], squares[m][s][b]);
    }
    if (WR && DO == 3) {
        fprintf(stderr, "%ld costs tried the long way, largest difference %.1g\n", checked, worse);
        fprintf(stderr, "numbers in both WORST sevens: %.2f of 7; WORST decided by a tie at its edge: cost %.1f, density %.1f, cost with equal costs settled by density %.1f (in 100)\n", 1. * overlap / wn, 100. * cuts[0] / wn, 100. * cuts[1] / wn, 100. * left_tied / wn);
        for (int z = 0; z < 2; z++) { double tot = wk[z][0] + wk[z][1] + wk[z][2], bt = bk[0] + bk[1] + bk[2]; fprintf(stderr, "square-ish matrix, share of WORST by %s against an even share: inside %.2f, edge %.2f, corner %.2f\n", z ? "density" : "cost", wk[z][0] / tot / (bk[0] / bt), wk[z][1] / tot / (bk[1] / bt), wk[z][2] / tot / (bk[2] / bt)); }
    }
    fprintf(stderr, "LANDINGS (every way and both edge rules): off the chart %.1f, exactly between boxes %.1f, on an empty box %.1f, on "
            "another's box %.1f; sets of seven needing the joint rule %.1f (in 100)\n", 100. * off / places, 100. * half / places, 100. * empty / places, 100. * same / places, 100. * repaired / sets);
    fprintf(stderr, "PAIRS OF DRAWS with more than one best pairing: least distance %.0f, least squares %.0f, greatest %.0f (in 100)\n",
            100. * tied[0] / pairs[0], 100. * tied[1] / pairs[1], 100. * tied[3] / pairs[3]);
    fprintf(stderr, "FORECASTS that are the last draw again, by arrows averaged, 1 to 5:");
    for (int x = 1; x <= 5; x++) fprintf(stderr, " %.1f", 100. * still[x] / sized[x]);
    fprintf(stderr, " (in 100)\n");
    return 0;
}
