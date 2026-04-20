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
            dado_venda = (hora, codigo, tipo, valor)
            vendas.append(dado_venda)

    with open(dl) as arquivo:
        for linha in arquivo:
            hora, estoque_d, estoque_c, valor_total = linha.split(",")
            dado_log = (hora, estoque_d, estoque_c, valor_total)
            logs.append(dado_log)

    return vendas, logs

def comparar_hora(hv, hl):
    'Recebe as listas de horários e os compara.'
    'Devolve uma lista indicando quais horários de logs estão presentes em vendas.'

    status_hora =[]
    if len(hv) == 2:
        for h in range(len(hl)):
            if (h == 0) or (h == len(hl) - 1):
                status_hora.append(True)

            else:
                status_hora.append(False)

    else:
        for h in hl:
            if h in hv:
                status_hora.append(True)
            
            else:
                status_hora.append(False)

    return status_hora
                
def comparar_tipo(tv, tl):
    'Recebe as listas de tipos e os compara.'
    'Devolve uma lista indicando os itens de logs cujos tipos estão presentes em vendas.'

    status_tipo = []
    if len(tv) == 2:
        for t in range(len(tl)):
            if (t == 0) or (t == len(tl) - 1):
                status_tipo.append(True)

            else:
                status_tipo.append(False)

    else:
        for t in tl:
            if t in tv:
                status_tipo.append(True)
            
            else:
                status_tipo.append(False)

    return status_tipo

def comparar_preço(pv, pl):
    'Recebe as listas de preços e os compara.'
    'Devolve uma lista indicando os itens de logs cujos preços estão presentes em vendas.'

    status_preço = []
    if len(pv) == 2:
        for p in range(len(pl)):
            if (p == 0) or (p == len(pl) - 1):
                status_preço.append(True)

            else:
                status_preço.append(False)

    else:
        for p in pl:
            if p in pv:
                status_preço.append(True)

            else:
                status_preço.append(False)

    return status_preço

def comparar_listas(vendas, logs):
    'Recebe as listas criadas na entrada e as compara.'
    'Devolve uma lista booleana indicando a presença de cada item de logs em vendas.'

    hora_vendas = []
    codigo_vendas = []
    tipo_vendas = []
    preço_vendas = []
    for v in range(len(vendas)):
        hv, c, tv, pv = vendas[v]
        hora_vendas.append(hv)
        codigo_vendas.append(c)
        tipo_vendas.append(tv)
        preço_vendas.append(float(pv))

    hora_logs = []
    tipo_logs = []
    preço_logs = []
    for l in range(len(logs)):
        hl, ed, ec, vt = logs[l]
        hora_logs.append(hl)

        if l > 0:
            hl_a, ed_a, ec_a, vt_a = logs[l - 1]
            
            if int(ed) < int(ed_a):
                tl = "dinossauro"
            elif int(ec) < int(ec_a):
                tl = "carro"

            tipo_logs.append(tl)

            pl = float(vt) - float(vt_a)
            preço_logs.append(pl)

        else:
            tipo_logs.append(tipo_vendas[0])
            preço_logs.append(preço_vendas[0])

    status_hora = comparar_hora(hora_vendas, hora_logs)

    status_tipo = comparar_tipo(tipo_vendas, tipo_logs)

    status_preço = comparar_preço(preço_vendas, preço_logs)

    status = []
   
    for i in range(len(logs)):
        if len(vendas) == len(logs):
            status.append(True)

        else:
            if (i == 0) or (i == len(logs) - 1):
                status.append(True)

            else:
                if (status_hora[i] == True) and (status_tipo[i] == True) and (status_preço[i] == True):
                    status.append(True)

                else:
                    status.append(False)

    return status

def correçao(status, vendas, logs):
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
                hora, estoque_d, estoque_c, valor_soma = logs[i]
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

    status = comparar_listas(vendas, logs)

    vendas_corrigidas = correçao(status, vendas, logs)

    vendas_restauradas = corrigindo_codigo(vendas_corrigidas)

    for i in range(len(vendas_restauradas)):
        print(vendas_restauradas[i])

main()