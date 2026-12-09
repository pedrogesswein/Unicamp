def ler_arquivo_matriz (arquivo):
    with open(arquivo) as arquivo:
        matriz = []
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != "\n":
                    lista.append(int(coluna))
            matriz.append(lista)
    return matriz

def calcular_determinante_matriz_2x2 (matriz):
    det_2x2 = matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]
    return det_2x2

def calcular_determinante_matriz_3x3 (matriz):
    det_3x3 = 0
    for i in range(3):
        pivo = matriz[0][i]
        if i == 0:
            matriz_2x2 = [
                [matriz[1][1], matriz[1][2]],
                [matriz[2][1], matriz[2][2]] 
            ]
        elif i == 1:
            matriz_2x2 = [
                [matriz[1][0], matriz[1][2]],
                [matriz[2][0], matriz[2][2]] 
            ]
        elif i == 2:
            matriz_2x2 = [
                [matriz[1][0], matriz[1][1]],
                [matriz[2][0], matriz[2][1]] 
            ]
        det_2x2 = calcular_determinante_matriz_2x2(matriz_2x2)
        if (i+1) % 2 == 0:
            pivo = -pivo
        det_3x3 += pivo*det_2x2
    return det_3x3

def main():
    arq = input()
    matriz = ler_arquivo_matriz(arq)
    det_3x3 = calcular_determinante_matriz_3x3(matriz)
    print(det_3x3)

if __name__ == "__main__":
    main()