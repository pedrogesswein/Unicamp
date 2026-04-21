def ler_arquivo():
    'Lê o arquivo indicado na entrada e devolve uma lista contendo suas informações.'
    
    av = str(input())

    vendas = []
    with open(av) as arquivo:
        for linha in arquivo:
            hora, codigo, tipo, valor = linha.split(",")
            dado_venda = (hora, codigo, tipo, valor)
            vendas.append(dado_venda)

    return vendas

def filtrar_vendas(vendas):
    'Filtra as horas inteiras dentro do arquivo.'
    'Conta o número de vendas realizadas naquela hora.'
    'Cria e devolve duas listas sincronizadas contendo as informações acima.'

    horas = []
    n_vendas = []

    for v in range(len(vendas)):
        d, codigo, tipo, valor = vendas[v]

        hora, minutos = d.split("h")

        if hora not in horas:
            horas.append(hora)

    for h in horas:
        contagem = 0
        for v in range(len(vendas)):
            d, codigo, tipo, valor = vendas[v]

            hora, minutos = d.split("h")

            if hora == h:
                contagem += 1

        n_vendas.append(contagem)

    return horas, n_vendas

def contar(n_vendas, vendas):
    'Conta o valor total vendido de um certo tipo em uma determinada hora.'
    'Devolve uma lista, para cada tipo, contendo esse valor total sincronizado com sua respectiva hora.'

    venda_c = []
    venda_d = []

    for n in n_vendas:
        vc = 0
        vd = 0
        for i in range(n):
            h, codigo, tipo, valor = vendas[0]

            if tipo == "carro":
                vc += float(valor)

            elif tipo == "dinossauro":
                vd += float(valor)

            vendas.pop(0)

        venda_c.append(vc)
        venda_d.append(vd)

    return venda_c, venda_d

def organizar(horas, vendas_c, vendas_d):
    'Organiza e reúne em um único pacote a hora de referência e o valor total do tipo vendido.'
    'Devolve uma lista para cada tipo, contendo os pacotes.'

    vco = []
    vdo = []

    horas_c = []
    horas_d = []
    for t in horas:
        horas_c.append(t)
        horas_d.append(t)

    for h in range(len(horas)):
        if vendas_c[h] != 0:
            grupo = (horas[h],vendas_c[h])
            vco.append(grupo)

        if vendas_d[h] != 0:
            grupo = (horas[h],vendas_d[h])
            vdo.append(grupo)

    return vco, vdo
            
def obter_maximo(lista):
    'Encontra o valor máximo dentro de uma lista.'
    'Devolve esse valor máximo.'

    maximo = 0

    valores = []
    for v in range(len(lista)):
        hora, valor = lista[v]
        valores.append(float(valor))

    for item in valores:
        if item > maximo:
            maximo = item

    return maximo

def ordenar(vco, vdo):
    'Recebe as listas com os pacotes de informação e as ordena.'
    'A odem é: maior valor primeiro'
    'Devolve duas listas idênticas às de referência, mas agora ordenada com a hora de maior venda primeiro, seguindo uma ordem decrescente.'

    final_c = []
    final_d = []

    valor_c = []
    lista_c = []
    for n in range(len(vco)):
        dado_n = vco[n]
        v = float(dado_n[1])
        valor_c.append(v)
        lista_c.append(vco[n])

    valor_d = []
    lista_d = []
    for n in range(len(vdo)):
        dado_n = vdo[n]
        v = float(dado_n[1])
        valor_d.append(v)
        lista_d.append(vdo[n])

    while lista_c != []:
        for i in range(len(vco)):
            if valor_c[i] == obter_maximo(lista_c):
                final_c.append(vco[i])
                lista_c.remove(vco[i])

    while lista_d != []:
        for i in range(len(vdo)):
            if valor_d[i] == obter_maximo(lista_d):
                final_d.append(vdo[i])
                lista_d.remove(vdo[i])
            

    return final_c, final_d

def saida(final_c, final_d):
    'Recebe as listas ordenadas e formula a saída.'
    'Apresenta os dados conforme o exigido.'

    print("Carros: ")
    if final_c != []:
        for c in range(len(final_c)):
            hora, valor = final_c[c]
            print(f"{hora}h: {valor:.02f}")

    print("")

    print("Dinossauros:")
    if  final_d != []:
        for d in range(len(final_d)):
            hora, valor = final_d[d]
            print(f"{hora}h: {valor:.02f}")

def main():
    # Ler o arquivo de vendas e devolver uma lista das suas informações. 
    # Criar uma lista que devolve o número de vendas em um respectivo horário: 
    #   - Filtrar quais horários pertencem a uma hora cheia. 
    #   - Devolver uma lista com as horas cheias (pivôs).
    #  Contar o valor dos itens de cada tipo que foram vendidos em cada horário:
    #   - Para cada tipo, somar o valor total da venda naquele horário. 
    #   - Devolver uma lista contendo o valor total vendido de cada tipo por horário. (Deve estar sincronizada com a lista de horas) 
    # Saída:
    #   - Devolver uma resposta diferente para cada tipo.
    #   - Relacionar o horário com o valor total vendido daquele tipo.

    vendas = ler_arquivo()

    horas, n_vendas = filtrar_vendas(vendas)

    venda_c, venda_d = contar(n_vendas, vendas)

    vco, vdo = organizar(horas, venda_c, venda_d)

    final_c, final_d = ordenar(vco, vdo)

    saida(final_c, final_d)

main()