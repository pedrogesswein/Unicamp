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
    c, b, e, d = verificar_adjacentes(matriz, i, j)

    if c=='branco' and b=='branco' and e=='branco' and d=='branco':
        matriz[i][j] = 255
    else:
        if c=='preto':
            matriz[i-1][j] = 255
            esconder_colonia(matriz, i-1, j)
        if b=='preto':
            matriz[i+1][j] = 255
            esconder_colonia(matriz, i+1, j)
        if e=='preto':
            matriz[i][j-1] = 255
            esconder_colonia(matriz, i, j-1)
        if d=='preto':
            matriz[i][j+1] = 255
            esconder_colonia(matriz, i, j+1)

def verificar_adjacentes(matriz, i, j):
    c = 'branco'
    b = 'branco'
    e = 'branco'
    d = 'branco'
    if i-1 >= 0:
        if matriz[i-1][j] == 0:
            c = 'preto'
    if i+1 <= len(matriz)-1:
        if matriz[i+1][j] == 0:
            b = 'preto'
    if j-1 >= 0:
        if matriz[i][j-1] == 0:
            e = 'preto'
    if j+1 <= len(matriz[i])-1:
        if matriz[i][j+1] == 0:
            d = 'preto'
    return c, b, e, d
    
def main():
    """
    Para analizar cada pixel de uma imagem binarizada, precisamos 
    """
    nome_entrada = input()

    matriz = ler_arquivo(nome_entrada)

    n_colonias = percorrer_matriz(matriz)

    print(f"A imagem tem {n_colonias} colônias.")

main()