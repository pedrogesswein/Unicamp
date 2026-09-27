#include <stdio.h>
#include <stdlib.h>


typedef struct No {
    int Valor;          //Valor daquele respectivo nó
    struct No *prox;    //Ponteiro para o próximo nó
} no;


typedef struct Conjunto {
    no *sentinela;      //Ponteiro para a sentinela daquele conjunto
    int Nome;           //Nome daquele conjunto (1 a 128)
} conjunto;


void cria_conjunto_vazio(conjunto* lista, int nome) {
    
    /*===================================================================================================
    Para criar o conjunto vazio, primeiro eu verifico se a posição desse conjunto no vetor "lista" já foi
    acessada anteriormente através no nome (int) salvo. Se o nome coincidir com o nome do conjunto, isso
    indica que já existe um conjunto com esse nome. Então, nesse caso, a memória será
    liberada ao percorrer cada nó do conjunto anterior. Após isso, um novo nó sentinela será criado e 
    adicionado ao novo conjunto.
    =====================================================================================================*/

    //Libera a memória dos nós, incluindo o sentinela (mesmo se o conjunto for vazio)
    no* atual = lista[nome].sentinela;
    no* auxiliar;
    while (atual != NULL) {
        auxiliar = atual -> prox;
        free(atual);
        atual = auxiliar;
    }

    //Cria o conjunto vazio (pela primeira vez ou após ter sido liberado)
    no* S = malloc(sizeof(no));
    if (S == NULL) {
        printf("Erro de alocação de memória\n");
    }
    S -> prox = NULL;

    lista[nome].Nome = nome;
    lista[nome].sentinela = S;
}


void inserir_elementos(conjunto* lista) {
    
    /*===================================================================================================
    Para a inserção, considerou-se um algoritmo onde cada novo elemento será procurado no conjunto, de 
    maneira que, mesmo que o conjunto já tenha elementos, se a pesquisa chegar em NULL ou em um valor
    maior que o novo Valor, então o novo elemento será adicionado ao conjunto respeitando a ordem cresecente!
    No caso de já existir um elemento igual no conjunto, o novo nó será liberado da memória e seu valor
    ignorado, respeitando as regras.
    =====================================================================================================*/
    
    int nome;       //Nome do conjunto para inserção
    int quantidade; //Quantidades de itens a serem adicionados
    scanf("%d %d", &nome, &quantidade);
    
    //Ponteiros para fazer a ordenação
        no* anterior;
        no* auxiliar;
        
    //Adicionando os demais elementos em ordem crescente (referente ao auxiliar)
    for (int i = 0; i < quantidade; i++) {
        
        //Ponteiros para fazer a ordenação
        anterior = lista[nome].sentinela;
        auxiliar = anterior -> prox;

        //Ainda não se sabe qual é o novo -> prox
        no* novo = malloc(sizeof(no));
        if (novo == NULL) {
            printf("Erro de alocação de memória\n");
        }
        scanf("%d", &novo -> Valor);
        
        //Procura no conjunto até o NULL ou até o valor se tornar maior que o novo valor
        while ((auxiliar != NULL) && (auxiliar -> Valor < novo -> Valor)) {
            anterior = auxiliar;
            auxiliar = auxiliar -> prox;
        }

        //Se parou pelo NULL, adiciona no final (após o anterior)
        if (auxiliar == NULL) {
            anterior -> prox = novo;
            novo -> prox = NULL;
        }

        //Casos em que não é NULL
        else {
            
            //Se parou porque o valor ficou maior que o novo Valor
            if (auxiliar -> Valor > novo -> Valor) {
                anterior -> prox = novo;
                novo -> prox = auxiliar;
            }

            //Se parou porque o valor é igual ao novo Valor, a memória deve ser liberada
            else if (auxiliar -> Valor == novo -> Valor) {
                free(novo);
            }
        }
    }        
}


