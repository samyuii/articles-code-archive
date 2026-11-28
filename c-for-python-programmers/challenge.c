#include <stdio.h>
#include <string.h>

int main(void) {
    char day[7] = "Tuesday";

    printf("%s has %zu letters\n", day, strlen(day));
    return 0;
}
