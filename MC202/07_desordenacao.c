#include <stdio.h>
#include <stdlib.h>
#include <string.h>


/*====================================================================
Tive que refazer o problema pois a estratégia de utilizar a forma de
ordenação qsort em uma char** matriz não contava com a instabilidade do
caso return 0. Para contornar essa imprevisibilidade, vou trocar a matriz
de tipo char** para um vetor do tipo de uma struct contendo, em cada célula
um vetor de "colunas" e o índice inicial, que será a condição de desempate
no caso return 0 do qsort.
=====================================================================*/


struct linha {
    char* cadeia;    //Vetor contendo a cadeia (colunas de uma linha na matriz)
    int indice;     //Fator de desempate no caso return 0
};


void ler_entrada(struct linha** matriz, int* linhas, int* colunas) {

    /*================================================================
    Para tentar realizar as alterações na função ler_entrada, mesmo tendo
    criado as variáveis na main, eu vou chamar os endereços de memória na
    função (utilizando &) e tratá-los como ponteiros.
    Logo, temos os seguintes ponteiros:
        * Para a *matriz    ----> *(*matriz) = **matriz
        * Para as linhas    ----> *(linhas) = *linhas
        * Para as colunas   ----> *(colunas) = *colunas
    Dessa maneira, espero poder alterar as variáveis na main diretamente de
    uma função secundária.
    =================================================================*/

    //Recebe os parâmetros para a matriz
    scanf("%d %d", colunas, linhas);

    //Aloca a memória de maneira que cada linha receba um vetor de caracteres
    *matriz = malloc(*linhas * sizeof(struct linha));
    for (int c = 0; c < *linhas; c++) {
        
        //Aloca a memória de maneira que cada coluna receba um char (+1 para o \0)
        (*matriz)[c].cadeia = malloc((*colunas + 1) * sizeof(char));

        //Aproveita o laço for para receber a entrada
        scanf("%s", (*matriz)[c].cadeia); //Os parênteses () são necessários pela ordem de prioridade

        //Salvando o fator de desempate (indice)
        (*matriz)[c].indice = c;
    }
}


int comparacao(const void *a, const void *b) {

    //Recebe duas linhas da matriz para comparar
    const struct linha* cadeia_a = (const struct linha*)a;
    const struct linha* cadeia_b = (const struct linha*)b;

    //Calcula a "desorganização" de cada cadeia
    int colunas = strlen(cadeia_a->cadeia);
    int desorganizacao_a = 0;
    int desorganizacao_b = 0;
    int posicao;

    for (int i = 0; i < colunas; i++) {

        /*=========================================================
        Caso a letra seja A, nem se preocupa em ler, pois ela é a menor
        de todas. Nos outros casos (G, C, T), a cadeia é percorrida e a
        desordenação contada.
        ==========================================================*/

        //Caso da cadeia A
        if (cadeia_a -> cadeia[i] == 'C') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if (cadeia_a -> cadeia[posicao] == 'A') {
                    desorganizacao_a++;
                }
            }
        }
        else if (cadeia_a -> cadeia[i] == 'G') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if ((cadeia_a -> cadeia[posicao] == 'A') || (cadeia_a -> cadeia[posicao] == 'C')) {
                    desorganizacao_a++;
                }
            }
        }
        else if (cadeia_a -> cadeia[i] == 'T') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if (cadeia_a -> cadeia[posicao] != 'T') {
                    desorganizacao_a++;
                }
            }
        }

        //Caso da cadeia B
        if (cadeia_b -> cadeia[i] == 'C') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if (cadeia_b -> cadeia[posicao] == 'A') {
                    desorganizacao_b++;
                }
            }
        }
        else if (cadeia_b -> cadeia[i] == 'G') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if ((cadeia_b -> cadeia[posicao] == 'A') || (cadeia_b -> cadeia[posicao] == 'C')) {
                    desorganizacao_b++;
                }
            }
        }
        else if (cadeia_b -> cadeia[i] == 'T') {
            for (posicao = i+1; posicao < colunas; posicao++) {
                if (cadeia_b -> cadeia[posicao] != 'T') {
                    desorganizacao_b++;
                }
            }
        }
    }

    //Compara as cadeias com base na "desorganização"
    if (desorganizacao_a < desorganizacao_b) {
        return -1;
    }
    else if (desorganizacao_a > desorganizacao_b) {
        return 1;
    }
    else {
        
        //Nova lógica de comparação por indice no caso return 0
        if (cadeia_a -> indice < cadeia_b -> indice) {
            return -1;
        }
        else if (cadeia_a -> indice > cadeia_b -> indice) {
            return 1;
        }
        return 0;
    }
}


int main(void) {

    /*===============================================================
    Vou salvar as entradas repetidas usando um vetor de structs, inicializado 
    com malloc, assim eu posso realocar a memória para os novos parâmetros
    da lista de entrada. A memória será liberada ao final de cada reordenação.
    Primeiramente, para cada índice do vetor de structs, um vetor contendo as 
    cadeias será preenchido e, em seguida, haverá uma função de reordenação 
    sob o vetor de structs. No fim, o vetor será devolvid0 e a memória limpa, 
    pronta para receber a próxima entrada.
    ================================================================*/

    //Recebe o número de entradas
    int n_entradas;
    scanf("%d", &n_entradas);

    //Inicializa o vetor, o seu tamanho e o tamanho do segundo vetor serão declarados posteriormente
    struct linha* matriz; //Pois é uma matriz de "letras" - (ACGT) --> Mantive o mesmo nome, apesar do tratamento distinto
    int linhas;
    int colunas;

    for (int i = 0; i < n_entradas; i++) {

        //Percorre a função de leitura e reorganização n_entrada vezes
        ler_entrada(&matriz, &linhas, &colunas);

        //Realiza um qsort entre as linhas da matriz para achar a menos desorganizada
        qsort(matriz, linhas, sizeof(struct linha), comparacao);

        //Devolve a matriz com as cadeias na ordem correta
        for (int j = 0; j < linhas; j++) {
            printf("%s\n", matriz[j].cadeia);
        }
        printf("\n");
    }
    return 0;
}