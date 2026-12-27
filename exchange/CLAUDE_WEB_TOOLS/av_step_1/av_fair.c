/* AV, average vectors: the whole experiment on INVENTED FAIR histories, fast, to find what luck gives.
   It works to the rules of exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 2 to 6, as the
   study's own Python does (a_p_r_i_r_DEV/DB/AV), but by its own ways: the least total distance by the Hungarian method
   with its prices, the pairings by one table a pair. compare_with_python.py holds the two together number by number.
   No real draw is read or can be: the draws are made here, from the game and the history's number alone.

   Build: gcc -O3 -march=native -o av_fair av_fair.c -lm
   Run:   ./av_fair POWERBALL|OZLOTTO <first history> <last history> <WORST up to history> SUMMARY > a_file
              A line for each history: its number, 14 totals, and 8 more of WORST or 8 empty places. Then, for the
              histories together, PLACE lines: setting (or M and a matrix), stage, place, the sum, the sum of squares.
          ./av_fair POWERBALL|OZLOTTO <history> <history> <WORST up to> ROWS <a name for the files>
              Everything of one history, as whole numbers of 64 bits, in four files: .links, .lands, .sets, .follow.
          ./av_fair POWERBALL|OZLOTTO <first history> <last history> <WORST up to history> LATER <draws further> > a_file
              The same histories gone on with for that many draws past 1597 or 1714, and every total as it stood after
              each last draw from there on: COUNT lines: the total's place in the summary's line (0 to 21), how many
              draws further, the value, in how many of the histories. Then the PLACE lines of the full length. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define D 7
#define MAXT 640
#define MAXF 128                                        /* the most draws further, and one */
#define MAXV 2048                                       /* more than any total can be */
#define MAXN 48
#define MAXL 16
#define MAXM (MAXL * 50)
#define EQUAL 1e-10
#define EACH(i, n) for (int i = 0; i < (n); i++)
typedef uint64_t u64;
typedef int64_t i64;

static int N, T, OZ, NL, M, RR[MAXL], CC[MAXL];
static int B;                                           /* the draws to 1597 or 1714: a history's first part */
static int order[MAXT][D], mains[MAXT][D];              /* a draw's numbers from 0, as they came and from the lowest */
static u64 drawn[MAXT], extra[MAXT];

/* ---- the invented draws: splitmix64, whole numbers throughout ---- */
static u64 state;
static int below(int many) {
    u64 z = (state += 0x9E3779B97F4A7C15ull);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
    return (int)(((z ^ (z >> 31)) >> 11) * (u64)many >> 53);
}
static void make_mains(int t) {
    drawn[t] = extra[t] = 0;
    for (int k = 0; k < D;) { int n = below(N); if (!(drawn[t] >> n & 1)) { drawn[t] |= 1ull << n; order[t][k++] = n; } }
    for (int n = 0, k = 0; n < N; n++) if (drawn[t] >> n & 1) mains[t][k++] = n;
}
static void make_others(int t) {
    while (OZ && __builtin_popcountll(extra[t]) < 3) { u64 bit = 1ull << below(N); if (!(drawn[t] & bit)) extra[t] |= bit; }
}
static void make_history(i64 number) {
    state = (2 * (u64)number + OZ) * 0xD1342543DE82EF95ull;
    /* the first part: every draw's mains, then every draw's supplementaries; past it, one whole draw after another */
    EACH(t, B) make_mains(t);
    EACH(t, B) make_others(t);
    for (int t = B; t < T; t++) { make_mains(t); make_others(t); }
}

