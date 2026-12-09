def ler_arquivo(arquivo):
    sem_espaço = []
    linha_n = []
    with open(arquivo, encoding="utf-8") as arquivo:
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
                    space = largura - (contagem - len(list(p)) - 1)

                    for s in range(space):
                        ajustada.append(" ")
                    for i in linha_lista:
                        ajustada.append(i)
                    for item in ajustada:
                        linha_str += item

                    coluna.append(linha_str)
                    contagem = 0
                    linha_lista = []

                    contagem += len(list(p))
                    linha_lista.append(p)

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

                coluna.append(linha_str)
                contagem = 0
                linha_lista = []
            
            vazio_str = ""
            for la in range(largura):
                vazio_str += " "

            coluna.append(vazio_str)

    if contagem != 0:
        linha_str = ""
        ajustada = []
        space = largura - contagem
        for s in range(space):
            ajustada.append(" ")
        for i in linha_lista:
            ajustada.append(i)
        for item in ajustada:
            linha_str += item

        coluna.append(linha_str)
        
    return coluna

def formatar_pagina(coluna, n_caracteres, n_linhas, largura):
    t_linhas = len(coluna)
    n_paginas = t_linhas//(2*(n_linhas)) + 1
    espaçamento = n_caracteres - (2*(largura))

    coluna1, coluna2 = dividir_colunas(coluna, n_linhas)

    final = montar_pagina(coluna1, coluna2, espaçamento, largura)

    for pg in range(n_paginas):
        if len(final) >= n_linhas:
            for ln in range(n_linhas):
                print(final[0])
                final.pop(0)

        else:
            for ln in range(len(final)):
                print(final[ln])

            for falta in range(n_linhas - len(final)):
                linha = ""
                for flt in range(n_caracteres):
                    linha += " "
                print(linha)

        print()
        print("--- // ---")
        print()

def dividir_colunas(coluna, n_linhas):
    n_colunas = (len(coluna)//n_linhas) + 1
    coluna1 = []
    coluna2 = []

    for cln in range(n_colunas):
        if cln % 2 == 0:
            if len(coluna) >= n_linhas:
                for li in range(n_linhas):
                    coluna1.append(coluna[0])
                    coluna.pop(0)
            
            else:
                for li in range(len(coluna)):
                    coluna1.append(coluna[0])
                    coluna.pop(0)

        else:
            if len(coluna) >= n_linhas:
                for li in range(n_linhas):
                    coluna2.append(coluna[0])
                    coluna.pop(0)
            
            else:
                for li in range(len(coluna)):
                    coluna2.append(coluna[0])
                    coluna.pop(0)

    return coluna1, coluna2

def montar_pagina(coluna1, coluna2, espaçamento, largura):
    final = []

    while len(coluna2) != 0:
        linha = ""
        linha += coluna1[0]
        for e in range(espaçamento):
            linha += " "
        linha += coluna2[0]

        final.append(linha)
        coluna1.pop(0)
        coluna2.pop(0)
        
    if len(coluna1) != 0:
        for i in range(len(coluna1)):
            linha = ""
            linha += coluna1[i]
            for e in range(espaçamento):
                linha += " "
            for la in range(largura):
                linha += " "

            final.append(linha)

    return final

def main():
    arquivo = input()
    n_caracteres, n_linhas = input().split()
    largura = int(input())
    
    n_linhas = int(n_linhas)
    n_caracteres = int(n_caracteres)

    sem_espaço = ler_arquivo(arquivo)

    coluna = formatar_coluna(sem_espaço, largura)

    formatar_pagina(coluna, n_caracteres, n_linhas, largura)


main()