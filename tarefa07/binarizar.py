def ler_arquivo(arquivo):
    'Recebe um arquivo e devolve sua informações mais importantes.'
    'As outras são inferíveis.'
    
    with open(arquivo) as arquivo:
        matriz = []
        for i, linha in enumerate(arquivo):
            if i == 0:
                escala = linha
            elif i == 2:
                n, m = linha.split()
            elif i == 3:    
                Imax = int(linha.strip())
            elif i > 3:    
                lista = []
                for coluna in linha.split():
                    if coluna != " " and coluna != "\n":
                        lista.append(int(coluna))
                matriz.append(lista)
        assert int(m) == len(matriz) and int(n) == len(matriz[0])

    return escala, Imax, matriz

def achar_valores_limite(matriz, Imax):
    'Acha o valor dos pixels mais e menos luminosos.'
    'Devolve esses valores.'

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

def linhas_janela(matriz, i, r):
    'Confere os índices das linhas englobadas pela janela.'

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
    'Confere os índices das colunas englobadas pela janela.'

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
    'Monta a janela para cada pixel da matriz.'
    'Devolve uma matriz correspondente a largura dada.'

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

def criar_arquivo(arq_saida, escala, Imax, matriz_pb):
    'Recebe os dados necessários para criar o arquivo contendo a imagem normalizada'

    with open(arq_saida, "w") as arquivo:
        arquivo.write(escala)
        arquivo.write("# " + arq_saida + "\n")
        arquivo.write(f"{len(matriz_pb[0])} {len(matriz_pb)}\n")
        arquivo.write(f"{Imax}\n")
        for i in range(len(matriz_pb)):
            linha = ""
            for j in range(len(matriz_pb[i])):
                if j != len(matriz_pb[i]) - 1:
                    linha += str(matriz_pb[i][j]) + " "
            linha += str(matriz_pb[i][j]) + "\n"
            arquivo.write(linha)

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

def saida(arq_entrada, arq_saida, Imax, matriz, matriz_pb):
    'Cria um arquivo com a matriz normalizada.'
    'Devolve o número de pixels brancos e pretos da imagem de entrada e saída.'

    pi = identificar_pixels(matriz, Imax)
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
    matriz_normalizada = normalizar_matriz(matriz, Imax)
    matriz_pb = montar_matriz(matriz_normalizada, largura, limiar, fator, Imax)
    criar_arquivo(arq_saida, escala, Imax, matriz_pb)
    saida(arq_entrada, arq_saida, Imax, matriz, matriz_pb)

main()