/* ---- pairings. from[k of b] = i of a. way: 0 least distance, 1 least squares, 2 order drawn, 3 greatest distance ---- */
static int pair(const int *a, const int *b, int C, int way, int *from) {
    double cost[D][D], best[1 << D];
    int used = 0, more = 0;
    if (way == 2) {
        int out[D];
        EACH(i, D) { out[i] = -1; EACH(j, D) if (a[i] == b[j]) { out[i] = j; used |= 1 << j; } }
        for (int i = 0, f = 0; i < D; i++) if (out[i] < 0) { while (used >> f & 1) f++; out[i] = f++; }
        EACH(i, D) from[out[i]] = i;
        return 0;
    }
    EACH(i, D) EACH(j, D) {
        double x = a[i] % C - b[j] % C, y = a[i] / C - b[j] / C, s = x * x + y * y;
        cost[i][j] = a[i] == b[j] ? (way == 1 ? -32768 : -1024) : way == 1 ? s : way == 0 ? sqrt(s) : -sqrt(s);
    }
    best[(1 << D) - 1] = 0;
    for (int s = (1 << D) - 2; s >= 0; s--) {
        int i = __builtin_popcount(s);
        best[s] = 1e9;
        EACH(j, D) if (!(s >> j & 1)) { double c = cost[i][j] + best[s | 1 << j]; if (c < best[s]) best[s] = c; }
    }
    for (int s = 0, i = 0; i < D; i++) {
        int found = -1;
        EACH(j, D) if (!(s >> j & 1) && cost[i][j] + best[s | 1 << j] < best[s] + EQUAL) { if (found < 0) found = j; else more = 1; }
        from[found] = i;
        s |= 1 << found;
    }
    return more;
}

/* ---- seven different boxes at the least total distance: the Hungarian method; then, among all that are as good, the one
   that keeps the most wanted boxes, and of equals the lowest box for the lowest number, then the next ---- */
static double dist[D][MAXN], least, tcost[D][MAXN];
static int tbox[D][MAXN], tn[D], most, want7[D], chosen7[D], trial7[D], can[D + 1];
static void look(int i, u64 used, double cost, int kept) {
    if (kept + can[i] <= most) return;
    if (i == D) { if (cost < least + EQUAL) { most = kept; memcpy(chosen7, trial7, sizeof chosen7); } return; }
    EACH(k, tn[i]) if (!(used >> tbox[i][k] & 1)) {
        trial7[i] = tbox[i][k];
        look(i + 1, used | 1ull << tbox[i][k], cost + tcost[i][k], kept + (tbox[i][k] == want7[i]));
    }
}
static void settle(int *given) {
    double u[D + 1] = {0}, v[MAXN + 1] = {0};
    int p[MAXN + 1] = {0}, way[MAXN + 1];
    for (int i = 1; i <= D; i++) {
        double low[MAXN + 1]; char seen[MAXN + 1] = {0}; int j0 = 0;
        p[0] = i;
        EACH(j, N + 1) low[j] = 1e18;
        do {
            int i0 = p[j0], j1 = 0; double step = 1e18;
            seen[j0] = 1;
            for (int j = 1; j <= N; j++) if (!seen[j]) {
                double z = dist[i0 - 1][j - 1] - u[i0] - v[j];
                if (z < low[j]) { low[j] = z; way[j] = j0; }
                if (low[j] < step) { step = low[j]; j1 = j; }
            }
            EACH(j, N + 1) if (seen[j]) { u[p[j]] += step; v[j] -= step; } else low[j] -= step;
            j0 = j1;
        } while (p[j0]);
        do { int j1 = way[j0]; p[j0] = p[j1]; j0 = j1; } while (j0);
    }
    least = 0;
    for (int j = 1; j <= N; j++) if (p[j]) least += dist[p[j] - 1][j - 1];
    can[D] = 0;
    for (int i = D - 1; i >= 0; i--) {
        int keeps = 0;
        tn[i] = 0;
        EACH(j, N) if (dist[i][j] - u[i + 1] - v[j + 1] < EQUAL) { tbox[i][tn[i]] = j; tcost[i][tn[i]++] = dist[i][j]; keeps |= j == want7[i]; }
        can[i] = can[i + 1] + keeps;
    }
    most = -1;
    look(0, 0, 0, 0);
    memcpy(given, chosen7, sizeof chosen7);
}

/* ---- WORST. After the seven given, every other number by a measure; the last seven. Rule 0: by what the least total
   distance would grow by if one of the seven had to have the box (the reviewer's chains), equal ones by density. Rule 1:
   by density, the logarithm of the seven soft hills. "Equal" is within EQUAL of the largest still left. ---- */
