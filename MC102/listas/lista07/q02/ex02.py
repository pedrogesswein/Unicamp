def ler_arquivo():
    with open(input()) as arquivo:
        matriz = []
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != " " and coluna != "\n":
                    lista.append(int(coluna))
            matriz.append(lista)
    return matriz

def verificar_tamanho(matriz):
    i = len(matriz)
    j = len(matriz[0])
    if i == j:
        status = True
    else:
        status = False
    return status

def comparar_linhas_colunas(matriz):
    for i in range (len(matriz)):
        linha = matriz[i]
        coluna = []
        for j in range(len(matriz)):
            coluna.append(matriz[j][i])
        if linha == coluna:
            status = True
        else: 
            status = False
            break
        return status

def saida(status):
    if status:
        print("É simétrica")
    else:
        print("Não é simétrica")

def main():
    matriz = ler_arquivo()
    status1 = verificar_tamanho(matriz)
    if status1:
        status2 = comparar_linhas_colunas(matriz)
        saida(status2)
    else: 
        saida(status1)

if __name__ == "__main__":
    main()