/* PCF (R-062): ONE flight routine for A and for B, in C. A trial, called by one_routine.py.
   It is given a list of runs. Each run says which setting it belongs to and which row of random numbers is its own; so A hands over one
   run for each of its recipes, and B many runs of one setting. Each run flies to TOP, or on until WORST is left, and where each flight
   ended is noted if that is asked for (A). Numbers in, numbers out: no file, no clock, no database, no library.
   A run that needs a piece of path or random numbers that are not there yet stops just there and says so; the caller adds them and calls
   again, and the run goes on from the same place. So no flight is ever cut short. */
#include <stdint.h>

enum { FINISHED = 0, WANTS_PATH = 1, WANTS_NUMBERS = 2, BINS = 11, FACTS = 4, TALLIES = 3 };

/* THE BOARD AND THE RULE  particles, numbers: how many.  flights: how many each run is to have made when it is finished (the particles for
     TOP; the numbers less the particles for WORST too).  parts: the pieces of path that make one launch.
   THE PATHS  near, number, width, made: [path x pieces + piece].  near and number have a row for each direction (one, unless way is
     given) and width columns; made says which directions are filled in, and is nothing where all are.
   THE SETTINGS  path: settings x particles, each particle's path.  radius: settings x numbers.
   THE RUNS  setting, row: each run's own.  way: runs x particles, each particle's direction; or nothing.
   THE RANDOM NUMBERS  dice: rows x columns.
   KEPT FROM CALL TO CALL, for each run: done, at, used, taken (x numbers), through.
   FILLED IN  caught, and piece and step (where it ended; may be nothing): runs x room.  bins: settings x (TOP, WORST) x 11 x (asked,
     caught, expected, taken).  tally: settings x (launched again, most launches, passed a taken circle).  wants: for each run.
   GIVEN BACK  how many runs are not finished. */
int64_t fly(int64_t runs, int64_t particles, int64_t numbers, int64_t flights, int64_t parts, int64_t pieces, int64_t room,
            const double *const *near, const int64_t *const *number, const int64_t *width, const uint8_t *const *made,
            const int64_t *path, const double *radius, const int64_t *setting, const int64_t *row, const int64_t *way,
            const double *dice, int64_t columns, int64_t *done, int64_t *at, int64_t *used, uint8_t *taken, uint8_t *through,
            int64_t *caught, int64_t *piece, int64_t *step, double *bins, int64_t *tally, uint8_t *wants) {
    int64_t waiting = 0;
    for (int64_t r = 0; r < runs; r++) {
        int64_t its = setting[r], *told = tally + its * TALLIES;
        const double *mine = dice + row[r] * columns, *reach = radius + its * numbers;
        uint8_t *gone = taken + r * numbers;
        wants[r] = FINISHED;
        while (done[r] < flights) {
            int64_t p = done[r] % particles, slot = path[its * particles + p] * pieces + at[r], turn = way ? way[r * particles + p] : 0;
            int64_t got = -1, s;
            if (at[r] >= pieces || !near[slot] || (made[slot] && !made[slot][turn])) { wants[r] = WANTS_PATH; break; }
            if (used[r] + width[slot] > columns) { wants[r] = WANTS_NUMBERS; break; }
            const double *off = near[slot] + turn * width[slot];
            const int64_t *of = number[slot] + turn * width[slot];
            double *sorted = bins + (2 * its + (done[r] >= particles)) * BINS * FACTS;
            for (s = 0; s < width[slot]; s++) {
                int64_t one = of[s];
                if (!(off[s] < reach[one])) continue;
                double chance = 1 - off[s] / reach[one];
                double *bin = sorted + FACTS * (chance == 1 ? 10 : (int64_t) (10 * chance));
                if (gone[one]) { bin[3]++; through[r] = 1; continue; }
                bin[0]++;
                bin[2] += chance;
                if (mine[used[r]++] < chance) { bin[1]++; got = one; break; }
            }
            if (got < 0) { at[r]++; continue; }
            int64_t place = r * room + done[r], launches = at[r] / parts + 1;
            gone[got] = 1;
            caught[place] = got;
            if (piece) { piece[place] = at[r]; step[place] = s; }
            told[0] += launches > 1;
            if (launches > told[1]) told[1] = launches;
            told[2] += through[r];
            through[r] = 0;
            at[r] = 0;
            done[r]++;
        }
        waiting += wants[r] != FINISHED;
    }
    return waiting;
}