void remover_elementos(conjunto* lista) {

   /*===================================================================================================
    Nessa operação, cada elemento a ser removido será pesquisado no conjunto e, ao ser encontrado, o nó
    correspondente aquele valor será liberado e o nó anterior passará a ter o seu apontador *prox apontado
    para o *prox do nó removido. Caso a procura pelo valor alcance um Valor maior que aquele que será 
    removido, o loop passa para o próximo valor. 
    =====================================================================================================*/

    int nome;       //Nome do conjunto para remoção
    int quantidade; //Quantidades de itens a serem removidos
    scanf("%d %d", &nome, &quantidade);

    //Ponteiros para fazer a ordenação pós remoção
        no* anterior;
        no* auxiliar;

    //Pesquisando cada elemento a ser removido dentro do conjunto
    for (int i = 0; i < quantidade; i++) {

        int valor_removido;  //Valor a ser removido
        scanf("%d", &valor_removido);

        //Ponteiros para fazer a ordenação pós remoção
        anterior = lista[nome].sentinela;
        auxiliar = anterior -> prox;

        //Percorre o conjunto até o NULL ou até o Valor se tornar igual ou maior ao valor_removido
        while ((auxiliar != NULL) && (auxiliar -> Valor < valor_removido)) {
            anterior = auxiliar;
            auxiliar = auxiliar -> prox;
        }
        
        //Caso não seja NULL (evitar um Segmentation Fault)
        if (auxiliar != NULL) {
            
            //Se existir um valor igual no conjunto, liberar o nó e fechar a corrente de apontadores
            if (auxiliar -> Valor == valor_removido) {
                anterior -> prox = auxiliar -> prox;
                free(auxiliar);
            }
            //Caso contrário, continuar a pesquisa/remoção do próximo elemento
        }
    }
}


void uniao_dos_conjuntos(conjunto* lista) {

    /*===================================================================================================
    Nessa operação, o ideal é um algoritmo que une os conjuntos já em ordem crescente. Para essa operação
    devemos liberar o conjunto antigo da memória e adicionar os elementos em ordem crescente. Para isso,
    um conjunto inteiro será adicionado ao novo/zerado e, após isso, cada elemento do outro conjunto 
    passará pela mesmo lógica de comparação individual para saber sua posição. Caso a pesquisa alcance NULL 
    ou um Valor maior do que o pesquisado, saberemos que B não tem esse nó, então ele será adicionado no 
    novo conjunto. Caso um valor igual seja encontrado, passa-se para o próximo. Nessa operação, não é 
    necessário liberar os dois conjuntos geradores da memória.
    =====================================================================================================*/

    int conjunto_novo;
    int conjunto_A;
    int conjunto_B;
    scanf("%d %d %d", &conjunto_novo, &conjunto_A, &conjunto_B);

    //Limpando o conjunto_novo, incluindo a sentinela, e criando-o novamente
    cria_conjunto_vazio(lista, conjunto_novo);

    //Adicionando os elementos do conjunto_A ao conjunto_novo
    no* add = lista[conjunto_A].sentinela -> prox;
    no* auxiliar = lista[conjunto_novo].sentinela;
    while (add != NULL) {
        no* novo = malloc(sizeof(no));
        if (novo == NULL) {
            printf("Erro de alocação de memória\n");
        }
        novo -> Valor = add -> Valor;       //Passando o valor de add para o novo nó
        auxiliar -> prox = novo;            //Ligando o novo nó ao conjunto_novo
        novo -> prox = NULL;                //Passando o NULL pra frente
        auxiliar = novo;                    //Tomando o novo nó de referência
        add = add -> prox;                  //Passando para o próximo nó do conjunto_A
    }

    //Para cada elemento de B, verificando se ele existe ou não em A
    add = lista[conjunto_B].sentinela -> prox;
    no* anterior;
    while (add != NULL) {
        anterior = lista[conjunto_novo].sentinela;
        auxiliar = anterior -> prox;
        while ((auxiliar != NULL) && (auxiliar -> Valor < add -> Valor)) {
            anterior = auxiliar;
            auxiliar = auxiliar -> prox;
        }

        //Caso o NULL tenha sido alcançado, então o valor add é grande e não está no conjunto
        if (auxiliar == NULL) {
            no* novo = malloc(sizeof(no));
            if (novo == NULL) {
                printf("Erro de alocação de memória\n");
            }
            novo -> Valor = add -> Valor;   //Passando o valor de add para o novo nó
            anterior -> prox = novo;        //Ligando o novo nó ao conjunto_novo
            novo -> prox = NULL;            //Declarando que o novo nó é o último
        }

        //Caso não seja NULL
        else {
            
            //Caso o valor add seja menor e distinto que o valor seguinte no conjunto_novo
            if ((add -> Valor < auxiliar -> Valor) && (add -> Valor != anterior -> Valor)) {
                no* novo = malloc(sizeof(no));
                if (novo == NULL) {
                    printf("Erro de alocação de memória\n");
                }
                novo -> Valor = add -> Valor;   //Passando o valor de add para o novo nó
                anterior -> prox = novo;        //Ligando o novo nó ao conjunto_novo
                novo -> prox = auxiliar;        //
            }
            //Caso o valor add já esteja no conjunto_novo, nada acontece (passa pro próximo)
        }

        //Passando para o próximo valor do conjunto B
        add = add -> prox;
    }
}


