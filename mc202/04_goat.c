#include <stdio.h>
#include <string.h>


//Declarando a função traducao no ínicio do programa devido à ordem de execução e chamada
int traducao(char lista[], int indice_ref, int soma, int tamanho);


void cria_lista(char lista[], int soma, int tamanho) {
    
    //Recebe toda a entrada como uma única linha dividida por '\n'
    int i = 0;
    char caractere;
    char letra_anterior = '\n';
    int numero = 0;
    int indice_ref = 0; //Índice de referência para a próxima impressão
    while (scanf("%c", &caractere) == 1) {
        
        //Caso o fim da linha ou da entrada não tenham sido atingidos: Continuar leitura
        if ((caractere != '\n') && (caractere != '\0')) {
            //Verifica o tipo do caractere
            if (48 <= caractere && caractere <= 57) { //Se for um número: verifica se é parte de uma número maior
                if (48 <= letra_anterior && letra_anterior <= 57) { //Se houver um número logo antes, adiciona ao existente 
                    numero *= 10;
                    numero += (caractere - '0');
                    letra_anterior = caractere;
                }
                else { //Caso contrário, inicia um novo
                    numero += (caractere - '0');
                    letra_anterior = caractere;
                }
            }
            else { //Se for uma letra ou símbolo
                if (numero != 0) { //Caso haja um número, somar ao total
                    soma += numero;
                    numero = 0;
                }

                //O if anterior não se relaciona com esses
                if ((33 <= caractere && caractere <= 47) || 
                    (58 <= caractere && caractere <= 64) ||
                    (91 <= caractere && caractere <= 96) ||
                    (123 <= caractere && caractere <= 126)){ //Se for um símbolo: não salva
                        letra_anterior = caractere;
                        continue;
                }
                else { //Se for uma letra: salva na lista
                    lista[i] = caractere;
                    letra_anterior = caractere;
                    i++;
                } 
            }
        }

        //Caso o fim da linha apareça: Devolve o que foi lido e inicia uma 'nova linha'
        /*===============================================================================
        Nessa condição temos:
            - Uma lista com i caracteres;
            - Uma letra_anterior diferente de 'A'
            - Uma soma diferente ou igual a zero
            - Um número possívelmente em construção (ainda não somado);

        Oque precisa ser feito:
            - Realizar a operação de tradução da linha lida (de um indice_inicial à um indice_final);
            - Imprimir essa tradução na formatação correta;
            - Resetar os parâmetros de leitura para continuar percorrendo a entrada;
        =================================================================================*/
        else if (caractere == '\n') {
            //O programa simples espera um '\0' ao fim da linha
            lista[i] = '\0';        //O índice i foi atualizado pelo último item lido
            i++;                    //Preparando para a continuação da leitura
            soma += numero;         //Garantir a questão da soma
            letra_anterior = '\n';   //Resetar a letra_anterior para o próximo ciclo

            //Realizar a operação de tradução para a linha gerada
            //Sem interromper a iteração de leitura!
            indice_ref = traducao(lista, indice_ref, soma, tamanho); //Realiza e imprime a tradução, e atualiza o índice
            soma = 0;
            numero = 0;
            printf("\n");
        }
    }
    //Caso a entrada chegue ao fim e não tenha sido processada por '\n'
    //Realiza a última tradução e não precisa atualizar os parâmetros
    if (letra_anterior != '\n') {
        lista[i] = '\0';
        soma += numero; //Garantindo que não há uma soma em aberto    
        traducao(lista, indice_ref, soma, tamanho);
        printf("\n");
    }
}


void comeca_saida(int soma) {

    //Se soma for 1: goat fica no singular
    if (soma == 1) {
        printf("1 goat says:");
    }

    //Caso contrário: goat fica no plural
    else {
        printf("%d goats say:", soma);
    }
}


char regra_consoante(char letra_inicial, int tamanho_palavra) {

    //Se for '!': essa função não deve ser chamada
    if (letra_inicial != '!') {
        
        //Se a letra_inicial for uma vogal: imprime normalmente
        if ((letra_inicial == 65) || (letra_inicial == 97) || // 'A' ou 'a'
            (letra_inicial == 69) || (letra_inicial == 101) || // 'E' ou 'e'
            (letra_inicial == 73) || (letra_inicial == 105) || // 'I' ou 'i'
            (letra_inicial == 79) || (letra_inicial == 111) || // 'O' ou 'o'
            (letra_inicial == 85) || (letra_inicial == 117)) { // 'U' ou 'u'
                printf("%c", letra_inicial);
                letra_inicial = '!'; //Marco para pular essa função no fim da palavra
            }
        
        //Caso contrário, é uma consoante
        else {

            //Se já houver uma palavra sendo processada: imprime a consoante
            if (tamanho_palavra != 0) {
                printf("%c", letra_inicial);
            }
        }
    }
    return letra_inicial;
}


