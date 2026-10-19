#include <stdio.h>
#include <string.h>
#include <stdlib.h>

typedef struct NO {
    char* palavra;
    int frequencia;
    struct NO* esquerdo;
    struct NO* direito;
} No;

typedef struct ITEM {
    char*palavra;
    int frequencia;
} item;

typedef struct LISTA {
    item** palavras;
    int tamanho;
    int capacidade;
} Lista;

No* inicializar_No(char* word, int frequencia) {
    No* no = malloc(sizeof(No));
    if (no == NULL) {printf("Erro de alocação"); return NULL;}
    no->palavra = malloc((strlen(word) +1) * sizeof(char));
    strcpy(no->palavra, word);
    no->frequencia = frequencia;
    no->esquerdo = NULL;
    no->direito = NULL;
    return no;
}

Lista* inicializar_Lista(Lista* lista) {
    lista = malloc(sizeof(Lista));
    if (lista == NULL) {printf("Erro de alocação"); return NULL;}
    lista->palavras = NULL;
    lista->tamanho = 0;
    lista->capacidade = 0;
    return lista;
}

No* inserir(No* no, char* word, int frequencia) {
    if (no == NULL) {
        return inicializar_No(word, frequencia);
    }
    else {
        int comparacao = strcmp(word, no->palavra);
        if (comparacao == 0) {
            no->frequencia = frequencia;
        }
        else if (comparacao > 0) {
            no->direito = inserir(no->direito, word, frequencia);
        }
        else if (comparacao < 0) {
            no->esquerdo = inserir(no->esquerdo, word, frequencia);
        }
    }
    return no;
}

No* procurar(No* no, char* word) {
    if (no == NULL) {
        return NULL;
    }
    else {
        int comparacao = strcmp(word, no->palavra);
        if (comparacao == 0) {
            return no;
        }
        else if (comparacao > 0) {
            return procurar(no->direito, word);
        }
        else if (comparacao < 0) {
            return procurar(no->esquerdo, word);
        }
    }
}

int comparar(const void* a, const void* b) {
    const item* itemA = *(const item**)a;
    const item* itemB = *(const item**)b;
    if (itemA->frequencia < itemB->frequencia) {
        return -1;
    } 
    else if (itemA->frequencia > itemB->frequencia) {
        return 1;
    }
    else {
        if (strcmp(itemA->palavra, itemB->palavra) < 0) {
            return -1;
        }
        else if (strcmp(itemA->palavra, itemB->palavra) > 0) {
            return 1;
        }
    }
}

void percorrer_autocomplete(No* no, Lista* lista) {
    if (no == NULL) {
        return;
    }
    else {
        if (lista->tamanho < lista->capacidade) {
            item* novo = malloc(sizeof(item));
            novo->palavra = malloc((strlen(no->palavra) +1) * sizeof(char));
            strcpy(novo->palavra, no->palavra);
            novo->frequencia = no-> frequencia;
            lista->palavras[lista->tamanho] = novo;
            lista->tamanho++;

            if (lista->tamanho == lista->capacidade) {
                qsort(lista->palavras, lista->tamanho, sizeof(item*), comparar);
            }
        }
        else {
            if (no->frequencia >= lista->palavras[lista->tamanho-1]->frequencia) {
                item* auxiliar;
                for (int i = 0; i < lista->tamanho; i++) {
                    if (lista->palavras[i]->frequencia <= no->frequencia) {
                        item* novo = malloc(sizeof(item));
                        novo->palavra = malloc((strlen(no->palavra) +1) * sizeof(char));
                        strcpy(novo->palavra, no->palavra);
                        novo->frequencia = no->frequencia;
                        item* lixo = lista->palavras[lista->tamanho -1];
                        for (int k = lista->tamanho -2; k >= i; k--) {
                            auxiliar = lista->palavras[k];
                            lista->palavras[k + 1] = auxiliar; 
                        }
                        lista->palavras[i] = novo;
                        free(lixo->palavra);
                        free(lixo);
                        break;
                    } 
                }
            }
        }
        percorrer_autocomplete(no->esquerdo, lista);
        percorrer_autocomplete(no->direito, lista);
    }
}

