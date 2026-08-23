import normalizar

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


def main():
    'Inicia lendo a entrada, para que não tenha que puxar tandos valores de uma função.'

    arq_entrada = input()
    arq_saida = input()
    largura, limiar, fator = input().split()

    escala, n, m, Imax, matriz = normalizar.ler_entrada(arq_entrada)
    
    matriz_normalizada = normalizar.normalizar(matriz, Imax)

    matriz_pb = montar_matriz(matriz_normalizada, largura, limiar, fator, Imax)
    
    normalizar.criar_arquivo(arq_saida, escala, Imax, matriz_pb)
    
    normalizar.saida(arq_entrada, arq_saida, Imax, matriz, matriz_pb)


if __name__ == "__main__":
    main()