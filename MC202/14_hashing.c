#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef struct {
    unsigned long chave;
    long valor;
    int ocupado;
} dado;

typedef struct {
    dado* t1;
    dado* t2;
    long n;
    long m;
} tabela;

tabela* Inserir(tabela* T, unsigned long chave, long valor);

void LiberarMemoria(tabela* T) {
    if (T == NULL) {
        return;
    }
    free(T->t1);
    free(T->t2);
    free(T);
    return;
}

tabela* CriarTabela(long n) {
    long m = n/1.4 + 1;
    tabela* nova = malloc(sizeof(tabela));
    nova->t1 = malloc((m) * sizeof(dado));
    nova->t2 = malloc((m) * sizeof(dado));
    nova->n = 0;
    nova->m = m;

    for (long i = 0; i < m; i++) {
        nova->t1[i].ocupado = 0;
        nova->t2[i].ocupado = 0;
    }
    return nova;
}

/*=============================================================================
Usando a estrtégia de tranformar as chaves em bits e aplicar multiplicação
e deslocamento. Iniciando com duas duplas (^= >>) - deslocamento e 
(*=) - multiplicação. Se necessário, após os testes, pode-se incrementar as
duplas de transformação. A organização das funções h1() e h2() tem liberdade
para variar conforme m muda, logo, são válidas para as reorganizações. As 
seeds são simplesmente constantes escolhidas para resultarem em um espalhamento
interessante.
=============================================================================*/

uint32_t Transformar(uint64_t chave, uint64_t seed) {
    chave ^= (chave >> 17);
    chave *= seed;
    chave ^= (chave >> 7);
    chave *= (seed * 3);
    return chave;
}

long h1(unsigned long chave, long m) {
    return (Transformar(chave, 637291) % m);
}

long h2(unsigned long chave, long m) {
    return (Transformar(chave, 392483) % m);
}

/*=============================================================================
=============================================================================*/

dado* Buscar(tabela* T, unsigned long chave) {
    if (T == NULL) {
        return NULL;
    }
    long i1 = h1(chave, T->m);
    long i2 = h2(chave, T->m);
    if (T->t1[i1].ocupado) {
        if (T->t1[i1].chave == chave) {
            return &T->t1[i1];
        }
    }
    if (T->t2[i2].ocupado) {
        if (T->t2[i2].chave == chave) {
            return &T->t2[i2];
        }
    }
    return NULL;
}

tabela* Redimencionar(tabela* T) {
    tabela* novaT = CriarTabela(2.8 * T->m);
    for (long i = 0; i < T->m; i++) {
        if (T->t1[i].ocupado) {
            novaT = Inserir(novaT, T->t1[i].chave, T->t1[i].valor);
        }
        if (T->t2[i].ocupado) {
            novaT = Inserir(novaT, T->t2[i].chave, T->t2[i].valor);
        }
    }
    LiberarMemoria(T);
    return novaT;
}

tabela* Inserir(tabela* T, unsigned long chave, long valor) {
    if (T == NULL) {
        return T;
    }

    dado* registro = Buscar(T, chave);
    if (registro != NULL) {
        registro->valor = valor;
        return T;
    }

    if (T->n + 1 > T->m * 1.4) {
        T = Redimencionar(T);
    }

    long i = h1(chave, T->m);
    dado* atual = &T->t1[i];
    dado aux;
    dado novo;
    novo.chave = chave;
    novo.valor = valor;
    novo.ocupado = 1;

    int tabela_atual = 1;
    long contagem = 0;
    long limiar = T->m/2 + 1;
    while (contagem < limiar) {
        if (!atual->ocupado) {
            *atual = novo;
            T->n++;
            return T;
        }

        aux = *atual;
        *atual = novo;
        novo = aux;
        if (tabela_atual == 1) {
            i = h2(novo.chave, T->m);
            atual = &T->t2[i];
            tabela_atual = 2;
        }
        else if (tabela_atual == 2) {
            i = h1(novo.chave, T->m);
            atual = &T->t1[i];
            tabela_atual = 1;
        }
        contagem++;
    }
    
    T = Redimencionar(T);
    return Inserir(T, novo.chave, novo.valor);
}   

void Remover(tabela* T, unsigned long chave) {
    if (T == NULL) {
        return;
    }
    dado* registro = Buscar(T, chave);
    if (registro != NULL) {
        registro->ocupado = 0;
        T->n--;
    }
    return;
}

int main(void) {

    tabela* T = NULL;
    int status = 1;
    char operacao;
    long n;
    unsigned long chave;
    long valor;

    while (status) {
        scanf(" %c", &operacao);
        if (operacao == 'c') {
            scanf("%ld", &n);
            LiberarMemoria(T);
            T = CriarTabela(n);
        }
        else if (operacao == 'i') {
            scanf("%lu %ld", &chave, &valor);
            T = Inserir(T, chave, valor);
        }
        else if (operacao == 'r') {
            scanf("%lu", &chave);
            Remover(T, chave);
        }
        else if (operacao == 'b') {
            scanf("%lu", &chave);
            dado* busca = Buscar(T, chave);
            if (busca != NULL) {
                printf("%lu -> %ld\n", chave, busca->valor);
            }
            else {
                printf("%lu -> !E\n", chave);
            }
        }
        else if (operacao == 'f') {
            LiberarMemoria(T);
            status = 0;
        }
    }
    return 0;
}