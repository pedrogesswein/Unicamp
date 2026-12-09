# **TAREFA02 - 2 - Linguagens de programação**
## a) Identificando variáveis
As variáveis presentes nos dois programas são
* Lista
> Nome: **lista**.\
> Tipo: Lista de números pré determinados.
* Mínimo
> Nome: **minimo**.\
> Tipo: Valor mínimo da **lista**.
* Valor
> Nome: **valor**.\
> Tipo: Um número dentro da **lista**.
* Senha
> Nome: **senha**.\
> Tipo: Conjunto de caracteres pré definidos.
* Senha digitada
> Nome: **senha_digitada**.\
> Tipo: Conjunto de caracteres digitado pelo usuário.
* Tentativas
> Nome: **tentativas**.\
> Tipo: Um número inteiro positivo.

## b) Identificação e reescrita das estruturas de controle
### Tradução da linguagem Python:
> for = para
> 
> in = dentro (pertencente)
>
> if = se
>
> else = do contrário
>
> while = enquanto
>
> print = imprima (devolva)

### As estruturas de controle presentes são:
* Execução Condicional:
    * **if**
    * **else**
    > Exemplos:
    > - **if** valor < minimo:\
    > ... (Ação executada caso a condição seja verdadeira)
    >
    > - ... (condição inicial não atendida)\
    >**else**:\
    >... (Ação executada pela condição secundária, complementar a primeira)
* Iteração Condicional:
    * **while**
    > Exemplo:
    > - **while** senha_digitada != senha:\
    > ... (Ação que será repetida até a condição mudar)
* Iteração Limitada
    * **for**...**in**...
    > Exemplo:
    >- **for** valor **in** lista:\
    > ... (Ação que será repetida até os itens - valores - da lista acabarem)

### Sintaxe das estruturas identificadas:
* **for**...**in**...
> Essa estrutura basicamente inicia uma iteração limitada aos itens de um determinado conjunto explicito de itens.\
> Para que ela funcione, é necessário que sejam definidos na entrada, um conjunto com um finito número de itens e uma atribuição dos itens à uma variável:
> * conjunto = {todos os itens contidos conjunto}
> * variável = item pertencente ao conjunto
>
> O uso da estrutura segue o seguinte padrão:
> * **for** (variável) **in** (conjunto):
>   * (ação exclusiva da iteração)
> 
>Dessa maneira, dizemos; "para um item dentro do conjunto:". Isso inicia um laço que só irá parar quando todos os itens do conjunto forem tratados.

* **if**...**else**...
> Essa estrutura pode ser usada junta, ou somente com a metade **if**. Ela é utilizada para controlar a execução do programa por meio de condições.\
> Para que ela funcione, a palavra **if** deve estabelecer alguma condição, seja ela baseada no valor de alguma variável, na propriedade de algum número, na ordem de certos caracteres, e qualquer outro tipo de qualidade quantitativa ou qualitativa.\
> A palavra **else** pode ser usada para incluir ações exclusivas do caso onde a condição especificada em **if** não é cumprida. Para que ambas funcionem, **if** precisa anteceder o **else** e ambas precisam ser seguidas de instruções. Desse modo:
> * **if** (primeira afirmação):
>   * (ação exclusiva da primeira condição);
> * **else**:
>   * (ação exclusiva da condição complementar)

* **while**
> Essa estrutura cria um laço que perdura enquanto uma determinada condição se mantiver inalterada. Ela finaliza quando essa condição mudar. Ou seja, é uma parte do programa que só deixará de ser executada quando uma certa condição delimitadora for alterada.\
>Essa condição pode ser o valor de uma variável, a comparação de dois valores, o estado de alguma variável, o comprimento de alguma seqência, e muitas outras opções.\
> Sua sintaxe pode ser expressa da seguinte maneira:
> * **while** (condição delimitadora)
>   * (ação a ser repetida)

* **print**
> O comando **print** não se caracteriza como uma estrutura condicional ou de laço, mas sim uma interação que manda o programa exibir uma saída ao usuário.\
> Essa saída pode ser uma frase, uma valor de uma vaíavel, um conjunto de caracteres, uma lista de números, e essesncialmente qualquer informação.\
> Para que o comando funcione, ele deve estar só na linha, e o conteúdo a ser exibido deve estar dentro de parênteses posicionados ao fim da palavra:
> * **print**(contrúdo a ser exibido)

## c) Últimas questões
* Em qual exemplo utilizamos iteração condicional?
    > A iteração condicional foi utilizada no segundo programa, o da rotina de verificação de senha. Isso porque o comando **while** estabelece um laço baseado em uma condição, de maneira que sua duração é indefinida e dependente do estado dessa condição. Logo, essa iteração não é limitada por um valor, mas sim por uma característica qualitativa ou quantitativa, cuja frequência de mudança está fora do controle do programador. 
* Explique se poderíamos reescrever os dois algoritmos usando **while** ou **for**.
    > Sim.
    >
    > No primeiro caso, o uso do **while** pode substituir o **for**...**in**... se ele significar "enquanto houver termos a serem processados na lista". Dessa maneira, o comando tratará de todos os itens do conjunto e, quando acabarem, o programa continuará normalmente.
    >
    > No segundo caso, o **for**...**in**... também pode ser usado no lugar no **while**. Afinal, a verificação de senha é limitada a 4 tentativas, logo, basta criar um conjunto de quatro itens, e iterar o laço 4 vezes, parando quando a senha digitada for igual a senha da entrada, ou os itens da lista acabarem, e o programa devolver "ERRO".