#include <stdio.h>

int main(void) {
    int N;
    scanf("%d", &N);
    
    int i = 0; int J; int Z;
    while (N != 0) {
        int diff = 0;
        i++;
        printf("Teste %d\n", i);
        
        for (int j = 0; j < N; j++) {
            scanf("%d %d", &J, &Z);
            diff += J - Z;
            printf("%d\n", diff);
        }
        printf("\n");
        scanf("%d", &N);
    }
    return 0;
}