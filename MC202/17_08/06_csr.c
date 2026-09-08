#include <stdio.h>
#include <stdlib.h>


struct tupla {
    int i; //Linha
    int j; //Coluna
    int x; //Valor
};


void recebe_VC(struct tupla *VC, int k) {
 
    //Recebe os k elementos da matriz que são != 0
    for (int i = 0; i < k; i++) {
        scanf("%d %d %d", &VC[i].i, &VC[i].j, &VC[i].x);
    }
}


int comparacao(const void *a, const void *b) {

    //Cria a lógica de comparação para o qsort
    int i_1 = ((struct tupla*) a) -> i;
    int i_2 = ((struct tupla*) b) -> i;
    int j_1 = ((struct tupla*) a) -> j;
    int j_2 = ((struct tupla*) b) -> j;

    //Comparando a posição relativa dos indices (i)
    if (i_1 == i_2) {
        if (j_1 == j_2) {
            return 0; //Caso os dois (i e j) sejam iguais
        }
        else if (j_1 < j_2) {
            return -1; //Caso em que j_1 vem antes de j_2
        }
        else {
            return 1; // Caso j_1 venha depois de j_2
        }
    }
    else if (i_1 < i_2) {
        return -1; //Caso que i_1 vem primeiro que i_2
    }
    else {
        return 1; //Caso em que i_1 vem depois que i_2
    }
}


void cria_vetores_CSR(struct tupla *VC, int k, int *A, int *C, int *R) {

    R[0] = 0; //Definição padrão

    //Variáveis para controlar a mudança de linha
    int ultima_linha = 0;
    int numero_elementos = 0;

    //Preenchendo os valores de *A, *C e *R
    for (int i = 0; i < k; i++) {
        A[i] = VC[i].x;     //Salva o valor da variável
        C[i] = VC[i].j;     // Salva o indice da coluna
        
        if (VC[i].i == ultima_linha) {
            numero_elementos++;
        }
        else if (VC[i].i == ultima_linha + 1) {
            R[ultima_linha + 1] = numero_elementos;
            numero_elementos = 1;
            ultima_linha++;
        }
        else {
            while (ultima_linha != VC[i].i - 1) {
                ultima_linha++;
                if (ultima_linha == VC[i].i - 1) {
                    R[ultima_linha + 1] = numero_elementos;
                    numero_elementos = 1;
                }
                else {
                   R[ultima_linha] = numero_elementos;
                    numero_elementos = 0; 
                }
            }
        } 
    }
    if (numero_elementos != 0) {
        R[ultima_linha + 1] = numero_elementos;
    }

    int posicao = 0;
    while (posicao < ultima_linha + 1) {
        R[posicao + 1] += R[posicao];
        posicao++;
    }
}


void verificar_valor(int *A, int *C, int *R) {

    //Recebe as coordenadas desejadas
    int i = 0;
    int j = 0;
    while ((i != -1) && (j != -1)) {
        scanf("%d %d", &i, &j); 

        if ((i != -1) && (j != -1)) {
            //Verificação utilizando *R
            int numero_de_elementos = R[i + 1] - R[i];
            if (numero_de_elementos == 0) {
                printf("(%d,%d) = 0\n", i, j);
            }

            //Verificando equivalência no *C
            int status = 0;
            for (int k = R[i]; k < R[i + 1]; k++) {
                if (C[k] == j) {
                    printf("(%d,%d) = %d\n", i, j, A[k]);
                    status = 1;
                }
            }
            if (status == 0) {
                printf("(%d,%d) = 0\n", i, j);
            }
        }
    }
}


int main(void) {

    /*==============================================================
        Recebe a entrada em um vetor de memória dinâmica com base num
        valor k declarado. Após ler k linhas de entrada no vetor VC, ordena
        os itens em função de i, e a ordem dos itens de mesmo i em função
        de j. Após isso, estabelece os vetores A, C e R a partir do vetor
        VC e procura os k pontos na matriz, identificando qual é o valor.
        Ao fim, libera toda a memória do programa.
    ==============================================================*/

    int k;
    scanf("%d", &k);

    //Cria um vetor VC de memória variável de tamanho k
    struct tupla *VC = malloc(k * sizeof(struct tupla));

    //Verifica se não houve erro na hora de alocar a memória no vetor
    if (VC == NULL) { 
        printf("Erro na alocação de memória");
        return 1;
    }

    //Recebe a entrada em VC
    recebe_VC(VC, k);
    
    //Ordena o vetor VC em função de i e j
    qsort(VC, k, sizeof(struct tupla), comparacao);

    //Cria os vetores A, C e R a partir de VC
    int *A = malloc(k * sizeof(int));
    int *C = malloc(k * sizeof(int));
    int *R = malloc((VC[k - 1].i + 2) * sizeof(int)); //Obtido pelo fato de VC estar ordenado
    cria_vetores_CSR(VC, k, A, C, R);

    //Recebe as coordenadas i,j e verifica qual é o valor daquela célula
    verificar_valor(A, C, R);

    //Liberando a memória dos vetores
    free(VC);
    free(A);
    free(C);
    free(R);

    return 0;
}