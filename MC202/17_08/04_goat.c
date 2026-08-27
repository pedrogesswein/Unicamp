#include <stdio.h>
#include <string.h>


int cria_lista(char lista[], int soma) {
    
    //Lê as palavras na linha de entrada enquanto houverem entradas válidas
    int i = 0;
    char caractere;
    char letra_anterior = 'A';
    int numero = 0;
    while (scanf("%c", &caractere) == 1) {
        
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
            else {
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
    }
    return soma;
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

    //Se for 'Z': essa função não deve ser chamada
    if (letra_inicial != 'Z') {
        
        //Se a letra_inicial for uma vogal: imprime normalmente
        if ((letra_inicial == 65) || (letra_inicial == 97) || // 'A' ou 'a'
            (letra_inicial == 69) || (letra_inicial == 101) || // 'E' ou 'e'
            (letra_inicial == 73) || (letra_inicial == 105) || // 'I' ou 'i'
            (letra_inicial == 79) || (letra_inicial == 111) || // 'O' ou 'o'
            (letra_inicial == 85) || (letra_inicial == 117)) { // 'U' ou 'u'
                printf("%c", letra_inicial);
                letra_inicial = 'Z'; //Marco para pular essa função no fim da palavra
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


int main(void) {

    int tamanho = 200000; //Define o tamanho máximo da entrada
    char lista[tamanho];
    int soma = 0;
    soma = cria_lista(lista, soma); //Recebe a entrada e salva numa lista
    comeca_saida(soma); //Imprime o começo padrão da saída

    //Inicialização do contador do tamanho das palavras 
    //Inicialização da variável letra_inicial
    int tamanho_palavra = 0;
    char letra_inicial;

    //Percorre os caracteres da lista e os diferencia dependendo do seu tipo e posição
    for (int j = 0; j < tamanho; j++) {
        
        //Acessa a lista e toma um caractere
        char item = lista[j];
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
            if (j == 0) { //Se for o primeiro item da frase
                letra_inicial = item;
                letra_inicial = regra_consoante(letra_inicial, tamanho_palavra);
                tamanho_palavra++;
            }
            else {
                if (item == 32) { //Se for um espaço, termina de formatar a última palavra
                    adicionar_palavra_na_saida(letra_inicial, tamanho_palavra);
                    tamanho_palavra = 0;
                    printf("%c", item);
                }
                else if (tamanho_palavra == 0) { //Caso seja a primeira letra da palavra
                    letra_inicial = item;
                    letra_inicial = regra_consoante(letra_inicial, tamanho_palavra);
                    tamanho_palavra++;
                }
                else { //Caso seja uma letra intermediária
                    tamanho_palavra++;
                    printf("%c", item);
                }
            }
        }
    }
    return 0;
}