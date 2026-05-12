def ler_arquivo(arquivo):
    'Recebe um arquivo e devolve sua informações mais importantes.'
    'As outras são inferíveis.'
    
    with open(arquivo) as arquivo:
        escala = arquivo.readline(0)
        Imax = int(arquivo.readline(3).strip())
        matriz = []
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != " " and coluna != "\n":
                    lista.append(int(coluna))
                matriz.append(lista)

    return escala, Imax, matriz

def achar_valores_limite(matriz, Imax):
    'Acha o valor dos pixels main e menos luminosos.'
    'Devolve esses valores.'

    p_min = matriz[0][0]
    p_max = matriz[0][0]
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz [i][j] > p_max:
                p_max = matriz [i][j]
            elif matriz [i][j] < p_min:
                p_min = matriz [i][j]

    return p_max, p_min

def normalizar(matriz, Imax):
    'Recebe uma matriz e analisa se ela já está normalizada.'
    'Se não estiver, normaliza e devolve a matriz normalizada.'

    p_max, p_min = achar_valores_limite(matriz, Imax)
    if p_min == 0 and p_max == Imax:
        matriz_normalizada = matriz
    else:
        matriz_normalizada = []
        for i in range(len(matriz)):
            linha = []
            for j in range(len(matriz[i])):
                pixel_normalizado = Imax*(matriz[i][j] - p_min)/(p_max - p_min)
                linha.append(int(pixel_normalizado))
            matriz_normalizada.append(linha)

    return matriz_normalizada

def montar_janela(matriz, largura):
    'Monta a janela para cada pixel da matriz.'
    'Devolve uma matriz da correspondente a largura dada.'

    pass

def main():
    'Inicia lendo a entrada, para que não tenha que puxar tandos valores de uma função.'

    arq_entrada = input()
    arq_saida = input()
    largura, limiar, fator = input().split()
    
    escala, Imax, matriz = ler_arquivo(arq_entrada)
    matriz_normalizada = normalizar(matriz, Imax)
    
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
    janela = montar_janela(matriz_normalizada, largura)
    
main()