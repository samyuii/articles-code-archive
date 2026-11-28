#include <stdio.h>

struct day {
    const char *name;
    int steps;
};

int main(void) {
    struct day tue = {"Tuesday", 8100};
    printf("%s: %d steps\n", tue.name, tue.steps);

    struct day *p = &tue;
    p->steps = 9000;
    printf("%s: %d steps\n", tue.name, tue.steps);
    return 0;
}
