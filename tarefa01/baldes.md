# **Tarefa 01.2 - Separar a água nos baldes**

## a) É ou não um algoritmo?
Um algoritnmo é um conjunto finito de instruções elementares que processam os dados fornecidos na entrada e devolvem uma respota na saída. O algoritmo, por definição, precisa ser simples, preciso e claro sem ter ambiguidades nem contradições. Ele precisa ter uma entrada bem definida e precisa produzir pelo menos uma saída.

O procedimento descrito:
> * Despeje a água do balde B no balde A até a borda;
> * Despeje metade da água do balde A no Balde C;
> * Entregue o balde A.

Não é um algoritmo! Isso porque ele é ambiguo. Na definição do problema, foi dito que os baldes não tem marcação, logo, é imposível afirmar com exatidão que o segundo passo pode ser realizado. Sem uma marcação, nâo se pode afirmar que exatamente metade da água no balde foi despejada.

## b) Reescrevendo o algoritmo
A entrada do primeiro problema será mantida:
> * Entrada:
>    * Temos três baldes, identificados como A, B e C e com capacidades 2, 7 e 4 litros respectivamente;
>    * os baldes A e C estão vazios enquanto o balde B está cheio de água;
>   * Não há indicadores de medidas nos baldes.

A saída também será a mesma:
> * Saída:
>   * Separar um litro de água, sem desperdiça-la.

Com isso, um novo algoritmo para resolver o problema seria simplesmente despejar a água do balde B nos baldes A e C, até a borda. Com isso, os sete litros iniciais do balde B seriam separados entre os 2 litros do balde A e os 4 litros do balde C, os quais totalizam 6 litros. Ou seja, restará apenas 1 litro no balde B, finalizando o problema. Tomando esse caminho não temos risco de torna-lo ambiguo, afinal, ao encher os baldes até a borda garantimos uma medida precisa.

### O algoritmo

* Despeje a água do balde B no balde A até a borda;
* Despeje a água do balde B no balde C até a borda;
* Entregue o balde B.