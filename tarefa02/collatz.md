# **TAREFA02 - 1 - O problema 3n+1**

## a) Algoritmo em texto
"Tradução" do fluxograma em algoritmo de texto:

* (1) Tome nota do número requisitado;
* (2) **n** <- Número requisitado;
* (3) Se **n** for um número inteiro positivo e diferente de zero:
    * (3.1) Vá para o passo *5*;
* (4) Do contrário:
    * (4.1) Devolva a mensagem "ERRO";
    * (4.2) Vá para o passo *1*;
* (5) C <- Comprimento de Sequência;
* (6) C <- 0;
* (7) Se **n** for ímpar:
    * (7.1) Se **n** = 1:
        * (7.1.1) Devolva o valor de C;
        * (7.1.2) Encerre o programa.
    * (7.2) Do contrário:
        * (7.2.1) **n** <- 3**n** -1;
        * (7.2.2) C <- C + 1;
        * (7.2.3) Vá para o passo *7*;
* (8) Do contrário:
    * (8.1) **n** <- **n**/2;
    * (8.2) C <- C + 1;
    * (8.3) Vá para o passo *7*;

## b) Estruturas de controle utilizadas:

* Desvio Condicional:
> O programa toma caminhos diferentes dependendo da variável de entrada.
* Desvio de Fluxo:
> Essa estrutura move a execução do programa de uma linha para outra, alterando a ordem sequencial. 
* Sequenciamento Númerico (Númeração):
> O programa define a ordem sequencial atribuindo números explícitos às linhas.

## c) Liberdades atribuídas às Instruções Elementares:

* Operações aritméticas básicas:
    * Soma;
    * Subtração;
    * Multiplicação;
    * Divisão;
* Atribuição de variáveis;
* Comparações de inteiros.
