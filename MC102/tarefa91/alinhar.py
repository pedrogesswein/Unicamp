def ler_arquivo(arquivo):
    sem_espaço = []
    linha_n = []
    with open(arquivo) as arquivo:
        for line in arquivo:
            linha_n = line.split()
            
            if linha_n == []:
                sem_espaço.append("break")
            else:
                for n in linha_n:
                    sem_espaço.append(n)

            linha_n = []

    return sem_espaço

def formatar(sem_espaço, largura):
    contagem = 0
    linha = []
    final = []
    for p in sem_espaço:
        if p != "break":
            if contagem == 0:
                contagem += len(list(p))
                linha.append(p)

            else:
                contagem += (len(list(p)) + 1)
                
                space = 0
                if contagem < largura:
                    linha.append(" ")
                    linha.append(p)

                elif contagem == largura:
                    linha.append(" ")
                    linha.append(p)
                    
                    for item in linha:
                        print(item, end="")
                    print()

                    linha = []
                    final = []
                    contagem = 0

                elif contagem > largura:
                    space = largura - (contagem - len(list(p)) - 1)
                    for s in range(space):
                        final.append(" ")
                    for palavra in linha:
                        final.append(palavra)
                    for item in final:
                        print(item, end="")
                    print()

                    linha = []
                    final = []
                    contagem = 0

                    linha.append(p)
                    contagem += len(list(p))
        
        else:
            if contagem != 0:
                space = largura - contagem
                for s in range(space):
                    final.append(" ")
                for palavra in linha:
                    final.append(palavra)
                for item in final:
                    print(item, end="")
                print()

                linha = []
                final = []
                contagem = 0

            print()

    if contagem != 0:
                space = largura - contagem
                for s in range(space):
                    final.append(" ")
                for palavra in linha:
                    final.append(palavra)
                for item in final:
                    print(item, end="")

def main():
    'Recebe um arquivo de texto e a largura da linha desejada.'
    'Transforma a linha do arquivo em uma lista.'
    'Ler o tamanho da linha, e separar as palavras/pontuação dos espaços.'
    'Ir completando a linha com caracteres, de forma que caso a palavra seja cortada, a linha será completa com espaços e pulada.'
    'Devolver o texto formatado.'

    arquivo = input()
    largura = int(input())

    sem_espaço = ler_arquivo(arquivo)

    formatar(sem_espaço, largura)

main()