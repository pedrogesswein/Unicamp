def criar_lista(requisitos, estilos):
    lista_estilos = []
    posicoes = []
    for i, e in enumerate(estilos):
        if e in requisitos:
            lista_estilos.append(e)
            posicoes.append(i)
    return lista_estilos, posicoes


def achar_menores_grupos(lista_estilos, posicoes, x):
    grupos = []
    indices = []
    sequencia = []
    for i, tipo in enumerate(lista_estilos):
        if tipo not in sequencia:
            sequencia.append(tipo)
            indices.append(posicoes[i])
            if len(sequencia) == x:
                divisao = []
                for local in indices:
                    divisao.append(local)
                grupos.append(divisao)

        else:
            if tipo == sequencia[0]:
                indices.pop(0)
                if len(sequencia) == x:
                    indices.append(posicoes[i])
                    sequencia.remove(tipo)
                    sequencia.append(tipo)
                    divisao = []
                    for local in indices:
                        divisao.append(local)
                    grupos.append(divisao)
                    break

            else:
                for p, item in enumerate(sequencia):
                    if item == tipo:
                        indices.pop(p)
                        break
            
            indices.append(posicoes[i])
            sequencia.remove(tipo)
            sequencia.append(tipo)
    #breakpoint()
    return grupos


def comparar_grupos(grupos, y):
    tamanho = y
    menores = []
    for ordem in grupos:
        maior = max(ordem)
        menor = min(ordem)
        t = maior - menor
        if tamanho > t:
            tamanho = t
            menores = []
            menores.append(ordem)
        elif tamanho == t:
            menores.append(ordem)
    
    m = y
    for ordem in menores:
        minimo = min(ordem)
        if minimo < m:
            m = minimo
            final = ordem
    #breakpoint()
    return final, tamanho+1


def saida(bandas, estilos, final, t):
    if t == 1:
        print(f"Menor trecho tem {t} show:")
    else:
        print(f"Menor trecho tem {t} shows:")

    for i in range(final[0], final[-1]+1):
        print(f"- {bandas[i]} ({estilos[i]})")


def main():
    x = int(input())
    requisitos = set(input().split())
    y = int(input())
    estilos = []
    bandas = []
    for _ in range(y):
        b, e = input().split()
        estilos.append(e)
        bandas.append(b)
    
    lista_estilos, posicoes = criar_lista(requisitos, estilos)

    grupos = achar_menores_grupos(lista_estilos, posicoes, x)

    final, t = comparar_grupos(grupos, y)

    saida(bandas, estilos, final, t)

main()