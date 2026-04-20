def ler_arquivo():
    av = str(input())

    vendas = []
    with open(av) as arquivo:
        for linha in arquivo:
            hora, codigo, tipo, valor = linha.split(",")
            dado_venda = (hora, codigo, tipo, valor)
            vendas.append(dado_venda)

    return vendas

def filtrar_vendas(vendas):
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
    vco = []
    vdo = []

    horas_c = []
    horas_d = []
    for t in horas:
        horas_c.append(t)
        horas_d.append(t)

    for h in range(len(horas)):
        if vendas_c[h] == 0:
            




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

    print(horas)
    print(venda_c)
    print(venda_d)

main()