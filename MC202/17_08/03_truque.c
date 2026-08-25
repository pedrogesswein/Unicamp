#include <stdio.h>
#include <math.h>


void cria_lista(int tamanho, int lista[]) {
    
    //Recebe os valores e os adiciona na lista
    for (int i = 0; i < tamanho; i++) {
        scanf("%d", &lista[i]);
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


int operacao_soma(int raiz_n, int lista[], int lista_raiz[], int indice_inicial, int indice_final) {

    int soma = 0;

    //Percorrer todos o itens entre os índices indicados
    for (indice_inicial; indice_inicial <= indice_final; indice_inicial++) {

        //Verificar se o indice_inicial é começo de um setor de raiz_n
        if (indice_inicial % raiz_n == 0) {

            //Verificar se é possível somar um setor inteiro
            if (indice_inicial + (raiz_n - 1) <= indice_final) {

                //Atualizar o indice de contagem e utilizar a lista_raiz
                soma += lista_raiz[indice_inicial / raiz_n];
                indice_inicial += raiz_n - 1;
            }
            
            //Do contrário, soma individual até indice_final
            else {
                soma += lista[indice_inicial];
            }
        }
        
        //Do contrário, somar aquele item ao total
        //As próximas iterações decidirão o status da soma
        else {
            soma += lista[indice_inicial];
        }
    }
    return soma;
}


void operacao_alterar(int raiz_n, int lista[], int lista_raiz[], int indice, int valor) {

    int valor_antigo = lista[indice];

    //Atualiza o valor na lista
    lista[indice] = valor;

    //Atualiza a soma na lista_raiz
    lista_raiz[indice / raiz_n] += valor - valor_antigo;
}


int main(void) {
    
    //Recebe o tamanho da lista
    int tamanho;
    scanf("%d", &tamanho);

    //Cria e preenche a lista de tamanho declarado
    int lista[tamanho];
    cria_lista(tamanho, lista);

    //Cria uma lista seguindo a divisão raiz(n)
    int raiz_n = sqrt(tamanho) + 1;
    int tamanho_raiz = tamanho / raiz_n;
    int lista_raiz[tamanho_raiz];
    cria_lista_truque_n(tamanho, raiz_n, lista_raiz, lista);
    
    //Variáveis declaradas para receber os três parâmetros
    char operacao;
    int i;
    int j;

    //Lista de somas
    int lista_somas[10];
    int quantidade_somas = 0;

    //Inicia um loop para receber as entradas de operação
    while (scanf(" %c %d %d", &operacao, &i, &j) == 3) {
        
        //Decide qual operação será realizada
        if (operacao == 's') {

            //Realiza a operação de soma e salva o resultado
            // i = indice_inicial
            // j = indice_final
            lista_somas[quantidade_somas] = operacao_soma(raiz_n, lista, lista_raiz, i, j);
            quantidade_somas++;
        }
        else if (operacao == 'a') {

            //Realiza a operação de alteração
            // i = indice - posição na lista
            // j = valor a ser trocado
            operacao_alterar(raiz_n, lista, lista_raiz, i, j);
        }
    }

    //Imprime as somas calculadas
    for (int i = 0; i < quantidade_somas; i++) {
        printf("%d\n", lista_somas[i]);
    }
    return 0;
}