void intersecao_dos_conjuntos(conjunto* lista) {

    /*===================================================================================================
    O novo conjunto conterá os elementos que estiverem tanto em A quanto em B. Pra isso, o conjunto_novo
    será liberado e então cada elemento de A será comparado com cada elemento de B a fim de encontrar um
    elemento que pertença a ambos. O loop de comparação parará caso chegue no NULL (sem valor) ou caso
    o valor de B se tornar maior que o de A, indicando que o valor pode existir em B. Ai basta comparar 
    esse caso em específico.
    =====================================================================================================*/

    int conjunto_novo;
    int conjunto_A;
    int conjunto_B;
    scanf("%d %d %d", &conjunto_novo, &conjunto_A, &conjunto_B);

    //Limpando o conjunto_novo, incluindo a sentinela, e criando-o novamente
    cria_conjunto_vazio(lista, conjunto_novo);

    //Percorrendo A e comparando com os valores de B
    no* no_A = lista[conjunto_A].sentinela -> prox;
    no* no_B;
    no* anterior;
    no* reff = lista[conjunto_novo].sentinela;

    while (no_A != NULL) {

        //Percorrendo B para comparar os valores e procurar um par igual
        anterior = lista[conjunto_B].sentinela;
        no_B = anterior -> prox;
        while ((no_B != NULL) && (no_B -> Valor < no_A -> Valor)) {
            anterior = no_B;
            no_B = no_B -> prox;
        }

        //Verificando se não vou procura um valor em NULL
        if (no_B != NULL) {
            if (no_B -> Valor == no_A -> Valor) {
                no* novo = malloc(sizeof(no));
                if (novo == NULL) {
                    printf("Erro de alocação de memória\n");
                }
                novo -> Valor = no_A -> Valor;  //Passando o valor da interseção para o novo nó
                reff -> prox = novo;            //Ligando o valor novo ao conjunto_novo
                novo -> prox = NULL;            //Declarando que ele é o último
                reff = novo;                    //Atualizando a reff
            }
            //Os casos em que o loop parou pelo NULL ou pelo > são ignorados
        }
        
        //Passando para o próximo valor de A
        no_A = no_A -> prox;
    }
}


