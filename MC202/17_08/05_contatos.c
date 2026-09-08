#include <stdio.h>
#include <string.h>


struct contatos { //Cria o conjunto de dados anexados à um contato
    char nome[51];              //Nome do contato str
    char endereco[101];         //Endereço do contato str
    char telefone[16];          //Telefone (somente números) => Pode começar em 0!!
    char data[10];               //Formato: 'dd/mm/aa\0'
};


void insercao (struct contatos lista_contatos[], int leitura) {
    scanf(" %[^\n]", lista_contatos[leitura].nome);
    scanf(" %[^\n]", lista_contatos[leitura].endereco);
    scanf(" %s", lista_contatos[leitura].telefone);
    scanf(" %s", lista_contatos[leitura].data);

    printf("Contato para %s inserido.\n", lista_contatos[leitura].nome);
    printf("\n");
}


int remocao (struct contatos lista_contatos[], int leitura) {
    
    int removidos = 0;              //Conta quantos contatos foram removidos
    char contato_removido[50];      //Salva o nome que será removido
    scanf(" %[^\n]", contato_removido);

    //Utiliza a biblioteca string.h para comparar o nome/palavra inteiro
    for (int i = 0; i < leitura; i++) {
        if (strcmp(contato_removido, lista_contatos[i].nome) == 0) {
            removidos++;
            
            //Percorre os itens depois do removido e os jogam uma posição pra trás
            for (int p = i; p < leitura - 1; p++) {
                lista_contatos[p] = lista_contatos[p + 1];
            }
            //****Mesmo com o os itens em p e p+1 sendo iguais, a saída da impressão é controlada pela leitura
        }
    }
    printf("Contatos de %s removidos: %d.\n", contato_removido, removidos);
    printf("\n");
    return leitura - removidos;
}


void busca (struct contatos lista_contatos[], int leitura) {

    printf("Resultado da busca:\n");
    char busca[50];
    scanf(" %[^\n]", busca);
    int status = 1;

    //Percorre a lista_contatos e identifica cada caso em que a busca aparece na ordem
    for (int i = 0; i < leitura; i++) {
        if (strstr(lista_contatos[i].nome, busca) != NULL) {
            printf("(%d) %s\t%s\t%s\t%s\n", 
                i+1,
                lista_contatos[i].nome,
                lista_contatos[i].endereco,
                lista_contatos[i].telefone,
                lista_contatos[i].data);
                printf("\n");
            status = 0;
        }
    }
    if (status) {
        printf("Nenhum contato.\n");
        printf("\n");
    }
}


void impressao (struct contatos lista_contatos[], int leitura) {
    printf("Listagem:\n");
    for (int i = 0; i < leitura; i++) {
        printf("(%d) %s\t%s\t%s\t%s\n", 
                i+1,
                lista_contatos[i].nome,
                lista_contatos[i].endereco,
                lista_contatos[i].telefone,
                lista_contatos[i].data);
            //printf("\n");
    }
    printf("\n");
}


int main(void) {

    struct contatos lista_contatos[1000]; //Inicializando a lista com os contatos
    int leitura = 0;          //Inicializando a contadora de posição na lista

    /*==============================================================
        A entrada vai ser recebida por um while e scanf. A leitura
        para assim que receber 'f'. As linhas específicas da entrada
        referentes a cada operação serão tratadas individualmente em
        cada caso, no meio da leitura.
    ==============================================================*/
    char operacao;
    while (scanf(" %c", &operacao)) {
        
        //Exeuta a operação de inserção
        if (operacao == 'i') {
            insercao(lista_contatos, leitura);
            leitura++; //Cada leitura é individual por contato
        }

        //Executa a operação de remoção
        else if (operacao == 'r') {
            leitura = remocao(lista_contatos, leitura);
        }
        
        //Executa a operação de busca
        else if (operacao == 'b') {
            busca(lista_contatos, leitura);
        }
        
        //Executa a operação de impressão
        else if (operacao == 'p') {
            impressao(lista_contatos, leitura);
        }

        //Finaliza o programa
        else if (operacao == 'f') {
            break;
        }
    }
    return 0;
}