/* PCF (R-062): the one flight routine, for A (the single prediction) and for B (the aggregated one).

   WHAT IT DOES. Particles fly one after another, in launch order and round after round. Along its path a particle meets
   circles. At a free one the next random number of its run decides: below the chance at that point it is caught, and
   that number is taken for the rest of the run. Through a taken circle it passes, and no random number is used. A run
   is finished when it has made as many flights as the caller asks for: as many as there are particles for TOP; for
   WORST the same run goes on.

   HOW IT WORKS WITH ITS CALLER (pcf_flight.py). It is given a list of runs: from A one for each recipe of a draw, from
   B the repeats of one setting. Each run names its setting and the row of random numbers that is its own. Paths are
   given in pieces. A run that needs a piece, or random numbers, that are not there yet stops just there and says which;
   the caller adds them and calls again, and the run goes on from the same place. So no flight is ever cut short.

   WHAT IT DOES NOT DO. It opens no file, asks no clock, keeps nothing between calls, uses no library and no other DLL.
   It uses ordinary arithmetic only: build it without fast mathematics and without joined multiply and add, for 64-bit
   Windows (or Linux, for the tests in the cloud), so that every PC gives the same answers.

   The rules: exchange/PCF/DESIGN/PCF_DESIGN.md, section 10; PCF_BASELINE.md FLT-1 to FLT-7, CIR-3, SNG-2. The same
   routine in plain Python, which this one is held to: tests/test_pcf_flight.py. */
#include <stdint.h>

#ifdef _WIN32
#define GIVEN_OUT __declspec(dllexport)
#else
#define GIVEN_OUT
#endif

/* A path that does not come inside a circle's edge by more than this, in boxes, has only touched it, and a touch is no
   meeting. The same as EDGE in pcf_path.py, which says why. */
#define EDGE 1e-9
/* What a run is waiting for when the routine returns. */
enum { FINISHED = 0, WANTS_PATH = 1, WANTS_NUMBERS = 2 };
/* Every time a circle is met, its chance is put in a bin: 0 to 9 by its tenth, and 10 for a path through the centre. A
   bin has four figures: how often a free circle was asked, how often it caught, the sum of those chances, and how often
   a taken one was passed. The flights before and after TOP is whole are counted apart. */
enum { BINS = 11, FIGURES = 4, ENDS = 2, ASKED = 0, CAUGHT = 1, EXPECTED = 2, TAKEN = 3 };
/* What is counted of each setting's flights: launched more than once; the most launches; passed a taken circle. */
enum { TALLIES = 3, AGAIN = 0, MOST = 1, PASSED = 2 };
/* Given back instead of a count when the caller's Work is not as long as this one: the DLL and pcf_flight.py do not
   belong together. Two fields changed about would not be seen so; that is what the known example is for. */
enum { ANOTHER_FORM = -1 };

/* All that goes in and comes out. Every field is 8 bytes long. pcf_flight.py has the same list in the same order. */
typedef struct {
    int64_t size;                       /* of this form in bytes, as the caller knows it */
    /* how much there is */
    int64_t runs, particles, numbers;
    int64_t flights;                    /* how many each run is to have made when it is finished */
    int64_t room;                       /* how many flights a run has room for in caught, end_piece and end_step */
    int64_t pieces_a_launch;
    /* the paths: tables of paths x pieces; for each piece, tables of headings x its width */
    int64_t pieces;
    const double *const *near_by;       /* how near the line comes to each box's centre; infinity where there is none */
    const int64_t *const *number;       /* the number in each box */
    const uint8_t *const *found;        /* whether a heading's boxes are there; no address: nothing of the piece is */
    const int64_t *width;
    /* the settings */
    const int64_t *path;                /* settings x particles: each particle's path */
    const double *radius;               /* settings x numbers */
    /* the runs */
    const int64_t *setting, *row;       /* of each run */
    const int64_t *heading;             /* runs x particles: which heading of the particle's path */
    /* the random numbers: rows x columns */
    const double *random;
    int64_t columns;
    /* how far each run has got, kept by the caller from call to call */
    int64_t *flown;                     /* flights made */
    int64_t *at_piece;                  /* the piece in which the present flight goes on */
    int64_t *used;                      /* random numbers used */
    uint8_t *taken;                     /* runs x numbers */
    uint8_t *passed;                    /* whether the present flight has passed a taken circle */
    /* the answers */
    int64_t *caught;                    /* runs x room: the number that caught each flight */
    int64_t *end_piece, *end_step;      /* runs x room: where each flight ended, or no address if nobody asks */
    double *bins;                       /* settings x ENDS x BINS x FIGURES */
    int64_t *tally;                     /* settings x TALLIES */
    uint8_t *wants;                     /* of each run: FINISHED, WANTS_PATH or WANTS_NUMBERS */
} Work;

