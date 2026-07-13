def ler_arquivo(nome_entrada):
    with open(nome_entrada) as arquivo:
        matriz = []
        for i, linha in enumerate(arquivo):
            if i > 3:    
                lista = []
                for coluna in linha.split():
                    if coluna != " " and coluna != "\n":
                        lista.append(int(coluna))
                matriz.append(lista)
    return matriz

def percorrer_matriz(matriz):
    contagem = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == 0:
                contagem += 1
                esconder_colonia(matriz, i, j)
    return contagem

def esconder_colonia(matriz, i, j):
    if ((matriz[i+1][j] == 255) and 
        (matriz[i-1][j] == 255) and 
        (matriz[i][j-1] == 255) and 
        (matriz[i][j+1] == 255)):
        matriz[i][j] = 255
    else:
        eixo = [-1, 1]
        for x in eixo:
            if matriz[i+x][j] == 0:
                matriz[i+x][j] = 255
                esconder_colonia(matriz, i+x, j)
        for y in eixo:    
            if matriz[i][j+y] == 0:
                matriz[i][j+y] = 255
                esconder_colonia(matriz, i, j+y)
    
def main():
    """
    Para analizar cada pixel de uma imagem binarizada, precisamos 
    """
    nome_entrada = input()

    matriz = ler_arquivo(nome_entrada)

    n_colonias = percorrer_matriz(matriz)

    print(f"A imagem tem {n_colonias} colônias.")

main()