void diferenca_dos_conjuntos(conjunto* lista) {

    /*===================================================================================================
    A diferença consiste do conjunto A - conjunto B, ou seja, serão salvos os itens de A que não estão em
    B. Logo, para criar esse novo conjunto, primeiro ele será liberado, depois, para cada elemento de A, B
    será percorrido para achar algum par, caso não haja, o elemento de A é adicionado no novo conjunto. 
    Caso o loop de B chegue ao fim (NULL) ou caso ele alcance um valor maior que o desejado (>), o valor
    de A será adicionado.
    =====================================================================================================*/

    int conjunto_novo;
    int conjunto_A;
    int conjunto_B;
    scanf("%d %d %d", &conjunto_novo, &conjunto_A, &conjunto_B);

    //Limpando o conjunto_novo, incluindo a sentinela, e criando-o novamente
    cria_conjunto_vazio(lista, conjunto_novo);

    //Percorrendo A e comparando com os valores de B
    no* no_A = lista[conjunto_A].sentinela -> prox;
    no* no_B;
    no* anterior;
    no* reff = lista[conjunto_novo].sentinela;

    while (no_A != NULL) {

        //Percorrendo B para comparar os valores e procurar um par igual
        anterior = lista[conjunto_B].sentinela;
        no_B = anterior -> prox;
        while ((no_B != NULL) && (no_B -> Valor < no_A -> Valor)) {
            anterior = no_B;
            no_B = no_B -> prox;
        }

        //Caso tenha chegado ao fim (NULL)
        if (no_B == NULL) {
            marco:  //Marco para o salto do goto (evitar o erro NULL)
            no* novo = malloc(sizeof(no));
            if (novo == NULL) {
                printf("Erro de alocação de memória\n");
            }
            novo -> Valor = no_A -> Valor;  //Passando o valor de A para o novo nó
            reff -> prox = novo;            //Ligando o novo nó ao novo conjunto
            novo -> prox = NULL;            //Declarando que o próximo é o NULL
            reff = novo;                    //Atualizando a reff
        }

        //Caso não seja NULL
        else{
            
            //Se ele parou por ser maior e diferente de A
            if (no_B -> Valor != no_A -> Valor) {
                goto marco; //Vai para a parte de adição de nó
            }
            //O caso de ser igual é o que configura uma não adição ao novo conjunto
        }

        //Passando para o próximo elemento de A
        no_A = no_A -> prox;
    }
}


void pesquisa_elemento(conjunto* lista) {

    /*===================================================================================================
    Dado um elemento x e um conjunto i, basta percorrer i até encontrar x ou, caso ele não exista em i,
    chegar ao NULL ou num valor maior que x. Dependendo do caso, devolver uma mensagem específica.
    =====================================================================================================*/

    int nome;
    int x;
    scanf("%d %d", &nome, &x);

    no* anterior = lista[nome].sentinela;
    no* elemento = anterior -> prox;
    //Percorrendo o conjunto procurando x
    while ((elemento != NULL) && (elemento -> Valor < x)) {
        anterior = elemento;
        elemento = elemento -> prox;
    }

    //Caso não tenha chegado no fim do conjunto esteja em i 
    if (elemento != NULL) {
        
        //Se x está no conjunto
        if (elemento -> Valor == x) {
            printf("%d esta em C%d\n", x, nome);
        }

        //Caso contrário
        else {
            printf("%d nao esta em C%d\n", x, nome);
        }
    }

    //Se chegar no fim
    else {
        printf("%d nao esta em C%d\n", x, nome);
    }
}


void imprimir_elementos(conjunto* lista) {

    /*===================================================================================================
    Percorre o conjunto e imprime. Percorre até o NULL.
    =====================================================================================================*/

    int nome;
    scanf("%d", &nome);

    //Percorrendo o conjunto e imprimindo
    no* reff = lista[nome].sentinela -> prox;
    int anterior = 0;
    printf("C%d = {", nome);    //Primeira metade (caso seja NULL)
    while (reff != NULL) {
        
        //Se houver um elemento já impresso, adiciona a vírgula
        if (anterior == 1) {
            printf (", %d", reff -> Valor);
        }

        //Do contrário, imprime direto
        else {
            printf("%d", reff -> Valor);
            anterior = 1;
        }
        
        //Passa para o próximo elemento
        reff = reff -> prox;
    }
    printf("}\n");  //Termina com a segunda metade das chaves
}


