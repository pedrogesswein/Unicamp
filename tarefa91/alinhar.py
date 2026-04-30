def ler_arquivo(arquivo):
    sem_espaço = []
    with open(arquivo) as arquivo:
        for line in arquivo:
            sem_espaço = line.split()

    return sem_espaço

def formatar(sem_espaço, largura):
    contagem = 0
    linha = []
    final = []
    for p in sem_espaço:
        if contagem == 0:
            contagem += len(list(p))
            linha.append(p)

        else:
            contagem += len(list(p))
            
            space = 0
            if contagem < largura:
                linha.append(" ")
                linha.append(p)
                contagem += 1

            elif contagem == largura:
                linha.append(p)
                
                for item in linha:
                    print(item, end="")
                print()

                linha = []
                final = []
                contagem = 0

            elif contagem > largura:
                space = largura - (contagem - len(p))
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
                linha.append(" ")
                contagem += len(list(p)) + 1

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