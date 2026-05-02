def ler_arquivo(arquivo):
    sem_espaço = []
    linha_n = []
    with open(arquivo) as arquivo:
        for line in arquivo:
            linha_n = line.split()
            
            if linha_n == []:
                sem_espaço.append("brk")
            else:
                for n in linha_n:
                    sem_espaço.append(n)

            linha_n = []

    return sem_espaço

def formatar_coluna(sem_espaço, largura):
    contagem = 0
    linha_lista = []
    coluna = []
    
    for p in sem_espaço:
        linha_str = ""

        if p != "brk":

            if contagem == 0:
                contagem += len(list(p))
                linha_lista.append(p)
            
            else:
                contagem += len(list(p)) + 1
                space = 0

                if contagem < largura:
                    linha_lista.append(" ")
                    linha_lista.append(p)

                elif contagem == largura:
                    linha_lista.append(" ")
                    linha_lista.append(p)

                    for i in linha_lista:
                        linha_str += i

                    coluna.append(linha_str)
                    contagem = 0
                    linha_lista = []
                
                elif contagem > largura:
                    ajustada = []
                    space = largura - (contagem - (len(list(p)) - 1))

                    for s in range(space):
                        ajustada.append(" ")
                    for i in linha_lista:
                        ajustada.append(i)
                    for item in ajustada:
                        linha_str += item

                    coluna.append(linha_str)
                    contagem = 0
                    linha_lista = []

        else:
            if contagem != 0:
                ajustada = []
                space = largura - contagem

                for s in range(space):
                    ajustada.append(" ")
                for i in linha_lista:
                    ajustada.append(i)
                for item in ajustada:
                    linha_str += item
                
    return coluna

def formatar_pagina(coluna, n_caracteres, n_linhas, largura):
    t_linhas = len(coluna)
    n_paginas = t_linhas//(2*(n_linhas))
    espaçamento = n_caracteres - (2*(largura))

    for p in range(n_paginas + 1):
        if t_linhas <= n_linhas:
            final = form_colun_ind(coluna, espaçamento, n_linhas, largura)
            
            for item in final:
                print(final, end="")
                print()
            final = []

        elif n_linhas < t_linhas <= (2*n_linhas):
            final = form_colun_dup(coluna, espaçamento, n_linhas, largura)

            
            

def form_colun_ind(coluna, espaçamento, n_linhas, largura):
    final = []
    for li in coluna:
            final.append(li)
            for e in range(espaçamento):
                final.append(" ")
            for la in range(largura):
                final.append(" ")
    
    return final

def form_colun_dup(coluna, espaçamento, n_linhas, largura):
    n = 0
    coluna1 = []
    coluna2 = []

    while n <= n_linhas: 
        for li in t_linhas:



def main():
    arquivo = input()
    n_caracteres, n_linhas = input().split()
    largura = int(input())
    
    n_linhas = int(n_linhas)
    n_caracteres = int(n_caracteres)

    sem_espaço = ler_arquivo(arquivo)

    coluna = formatar_coluna(sem_espaço, largura)

    pagina = formatar_pagina(coluna, n_caracteres, n_linhas, largura)

    breakpoint()

main()