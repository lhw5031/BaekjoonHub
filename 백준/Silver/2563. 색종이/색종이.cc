#include <stdio.h>

int main() {
    int papers;
    scanf("%d", &papers);

    int x, y;
    int arr[100][100] = {0};
    int count = 0;

    for (int i = 0; i < papers; i++) {
        scanf("%d %d", &x, &y);

        for (int j = x; j < x + 10; j++) {
            for (int k = y; k < y + 10; k++) {
                if (arr[j][k] == 0) {
                    arr[j][k] = 1;
                    count++;
                }
            }
        }
    }

    printf("%d", count);

    return 0;
}