/* R-062B (PCF): one piece of one particle's path, for every repeat still flying, in C. A trial, called by b_whole_speed.py.
   It does all that the NumPy form does: catches, the bins of the chances, and which flights passed a circle already taken.
   Numbers in, numbers out: no file, no clock, no database, and it never asks for more: the caller sees to it beforehand that
   each repeat has at least one random number left for every box of the piece. */
#include <stdint.h>

/* flying: the repeats still flying, `many` of them; those that are caught are taken out, and the number left is given back.
   way: for each of them the row of near and number it follows.  near, number: rows x width.  radius: each number's own.
   dice: repeats x columns.  used, taken, through, caught: each repeat's own.  bins: 11 x asked, caught, expected, taken. */
int64_t piece(int64_t many, int64_t *flying, int64_t *way, const double *near, const int64_t *number, int64_t width,
              const double *radius, int64_t numbers, const double *dice, int64_t columns, int64_t *used, uint8_t *taken,
              uint8_t *through, int64_t *caught, int64_t particles, int64_t particle, double *bins) {
    int64_t left = 0;
    for (int64_t i = 0; i < many; i++) {
        int64_t repeat = flying[i], row = way[i], got = -1;
        const double *off = near + row * width, *mine = dice + repeat * columns;
        const int64_t *of = number + row * width;
        uint8_t *mine_taken = taken + repeat * numbers;
        for (int64_t s = 0; s < width && got < 0; s++) {
            int64_t one = of[s];
            if (!(off[s] < radius[one])) continue;
            double chance = 1 - off[s] / radius[one];
            double *bin = bins + 4 * (chance == 1 ? 10 : (int64_t) (10 * chance));
            if (mine_taken[one]) { bin[3]++; through[repeat] = 1; continue; }
            bin[0]++;
            bin[2] += chance;
            if (mine[used[repeat]++] < chance) { bin[1]++; got = one; }
        }
        if (got >= 0) { mine_taken[got] = 1; caught[repeat * particles + particle] = got; }
        else { flying[left] = repeat; way[left++] = row; }
    }
    return left;
}
