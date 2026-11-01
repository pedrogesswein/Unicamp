#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct NO {
    long id;
    char* nivel;
    char* estado;
    int fb;
    struct NO* esquerdo;
    struct NO* direito;
    struct NO* pai;
} no;

no* cria_no(no* pai, long id, char* nivel, char* estado) {
    no* novo = malloc(sizeof(no));
    novo->id = id;
    novo->fb = 0;

    novo->nivel = malloc(10 * sizeof(char));
    novo->estado = malloc(14 * sizeof(char));
    strcpy(novo->nivel, nivel);
    strcpy(novo->estado, estado);

    novo->direito = NULL;
    novo->esquerdo = NULL;
    novo->pai = pai;
    return novo;
}

void virar_direita(no* ref) {
    no* aux = ref->esquerdo;
    ref->esquerdo = aux->direito;
    if (aux->direito != NULL) {
        aux->direito->pai = ref;
    }
    aux->pai = ref->pai;
    if (ref->pai != NULL) {
        if (ref = ref->pai->direito) {
            ref->pai->direito = aux;
        }
        else if (ref = ref->pai->esquerdo) {
            ref->pai->esquerdo = aux;
        }
    }
    aux->direito = ref;
    ref->pai = aux;
}

void virar_esquerda(no* ref) {
    no* aux = ref->direito;
    ref->direito = aux->esquerdo;
    if (aux->esquerdo != NULL) {
        aux->esquerdo->pai = ref;
    }
    aux->pai = ref->pai;
    if (ref->pai != NULL) {
        if (ref == ref->pai->direito) {
            ref->pai->direito = aux;
        }
        else if (ref == ref->pai->esquerdo) {
            ref->pai->esquerdo = aux;
        }
    }
    aux->esquerdo = ref;
    ref->pai = aux;
}

void rebalancear(no* raiz, no* pai) {
    if (pai == NULL) {
        return;
    }

    if (raiz == pai->direito) {
        pai->fb += -1;
    }
    else if (raiz == pai->esquerdo) {
        pai->fb += 1;
    }

    if (pai->fb == -1 || pai->fb == 1) {
        rebalancear(pai, pai->pai);
    }
    else if (pai->fb == -2) {
        if (pai->direito->fb == -1) {
            virar_esquerda(pai);
        }
        else if (pai->direito->fb == 1) {
            virar_direita(pai->direito);
            virar_esquerda(pai);
        }
        pai->fb = 0;
        pai->pai->fb = 0;
    }
    else if (pai->fb == 2) {
        if (pai->esquerdo->fb == 1) {
            virar_direita(pai);
        }
        else if (pai->esquerdo->fb = -1) {
            virar_esquerda(pai->esquerdo);
            virar_direita(pai);
        }
        pai->fb = 0;
        pai->pai->fb = 0;
    }
    return;
}

no* inserir_no(no* raiz, no* pai, long id, char* nivel, char* estado) {
    if (raiz == NULL) {
        raiz = cria_no(pai, id, nivel, estado);
        rebalancear(raiz, pai);
    }
    else if (raiz->id < id) {
        raiz->direito = inserir_no(raiz->direito, raiz, id, nivel, estado);

    }
    else if (raiz->id > id) {
        raiz->esquerdo = inserir_no(raiz->esquerdo, raiz,  id, nivel, estado);
    }
    return raiz;
}

void imprimir(no* raiz) {
    if (raiz == NULL) {
        return;
    }

    imprimir(raiz->esquerdo);
    printf("%ld ", raiz->id);
    imprimir(raiz->direito);  
}

int main(void) {

    char operacao;
    int leitura = 1;
    long id;
    char nivel[10];
    char estado[14];
    no* raiz = NULL;
    no* pai = NULL;
    
    while (leitura) {
        scanf(" %c", &operacao);
        switch (operacao) {
            case 'i':
                scanf("%ld %s %s", &id, &nivel, &estado);
                raiz = inserir_no(raiz, pai, id, nivel, estado);
                break;

            case 'a':
                break;

            case 'b':
                break;

            case 'l':
                if (raiz == NULL) {
                    printf("indice vazio\n");
                }
                else {
                    printf("documentos: ");
                    imprimir(raiz);
                    printf("\n");
                }
                break;
            
            case 't':
                break;
            
            case 'f':
                leitura = 0;
                break;        
            
            default:
                printf("Operação inválida: %c\n", operacao);
                leitura = 0;
                break;
        }
    }
    return 0;
}
