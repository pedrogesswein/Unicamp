#include <stdio.h>
#include <math.h>


void cria_lista(int tamanho, int lista[]) {
    
    //Recebe os valores e os adiciona na lista
    for (int i = 0; i < tamanho; i++) {
        scanf("%d", lista[i]);
    }
}


void cria_lista_truque_n(int tamanho, int raiz_n, int lista_raiz[], int lista[]) {

    //Soma os itens da lista dentro do intervalo raiz_n e adiciona na lista_raiz
    int contador = 0;
    int soma = 0;
    int j = 0;
    for (int i = 0; i < tamanho; i++) {

        //Salva a soma na lista_raiz se o tamanho raiz_n for alcançado
        if (contador == raiz_n) {
            contador = 0;
            lista_raiz[j] = soma;
            j++;
            soma = 0;
        }
        else {
            contador++;
            soma += lista[i];
        }
    }

    //Verifica se sobrou alguma soma não inseria na lista_raiz
    if (soma != 0) {
        lista_raiz[j] = soma;
    }
}


void operacao_soma(int raiz_n, int lista[], int lista_raiz[], int indice_inicial, int indice_final) {

    int soma = 0;

    //Verifica se existem somas que podem ser retiradas do vetor lista_raiz
    if (indice_final - indice_inicial < raiz_n - 1) {
        for (indice_inicial; indice_inicial <= indice_final; indice_inicial++) {
            soma += lista[indice_inicial];
        }
    }
    else {
        
        //Identificando onde estão os índices
        int setor_inicial = indice_inicial / raiz_n;
        int setor_final = indice_final / raiz_n;
        
        //Caso onde ambos os índices coincidem com as divisões da raiz_n
        if (indice_inicial % raiz_n == 0) {
            if (indice_final % raiz_n == 0) {
                for (setor_inicial; setor_inicial <= setor_final; setor_inicial++) {
                    soma += lista_raiz[setor_inicial];
                }
            }
            
            //Caso em que somente o indice_inicial coincide
            else {
                for (setor_inicial; setor_inicial < setor_final; setor_inicial++) {
                    soma += lista_raiz[setor_inicial];
                }
                int i_inicial = setor_final * raiz_n;
                for (i_inicial; i_inicial <= indice_final; i_inicial++) {
                    soma += lista[i_inicial];
                }
            }
        }
        
        //Caso em que somente o indice_final coincide
        else if (indice_final % raiz_n == 0) {
            int flag = (setor_inicial + 1) * raiz_n;
            for (indice_inicial; indice_inicial < flag; indice_inicial++) {
                soma += lista[indice_inicial];
            }
            int divisao_inicial = setor_inicial + 1;
            for (divisao_inicial; divisao_inicial + 1 < setor_final; divisao_inicial++) {
                soma += lista_raiz[divisao_inicial];
            }
        }
        
        //Caso em que nenhum coincide
        else {
            int i_inicial = setor_inicial * raiz_n;
            int i_final = setor_final * raiz_n;
            int divisao_inicial = setor_inicial + 1;
            for (divisao_inicial; divisao_inicial < setor_final; divisao_inicial++) {
                soma += lista_raiz[divisao_inicial];
            }
            for (i_inicial; i_inicial <= )
        }    
    }
}


void operacao_alterar(int lista[], int lista_raiz[], int indice, int valor) {

}

int main(void) {
    
    //Recebe o tamanho da lista
    int tamanho;
    scanf("%d", &tamanho);

    //Cria e preenche a lista de tamanho declarado
    int lista[tamanho];
    cria_lista(tamanho, lista);

    //Cria uma lista seguindo a divisão raiz(n)
    int raiz_n = sqr(tamanho) + 1;
    int lista_raiz;
    cria_lista_truque_n(tamanho, raiz_n, lista_raiz, lista);
    
    //Variáveis declaradas para receber os três parâmetros
    char operacao;
    int i;
    int j;

    //Inicia um loop para receber as entradas de operação
    while (scanf("%c %d %d", &operacao, &i, &j) == 3) {
        
        //Decide qual operação será realizada
        if (operacao == 's') {

            //Realiza a operação de soma e imprime o resultado
            // i = indice_inicial
            // j = indice_final
            operacao_soma(raiz_n, lista, lista_raiz, i, j);
        }
        else if (operacao == 'a') {

            //Realiza a operação de alteração
            // i = indice - posição na lista
            // j = valor a ser trocado
            operacao_alterar(lista, lista_raiz, i, j);
        }
    }

    return 0;
}