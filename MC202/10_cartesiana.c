#include <stdio.h>
#include <stdlib.h>
#include <math.h>

typedef struct No {
    int valor;
    struct No* esquerdo;
    struct No* direito;
} no;

typedef struct fila {
    no** data;
    int first;
    int size;
} F;

int posicao_minimo(int* vetor, int inicio, int fim) {
    int posicao = inicio;
    for (int i = inicio; i <= fim; i++) {
        if (vetor[i] < vetor[posicao]) {posicao = i;}
    }
    return posicao;
}

void cria_arvore_canonica_minimos(int* vetor, no* p, int inicio, int fim) {
    if (inicio == fim) {
        p -> valor = inicio;
        p -> esquerdo = NULL;
        p -> direito = NULL;
    }
    else if (inicio < fim) {
        int i = posicao_minimo(vetor, inicio, fim);
        p -> valor = i;
        if (i != inicio) {
            p -> esquerdo = malloc(sizeof(no));
            cria_arvore_canonica_minimos(vetor, p -> esquerdo, inicio, i - 1);
        }
        else {p -> esquerdo = NULL;}

        if (i != fim) {
            p -> direito = malloc(sizeof(no));
            cria_arvore_canonica_minimos(vetor, p -> direito, i + 1, fim);
        }
        else {p -> direito = NULL;}
    }
}

void push(F* fila, no* p) {
    fila -> data[fila -> first + fila -> size] = p;
    fila -> size++;
}

no* eject(F* fila) {
    no* p = fila -> data[fila -> first];
    fila -> first++;
    fila -> size--;
    return p;
}

void libera_arvore(no* p) {
    if (p -> esquerdo != NULL) {libera_arvore(p -> esquerdo);}
    if (p -> direito != NULL) {libera_arvore(p -> direito);}
    free(p);
}

int main(void) {

    int tamanho;
    while (true) {
        scanf("%d", &tamanho);
        if (tamanho == 0) {break;}
        else {
            int* vetor = malloc(tamanho * sizeof(int));
            if (vetor == NULL) {return 1;}
            for (int i = 0; i < tamanho; i++) {
                scanf("%d", &vetor[i]);
            }

            int inicio = 0;
            int fim = tamanho - 1;
            no* raiz = malloc(sizeof(no));
            if (raiz == NULL) {free(vetor); return 1;};
            cria_arvore_canonica_minimos(vetor, raiz, inicio, fim);
            free(vetor);                                                //Libera a mamória do vetor de entrada

            F* fila = malloc(sizeof(F));
            if (fila == NULL) {libera_arvore(raiz); return 1;}
            fila -> data = malloc(tamanho * sizeof(no*));
            if (fila -> data == NULL) {libera_arvore(raiz); free(fila); return 1;}
            fila -> first = 0;
            fila -> size = 0;
    
            push(fila, raiz);        
            while (fila -> size != 0) {
                int quantidade = fila -> size;
                for (int i = 0; i < quantidade; i++) {
                    no* p = eject(fila);
                    printf("%d ", p -> valor);

                    if (p -> esquerdo != NULL) {push(fila, p -> esquerdo);}
                    if (p -> direito != NULL) {push(fila, p -> direito);}
                }
                printf("\n");
            }
            libera_arvore(raiz);
            free(fila -> data);
            free(fila);
            printf("\n");
        }
    }
    return 0;
}