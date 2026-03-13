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
> Para que o computador consiga entender o programa desenvolvido, ele deve ser incumbido das seguintes noções básicas:
> * Capacidade de somar um número ao outro.
> * Capacidade de subtrair um númeor ao outro.
> * Compreenção de inequações.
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
>   * Todos os anos tem 365 dias (por definição, não serão considerados anos bissextos).
>
> A partir das noções básicas, o programa pode comprender as seguintes instruções elementares:
> * `some (número 1) ao (número 2)`
> * `O (número 1) é maior que o (número 2)?`

### O Algoritmo
---
1) Tome nota da data inicial;
2) Tome nota do número requisitado de dias;
3) *X* <- Número de dias da data inicial;
4) *Y* <- Mês da data inicial;
5) *Z* <- Ano da data inicial;
6) *Dias* <- Número requisitado de dias + *X*
7) *Limite* <- Número máximo de dias em *Y*
8) 