static double cost_of[MAXN], empty_of[MAXN];
static u64 last_seven(int rule, u64 top, int *equal, int *by_number) {
    u64 out = top; int pick[D + 1];
    EACH(turn, D + 1) {
        double big = -1e18, big2 = -1e18; int b = -1;
        const double *v = rule ? empty_of : cost_of;
        EACH(j, N) if (!(out >> j & 1) && v[j] > big) big = v[j];
        if (!rule) EACH(j, N) if (!(out >> j & 1) && v[j] > big - EQUAL && empty_of[j] > big2) big2 = empty_of[j];
        EACH(j, N) if (!(out >> j & 1) && v[j] > big - EQUAL && (rule || empty_of[j] > big2 - EQUAL)) b = j;
        pick[turn] = b;
        out |= 1ull << b;
    }
    int x = pick[D - 1], y = pick[D], e = fabs(empty_of[x] - empty_of[y]) < EQUAL, c = fabs(cost_of[x] - cost_of[y]) < EQUAL;
    *equal = rule ? e : c;
    *by_number = rule ? e : c && e;
    return (out & ~top) & ~(1ull << y);
}
static void measures(const int *given) {
    double ds[D][MAXN], sw[D][D], b[D] = {0};
    EACH(i, D) EACH(j, N) ds[i][j] = dist[i][j] - dist[i][given[i]];
    EACH(k, D) EACH(i, D) sw[k][i] = ds[k][given[i]];
    EACH(r, D - 1) {
        double c[D];
        EACH(i, D) { c[i] = b[i]; EACH(k, D) if (sw[k][i] + b[k] < c[i]) c[i] = sw[k][i] + b[k]; }
        memcpy(b, c, sizeof b);
    }
    EACH(j, N) {
        double m = 1e18, near = 1e18, z = 0;
        EACH(i, D) { if (ds[i][j] + b[i] < m) m = ds[i][j] + b[i]; if (dist[i][j] < near) near = dist[i][j]; }
        EACH(i, D) z += exp(-.5 * (dist[i][j] * dist[i][j] - near * near));
        cost_of[j] = m;
        empty_of[j] = .5 * near * near - log(z);
    }
}

/* The highest division only, the lowest worth 1, Division 1 double; the Powerball taken as won. */
static int points(int m, int s) {
    static const int pb[8] = {0, 0, 1, 2, 4, 5, 7, 18};
    if (!OZ) return pb[m];
    if (m == 3) return s > 0;
    if (m == 5 || m == 6) return (m == 5 ? 3 : 5) + (s > 0);
    return m == 7 ? 14 : m == 4 ? 2 : 0;
}

/* ---- what is kept of a history, and added up over them ---- */
enum { WANTED, GIVEN, HIT, STAGES };
static unsigned char hit[3][MAXM][MAXT], pts[3][MAXM][MAXT];          /* TOP, WORST by cost, WORST by density */
static u64 seven[MAXM][MAXT];
static int now_at[MAXM][STAGES][MAXN + 1], now_off[MAXM][6], from_at[MAXN + 1], next_at[MAXN + 1];
static i64 box_sum[MAXM][STAGES][MAXN + 1], box_sq[MAXM][STAGES][MAXN + 1], kind_sum[MAXM][STAGES][4], kind_sq[MAXM][STAGES][4];
static i64 off_sum[MAXM][6], off_sq[MAXM][6], num_sum[2][MAXN + 1], num_sq[2][MAXN + 1], mat_sum[MAXL][2][4], mat_sq[MAXL][2][4];
static char kind[MAXL][4][MAXN];                        /* inside, edge, corner, beside an empty box */
static FILE *f_links, *f_lands, *f_sets, *f_follow;

static void write_out(FILE *f, int n, const i64 *v) { fwrite(v, sizeof *v, n, f); }
static void kinds_of(const int *at, int L, i64 *sum, i64 *sq) {
    EACH(q, 4) { i64 z = 0; EACH(j, N) if (kind[L][q][j]) z += at[j + 1]; sum[q] += z; sq[q] += z * z; }
}

