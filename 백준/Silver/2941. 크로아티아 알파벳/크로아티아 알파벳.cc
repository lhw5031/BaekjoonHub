#include <stdio.h>

int main() {
    char string[105];
    scanf("%s", string);

    int count = 0;
    
    for (int i = 0; string[i] != '\0'; i++) {
        if (string[i] == 'c' && string[i+1] == '=') {
            count++;
            i++;
        }
        else if (string[i] == 'c' && string[i+1] == '-') {
            count++;
            i++;
        }
        else if (string[i] == 'd' && string[i+1] == 'z' && string[i+2] == '=') {
            count++;
            i+=2;
        }
        else if (string[i] == 'd' && string[i+1] == '-') {
            count++;
            i++;
        }
        else if (string[i] == 'l' && string[i+1] == 'j') {
            count++;
            i++;
        }
        else if (string[i] == 'n' && string[i+1] == 'j') {
            count++;
            i++;
        }
        else if (string[i] == 's' && string[i+1] == '=') {
            count++;
            i++;
        }
        else if (string[i] == 'z' && string[i+1] == '=') {
            count++;
            i++;
        } else {
            count++;
        }
    }
    printf("%d", count);
    return 0;
}