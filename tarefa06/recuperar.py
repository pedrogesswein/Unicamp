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
    'Compara o status de cada item em logs para decidir qual está faltando.'
    'Adiciona os dados faltantes na lista corrigida de vendas.'
    'Deixa vazio o espaço para o código. Isso será decidido depois.'
    # Assumindo que o primeiro e o último item em logs estão presentes em vendas:

    vendas_corrigidas = []
    if False in status:
        for i in range(len(logs)):
            if status[i] == True:
                vendas_corrigidas.append(vendas[0])
                vendas.pop(0)

            else: 
                dado_falta = logs[i]
                hora, estoque_d, estoque_c, valor_soma = dado_falta
                ed = int(estoque_d)
                ec = int(estoque_c)
                vs = float(valor_soma)

                dado_antes = logs[i - 1]
                ed_antes = int(dado_antes[1])
                ec_antes = int(dado_antes[2])
                valor_antes = float(dado_antes[3])         
                
                if ed == ed_antes and ec == ec_antes:
                    continue
                else:
                    if ed < ed_antes:
                        tipo = "dinossauro"
                    elif ec < ec_antes:
                        tipo = "carro"

                    valor_item = vs - valor_antes

                    codigo = "-"

                    dado_corrigido = (hora,codigo,tipo,valor_item)
                    vendas_corrigidas.append(dado_corrigido)

    return vendas_corrigidas

def corrigindo_codigo(vendas_corrigidas):
    vendas_restauradas = []
    codigos = []
    for v in range(len(vendas_corrigidas)):
        hora, codigo, tipo, valor = vendas_corrigidas[v]

        if codigo != "-":
            codigos.append(codigo)
        
        else:
            c_antes = codigos[v - 1]
            
            caracteres = list(c_antes)
            n = len(caracteres)
            nhalf = n//2
            base = int(c_antes[:nhalf])
            
            if c_antes != (f"{base}{base}"):
                novo_codigo = (f"{base}{base}")
                codigos.append(novo_codigo)

            else:
                for u in range(v, len(codigo)):
                    if codigo[u] != "-":    
                        c_depois = codigo[u]

                base_depois = int(c_depois[nhalf])
                if base_depois - base >= 1:
                    base += 1
                    novo_codigo = (f"{base}{base}")
                    codigos.append(novo_codigo)
                
            dado_restaurado = (f"{hora},{novo_codigo},{tipo},{valor:.2f}")
            vendas_restauradas.append(dado_restaurado)

    return vendas_restauradas

def main():
    'Compara o número de itens nos arquivos e restitui as vendas deletadas.'
    'Restitui os valores procurando padrões "engraçados"'

    vendas, logs = leitura_arquivos()

    status = comparar_dados(vendas, logs)

    vendas_corrigidas = correcao(status, vendas, logs)

    vendas_restauradas = corrigindo_codigo(vendas_corrigidas)

    for i in range(len(vendas_restauradas)):
        print(vendas_restauradas[i])

main()