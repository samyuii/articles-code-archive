#include <stdio.h>

int best_day(int steps[], int count) {
    int best = 0;
    for (int i = 1; i < count; i++) {
        if (steps[i] > steps[best]) {
            best = i;
        }
    }
    return best;
}

int main(void) {
    int steps[7] = {4200, 8100, 6500, 12000, 3900, 7600, 9800};
    printf("best day: %d\n", best_day(steps, 7));
    return 0;
}
