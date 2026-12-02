#include <stdio.h>

int main() {
    char string[105];
    scanf("%100s", string);

    int count = 0;

    for (int i = 0; string[i] != '\0'; i++) {
        char cur = string[i];
        char next = string[i + 1];

        if (cur == 'd' && next == 'z' && string[i + 2] == '=') {
            i += 2;
        }
        else if ((cur == 'c' && (next == '=' || next == '-')) ||
                 (cur == 'd' && next == '-') ||
                 ((cur == 'l' || cur == 'n') && next == 'j') ||
                 ((cur == 's' || cur == 'z') && next == '=')) {
            i++;
        }

        count++;
    }

    printf("%d", count);
    return 0;
}