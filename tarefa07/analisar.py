import normalizar
import binarizar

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
            py = i + 0.5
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

    escala, n, m, Imax, matriz = normalizar.ler_arquivo(arq_entrada)

    matriz_normalizada = normalizar.normalizar(matriz, Imax)

    matriz_binarizada = binarizar.montar_matriz(matriz_normalizada, largura, limiar, fator, Imax)

    contagem_pixels = analisar_imagem(matriz_binarizada, int(x), int(y), int(raio))
    
    saida(int(n_medio), contagem_pixels)

main()