/* One setting at one draw: from the seven numbers and their arrows' sums to the seven given, WORST, and the scores. */
static void forecast(int m, int L, int t, const int *old, const int *ax, const int *ay, int den, int edge, int with_worst) {
    int R = RR[L], C = CC[L], given[D], raw[D][2], goal[D][2], bad = 0;
    u64 top = 0;
    EACH(k, D) {
        int at[2] = {mains[t][k] % C, mains[t][k] / C}, go[2] = {ax[k], ay[k]}, len[2] = {C, R}, box[2], any = 0, seam = 0;
        EACH(z, 2) {
            int one = 2 * den, p = one * at[z] + 2 * go[z], w, low = p <= -den, high = p >= one * len[z] - den;
            raw[k][z] = p;
            now_off[m][2 * z] += low; now_off[m][2 * z + 1] += high;
            any |= low | high; seam |= p == -den || p == one * len[z] - den;
            if (edge == 0) { w = (((p + den) % (one * len[z])) + one * len[z]) % (one * len[z]); if (w == 0 && go[z] < 0) w = one * len[z]; }
            else w = (p < 0 ? 0 : p > one * (len[z] - 1) ? one * (len[z] - 1) : p) + den;
            box[z] = w / one - (w % one == 0 && go[z] < 0);
            goal[k][z] = w - den;
        }
        now_off[m][4] += any; now_off[m][5] += seam;
        int b = box[1] * C + box[0];
        want7[k] = b < N ? b : -1;
        if (b >= N || top >> b & 1) bad = 1; else top |= 1ull << b;
        double x = goal[k][0] / (2. * den), y = goal[k][1] / (2. * den);
        EACH(j, N) { double c = x - j % C, r = y - j / C; dist[k][j] = sqrt(c * c + r * r); }
    }
    if (bad) settle(given); else memcpy(given, want7, sizeof given);
    top = 0;
    EACH(k, D) top |= 1ull << given[k];
    u64 set[3] = {top}; int equal[2] = {0}, by_number[2] = {0};
    if (with_worst) { measures(given); EACH(r, 2) set[r + 1] = last_seven(r, top, &equal[r], &by_number[r]); }
    seven[m][t + 1] = top;
    EACH(q, with_worst ? 3 : 1) {
        hit[q][m][t + 1] = __builtin_popcountll(set[q] & drawn[t + 1]);
        pts[q][m][t + 1] = points(hit[q][m][t + 1], __builtin_popcountll(set[q] & extra[t + 1]));
    }
    EACH(k, D) { now_at[m][WANTED][want7[k] + 1]++; now_at[m][GIVEN][given[k] + 1]++; now_at[m][HIT][given[k] + 1] += drawn[t + 1] >> given[k] & 1; }
    if (f_lands) {
        EACH(k, D) write_out(f_lands, 12, (i64[]){m, t + 1, mains[t][k], old ? old[k] : -1, ax[k], ay[k], raw[k][0], raw[k][1], goal[k][0], goal[k][1], want7[k], given[k]});
        write_out(f_sets, 17, (i64[]){m, t + 1, bad, hit[0][m][t + 1], __builtin_popcountll(top & extra[t + 1]), pts[0][m][t + 1], top, set[1], set[2],
            equal[0], by_number[0], equal[1], by_number[1], hit[1][m][t + 1], pts[1][m][t + 1], hit[2][m][t + 1], pts[2][m][t + 1]});
    }
}

/* Every setting at every draw of one history. */
static void whole_walk(int with_worst) {
    static int back[MAXT][D];
    EACH(L, NL) EACH(way, 5) {
        int C = CC[L];
        if (way < 4) for (int t = 1; t < T; t++) {
            int from[D], tie = pair(way == 2 ? order[t - 1] : mains[t - 1], way == 2 ? order[t] : mains[t], C, way, from);
            EACH(k, D) {                                /* as places among the draw's numbers from the lowest */
                int number = (way == 2 ? order : mains)[t][k], old = (way == 2 ? order : mains)[t - 1][from[k]];
                int a = __builtin_popcountll(drawn[t] & ((1ull << number) - 1)), b = __builtin_popcountll(drawn[t - 1] & ((1ull << old) - 1));
                back[t][a] = b;
                if (f_links) write_out(f_links, 6, (i64[]){L, way, t, number, old, tie});
            }
        }
        for (int t = 5; t < T - 1; t++) {
            int at[D], cx = 0, cy = 0;
            EACH(k, D) { at[k] = k; cx += mains[t][k] % C; cy += mains[t][k] / C; }
            for (int x = 1; x <= 5; x++) {
                int old[D], ax[D], ay[D], ox = 0, oy = 0;
                EACH(k, D) { ox += mains[t - x][k] % C; oy += mains[t - x][k] / C; }
                EACH(k, D) {
                    if (way == 4) { ax[k] = cx - ox; ay[k] = cy - oy; continue; }
                    at[k] = back[t - x + 1][at[k]];
                    old[k] = mains[t - x][at[k]];
                    ax[k] = mains[t][k] % C - old[k] % C; ay[k] = mains[t][k] / C - old[k] / C;
                }
                EACH(e, 2) forecast(((L * 5 + way) * 5 + x - 1) * 2 + e, L, t, way < 4 ? old : NULL, ax, ay, way == 4 ? 7 * x : x, e, with_worst);
            }
        }
    }
}

