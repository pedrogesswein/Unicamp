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

def soma_da_primeira_coluna(matriz):
    soma = 0
    for i in range(len(matriz)):
        soma += matriz[i][0]
    return soma

def soma_da_diagonal_principal(matriz):
    soma = 0
    for i in range(len(matriz)):
        soma += matriz[i][i]
    return soma

def soma_da_diagonal_secundaria(matriz):
    soma = 0
    n = len(matriz) - 1
    for i in range(n, -1, -1):
        soma += matriz[n-i][i]
    return soma

def soma_de_todos_os_elementos(matriz):
    soma = 0
    for linha in matriz:
        soma += sum(linha)
    return soma

def main():
    arq = input()
    matriz = ler_arquivo_matriz(arq)
    print(soma_da_primeira_coluna(matriz))
    print(soma_da_diagonal_principal(matriz))
    print(soma_da_diagonal_secundaria(matriz))
    print(soma_de_todos_os_elementos(matriz))

if __name__ == "__main__":
    main()