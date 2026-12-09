def ler_arquivo():
    with open(input()) as arquivo:
        matriz = []
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != " " and coluna != "\n":
                    lista.append(int(coluna))
            matriz.append(lista)
    return matriz

def trocar_linhas_colunas(matriz):
    transposta = []
    for j in range (len(matriz[0])):
        coluna = []
        for i in range(len(matriz)):
            coluna.append(matriz[i][j])
        transposta.append(coluna)
    return transposta

def saida(transposta):
    for i in range(len(transposta)):
        for j in range(len(transposta[i])):
                print(transposta[i][j], end=" ")
        print()

def main():
    matriz = ler_arquivo()
    transposta = trocar_linhas_colunas(matriz)
    saida(transposta)

if __name__ == "__main__":
    main()