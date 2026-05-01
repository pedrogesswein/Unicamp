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
                


    return coluna

def main():
    arquivo = input()
    n_caracteres, n_linhas = input().split()
    largura = int(input())
    
    n_linhas = int(n_linhas)
    n_caracteres = int(n_caracteres)

    sem_espaço = ler_arquivo(arquivo)

    formatar_coluna(sem_espaço, largura)

    breakpoint()

main()