/* The scoreboard, the followers, and the history's totals; one line of the summary, or the totals as they stood after each
   last draw from the end of the first part on, counted. */
static int stood[22][MAXF][MAXV];
static void totals(i64 number, int with_worst, int say, int later) {
    static int sum[6][MAXM];
    int got[4] = {0}, last[4] = {0}, one = 0, same = 0;
    memset(sum, 0, sizeof sum);
    for (int t = 6; t < T; t++) {
        if (t >= 56) {                                  /* the first 50 are only scored; a choice uses the draws before t alone */
            int pick[2], level[2][2];
            EACH(f, 2) {
                const int *first = sum[f], *second = sum[1 - f]; int b = 0, n1 = 0, n2 = 0;
                EACH(m, M) if (first[m] > first[b] || (first[m] == first[b] && second[m] > second[b])) b = m;
                EACH(m, M) if (first[m] == first[b]) { n1++; n2 += second[m] == second[b]; }
                pick[f] = b; level[f][0] = n1; level[f][1] = n2;
                got[2 * f] += hit[0][b][t]; got[2 * f + 1] += pts[0][b][t];
            }
            one += pick[0] == pick[1]; same += seven[pick[0]][t] == seven[pick[1]][t];
            if (f_follow) write_out(f_follow, 7, (i64[]){t, pick[0], pick[1], level[0][0], level[0][1], level[1][0], level[1][1]});
        }
        EACH(m, M) EACH(q, 3) { sum[2 * q][m] += hit[q][m][t]; sum[2 * q + 1][m] += pts[q][m][t]; }
        int m = __builtin_popcountll(drawn[t - 1] & drawn[t]), p = points(m, __builtin_popcountll(drawn[t - 1] & extra[t]));
        last[0] += m; last[1] += p; last[2] += t >= 56 ? m : 0; last[3] += t >= 56 ? p : 0;
        if (later && t >= B - 1) {
            int v[22] = {-1, -1, 1 << 30, 1 << 30, got[0], got[1], got[2], got[3], last[0], last[1], last[2], last[3], one, same};
            EACH(m, M) EACH(z, 2) { if (sum[z][m] > v[z]) v[z] = sum[z][m]; if (sum[z][m] < v[2 + z]) v[2 + z] = sum[z][m]; }
            EACH(q, 4) { v[14 + 2 * q] = 1 << 30; v[15 + 2 * q] = -1; EACH(m, M) { int s = sum[2 + q][m];
                if (s < v[14 + 2 * q]) v[14 + 2 * q] = s; if (s > v[15 + 2 * q]) v[15 + 2 * q] = s; } }
            EACH(q, with_worst ? 22 : 14) { if (v[q] < 0 || v[q] >= MAXV) { fprintf(stderr, "a total past MAXV\n"); exit(1); } stood[q][t - B + 1][v[q]]++; }
        }
    }
    if (!say) return;
    int low[6], high[6];
    EACH(q, 6) { low[q] = high[q] = sum[q][0]; EACH(m, M) { if (sum[q][m] < low[q]) low[q] = sum[q][m]; if (sum[q][m] > high[q]) high[q] = sum[q][m]; } }
    printf("%lld,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d", (long long)number, high[0], high[1], low[0], low[1], got[0], got[1], got[2], got[3],
           last[0], last[1], last[2], last[3], one, same);
    for (int q = 2; q < 6; q++) if (with_worst) printf(",%d,%d", low[q], high[q]); else printf(",,");
    printf("\n");
}

static void add_places(void) {
    EACH(m, M) {
        EACH(s, STAGES) {
            EACH(b, N + 1) { i64 z = now_at[m][s][b]; box_sum[m][s][b] += z; box_sq[m][s][b] += z * z; }
            kinds_of(now_at[m][s], m / 50, kind_sum[m][s], kind_sq[m][s]);
        }
        EACH(q, 6) { i64 z = now_off[m][q]; off_sum[m][q] += z; off_sq[m][q] += z * z; }
    }
    memset(from_at, 0, sizeof from_at); memset(next_at, 0, sizeof next_at);
    for (int t = 5; t < T - 1; t++) EACH(k, D) { from_at[mains[t][k] + 1]++; next_at[mains[t + 1][k] + 1]++; }
    EACH(b, N + 1) { i64 z = from_at[b], y = next_at[b]; num_sum[0][b] += z; num_sq[0][b] += z * z; num_sum[1][b] += y; num_sq[1][b] += y * y; }
    EACH(L, NL) { kinds_of(from_at, L, mat_sum[L][0], mat_sq[L][0]); kinds_of(next_at, L, mat_sum[L][1], mat_sq[L][1]); }
}

