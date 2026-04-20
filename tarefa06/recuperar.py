def leitura_arquivos():
    'Recebe os dados presentes nos aquivos "vendas" e "log".'
    'Cria listas com esses dados.'
    
    dv = str(input())
    dl = str(input())

    vendas = []
    logs = []
    with open(dv) as arquivo:
        for linha in arquivo:
            hora, codigo, tipo, valor = linha.split(",")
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
    tipo_vendas = []
    status = []
    ec = []
    ed = []

    if nv == nl:
        for p in range(nv):
            presente = True
            status.append(presente)

    else:
        for j in range(nv):
            dado_v = vendas[j]
            data_v = dado_v[0]
            tipo_vendas = dado_v[3]
            horarios_vendas.append(data_v)

        for i in range(nl):
            dado_l = logs[i]
            data_l = dado_l[0]
            ec.append(dado_l[3])
            ed.append(dado_l[2])
            horarios_logs.append(data_l)

            if i > 0:
                for e in range(len(ec)):
                    if ec[e] < ec[e - 1]:
                        tipo_logs = "carro"

                    elif ed[e] < ed[e - 1]:
                        tipo_logs = "dinossauro"
                
                if horarios_logs[i] in horarios_vendas:
                    if horarios_logs[i] != horarios_logs[i - 1]:
                        presente = True
                        status.append(presente)
                    
                    elif horarios_logs[i] == horarios_logs[i - 1]:
                        if tipo_logs[i] == 
               
               
               
               
                if horarios_logs[i] in horarios_vendas and horarios_logs[i] != horarios_logs[i - 1]:
                    presente = True
                    status.append(presente)

                elif horarios_logs[i] in horarios_vendas and horarios_logs[i] == horarios_logs[i - 1]:
                    presente = False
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
    else:
        for venda in vendas:
            vendas_corrigidas.append(venda)

    return vendas_corrigidas

def corrigindo_codigo(vendas_corrigidas):
    'Recebe a lista "vendas_corrigidas" e separa os códigos que precisam ser corrigidos.'
    'Lê os códigos "-" e tenda decifrar o número engraçado eliminado.'
    'Devolve uma lista contendo somente os dados que tiveram seus códigos restaurados.' 
    
    codigos_copia = []
    for w in range(len(vendas_corrigidas)):
        hora, codigo, tipo, v = vendas_corrigidas[w]
        codigos_copia.append(codigo)
    
    vendas_restauradas = []
    codigos_corrigidos = []
    for v in range(len(vendas_corrigidas)):
        hora, codigo, tipo, valor = vendas_corrigidas[v]

        if codigo != "-":
            codigos_corrigidos.append(codigos_copia[v])
        
        else:
            # Assumindo que o primeiro sempre está correto:
            c_antes = int(codigos_corrigidos[v - 1])

            caracteres = list(str(c_antes))
            n = len(caracteres)

            if n % 2 == 0:
                nhalf = n//2
                base = str(c_antes)[:nhalf]
                
                if c_antes < int(f"{base}{base}"):
                    novo_codigo = (f"{base}{base}")
                    codigos_corrigidos.append(novo_codigo)

                else:
                    base = int(base) + 1
                    novo_codigo = (f"{base}{base}")
                    codigos_corrigidos.append(novo_codigo)

            else:
                nhalf = n//2
                base = 0
                for t in range(nhalf + 1):
                    base += 10**t

                novo_codigo = (f"{base}{base}")
                codigos_corrigidos.append(novo_codigo)

            dado_restaurado = (f"{hora},{novo_codigo},{tipo},{valor:.2f}")
            vendas_restauradas.append(dado_restaurado)

    return vendas_restauradas

def main():
    # Ler os arquivos de vendas e logs - Fazer listas rspectivas contendo todas as informações.
    # Comparar as listas para checar se estão completas:
    #   - Devolver uma lista booleana atribuindo a presença para cada item na lista logs. 
    #   - Subfunção para comparar as listas. 
    # Corrigir a lista vendas com os itens faltantes - Devolver uma lista vendas quase completa (faltando os codigos)
    # Corrigir e integrar os codigos faltantes - Devolver as linhas faltantes da lista vendas original. 

    vendas, logs = leitura_arquivos()

    status = comparar_dados(vendas, logs)

    vendas_corrigidas = correcao(status, vendas, logs)

    vendas_restauradas = corrigindo_codigo(vendas_corrigidas)

    for i in range(len(vendas_restauradas)):
        print(vendas_restauradas[i])

main()