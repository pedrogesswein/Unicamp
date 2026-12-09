#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct NO {
    long id;
    char nivel[10];
    char estado[14];
    int altura;
    struct NO* esquerdo;
    struct NO* direito;
} no;

no* cria_no(long id, char* nivel, char* estado) {
    no* novo = malloc(sizeof(no));
    novo->id = id;
    novo->altura = 1;

    strcpy(novo->nivel, nivel);
    strcpy(novo->estado, estado);

    novo->direito = NULL;
    novo->esquerdo = NULL;
    return novo;
}

int calcular_altura(no* raiz) {
    if (raiz == NULL) {
        return 0;
    }
    return raiz->altura;
}

int maior(int a, int b) {
    if (a > b) {
        return a;
    }
    return b;
}

int calcular_fb(no* raiz) {
    if (raiz == NULL) {
        return 0;
    }
    return calcular_altura(raiz->esquerdo) - calcular_altura(raiz->direito);
}

no* virar_direita(no* ref) {
    no* aux = ref->esquerdo;
    ref->esquerdo = aux->direito;
    aux->direito = ref;

    ref->altura = 1 + maior(calcular_altura(ref->esquerdo), calcular_altura(ref->direito));
    aux->altura = 1 + maior(calcular_altura(aux->esquerdo), calcular_altura(aux->direito));
    return aux;
}

no* virar_esquerda(no* ref) {
    no* aux = ref->direito;
    ref->direito = aux->esquerdo;
    aux->esquerdo = ref;

    ref->altura = 1 + maior(calcular_altura(ref->esquerdo), calcular_altura(ref->direito));
    aux->altura = 1 + maior(calcular_altura(aux->esquerdo), calcular_altura(aux->direito));
    return aux;
}

no* rebalancear(no* raiz) {
    if (raiz == NULL) {
        return NULL;
    }

    raiz->altura = 1 + maior(calcular_altura(raiz->esquerdo), calcular_altura(raiz->direito));
    int fb = calcular_fb(raiz);

    if (fb > 1) {
        if (calcular_fb(raiz->esquerdo) < 0) {
            raiz->esquerdo = virar_esquerda(raiz->esquerdo);
        }
        return virar_direita(raiz);
    }
    else if (fb < -1) {
        if (calcular_fb(raiz->direito) > 0) {
            raiz->direito = virar_direita(raiz->direito);
        }
        return virar_esquerda(raiz);
    }
    return raiz;    
}

no* inserir_no(no* raiz, long id, char* nivel, char* estado) {
    if (raiz == NULL) {
        return cria_no(id, nivel, estado);
    }
    
    if (raiz->id < id) {
        raiz->direito = inserir_no(raiz->direito, id, nivel, estado);
    }
    else if (raiz->id > id) {
        raiz->esquerdo = inserir_no(raiz->esquerdo, id, nivel, estado);
    }
    else {
        return raiz;
    }
    return rebalancear(raiz);
}

void atualizar(no* raiz, long id, char* nivel, char* estado) {
    if (raiz == NULL) {
        return;        
    }

    if (raiz->id == id) {
        strcpy(raiz->nivel, nivel);
        strcpy(raiz->estado, estado);
    }
    else if (id < raiz->id) {
        atualizar(raiz->esquerdo, id, nivel, estado);
    }
    else if (id > raiz->id) {
        atualizar(raiz->direito, id, nivel, estado);
    }
    return;
}

no* buscar(no* raiz, long id) {
    if (raiz == NULL) {
        return NULL;
    }

    if (raiz->id == id) {
        return raiz;
    }
    else if (id < raiz->id) {
        return buscar(raiz->esquerdo, id);
    }
    else if (id > raiz->id) {
        return buscar(raiz->direito, id);
    }
}

void imprimir(no* raiz) {
    if (raiz == NULL) {
        return;
    }

    imprimir(raiz->esquerdo);
    printf("%ld ", raiz->id);
    imprimir(raiz->direito);  
}

void liberar_memoria(no* raiz) {
    if (raiz == NULL) {
        return;
    }
    liberar_memoria(raiz->esquerdo);
    liberar_memoria(raiz->direito);
    free(raiz);
    return;
}

void contar_estados(no* raiz, int* q) {
    if (raiz == NULL) {
        return;
    }

    if (strcmp(raiz->estado, "atualizado") == 0) {
        q[0] += 1;
    }
    else if (strcmp(raiz->estado, "desatualizado") == 0) {
        q[1] += 1;
    }
    else if (strcmp(raiz->estado, "obsoleto") == 0) {
        q[2] += 1;
    }

    contar_estados(raiz->esquerdo, q);
    contar_estados(raiz->direito, q);
}

int main(void) {

    char operacao;
    int leitura = 1;
    long id;
    char nivel[10];
    char estado[14];
    int quantidades[3] = {0};
    no* raiz = NULL;
    
    while (leitura) {
        scanf(" %c", &operacao);
        switch (operacao) {
            case 'i':
                scanf("%ld %s %s", &id, nivel, estado);
                raiz = inserir_no(raiz, id, nivel, estado);
                break;

            case 'a':
                scanf("%ld %s %s", &id, nivel, estado);
                atualizar(raiz, id, nivel, estado);
                break;

            case 'b':
                scanf("%ld", &id);    
                no* busca = buscar(raiz, id);
                if (busca == NULL) {
                    printf("%ld nao existe\n", id);
                }
                else {
                    printf("%ld, %s, %s\n", busca->id, busca->nivel, busca->estado);
                }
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
                contar_estados(raiz, quantidades);
                printf("atualizado: %d, desatualizado: %d, obsoleto: %d\n", quantidades[0], quantidades[1], quantidades[2]);
                quantidades[0] = 0;
                quantidades[1] = 0;
                quantidades[2] = 0;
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
    liberar_memoria(raiz);
    return 0;
}