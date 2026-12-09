# **Tarefa 01.1 - Calculadora de datas**

## a) Descrição do problema
O problema pede que o programa seja capaz de somar um certo número de dias a uma data especificada, de maneira a apresentar uma nova data que seja a inicial acrescida do número de dias requisitado. Para que isso seja possível, é necessário que o computador receba do usuário qual é o dia inicial para a contagem e quantos dias devem ser somados a ele, para que então ele possa apresentar uma saída, que será a nova data, ajustada ao mês e ao ano, se necessário. Então temos:
> * Entradas:
>   * Data inicial, no formato (dia)/(mês)/(ano)
>   * O número de dias até a próxima data, no formato de um número inteiro positivo.
>
> * Saída:
>   * Data final (após a soma dos dias), no formato (dia)/(mês)/(ano)

Detro das capacidades do programa, ele deve ser capaz de cálcular quando uma data realmente muda, quando isso se trata de uma mudança nos dias de um mesmo mês, quando há uma mudança de mês e quando há uma mudança de ano. Ele deve saber quando o número de dias decorridos supera os dias de um mês e de um ano para dar uma resposta precisa.

## b) Escrevendo o algoritmo

> ### Instruções elementares
> Para que o computador consiga entender o programa desenvolvido, ele deve ser incumbido das seguintes capacidades básicas:
> * Somatória
> * Subtração
> * Inequações
> * Atribuição de valores a uma variável
> * Atualizações no valor de uma variável
>
>O Programa deve ter as seguintes definições:
> * O ano da data inicial não é bissexto.
> * A soma dos dias não ira ultrapassar o próximo ano bissexto.
>
>Além disso, o computador deve ser capaz de analizar uma data de maneira seccionada, ou seja:
> * Compreender uma data como uma representação de três conjuntos de números distintos: (conjunto 1)/(conjunto 2)/(conjunto 3), sendo eles dias, meses e anos.
> * Cada mês - número do (conjunto 2) - pode armazenar um respectivo número de dias - número do (conjunto 1).
> * Ao se ultrapassar o número limite de um determinado conjunto (número de dias em um mês, ou o número de meses em um ano) então haverá uma atualização no conjunto seguinte para alocar todos os números propriamente.
>
>A seguir está a definição das variáveis dias, meses e anos em formas algébricas, para facilitar os cálculos:
>* Dias = X
>* Meses = Y
>* Anos = Z
>
> Com a leitura das datas definida, falta definir quais são os limites de cada conjunto. Eles são:
> * Mêses
>   * Meses com 31 dias:
>       * 01
>       * 03
>       * 05
>       * 07
>       * 08
>       * 10
>       * 12
>   * Meses com 30 dias:
>       * 04
>       * 06
>       * 09
>       * 11
>   * Meses com 28 dias:
>       * 02
> * Anos
>   * Todos os anos tem 365 dias (por definição, não serão considerados anos bissextos)
>   * Todos os anos são compostos de 12 meses
>
> A partir das noções básicas, o programa pode comprender as seguintes instruções elementares:
> * Atribuir um valor numérico a uma variável `X <- (número)`
> * Atualizar o valor atribuido a uma variável `X <- X + (número)`
> * Somar uma variável a um número `(número) + X`
> * Somar ou subtrair duas variáveis `X + Y`, `X - Y`
> * Reconhecer inequações entre variáveis `X < Y`
> * Reconhecer inequações entre uma variável e um número `X < 31`

### O Algoritmo
---

* Tome nota da data inicial;
* Tome nota do número requisitado de dias;
* X <- Número de dias na data inicial;
* Y <- Mês da data inicial;
* Z <- Ano da data inicial;
* Se X, Y, Z ou o número requisitado de dias não forem inteiros positivos:
    * Devolva a mensagem de "ERRO";
* Se X > 31:
    * Devolva a mensagem de "ERRO";
* Se Y > 12:
    * Devolva a mensagem de "ERRO";
* D <- X + Número requisitado de dias;
* L <- Número máximo de dias no mês;
* Se Y = {01, 03, 05, 07, 08, 10, 12}:
    * L = 31;
* Se Y = {04, 06, 09, 11}:
    * L = 30
* Se Y = {02}:
    * L = 28
* Se D > L:
    * D <- D - L
    * Y <- Y + 1
    * Se Y > 12:
        * Z <- Z + 1
        * Y <- Y - 12
    * Volte para o início do programa;
* Do contrário:
    * Formule a data final no formato D/Y/Z;
    * Devolva a data final.

## c) Soma das datas contando os dias úteis

### Definição 
Nesse novo problema, o númeoro de dias requisitado carrega uma limitação, que impede sua soma direta no número de dias da data inicial. Nesse caso, devemos contar somento os dias úteis, ou seja, sábados e domingos devem ser desconsiderados. Dessa maneira, o novo problema consiste em somar um número de dias à uma data inicial, contando somente os dias úteis e apresentando a nova data, acrescida dos dias, ao final do programa.

### Diferença
A principal diferença entre os dois problemas é o fato de que devemos desconsiderar os finais de semana na contagem. Isso resulta na necessidade de mais informações de entrada para que o programa consiga calcular uma data final.\
Um dos caminhos possíveis poderia ser um programa que peça as seguintes informações de entrada:
* Data inicial;
* Número de dias que serão acrescentados;
* Dia da semana da data inicial.

Com a nova informação do dias da semana, poderiamos criar um programa que some os dias até chegar no sábado, então acresente dois números extras à data, que a faria "pular" o final de semana sem utilizar da contagem de dias úteis requisitada. Isso poderia formar um loop até que a contagem não alcance o próximo sábado. Além disso, terimanos que definir os dias do ano que são feriados, de maneira que eles não sejam contados e possam ser "pulados". O mesmo vale para férias. As que ocorrem periodicamente no ano têm dias fixos, que pode ser definidos diretamente, entretando, caso os dias de férias facultativas também devam ser considerados, então deveria haver mais uma informação de entrada para isso.\
Com isso, a saída manteria o mesmo formato do problema inicial, no qual era devolvido um dia, um mês e um ano (dia/mês/ano).