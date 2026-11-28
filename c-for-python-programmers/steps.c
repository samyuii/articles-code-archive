#include <stdio.h>

int main(void) {
    int steps[7] = {4200, 8100, 6500, 12000, 3900, 7600, 9800};

    int total = 0;
    for (int i = 0; i < 7; i++) {
        total += steps[i];
    }

    printf("total: %d\n", total);
    printf("average: %d\n", total / 7);
    return 0;
}