void imprimir_autocomplete(Lista* lista) {
    qsort(lista->palavras, lista->tamanho, sizeof(item*), comparar);
    for (int i = 0; i < lista->tamanho; i++) {
        printf("(%s,%d) ", lista->palavras[i]->palavra, lista->palavras[i]->frequencia);
        free(lista->palavras[i]->palavra);
        free(lista->palavras[i]);
    }
    free(lista->palavras);
    printf("\n");
}

No* deletar(No* no, char* word) {
    if (no == NULL) {
        return NULL;
    }
    else {
        int comparacao = strcmp(no->palavra, word);
        if (comparacao > 0) {
            no->direito = deletar(no->direito, word);
        }
        else if (comparacao < 0) {
            no->esquerdo = deletar(no->esquerdo, word);
        }
        else {
            No* eliminar = no;
            No* sucessor;
            if (no->direito != NULL) {
                sucessor = no->direito;
                while (sucessor->esquerdo != NULL) {
                    sucessor = sucessor->esquerdo;
                }
                sucessor->direito = eliminar->direito;
                sucessor->esquerdo = eliminar->esquerdo;
                free(eliminar->palavra);
                free(eliminar);
                return sucessor;
            }
            else if (no->esquerdo != NULL) {
                sucessor = no->esquerdo;
                sucessor->direito = eliminar->direito;
                sucessor->esquerdo = eliminar->esquerdo;
                free(eliminar->palavra);
                free(eliminar);
                return sucessor;
            }
            else {
                free(eliminar->palavra);
                free(eliminar);
                return NULL;
            }
        }
    }
}

void imprimir(No* no) {
    if (no == NULL) {
        return;
    }
    imprimir(no->esquerdo);
    printf("%s ", no->palavra);
    imprimir(no->direito);
}

void liberar_No(No* no) {
    if (no == NULL) {
        return;
    }
    liberar_No(no->esquerdo);
    liberar_No(no->direito);
    free(no->palavra);
    free(no);
}

void liberar_memoria(No* raiz, Lista* lista) {
    for (int i = 0; i < lista->tamanho-1; i++) {
        free(lista->palavras[i]);
    }
    free(lista->palavras);
    free(lista);
    liberar_No(raiz);
}

int main(void) {
    No* raiz = NULL;
    Lista* lista = NULL;
    char word[256];
    int frequencia = 0;
    int status = 1;
    
    lista = inicializar_Lista(lista);

    char operacao[32];
    while (1) {
        status = scanf("%s", operacao);
        if (status == 0) {printf("Erro de leitura"); return 0;}

        if (strcmp(operacao, "INSERT") == 0) {
            scanf("%s %d", word, &frequencia);
            raiz = inserir(raiz, word, frequencia);
        }

        else if (strcmp(operacao, "SEARCH") == 0) {
            scanf("%s", word);
            No* busca = procurar(raiz, word);
            if (busca == NULL) {
                printf("%s not found.\n", word);
            }
            else {
                printf("%s %d\n", busca->palavra, busca->frequencia);
            }
        }
        
        else if (strcmp(operacao, "AUTOCOMPLETE") == 0) {
            int k = 0;
            scanf("%s %d", word, &k);
            lista->capacidade = k;
            lista->palavras = malloc(k * sizeof(item*));
            No* pivo = procurar(raiz, word);
            percorrer_autocomplete(pivo, lista);
            imprimir_autocomplete(lista);
        }

        else if (strcmp(operacao, "DELETE") == 0) {
            scanf("%s", word);
            raiz = deletar(raiz, word);
        }

        else if (strcmp(operacao, "PRINT") == 0) {
            if (raiz == NULL) {
                printf("the dictionary is empty.\n");
            }
            else {
                imprimir(raiz);
                printf("\n");
            }
        }

        else if (strcmp(operacao, "EXIT") == 0) {
            break;
        }
        else{
            return 0;
        }
    }
    liberar_memoria(raiz, lista);
    return 1;
}