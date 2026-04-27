def ler_arquivo(arquivo)
    linha = []
    sem_espaço = []
    with open(arquivo) as arquivo:
        for line in arquivo:
            linha.append(line)
            sem_espaço.append(line.split())

    return linha, sem_espaço

def construção(linha, sem_espaço):
    n = len(linha)



def main():
    'Recebe um arquivo de texto e a largura da linha desejada.'
    'Transforma a linha do arquivo em uma lista.'
    'Ler o tamanho da linha, e separar as palavras/pontuação dos espaços.'
    'Ir completando a linha com caracteres, de forma que caso a palavra seja cortada, a linha será completa com espaços e pulada.'
    'Devolver o texto formatado.'

    arquivo = input()
    largura = input()

    linha, sem_espaço = ler_arquivo(arquivo)

    construção(linha, sem_espaço)

main()