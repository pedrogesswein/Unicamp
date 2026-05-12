import normalizar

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

def montar_janela(matriz, i, j, largura):
    'Monta a janela para cada pixel da matriz.'
    'Devolve uma matriz da correspondente a largura dada.'

    r = (largura - 1)//2
    if (i - r > 0) and (i + r < len(matriz)):
        i_inicial = i - r
        i_final = i + r
    elif (i - r < 0) and (i + r > len(matriz)):
        i_inicial = 0
        i_final = len(matriz)
    elif (i - r < 0) and (i + r < len(matriz)):
        i_inicial = 0
        i_final = i + r
    elif (i - r > 0) and (i + r > len(matriz)):
        i_inicial = i - r
        i_final = len(matriz)

    if (j - r > 0) and (j + r < len(matriz[i])):
        j_inicial = j - r
        j_final = j + r
    elif (j - r < 0) and (j + r > len(matriz[i])):
        j_inicial = 0
        j_final = len(matriz[i])
    elif (j - r < 0) and (j + r < len(matriz[i])):
        j_inicial = 0
        j_final = j + r
    elif (j - r > 0) and (j + r > len(matriz[i])):
        j_inicial = j - r
        j_final = len(matriz[i])

    janela = []
    for linha in range(i_inicial, i_final + 1):
        lista = []
        for coluna in range(j_inicial, j_final + 1):
            lista.append(matriz[linha][coluna])
        janela.append(lista)
    
    return janela

def verificar_preto_branco(janela, limiar, fator, largura, Imax):
    'Recebe a janela e verifica se o respectivo pixel deve ser preto ou branco.'

    contagem = 0
    for i in range(len(janela)):
        for j in range(len(janela[i])):
            if janela[i][j] <= limiar:
                contagem += 1
    percent = contagem/(largura**2)
    if percent >= fator:
        tipo = 0
    else:
        tipo = Imax

    return tipo

def montar_matriz(matriz, largura, limiar, fator, Imax):
    'Recebe todas as indormações necessárias e monta a matriz preto e branco.'

    matriz_pb = []
    for i in range(len(matriz)):
        linha = []
        for j in range(len(matriz[i])):
            janela = montar_janela(matriz, i, j, int(largura))
            tipo = verificar_preto_branco(janela, int(limiar), float(fator), int(largura), Imax)
            linha.append(tipo)
        matriz_pb.append(linha)

    return matriz_pb

def identificar_pixels(matriz, Imax):
    'Toma uma matriz imagem e identifica o número de pixels pretos e brancos.'
    'Devolve esses valores.'

    pixels_brancos = 0
    pixels_pretos = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == 0:
                pixels_pretos += 1
            elif matriz[i][j] == Imax:
                pixels_brancos += 1
    pixels = (pixels_brancos, pixels_pretos)

    return pixels

def saida(arq_entrada, arq_saida, Imax, matriz_normalizada, matriz_pb):
    'Cria um arquivo com a matriz normalizada.'
    'Devolve o número de pixels brancos e pretos da imagem de entrada e saída.'

    pi = identificar_pixels(matriz_normalizada, Imax)
    pbi, ppi = pi
    print(f"{arq_entrada}: {ppi} pixels pretos e {pbi} pixels brancos ")
    pf = identificar_pixels(matriz_pb, Imax)
    pbf, ppf = pf
    print(f"{arq_saida}: {ppf} pixels pretos e {pbf} pixels brancos")

def main():
    'Inicia lendo a entrada, para que não tenha que puxar tandos valores de uma função.'

    arq_entrada = input()
    arq_saida = input()
    largura, limiar, fator = input().split()
    
    escala, Imax, matriz = ler_arquivo(arq_entrada)
    matriz_normalizada = normalizar(matriz, Imax)
    matriz_pb = montar_matriz(matriz_normalizada, largura, limiar, fator, Imax)
    normalizar.criar_arquivo(arq_saida, escala, Imax, matriz_pb)
    saida(arq_entrada, arq_saida, Imax, matriz_normalizada, matriz_pb)

main()