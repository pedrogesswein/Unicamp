def leitura_arquivos():
    'Recebe os dados presentes nos aquivos "vendas" e "log".'
    'Cria listas com esses dados.'
    
    dv = str(input())
    dl = str(input())

    vendas = []
    logs = []
    with open(dv) as arquivo:
        for linha in arquivo:
            hora, código, tipo, valor = linha.split(",")
            dado_venda = (hora, código, tipo, valor)
            vendas.append(dado_venda)

    with open(dl) as arquivo:
        for linha in arquivo:
            hora, estoque_d, estoque_c, valor_total = linha.split(",")
            dado_log = (hora, estoque_d, estoque_c, valor_total)
            logs.append(dado_log)

    return vendas, logs

def comparar_dados(vendas, logs):
    'Recebe as listas da leitura e identifica quais dados em logs não estao em vendas.'
    'Devolve uma lista com o status de cada item na lista logs.'

    nv = len(vendas)
    nl = len(logs)
    horarios_logs = []
    horarios_vendas = []
    status = []

    if nv == nl:
        situacao = "O arquivo está completo."
        status.append(situacao)

    else:
        for j in range(nv):
            dado_v = vendas[j]
            data_v = dado_v[0]
            horarios_vendas.append(data_v)

        for i in range(nl):
            dado_l = logs[i]
            data_l = dado_l[0]
            horarios_logs.append(data_l)

            if horarios_logs[i] in horarios_vendas:
                presente = True
                status.append(presente)
            else:
                presente = False
                status.append(presente)

    return status

def correcao(status, vendas, logs):
    e_dinossauros = 0
    e_carros = 0
    valor_soma = 0
    vendas_corrigidas = []
    for i in range(len(logs)):
        if status[i] == True:
            vendas.corrigidas.append(vendas[0])
            vendas.pop(0)
            dado_presente = logs[i]
            hora, estoque_d, estoque_c, valor_total = dado_presente.plit(",")
            e_dinossauros

        else: 
            dado_falta = logs[i]
            hora, estoque_d, estoque_c, valor_total = dado_falta.plit(",")

    return vendas_corrigidas


def main():
    'Compara o número de itens nos arquivos e restitui as vendas deletadas.'
    'Restitui os valores procurando padrões "engraçados"'

    vendas, logs = leitura_arquivos()

    status = comparar_dados(vendas, logs)

    print(vendas)
    print(logs)
    print(status)

main()