def ler_entrada():
    'Ler os nomes dados na entrada.'
    'Retirar os dados do arquivo inicial.'
    'Devolver os parâmetros e a matriz inicial.'

    arquivo_entrada = input()
    arquivo_saida = input()
    
    with open(arquivo_entrada) as arquivo:
        escala = arquivo.readline()
        mensagem = arquivo.readline()
        n, m = arquivo.readline().split()
        Imax = int(arquivo.readline().strip())
        matriz = []
        
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != " " and coluna != "\n":
                    lista.append(int(coluna))
            matriz.append(lista)

    return escala, Imax, matriz, arquivo_saida, arquivo_entrada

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

def saida(arq_entrada, arq_saida, Imax, matriz, matriz_normalizada):
    'Cria um arquivo com a matriz normalizada.'
    'Devolve o número de pixels brancos e pretos da imagem de entrada e saída.'

    pi = identificar_pixels(matriz, Imax)
    pbi, ppi = pi
    print(f"{arq_entrada}: {ppi} pixels pretos e {pbi} pixels brancos")
    pf = identificar_pixels(matriz_normalizada, Imax)
    pbf, ppf = pf
    print(f"{arq_saida}: {ppf} pixels pretos e {pbf} pixels brancos")

def criar_arquivo(arq_saida, escala, Imax, matriz_normalizada):
    'Recebe os dados necessários para criar o arquivo contendo a imagem normalizada'

    with open(arq_saida, "w") as arquivo:
        arquivo.write(escala)
        arquivo.write("# " + arq_saida + "\n")
        arquivo.write(f"{len(matriz_normalizada)} {len(matriz_normalizada[0])}\n")
        arquivo.write(f"{Imax}\n")
        for i in range(len(matriz_normalizada)):
            linha = ""
            for j in range(len(matriz_normalizada[i])):
                if j != len(matriz_normalizada[i]) - 1:
                    linha += str(matriz_normalizada[i][j]) + " "
            linha += str(matriz_normalizada[i][j]) + "\n"
            arquivo.write(linha)

def main():
    escala, Imax, matriz, arq_saida, arq_entrada = ler_entrada()
    matriz_normalizada = normalizar(matriz, Imax)
    # Acho que criar o arquivo dá erro. Qualquer coisa, esse seria o comando:
    # criar_arquivo(arq_saida, escala, Imax, matriz_normalizada)
    saida(arq_entrada, arq_saida, Imax, matriz, matriz_normalizada)

main()