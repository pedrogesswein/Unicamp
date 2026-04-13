import math

def ler_trajetoria():
    """
    Lê os dados de telemetria da entrada padrão.
    A entrada contém o número N de leituras, a velocidade máxima V_max
    e N linhas com instante t, coordenada x e coordenada y.
    Devolve a velocidade máxima e uma lista de tuplas (t, x, y).

    Exemplo de uso: v_max, leituras = ler_trajetoria()
    """

    N = int(input())
    v_max = float(input())
    tuplas = []
    for n in range(N):
        t, coordenada_x, coordenada_y = input().split()

        t = int(t)
        coordenada_x = float(coordenada_x)
        coordenada_y = float(coordenada_y)

        ponto = (t, coordenada_x, coordenada_y)
        tuplas.append(ponto)
    
    return v_max, tuplas
    

def distancia(x1, y1, x2, y2):
    """
    Recebe as coordenadas de dois pontos (x1, y1) e (x2, y2).
    Devolve a distância euclidiana entre eles.

    Exemplo: distancia(0, 0, 3, 4) devolve 5.0.
    """
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    

def detectar_corrompidas(leituras, v_max):
    """
    Recebe uma lista de tuplas (t, x, y) representando as leituras
    de telemetria e a velocidade máxima da sonda.
    Devolve uma lista de booleanos de mesmo tamanho, onde True
    indica que a leitura correspondente é corrompida.
    A primeira e a última leitura são sempre válidas (False).

    Exemplo de uso: corrompidas = detectar_corrompidas(leituras, v_max)
    """

    q = len(leituras)
    status = []
    for h in range(q):
        corrompida = False
        if h == 0 or h == q - 1:
            status.append(corrompida)
            ultimo_dado_nao_corrompido = leituras[h]

        else:
            c1 = ultimo_dado_nao_corrompido
            c2 = leituras[h]

            d = distancia(c1[1], c1[2], c2[1], c2[2])
            v = d / (c2[0] - c1[0])

            if v > v_max:
                corrompida = True
                status.append(corrompida)

            else:
                status.append(corrompida)
                ultimo_dado_nao_corrompido = leituras[h]

    
    return status


def interpolar(xa, ya, ta, xb, yb, tb, t):
    """
    Recebe as coordenadas e instantes de dois pontos válidos
    (xa, ya) no instante ta e (xb, yb) no instante tb,
    e o instante t de uma leitura corrompida (ta < t < tb).
    Devolve um par x, y com as coordenadas interpoladas.

    Exemplo: interpolar(0, 0, 0, 10, 10, 4, 2) devolve 5.0, 5.0.
    """

    x_corrigido = xa + (xb - xa)*((t - ta)/(tb - ta))

    y_corrigido = ya + (yb - ya)*((t - ta)/(tb - ta))

    return x_corrigido, y_corrigido



def reconstruir(leituras, corrompidas):
    """
    Recebe uma lista de tuplas (t, x, y) representando as leituras
    de telemetria e uma lista de booleanos indicando quais leituras
    são corrompidas.
    Devolve uma nova lista de tuplas (t, x, y) com a trajetória
    corrigida, substituindo leituras corrompidas por valores
    interpolados.

    Exemplo de uso: corrigida = reconstruir(leituras, corrompidas)
    """
    reconstruidas = []
    indice = 0
    q = len(leituras)
    for r in range(q):
        if r == 0 or r == q - 1:
            reconstruidas.append(leituras[r])
            indice += 1

        else:
            if corrompidas[r] == False:
                reconstruidas.append(leituras[r])
                indice += 1

            else:            
                for resto in range(r, q):
                    if corrompidas[resto] == False:
                        c_antes = reconstruidas[indice - 1]
                        c_depois = leituras[resto]
                        c_atual = leituras[r]

                        x_corrigido, y_corrigido  = interpolar(c_antes[1], c_antes[2], c_antes[0], c_depois[1], c_depois[2], c_depois[0], c_atual[0])

                        ponto = (c_atual[0], x_corrigido, y_corrigido)
                        reconstruidas.append(ponto)
                        indice += 1
                        break

    return reconstruidas


def max_variacao(valores):
    """
    Recebe uma lista de números (com pelo menos dois elementos).
    Devolve a maior diferença absoluta entre dois elementos
    consecutivos da lista.

    Exemplo: max_variacao([1.0, 3.0, 2.0, 5.0]) devolve 3.0,
    pois |5.0 - 2.0| = 3.0 é a maior variação consecutiva.
    """
    maior_variacao = 0
    for v in range(1, len(valores)):
        v1 = valores[v - 1]
        v2 = valores[v]

        variacao1 = v2 - v1
        variacao2 = abs(v1 - v2)
        if variacao1 > variacao2:
           maior = variacao1
        else:
            maior = variacao2

        if maior > maior_variacao:
            maior_variacao = maior

    return maior_variacao
