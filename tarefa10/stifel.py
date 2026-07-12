def stifel(n, k):
    coeficientes = []
    for _ in range(n + 1):
        coeficientes.append([None] * (k + 1))
    return coeficiente(n, k, coeficientes)

def coeficiente(n, k, matriz):    
    if matriz[n][k] == None:
        if (k == 0) or (k == n): 
            matriz[n][k] = 1
        else:
            matriz[n][k] = coeficiente(n-1, k-1, matriz) + coeficiente(n-1, k, matriz)
    return matriz[n][k]

def main():
    n, k = input().split()

    print(stifel(int(n), int(k)))

main()