def determinante(matriz, n):
    if n == 1:
        return matriz[0][0]
    if n == 2:
        return matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]
    else:
        det = 0
        for j in range(n):
            det += matriz[0][j]*((-1)**(1+(j+1)))*determinante(cofator(j, matriz), n-1)
        return det

def cofator(j_removido, matriz):
    mtrz = []
    for i in range(len(matriz)):
        if i != 0:
            linha = []
            for j in range(len(matriz[i])):
                if j != j_removido:
                    linha.append(matriz[i][j])
            mtrz.append(linha)
    return mtrz

def main():
    n = int(input())
    matriz = []
    for _ in range(n):
        lista = input().split()
        linha = []
        for num in lista:
            linha.append(float(num))
        matriz.append(linha)

    print(f"{determinante(matriz, n):.2f}")

main()