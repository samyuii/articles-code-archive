#include <stdio.h>

int main(void) {
    int tuesday = 8100;
    int *p = &tuesday;

    printf("value through p: %d\n", *p);
    *p = 9000;
    printf("tuesday is now:  %d\n", tuesday);
    return 0;
}
