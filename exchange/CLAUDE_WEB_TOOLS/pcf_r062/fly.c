/* R-062 (PCF): particles that fly straight on until a field catches them. Built by any_angle.py; a trial, on invented draws only.
   The board is laid out again and again, so a path is a straight line over whole numbers of boxes; a box's number is found by wrapping or
   by bouncing. Each field met is asked once, at the path's closest point: chance 1 at the centre, straight down to 0 at the radius. */
#include <math.h>
#include <stdint.h>

static uint64_t state;
static double chance(void) {                                   /* splitmix64; from 0 to just under 1 */
    uint64_t z = (state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return (double)((z ^ (z >> 31)) >> 11) * 0x1.0p-53;
}
static int fold(long v, int n, int bounce) {
    int period = bounce ? 2 * n : n;
    int m = (int)(((v % period) + period) % period);
    return m < n ? m : 2 * n - 1 - m;
}

/* moves: for each of the 7 particles, count[k] moves (down, across), beginning at first[k].  start: 7 numbers from 0.
   radius: each number's own.
   loose: 1 if a particle starts anywhere in its box and aims at anywhere in the box it goes to, 0 for centre to centre.
   taken: tickets x 7.  told: fields asked, boxes flown, distance from the centre as a part of the radius (sums over captures), captures,
   captures within a thousandth of the centre, never caught. */
void fly(int tickets, int rows, int cols, int numbers, const int *start, const int *first, const int *count, const double *moves,
         const double *radius, int bounce, int loose, double far, uint64_t seed, int *taken, double *told) {
    double widest = 0;
    for (int n = 0; n < numbers; n++) if (radius[n] > widest) widest = radius[n];
    state = seed;
    for (int t = 0; t < tickets; t++) {
        char used[64] = {0};
        for (int k = 0; k < 7; k++) {
            int own_row = start[k] / cols, own_col = start[k] % cols, got = -1;
            const double *move = moves + 2 * (first[k] + (int)(chance() * count[k]));
            double y = own_row, x = own_col, dy = move[0], dx = move[1];
            if (loose) {
                double sy = chance() - .5, sx = chance() - .5;
                y += sy; x += sx;
                dy += chance() - .5 - sy; dx += chance() - .5 - sx;
            }
            double length = hypot(dy, dx);
            if (length < 1e-9) { double turn = 6.283185307179586 * chance(); dy = sin(turn); dx = cos(turn); length = 1; }
            dy /= length; dx /= length;
            int flat = fabs(dx) >= fabs(dy);                   /* walk along the longer way, one row or column of boxes at a time */
            double a = flat ? x : y, b = flat ? y : x, da = flat ? dx : dy, db = flat ? dy : dx;
            int way = da > 0 ? 1 : -1, held = 0;
            struct { double along, off; int number; } met[64];             /* fields met and not yet asked, in the order of the path */
            for (long A = way > 0 ? (long)ceil(a - 1) : (long)floor(a + 1); got < 0 && fabs((double)A - a) < far; A += way) {
                double here = b + (A - a) * db / da;
                for (long B = (long)ceil(here - widest / fabs(da)); B <= (long)floor(here + widest / fabs(da)); B++) {
                    double along = (A - a) * da + (B - b) * db, off = fabs((B - b) * da - (A - a) * db);
                    long row = flat ? B : A, col = flat ? A : B;
                    if (along <= 1e-12 || (row == own_row && col == own_col)) continue;
                    int number = fold(row, rows, bounce) * cols + fold(col, cols, bounce);
                    if (number >= numbers || off > radius[number] - 1e-12) continue;   /* its edge: no chance */
                    int at = held++;
                    for (; at > 0 && met[at - 1].along > along; at--) met[at] = met[at - 1];
                    met[at].along = along; met[at].off = off; met[at].number = number;
                }
                /* the next row or column can hold nothing nearer than this, so all that is nearer can be asked now */
                double sure = (fabs((double)(A + way) - a) - widest * fabs(db)) / fabs(da);
                int asked = 0;
                for (; asked < held && met[asked].along < sure && got < 0; asked++) {
                    int number = met[asked].number;
                    if (used[number]) continue;
                    told[0] += 1;
                    if (chance() < 1 - met[asked].off / radius[number]) {
                        got = number;
                        told[1] += met[asked].along; told[2] += met[asked].off / radius[number];
                        told[3] += 1; told[4] += met[asked].off / radius[number] < .001;
                    }
                }
                for (int k2 = asked; k2 < held; k2++) met[k2 - asked] = met[k2];
                held -= asked;
            }
            if (got < 0) {
                told[5] += 1;
                do got = (int)(chance() * numbers); while (used[got]);
            }
            used[got] = 1;
            taken[7 * t + k] = got;
        }
    }
}
