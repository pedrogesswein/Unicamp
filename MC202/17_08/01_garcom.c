#include <stdio.h>

int main(void) {
    int N;
    int Q = 0;
    scanf ("%d", &N);

    int L;
    int C;
    for (int i = 0; i < N; i++) {
        scanf("%d %d", &L, &C);
        if (L > C) {
            Q += (C);
        }
    }
    printf("%d\n", Q);
    return 0;
}