void adicionar_palavra_na_saida(char letra_inicial, int tamanho_palavra) {
    
    //Executa um pacote de operações que finaliza a "tradução" de uma palavra
    
    regra_consoante(letra_inicial, tamanho_palavra); //Verifica se a letra_inicial é consoante e aplica a regra
    
    printf("ma"); //Imprime o 'ma' no final da palavra
    
    for (int i = 0; i < tamanho_palavra; i++) { //Imprime a leta 'a' n vezes {n = tamanho da palavra}
        printf("a");
    }
}


int traducao(char lista[], int indice_ref, int soma, int tamanho) {

    //Inícia a saída para aquela linha
    comeca_saida(soma);

    //Realiza a tradução da frase
    int tamanho_palavra = 0;        //Inicialização do contador do tamanho das palavras
    char letra_inicial = '!';       //Inicialização da variável letra_inicial
    int zero_ref = indice_ref;      //Inicialização da variavel referente ao índice 0
    char item_anterior = '?';       //Inicialização da variável de controle de espaços finais

    //Percorre os caracteres da lista e os diferencia dependendo do seu tipo e posição
    for (; indice_ref < tamanho; indice_ref++) { //A leitura da lista se inicia no indice_ref
        
        //Acessa a lista e toma um caractere
        char item = lista[indice_ref];
        if (item == '\0') { //Se for \0, termina a execução
            if (tamanho_palavra == 0) {
                break;
            }
            else { //Caso haja uma palavra ainda não totalmente traduzida
                adicionar_palavra_na_saida(letra_inicial, tamanho_palavra);
                break;
            }
        }
        else {
            if ((indice_ref - zero_ref) == 0) { //Se for o primeiro item da frase
                
                //Caso não seja um espaço
                if (item != 32) {
                    printf(" ");
                    letra_inicial = item;
                    letra_inicial = regra_consoante(letra_inicial, tamanho_palavra);
                    tamanho_palavra++;
                    item_anterior = item;
                }
                else { //Caso seja, atualiza o zero_ref
                    zero_ref++;
                }
            }
            else {
                if (item == 32) { //Se for um espaço, termina de formatar a última palavra
                    
                    //Caso não seja um espaço "perdido" (sem palavra)
                    if (tamanho_palavra != 0) {
                        adicionar_palavra_na_saida(letra_inicial, tamanho_palavra);
                        tamanho_palavra = 0;
                
                        //O espaço ainda não é impresso, pois ele pode ser o último item
                        item_anterior = item;
                    } 
                }
                else if (tamanho_palavra == 0) { //Caso seja a primeira letra da palavra
                    
                    //Caso haja um espaço antes
                    if (item_anterior == 32) {
                        printf(" ");
                    }

                    //Verifica o tipo da primeira letra para decidir a impressão
                    letra_inicial = item;
                    letra_inicial = regra_consoante(letra_inicial, tamanho_palavra);
                    tamanho_palavra++;
                    item_anterior = item;
                    
                }
                else { //Caso seja uma letra intermediária
                    printf("%c", item);
                    item_anterior = item;
                    tamanho_palavra++;
                }
            }
        }
    }
    indice_ref++; //A próxima iteração da função tradução deve comçar uma posição depois
    return indice_ref;
}


int main(void) {

    int tamanho = 200000; //Define o tamanho máximo da entrada
    char lista[tamanho];
    int soma = 0;
    
    /*=====================================================================
    A função main serve somente para inicializar a lista e chamar a função de
    leitura.
    
    A função cria_lista recebe os caracteres da entrada, realizando a operação 
    de tradução toda vez que finaliza de ler uma linha.
    
    Toda a operação de tradução está sendo chamada dentro da função cria_lista
    pela função traducao.
    =======================================================================*/
    
    cria_lista(lista, soma, tamanho); //Recebe a entrada e salva numa lista
    return 0;
}