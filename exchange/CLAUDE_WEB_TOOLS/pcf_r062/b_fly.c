/* R-062B (PCF): the flying alone, in C. A throwaway trial, called by b_in_c.py. Numbers in, numbers out: no file, no clock, no database.
   Every repeat goes along its own row of random numbers, and only a circle that is still free uses one. */
#include <stdint.h>

/* who: the repeats to fly (many of them).  near, number: for each particle the boxes along its paths, in order, paths x steps.
   way: repeats x particles, which path; or nothing when each particle has one.  radius: each number's own; the last is 0, for no box.
   dice: repeats x columns.  caught: repeats x particles, filled in.  ran_out: 1 where a path was too short, 2 where a row
   of random numbers was. */
void fly(int64_t many, const int64_t *who, int64_t particles, const int64_t *steps, const double *const *near,
         const int32_t *const *number, const int32_t *way, const double *radius, const double *dice, int64_t columns,
         int32_t *caught, uint8_t *ran_out) {
    for (int64_t i = 0; i < many; i++) {
        int64_t repeat = who[i], used = 0;
        const double *mine = dice + repeat * columns;
        uint8_t taken[64] = {0};
        ran_out[repeat] = 0;
        for (int64_t p = 0; p < particles && !ran_out[repeat]; p++) {
            int64_t from = way ? way[repeat * particles + p] * steps[p] : 0;
            const double *off = near[p] + from;
            const int32_t *of = number[p] + from;
            int32_t got = -1;
            for (int64_t s = 0; s < steps[p] && got < 0; s++) {
                int32_t one = of[s];
                if (off[s] >= radius[one] || taken[one]) continue;
                if (used == columns) { ran_out[repeat] = 2; break; }
                if (mine[used++] < 1 - off[s] / radius[one]) got = one;
            }
            if (got < 0) { if (!ran_out[repeat]) ran_out[repeat] = 1; break; }
            taken[got] = 1;
            caught[repeat * particles + p] = got;
        }
    }
}