/* Fly every run on, as far as what is there allows. Returns how many runs are not finished, or ANOTHER_FORM. */
GIVEN_OUT int64_t pcf_fly(const Work *w) {
    int64_t waiting = 0, run, step;
    if (w->size != (int64_t) sizeof(Work)) return ANOTHER_FORM;
    for (run = 0; run < w->runs; run++) {
        const int64_t setting = w->setting[run];
        const double *random = w->random + w->row[run] * w->columns, *radius = w->radius + setting * w->numbers;
        uint8_t *taken = w->taken + run * w->numbers;
        int64_t *tally = w->tally + setting * TALLIES;
        w->wants[run] = FINISHED;
        while (w->flown[run] < w->flights) {
            const int64_t flight = w->flown[run], particle = flight % w->particles, piece = w->at_piece[run];
            const int64_t place = w->path[setting * w->particles + particle] * w->pieces + piece;
            const int64_t heading = w->heading[run * w->particles + particle];
            const double *near_by;
            const int64_t *number;
            double *bins;
            int64_t caught = -1, width, launches;
            if (piece >= w->pieces || !w->found[place] || !w->found[place][heading]) {
                w->wants[run] = WANTS_PATH;
                break;
            }
            width = w->width[place];
            if (w->used[run] + width > w->columns) {        /* a piece never needs more numbers than it has boxes */
                w->wants[run] = WANTS_NUMBERS;
                break;
            }
            near_by = w->near_by[place] + heading * width;
            number = w->number[place] + heading * width;
            bins = w->bins + (ENDS * setting + (flight >= w->particles)) * BINS * FIGURES;
            for (step = 0; step < width; step++) {
                const int64_t one = number[step];
                if (near_by[step] < radius[one] - EDGE) {
                    const double chance = 1 - near_by[step] / radius[one];
                    double *bin = bins + FIGURES * (chance == 1 ? BINS - 1 : (int64_t) (10 * chance));
                    if (taken[one]) {
                        bin[TAKEN]++;
                        w->passed[run] = 1;
                        continue;
                    }
                    bin[ASKED]++;
                    bin[EXPECTED] += chance;
                    if (random[w->used[run]++] < chance) {
                        bin[CAUGHT]++;
                        caught = one;
                        break;
                    }
                }
            }
            if (caught < 0) {
                w->at_piece[run]++;                         /* on into the next piece, or the next launch */
                continue;
            }
            taken[caught] = 1;
            w->caught[run * w->room + flight] = caught;
            if (w->end_piece) {
                w->end_piece[run * w->room + flight] = piece;
                w->end_step[run * w->room + flight] = step;
            }
            launches = piece / w->pieces_a_launch + 1;
            tally[AGAIN] += launches > 1;
            if (launches > tally[MOST]) tally[MOST] = launches;
            tally[PASSED] += w->passed[run];
            w->passed[run] = 0;
            w->at_piece[run] = 0;
            w->flown[run]++;
        }
        waiting += w->wants[run] != FINISHED;
    }
    return waiting;
}
