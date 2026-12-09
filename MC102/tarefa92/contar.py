def ler_arquivo(nome_entrada):
    """
    Lê o arquivo de entrada e devolve uma matriz com os valores 255 ou 0.
    """
    with open(nome_entrada) as arquivo:
        matriz = []
        for i, linha in enumerate(arquivo):
            if i > 3:    
                lista = []
                for coluna in linha.split():
                    if coluna != " " and coluna != "\n":
                        lista.append(int(coluna))
                matriz.append(lista)
    return matriz

def percorrer_matriz(matriz):
    """
    Essa função percorre todos os pixels da matriz. Assim que ela encontra um pixel 
    preto, ela contabiliza +1 colônias, pois cada pixel preto encontrado deve obrigatóriamente
    pertencer à uma nova colônia, pelo fato da última ter sido 'apagada'.
    """
    contagem = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == 0:
                contagem += 1
                esconder_colonia(matriz, i, j)
    return contagem

def esconder_colonia(matriz, i, j):
    """
    Essa é a função recursiva!
    Assim que um pixel preto é encontrado, a função é chamada para verificar se ele tem 
    algum outro pixel preto adjcente. Se não tiver mais nenhum (caso base) ela transforma 
    o pixel analisado em branco e para a recursão. Se houver um pixel preto adjacente, ela 
    'passa' para esse pixel e analisa os adjacentes referentes à ele (o anterior vira branco). 
    Isso se repete até não haver mais nenhum pixel preto adjacente à nenhuma referência!

    Entrada:
        - A matriz completa
        - A linha da matriz onde o pixel está (i)
        - A coluna da matriz onde o pixel está (j)

    Saída:
        - Ela não faz nenhum return, mas ela altera o pixel preto para branco.
            - Logo, pode se dizer que a saída são pixels brancos no lugar de pretos.

    Caso básico:
        - O único caso básico é quando um pixel preto 'referência' tem todos os seus
        pixels adjacentes brancos.

    Redução do caso geral em instâncias menores:
        - O caso geral seria um pixel com um ou mais 0's adjacentes. Nesse caso, uma
        instância menor seria ir para cada um dos pixels adjacentes e verificar se eles são 
        rodeados por 255's (caso básico). Se sim, conseguimos reduzir a complexidade do caso,
        senão, repete-se a recursão até alcançar o caso básico.
    """
    c, b, e, d = verificar_adjacentes(matriz, i, j)

    if c=='branco' and b=='branco' and e=='branco' and d=='branco':
        matriz[i][j] = 255
    else:
        if c=='preto':
            matriz[i-1][j] = 255
            esconder_colonia(matriz, i-1, j)
        if b=='preto':
            matriz[i+1][j] = 255
            esconder_colonia(matriz, i+1, j)
        if e=='preto':
            matriz[i][j-1] = 255
            esconder_colonia(matriz, i, j-1)
        if d=='preto':
            matriz[i][j+1] = 255
            esconder_colonia(matriz, i, j+1)

def verificar_adjacentes(matriz, i, j):
    """
    Essa função serve para verificar se o pixel adjacente em questão:
        c = cima
        b = baixo
        e = esquerda
        d = direita
    faz parte da matriz e se ele é preto ou branco. Para não dar problema de indexação na matriz,
    mesmo que um pixel esteja fora da matriz i.e.'não exista', ele recebe o valor 0 = branco, de maneira
    que a recursão não prossiga para uma área que não temos dados.
    """
    c = 'branco'
    b = 'branco'
    e = 'branco'
    d = 'branco'
    if i-1 >= 0:
        if matriz[i-1][j] == 0:
            c = 'preto'
    if i+1 <= len(matriz)-1:
        if matriz[i+1][j] == 0:
            b = 'preto'
    if j-1 >= 0:
        if matriz[i][j-1] == 0:
            e = 'preto'
    if j+1 <= len(matriz[i])-1:
        if matriz[i][j+1] == 0:
            d = 'preto'
    return c, b, e, d
    
def main():
    """
    Para analizar cada pixel de uma imagem binarizada, precisamos percorrer cada pixel
    da matriz e verificar se ele é branco ou preto. Ao achar um pixel preto, iniciamos
    uma recursão que vai perseguir cada pixel preto adjacente e irá transformá-lo em 
    um branco. A cada encontro com um pixel preto, contamos +1 colônias.
    """
    nome_entrada = input()

    matriz = ler_arquivo(nome_entrada)

    n_colonias = percorrer_matriz(matriz)

    print(f"A imagem tem {n_colonias} colônias.")

main()