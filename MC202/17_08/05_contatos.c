#include <stdio.h>


struct contatos { //Cria o conjunto de dados anexados à um contato
    char nome[50];              //Nome do contato str
    char endereco[100];         //Endereço do contato str
    long long int telefone;     //Telefone (somente números)
    int data[3];               //Formato: dd/mm/aa
};


void insercao (struct contatos lista_contatos[], int leitura) {
    scanf(" %[^\n]", lista_contatos[leitura].nome);
    scanf(" %[^\n]", lista_contatos[leitura].endereco);
    scanf("%lld", lista_contatos[leitura].telefone);
    scanf("%d/%d/%d",   &lista_contatos[leitura].data[0], 
                        &lista_contatos[leitura].data[1], 
                        &lista_contatos[leitura].data[2]);
}


int remocao (struct contatos lista_contatos[], int leitura) {
    int removidos = 0;              //Conta quantos contatos foram removidos
    char contato_removido[50];      //Salva o nome que será removido
    int status = 0;                 //Identifica se há uma comparação em andamento
    scanf(" %[^\n]", contato_removido);
    for (int i = 0; i < leitura; i++) {
        char nome = lista_contatos[i].nome;
        for (int c = 0; c < 50; c++) {
            
            //Caso chegue ao final do nome no contato
            if (nome[c] == '\0') {
                break;
            }

            //Caso haja um nome sendo comparado
            else if (status) {
                if (nome[c] == contato_removido[s])
            }

            //Caso não haja um nome sendo comparado
            else {

                //Caso apareça uma semelhança, muda o status
                if (nome[c] == contato_removido[0]) {
                    status = 1;
                    int s = 1;
                }
            }
        }
    }
}


void busca (char lista_contatos[]) {}


void impressao (char lista_contatos[]) {}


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
    while (scanf("%c", &operacao)) {
        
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
            busca(lista_contatos);
        }
        
        //Executa a operação de impressão
        else if (operacao == 'p') {
            impressao(lista_contatos);
        }

        //Finaliza o programa
        else if (operacao = 'f') {
            break;
        }
    }
    return 0;
}