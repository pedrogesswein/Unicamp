def ler_arquivo(arq):
    with open(arq) as arquivo:
        matriz = []
        for i, linha in enumerate(arquivo):
            if i == 3:    
                Imax = int(linha.strip())
            elif i > 3:    
                lista = []
                for coluna in linha.split():
                    if coluna != " " and coluna != "\n":
                        lista.append(int(coluna))
                matriz.append(lista)

    return Imax, matriz

def achar_valores_limite(matriz, Imax):
    p_min = matriz[0][0]
    p_max = matriz[0][0]
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] > p_max:
                p_max = matriz[i][j]
            elif matriz[i][j] < p_min:
                p_min = matriz[i][j]
    
    return p_max, p_min

def normalizar_matriz(matriz, Imax):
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

def linhas_janela(matriz, i, r):
    if i - r < 0:
        i_inicial = 0
    elif i - r >= 0:
        i_inicial = i - r

    if i + r > len(matriz) - 1:
        i_final = len(matriz) - 1
    elif i + r <= len(matriz) - 1:
        i_final = i + r

    return i_inicial, i_final

def colunas_janela(matriz, i, j, r):
    if j - r < 0:
        j_inicial = 0
    elif j - r >= 0:
        j_inicial = j - r

    if j + r > len(matriz[i]) - 1:
        j_final = len(matriz[i]) - 1
    elif j + r <= len(matriz[i]) - 1:
        j_final = j + r

    return j_inicial, j_final

def montar_janela(matriz, i, j, largura):
    r = (largura - 1)//2
    i_i, i_f = linhas_janela(matriz, i, r)
    j_i, j_f = colunas_janela(matriz, i, j, r)
    
    janela = []
    for linha in range(i_i, (i_f + 1)):
        lista = []
        for coluna in range(j_i, (j_f + 1)):
            lista.append(matriz[linha][coluna])
        janela.append(lista)
    
    return janela

def verificar_preto_branco(janela, limiar, fator, largura, Imax):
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
    matriz_pb = []
    for i in range(len(matriz)):
        linha = []
        for j in range(len(matriz[i])):
            janela = montar_janela(matriz, i, j, int(largura))
            tipo = verificar_preto_branco(janela, int(limiar), float(fator), int(largura), Imax)
            linha.append(tipo)
        matriz_pb.append(linha)

    return matriz_pb

def calcular_distancia(centro, ponto):
    import math
    distancia = math.sqrt((centro[0] - ponto[0])**2 + (centro[1] - ponto[1])**2)
    return distancia

def analisar_imagem(matriz, x, y, raio):
    centro = (x + 0.5, (len(matriz) - 1 - y + 0.5))
    contagem = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            px = j + 0.5
            py = (len(matriz) - 1 - i) + 0.5
            ponto = (px, py)
            distancia = calcular_distancia(centro, ponto)
            tipo = matriz[i][j]
            if tipo == 0:
                if distancia <= raio:
                    contagem += 1

    return contagem

def saida(n_medio, contagem):
    n_colonias = contagem//n_medio
    if 30 <= n_colonias <= 300:
        print(f"Número de colônias estimado: {n_colonias}")
        print("Placa adequada para contagem.") 
    elif n_colonias > 300:
        print(f"Número de colônias estimado: {n_colonias}")
        print("Placa inadequada, dilua mais a amostra.") 
    elif n_colonias < 30:
        print(f"Número de colônias estimado: {n_colonias}")
        print("Placa inadequada, dilua menos a amostra.") 

def main():
    
    arq_entrada = input()
    largura, limiar, fator = input().split()
    x, y, raio = input().split()
    n_medio = input()

    Imax, matriz = ler_arquivo(arq_entrada)
    matriz_normalizada = normalizar_matriz(matriz, Imax)
    matriz_binarizada = montar_matriz(matriz_normalizada, int(largura), int(limiar), float(fator), Imax)
    contagem_pixels = analisar_imagem(matriz_binarizada, int(x), int(y), int(raio))
    saida(int(n_medio), contagem_pixels)

main()