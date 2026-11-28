#include <stdio.h>

void show_size(int steps[]) {
    printf("inside the function: %zu bytes\n", sizeof(steps));
}

int main(void) {
    int steps[7] = {4200, 8100, 6500, 12000, 3900, 7600, 9800};
    printf("where it was made:   %zu bytes\n", sizeof(steps));
    show_size(steps);
    return 0;
}
