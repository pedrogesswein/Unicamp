#include <stdio.h>
#include <stdlib.h>

typedef struct POSICAO {
    long ini;
    long fim;
} posicao;

typedef struct NO {
    int* chaves;
    struct NO** filhos;
    posicao* locais;
    int n;
    int folha;
} no;

void libera_arvore(no* arvore) {
    if (arvore == NULL) {
        return;
    }
    if (!arvore->folha) {
        for (int i = 0; i <= arvore->n; i++) {
            libera_arvore(arvore->filhos[i]);
        }
    }
    free(arvore->chaves);
    free(arvore->locais);
    free(arvore->filhos);
    free(arvore);
    return;
}

int achar_posicao(int* lista,int n, int x) {
    int i = 0;
    while (i < n && lista[i] < x) {
        i++;
    }
    return i;
}

int altura(no* arvore) {
    if (arvore == NULL) {
        return 0;
    }
    if (arvore->folha) {
        return 1;
    }
    return 1 + altura(arvore->filhos[0]);
}

no* cria_arvore(int t) {
    no* raiz = malloc(sizeof(no));
    raiz->chaves = malloc((2*t - 1) * sizeof(int));
    raiz->locais = malloc((2*t - 1) * sizeof(posicao));
    raiz->filhos = malloc((2*t) * sizeof(no*));
    raiz->folha = 1;
    raiz->n = 0; 
    
    for (int i = 0; i < (2*t); i++) {
        raiz->filhos[i] = NULL;
    }
    return raiz;
}

no* divide_no(no* arvore, int t) {
    no* novo = cria_arvore(t);

    for (int i = t; i < 2*t - 1; i++) {
        novo->chaves[i - t] = arvore->chaves[i];
        novo->locais[i - t] = arvore->locais[i];
        novo->n++;
    }
    if (!arvore->folha) {
        novo->folha = arvore->folha;
        for (int i = t; i < 2*t; i++) {
            novo->filhos[i - t] = arvore->filhos[i];
            arvore->filhos[i] = NULL;
        }
    }
    arvore->n = t - 1;
    return novo;
}

no* divide_raiz(no* arvore, int t) {
    no* arvore_dir = divide_no(arvore, t);
    no* raiz = cria_arvore(t);
    raiz->folha = 0;

    raiz->chaves[0] = arvore->chaves[t - 1];
    raiz->locais[0] = arvore->locais[t - 1];
    raiz->filhos[0] = arvore;
    raiz->filhos[1] = arvore_dir;
    raiz->n = 1;
    
    return raiz;
}

void adicionar(no* arvore, int i, int x, long ini, long fim) { 
    for (int k = arvore->n; k > i; k--) {
        arvore->chaves[k] = arvore->chaves[k - 1];
        arvore->locais[k] = arvore->locais[k - 1];
    }
    arvore->chaves[i] = x;
    arvore->locais[i].ini = ini;
    arvore->locais[i].fim = fim;
    arvore->n++;
    return;
}

int divide_filho(no* arvore, int i, int t) {
    int chave_meio = arvore->filhos[i]->chaves[t - 1];
    posicao local_meio = arvore->filhos[i]->locais[t - 1];

    no* novo = divide_no(arvore->filhos[i], t);
    for (int k = arvore->n; k > i; k--) {
        arvore->filhos[k + 1] = arvore->filhos[k];
    }   
    arvore->filhos[i + 1] = novo;
    adicionar(arvore, i, chave_meio, local_meio.ini, local_meio.fim);
    return chave_meio;
}

no* inserir(no* arvore, int t, int x, long ini, long fim) {
    if (arvore == NULL) {
        return NULL;
    }
    if (arvore->n == 2*t - 1) {
        arvore = divide_raiz(arvore, t);
    }
    else if (arvore->n == 0) {
        adicionar(arvore, 0, x, ini, fim);
        return arvore;
    }
    
    int i = achar_posicao(arvore->chaves, arvore->n, x);
    if (i < arvore->n && arvore->chaves[i] == x) {
        return arvore;  
    }

    if (arvore->folha) {
        adicionar(arvore, i, x, ini, fim);
        return arvore;
    }

    if (arvore->filhos[i]->n == 2*t - 1) {
        int chave = divide_filho(arvore, i, t);
        if (chave == x) {
            return arvore;
        }
        else if (x > chave) {
            i++;
        }
    }
    arvore->filhos[i] = inserir(arvore->filhos[i], t, x, ini, fim);
    return arvore;
}

posicao* buscar(no* arvore, int x) {
    if (arvore == NULL) {
        return NULL;
    }
    if (arvore->n == 0) {
        return NULL;
    }

    int i = 0;
    while (i < arvore->n && arvore->chaves[i] < x) {
        i++;
    }
    if (i < arvore->n && arvore->chaves[i] == x) {
        return &arvore->locais[i];
    }
    if (arvore->folha) {
        return NULL;
    }
    return buscar(arvore->filhos[i], x);
}

void imprimir_por_niveis(no* arvore, int h_atual, int h_alvo) {
    if (arvore == NULL) {
        return;
    }

    if (h_atual == h_alvo) {
        printf("[");
        for (int i = 0; i < arvore->n; i++) {
            printf("%d", arvore->chaves[i]);
            if (i < arvore->n - 1) {
                printf(",");
            }
        }
        printf("] ");
        return;
    }

    if (!arvore->folha) {
        for (int i = 0; i <= arvore->n; i++) {
            imprimir_por_niveis(arvore->filhos[i], h_atual + 1, h_alvo);
        }
    }
    return;
}

void imprimir_em_ordem(no* arvore) {
    if (arvore == NULL) {
        return;
    }

    if (!arvore->folha) {
        for (int i = 0; i <= arvore->n; i++) {
            imprimir_em_ordem(arvore->filhos[i]);
            if (i < arvore->n) {
                printf("%d ", arvore->chaves[i]);
            }
        }
    }
    else {
        for (int i = 0; i < arvore->n; i++) {
            printf("%d ", arvore->chaves[i]);
        }
    }
    return;
}

int main(void) {

    int grau = 0;
    no* arvore = NULL;
    char operacao;
    int status = 1;

    while (status) {
        scanf(" %c", &operacao);
        if (operacao == 'c') {
            scanf("%d", &grau);
            libera_arvore(arvore);
            arvore = cria_arvore(grau);
        }
        if (operacao == 'i') {
            int x;
            long ini;
            long fim;
            scanf("%d %ld %ld", &x, &ini, &fim);
            arvore = inserir(arvore, grau, x, ini, fim);
        }
        if (operacao == 'b') {
            int x;
            scanf("%d", &x);
            posicao* local = buscar(arvore, x);
            if (local == NULL) {
                printf("%d nao esta na arvore\n", x);
            }
            else {
                printf("%d: %ld %ld\n", x, local->ini, local->fim);
            }
        }
        if (operacao == 'p') {
            if (arvore == NULL || arvore->n == 0) {
                printf("A arvore esta vazia.\n");
            }
            else {
                int h = altura(arvore);
                for (int i = 0; i < h; i ++) {
                    printf("nivel %d: ", i);
                    imprimir_por_niveis(arvore, 0, i);
                    printf("\n");
                }
            }
        }
        if (operacao == 'l') {
            if (arvore == NULL || arvore->n == 0) {
                printf("A arvore esta vazia.\n");
            }
            else {
                imprimir_em_ordem(arvore);
                printf("\n");
            }
        }
        if (operacao == 'f') {
            status = 0;
        }
    }
    libera_arvore(arvore);
    return 0;
}