#include <stdio.h>
#include <string.h>
#include <stdlib.h>

typedef struct NO {
    char* palavra;
    int frequencia;
    struct NO* esquerdo;
    struct NO* direito;
} No;

typedef struct LISTA {
    No** v;
    int tamanho;
    int k;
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

No* inserir(No* no, char* word, int frequencia) {
    if (no == NULL) {
        return inicializar_No(word, frequencia);
    }
    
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
    return no;
}

No* procurar(No* no, char* word) {
    if (no == NULL) {
        return NULL;
    }
    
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

int melhor(No* candidato, No* veterano) {
    if (candidato->frequencia > veterano->frequencia) {return 1;}
    else if (candidato->frequencia == veterano->frequencia) {
        if (strcmp(candidato->palavra, veterano->palavra) < 0) {return 1;}
        else {return 0;}
    }
    else {return 0;}
}

void inserir_lista(Lista* lista, No* no) {
    int i;
    if (lista->tamanho == lista->k) {
        if (melhor(no, lista->v[lista->k - 1]) == 0) {
            return;
        }
        else {
            i = lista->k - 1; 
        }
    }
    else {
        i = lista->tamanho;
        lista->tamanho++;
    }
    while (i > 0 && melhor(no, lista->v[i - 1]) == 1) {
        lista->v[i] = lista->v[i - 1];
        i--;
    }
    lista->v[i] = no;
}

void encontrar(No* no, char* word, Lista* lista) {
    if (no == NULL) {
        return;
    }
    
    int comparacao = strncmp(word, no->palavra, strlen(word));
    if (comparacao == 0) {
        inserir_lista(lista, no);
        encontrar(no->esquerdo, word, lista);
        encontrar(no->direito, word, lista);
    }
    else if (comparacao > 0) {
        encontrar(no->direito, word, lista);
    }
    else if (comparacao < 0) {
        encontrar(no->esquerdo, word, lista);
    }
}

No* achar_sucessor(No* no, No** sucessor) {
    if (no->esquerdo == NULL) {
        *sucessor = no;
        return no->direito;
    }
    no->esquerdo = achar_sucessor(no->esquerdo, sucessor);
    return no;
}

No* deletar(No* no, char* word) {
    if (no == NULL) {
        return NULL;
    }

    int comparacao = strcmp(word, no->palavra);
    if (comparacao > 0) {
        no->direito = deletar(no->direito, word);
    }
    else if (comparacao < 0) {
        no->esquerdo = deletar(no->esquerdo, word);
    }
    else if (comparacao == 0) {
        if (no->esquerdo == NULL) {
            No* aux = no->direito;
            free(no->palavra);
            free(no);
            return aux;
        }
        if (no->direito == NULL) {
            No* aux = no->esquerdo;
            free(no->palavra);
            free(no);
            return aux;
        }
        No* aux = no->direito;
        while (aux->esquerdo != NULL) {
            aux = aux->esquerdo;
            if (aux->esquerdo == NULL) {
                if (aux->direito != NULL) {
                    aux = aux->direito;
                }
            }
        }
        No* sucessor;
        no->direito = achar_sucessor(no->direito, &sucessor);
        sucessor->esquerdo = no->esquerdo;
        sucessor->direito = no->direito;
        free(no->palavra);
        free(no);
        return sucessor;
    }
    return no;
}

void imprimir(No* no) {
    if (no == NULL) {
        return;
    }
    imprimir(no->esquerdo);
    printf("%s ", no->palavra);
    imprimir(no->direito);
}

void liberar_memoria(No* no) {
    if (no == NULL) {
        return;
    }
    liberar_memoria(no->esquerdo);
    liberar_memoria(no->direito);
    free(no->palavra);
    free(no);
}

int main(void) {
    No* raiz = NULL;
    char word[128];
    char operacao[32];
    int frequencia = 0;
    int k = 0;
    Lista lista;

    while (scanf("%s", operacao) == 1) {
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
            scanf("%s %d", word, &k);
            lista.tamanho = 0;
            lista.k = k;
            lista.v = malloc(k * sizeof(No*));

            if (k > 0) {
                encontrar(raiz, word, &lista);
            }

            if (lista.tamanho == 0) {
                printf("nothing for %s.\n", word);
            }
            else {
                for (int i = 0; i < lista.tamanho; i++) {
                    printf("(%s,%d) ", lista.v[i]->palavra, lista.v[i]->frequencia);
                }
                printf("\n");
            }
            free(lista.v);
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
    liberar_memoria(raiz);
    return 0;
}