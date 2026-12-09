#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int n;
    int m;
    int* V;
    int* E;
    double* P;
} Grafo;

void LerValores(Grafo* grafo, int n, int m) {
    int indice;
    double peso;
    for (int i = 0; i < n; i++) {
        scanf("%d %lf", &indice, &peso);
        grafo->P[indice] = peso;
    }
    
    int* grau = calloc(n, sizeof(int));
    int* origem = malloc(m * sizeof(int));
    int* destino = malloc(m * sizeof(int));
    int a;
    int b;
    for (int i = 0; i < m; i++) {
        scanf("%d %d", &a, &b);
        origem[i] = a;
        destino[i] = b;
        grau[a]++;
        grau[b]++;
    }
    
    grafo->V[0] = 0;
    int* livre = malloc(n * sizeof(int));
    for (int i = 0; i < n; i ++) {
        grafo->V[i+1] = grafo->V[i] + grau[i];
        livre[i] = grafo->V[i];
    }
    for (int i = 0; i < m; i++) {
        a = origem[i];
        b = destino[i];
        grafo->E[livre[a]++] = b;
        grafo->E[livre[b]++] = a;
    }
    free(grau);
    free(livre);
    free(origem);
    free(destino);
}

Grafo* CriarGrafo(int n, int m) {
    Grafo* grafo = malloc(sizeof(Grafo));
    grafo->n = n;
    grafo->m = m;
    grafo->V = malloc((n+1) * sizeof(int));
    grafo->E = malloc((2*m) * sizeof(int));
    grafo->P = malloc(n * sizeof(double));
    LerValores(grafo, n, m);
    return grafo;
}

double AbsDiff(double a, double b) {
    double diff = a - b;
    if (diff < 0) {return -diff;}
    return diff;
}

double MediaVizinhos(Grafo* grafo, int vertice, int D) {
    double soma = 0;
    int vizinhos = 0;
    int* distancia = malloc(grafo->n * sizeof(int));
    for (int i = 0; i < grafo->n; i++) {
        distancia[i] = -1;
    }
    
    int* fila = calloc(grafo->n, sizeof(int));
    int inicio = 0;
    int fim = 0;
    fila[fim++] = vertice;
    distancia[vertice] = 0;
    
    while (inicio < fim) {
        int atual = fila[inicio++];
        soma += grafo->P[atual];
        vizinhos++;
        if (distancia[atual] < D) {
            
            for (int i = grafo->V[atual]; i < grafo->V[atual+1]; i++) {
                int adjacente = grafo->E[i];
                if (distancia[adjacente] < 0) {
                    distancia[adjacente] = distancia[atual]+1;
                    fila[fim++] = adjacente;
                }
            }
        }
    }
    free(distancia);
    free(fila);
    return soma/vizinhos;
}

int Difusao(Grafo* grafo, int K, int D) {
    double* novo = malloc(grafo->n * sizeof(double));
    int iteracoes = 0;
    while (iteracoes < K) {
        double maior_mudanca = 0;
        for (int i = 0; i < grafo->n; i++) {
            novo[i] = MediaVizinhos(grafo, i, D);
            if (AbsDiff(novo[i], grafo->P[i]) > maior_mudanca) {
                maior_mudanca = AbsDiff(novo[i], grafo->P[i]);
            }
        }
        
        for (int i = 0; i < grafo->n; i++) {
            grafo->P[i] = novo[i];
        }
        iteracoes++;
        
        if (maior_mudanca < 0.0001) {
            break;
        }
    }
    free(novo);
    return iteracoes;
}

void ImprimirVertices(Grafo* grafo, int iteracoes) {
    for (int i = 0; i < grafo->n; i++) {
        printf("Vertice %d: %.2f\n", i, grafo->P[i]);
    }
    printf("Iteracoes: %d\n", iteracoes);
}

void LiberaGrafo(Grafo* grafo) {
    free(grafo->V);
    free(grafo->E);
    free(grafo->P);
    free(grafo);
}

int main(void) {
    int n;
    int m;
    int K;
    int D;
    scanf("%d %d %d %d", &n, &m, &K, &D);
    Grafo* grafo = CriarGrafo(n, m);
    int iteracoes = Difusao(grafo, K, D);
    ImprimirVertices(grafo, iteracoes);
    LiberaGrafo(grafo);
    return 0;
}