def ler_arquivo(arq):
    with open(arq) as arquivo:
        matriz = []
        for linha in arquivo:
            lista = []
            for coluna in linha.split():
                if coluna != " " and coluna != "\n":
                    lista.append(complex(coluna))
            matriz.append(lista)
    return matriz

def calcular_conjunta(matriz):
    conjugada = []
    for i in range(len(matriz)):
        linha = []
        for complexo in matriz[i]:
            zi = str(int(-1 * complexo.imag))
            conj = zi + "j"
            zr = str(int(complexo.real))
            zstr = zr + conj
            z = complex(zstr)
            linha.append(z)
        conjugada.append(linha)
    return conjugada

def trocar_linhas_colunas(matriz):
    transposta = []
    for j in range (len(matriz[0])):
        coluna = []
        for i in range(len(matriz)):
            coluna.append(matriz[i][j])
        transposta.append(coluna)
    return transposta

def saida(transposta):
    for i in range(len(transposta)):
        for j in range(len(transposta[i])):
                print(transposta[i][j], end=" ")
        print()

def main():
    arq = input()
    matriz = ler_arquivo(arq)
    conjugada = calcular_conjunta(matriz)
    transposta = trocar_linhas_colunas(conjugada)
    saida(transposta)

if __name__ == "__main__":
    main()