static void say_places(void) {
    static const char *stage[] = {"WANTED", "GIVEN", "HIT"}, *kinds[] = {"K0", "K1", "K2", "KE"}, *both[] = {"FROM", "NEXT"};
    static const char *side[] = {"LEFT", "RIGHT", "TOP", "BOTTOM", "ANY", "SEAM"};
    EACH(L, NL) EACH(w, 2) {
        for (int b = 1; b <= N; b++) printf("PLACE,M%d,%s,%d,%lld,%lld\n", L, both[w], b, (long long)num_sum[w][b], (long long)num_sq[w][b]);
        EACH(q, 4) printf("PLACE,M%d,%s,%s,%lld,%lld\n", L, both[w], kinds[q], (long long)mat_sum[L][w][q], (long long)mat_sq[L][w][q]);
    }
    EACH(m, M) {
        EACH(s, STAGES) {
            for (int b = s != WANTED; b <= N; b++) printf("PLACE,%d,%s,%d,%lld,%lld\n", m, stage[s], b, (long long)box_sum[m][s][b], (long long)box_sq[m][s][b]);
            EACH(q, 4) printf("PLACE,%d,%s,%s,%lld,%lld\n", m, stage[s], kinds[q], (long long)kind_sum[m][s][q], (long long)kind_sq[m][s][q]);
        }
        EACH(q, 6) printf("PLACE,%d,RAW,%s,%lld,%lld\n", m, side[q], (long long)off_sum[m][q], (long long)off_sq[m][q]);
    }
}

static FILE *file_named(const char *name, const char *ending) {
    char path[1000];
    snprintf(path, sizeof path, "%s%s", name, ending);
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); exit(1); }
    return f;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "see the top of av_fair.c\n"); return 2; }
    OZ = argv[1][0] == 'O'; N = OZ ? 47 : 35; B = OZ ? 241 : 454;
    i64 first = atoll(argv[2]), last = atoll(argv[3]), worst_to = atoll(argv[4]);
    int say = argv[5][0] == 'S', later = argv[5][0] == 'L', further = later ? atoi(argv[6]) : 0;
    if (further < 0 || further >= MAXF || B + further > MAXT) { fprintf(stderr, "too many draws further\n"); return 2; }
    T = B + further;
    for (int r = 1; r < N; r++) { int c = (N + r - 1) / r; if ((N + c - 1) / c == r) { RR[NL] = r; CC[NL++] = c; } }
    M = NL * 50;
    EACH(L, NL) EACH(j, N) {
        int R = RR[L], C = CC[L], r = j / C, c = j % C, ends = (C > 1 && (c == 0 || c == C - 1)) + (R > 1 && (r == 0 || r == R - 1));
        kind[L][ends][j] = 1;
        for (int e = N; e < R * C; e++) if (abs(e / C - r) <= 1 && abs(e % C - c) <= 1) kind[L][3][j] = 1;
    }
    if (!say && !later) {
        f_links = file_named(argv[6], ".links"); f_lands = file_named(argv[6], ".lands");
        f_sets = file_named(argv[6], ".sets"); f_follow = file_named(argv[6], ".follow");
    }
    for (i64 h = first; h <= last; h++) {
        int with_worst = h <= worst_to;
        memset(hit, 0, sizeof hit); memset(pts, 0, sizeof pts);
        memset(now_at, 0, sizeof now_at); memset(now_off, 0, sizeof now_off);
        make_history(h);
        whole_walk(with_worst);
        totals(h, with_worst, say, later);
        add_places();
    }
    if (later) EACH(q, 22) EACH(f, further + 1) EACH(v, MAXV) if (stood[q][f][v]) printf("COUNT,%d,%d,%d,%d\n", q, f, v, stood[q][f][v]);
    if (say || later) { say_places(); printf("END\n"); }
    else { fclose(f_links); fclose(f_lands); fclose(f_sets); fclose(f_follow); }
    return 0;
}