void libera_a_memoria(conjunto* lista) {

    /*===================================================================================================
    Como toda a memória alocada deve ser liberada, a lógica é a seguinte: percorrer o vetor de 128 
    conjuntos, liberando a memória de cada nó do conjunto. A limpeza para quando o *prox for NULL. No fim
    libera a memória reservada para a lista de conjuntos.
    =====================================================================================================*/

    //Percorrendo cada elemento/conjunto da lista
    for (int i = 0; i < 128; i++) {

        //Iniciando um loop que vai limpar todos os nós até o NULL
        no* cheio = lista[i].sentinela;
        no* auxiliar;
        while (cheio != NULL) {
            auxiliar = cheio -> prox;
            free(cheio);
            cheio = auxiliar;
        }
    }

    //Limpa o espaço na memória reservado para a lista de conjuntos
    free(lista);
}


int main(void) {

    /*===================================================================================================
    A ideia principal para organizar os dados nesse problema é criar um vetor com 128 espaços para guardar 
    structs que representarão cada conjunto. Os elementos dessas structs serão os apontadores para as
    sentinelas de cada conjunto/lista encadeada e o seu respectivo nome. Por sua vez, cada lista
    encadeada/conjunto será formado, a partir da sentinela, por nós do tipo struct No que conterão o
    valor daquele nó e o endereço de memória/apontador para o próximo nó, seja ele um valor ou NULL.
    Escolheu-se utilizar as sentinelas no início dos conjuntos para facilitar as operações de incerção e
    remoção pois com elas o tratamentos dos dados no primeiro nó se torna o mesmo dos demais,
    possibilitando a generalização desses casos. 

    O programa será basicamente receber a operação na main e direcionar o código para seu respectivo ramo
    de execução. Isso se repetirá até chegar no 't'. Cada operação será executada dentro de uma função
    específica e certas operações mais repetidas poderão receber uma função a parte também.
    =====================================================================================================*/

    //Criando a o vetor "lista" com os conjuntos e zerando os nomes (nome = 128 == zero)
    conjunto* lista = malloc(128 * sizeof(conjunto));
    if (lista == NULL) {
        printf("Erro de alocação de memória\n");
    }
    for (int i = 0; i < 128; i++) {
        lista[i].Nome = 128;
        lista[i].sentinela = NULL;
    }

    char operacao;  //Identificador da operação
    scanf(" %c", &operacao);  

    //Entra em loop até receber o 't'
    while (operacao != 't') {

        //Identifica a operação para adaptar a entrada
        if (operacao == 'c') {      //Operação de criação de conjunto
            int nome;   //Nome do conjunto
            scanf("%d", &nome);
            cria_conjunto_vazio(lista, nome); 
        }

        else if (operacao == 'i') { //Operação de inserção de elementos
            inserir_elementos(lista);

        }

        else if (operacao == 'r') { //Operação de remoção de elementos
            remover_elementos(lista);
        }

        else if (operacao == 'u') { //Operação de união de conjuntos
            uniao_dos_conjuntos(lista);
        }

        else if (operacao == 'n') { //Operação de interseção de conjuntos
            intersecao_dos_conjuntos(lista);
        }

        else if (operacao == 'm') { //Operação de diferença de conjuntos
            diferenca_dos_conjuntos(lista);
        }

        else if (operacao == 'e') { //Operação de pesquisa de elemento
            pesquisa_elemento(lista);
        }

        else if (operacao == 'p') { //Operação de imprimir o conjunto
            imprimir_elementos(lista);
        }

        //Lê a próxima operação
        scanf(" %c", &operacao);
    }
    
    //Liberando a memória dos nós e dos conjuntos
    libera_a_memoria(lista);
    return 0;
}