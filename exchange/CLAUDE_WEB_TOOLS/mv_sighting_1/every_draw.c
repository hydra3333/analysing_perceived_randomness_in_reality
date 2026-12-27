/* Every possible Powerball main draw (35 choose 7 = 6,724,520) in the 7x5 layout: how many blobs, the largest, and how
   many numbers the two largest hold. Boxes touch across sides or corners. Exact; no draw is read.
   Build: gcc -O3 -o every_draw every_draw.c     Run: ./every_draw */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint64_t near[35];
    static long blobs[8], big[8], two[8], total;
    for (int i = 0; i < 35; i++) {
        near[i] = 0;
        for (int j = 0; j < 35; j++) {
            int r = i / 5 - j / 5, c = i % 5 - j % 5;
            if (i != j && r * r <= 1 && c * c <= 1) near[i] |= 1ull << j;
        }
    }
    uint64_t s = 127, end = 1ull << 35;
    while (s < end) {
        uint64_t left = s;
        int n = 0, a = 0, b = 0;
        while (left) {
            uint64_t got = left & -left, edge = got;
            left ^= got;
            while (edge) {
                int i = __builtin_ctzll(edge);
                edge &= edge - 1;
                uint64_t more = near[i] & left;
                left ^= more; edge |= more; got |= more;
            }
            int k = __builtin_popcountll(got);
            n++;
            if (k > a) { b = a; a = k; } else if (k > b) b = k;
        }
        blobs[n]++; big[a]++; two[a + b]++; total++;
        uint64_t low = s & -s, up = s + low;
        s = (((up ^ s) >> 2) / low) | up;
    }
    printf("draws %ld\n", total);
    for (int k = 1; k < 8; k++) printf("%d %ld %ld %ld\n", k, blobs[k], big[k], two[k]);
    return 0;
}
