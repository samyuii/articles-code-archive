#include <stdio.h>
#include <string.h>

int main(void) {
    char day[] = "Tuesday";

    printf("bytes in the array: %zu\n", sizeof(day));
    printf("letters (strlen):   %zu\n", strlen(day));
    printf("last byte:          %d\n", day[7]);
    return 0;
}
