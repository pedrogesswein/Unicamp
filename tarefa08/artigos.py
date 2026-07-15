"""
FIXME: Como cada artigo seria melhor representado utilizando um dicionário, 
onde cada índice seria uma das informações principais (id, ano, referências, 
título,...), a coleção será representada como uma lista. Foi decidido assim,
pois um conjunto não consegue guardar dicionários. Também optou-se por tornar 
as listas nos artigos em conjuntos, assim a busca por itens específicos se 
torna mais rápida. 
"""

import json


def criar_colecao():
    # FIXME: modifique conforme a sua descrição acima
    """
    Demosntração da ideia de organização da coleção:
        colecao = [
            {
                'id' : ...,
                'titulo' : ...,
                'autores' : [...],
                'palavras-chave' : {...},
                'ano' : ...,
                'referencias' : {...}
            },
            {...},
            {...},
            ...
        ]
    """
    colecao = []
    return colecao


def criar_artigo(item):
    #Eu decidi criar uma função para adicionar os arquivos na colecao. 
    #Achei melhor transformar as listas em conjuntos para facilitar buscas futuras.
    artigo = {
        "id" : item["id"],
        "titulo" : item["titulo"],
        "autores" : item["autores"],
        "palavras-chave" : set(item["palavras-chave"]),
        "ano" : item["ano"],
        "referencias" : set(item["referencias"])
    }
    return artigo


def criar_dicionarios_auxiliares(): #Parte da correção proposta
    dic_autores = {}
    dic_referencias = {}
    dic_palavras = {}
    return dic_autores, dic_referencias, dic_palavras


def implementar_auxiliares(p, item, dic_autores, dic_referencias, dic_palavras): #Parte da correção proposta
    for a in item["autores"]:
        if a not in dic_autores:
            dic_autores[f"{a}"] = [p]
        else:
            dic_autores[f"{a}"].append(p)  
    for r in item["referencias"]:
        if str(r) not in dic_referencias:
            dic_referencias[f"{r}"] = [p]
        else:
            dic_referencias[f"{r}"].append(p)
    for w in item["palavras-chave"]:
        if w not in dic_palavras:
            dic_palavras[f"{w}"] = [p]
        else:
            dic_palavras[f"{w}"].append(p)


def obter_nome_artigo(colecao, id_artigo):
    for artigo in colecao:
        if artigo["id"] == id_artigo:
            nome_artigo = artigo["titulo"]
    return nome_artigo


def carregar_arquivo(colecao, nome_arquivo, dic_autores, dic_referencias, dic_palavras):
    with open(nome_arquivo, encoding="utf-8") as arquivo:
        lista_artigos = json.load(arquivo)

    # FIXME: carregue a lista de artigos lidos na sua coleção
    for p, item in enumerate(lista_artigos):
        artigo = criar_artigo(item)
        implementar_auxiliares(p, item, dic_autores, dic_referencias, dic_palavras) #Parte da correção proposta
        colecao.append(artigo)


def obter_numero_artigos(colecao):
    numero_artigos = len(colecao)
    return numero_artigos


def obter_palavras(dic_palavras):
    lista = []
    for palavra in dic_palavras:
        lista.append(palavra)
    return sorted(lista)


def obter_principais_autores(dic_autores):
    lista = []
    n = 0
    for autor, publicacoes in dic_autores.items():
        if len(publicacoes) > n:
            n = len(publicacoes)
    for autor, publicacoes in dic_autores.items():
        if len(publicacoes) == n:
            lista.append(autor)
    return n, sorted(lista)


def obter_referencias_orfas(colecao, dic_referencias):
    codigos = set()
    for artigo in colecao:
        codigos.add(artigo["id"])
    lista = []
    for referencia in dic_referencias:
        if int(referencia) not in codigos:
            lista.append(referencia)
    return sorted(lista)


def buscar_citacoes(colecao, dic_referencias, id_artigo):
    lista = []
    for i in dic_referencias[f"{id_artigo}"]:
        lista.append(colecao[i]["id"])
    breakpoint()
    return lista


def buscar_palavras(colecao, dic_palavras, consulta):
    lista = []
    for palavras in consulta:
        pertence = []
        for chave in palavras:
            pertence += dic_palavras[f"{chave}"]
        for i in pertence:
            if pertence.count(i) == len(palavras):
                if colecao[i]["id"] not in lista:
                    lista.append(colecao[i]["id"])
    return lista


def inserir_artigo(colecao, id_artigo, titulo, autores, ano, palavras, referencias, dic_autores, dic_referencias, dic_palavras):
    artigo = {
        "id" : id_artigo,
        "titulo" : titulo,
        "autores" : list(autores),
        "palavras-chave" : set(palavras),
        "ano" : ano,
        "referencias" : set(referencias)
    }
    for item in colecao:
        if item["id"] == id_artigo:
            return False
    colecao.append(artigo)
    implementar_auxiliares(len(colecao)-1, artigo, dic_autores, dic_referencias, dic_palavras)
    return True


def remover_itens_dos_dicionarios(p, n, artigo, dic_autores, dic_referencias, dic_palavras): #Parte da correção proposta
    for a in artigo["autores"]:
        dic_autores[f"{a}"].remove(p)
    for r in artigo["referencias"]:
        dic_referencias[f"{r}"].remove(p)   
    for w in artigo["palavras-chave"]:
        dic_palavras[f"{w}"].remove(p)

    for i in range(p+1, n+1):
        for a in dic_autores:
            if i in dic_autores[f"{a}"]:
                dic_autores[f"{a}"].remove(i)
                dic_autores[f"{a}"].append(i-1)
        for r in dic_referencias:
            if i in dic_referencias[f"{r}"]:
                dic_referencias[f"{r}"].remove(i)
                dic_referencias[f"{r}"].append(i-1) 
        for w in dic_palavras:
            if i in dic_palavras[f"{w}"]:
                dic_palavras[f"{w}"].remove(i)
                dic_palavras[f"{w}"].append(i-1)


def remover_artigo(colecao, id_artigo, dic_autores, dic_referencias, dic_palavras):
    for p, artigo in enumerate(colecao):
        if artigo["id"] == id_artigo:
            colecao.remove(artigo)
            remover_itens_dos_dicionarios(p, len(colecao), artigo, dic_autores, dic_referencias, dic_palavras)
            return True


def alterar_palavras(colecao, id_artigo, palavras_novas, dic_palavras):
    for p, artigo in enumerate(colecao):
        if artigo["id"] == id_artigo:
            removidas = artigo["palavras-chave"] - set(palavras_novas)
            artigo["palavras-chave"] = set(palavras_novas)
            for palavra in palavras_novas:
                if palavra not in dic_palavras:
                    dic_palavras[f"{palavra}"] = [p]
                else:
                    if p not in dic_palavras[f"{palavra}"]:
                        dic_palavras[f"{palavra}"].append(p)
           
            for palavra in list(removidas):
                dic_palavras[f"{palavra}"].remove(p)
            return True


def alterar_referencias(colecao, id_artigo, referencias_novas, dic_referencias):
    for p, artigo in enumerate(colecao):
        if artigo["id"] == id_artigo:
            removidas = artigo["referencias"] - set(referencias_novas)
            artigo["referencias"] = set(referencias_novas)     
            for referencia in referencias_novas:
                if str(referencia) not in dic_referencias:
                    dic_referencias[f"{referencia}"] = [p]
                else:
                    if p not in dic_referencias[f"{referencia}"]:
                        dic_referencias[f"{referencia}"].append(p)
            for referencia in removidas:
                dic_referencias[f"{referencia}"].remove(p) 
            return True


def formato_JSON(colecao):
    lista_artigos = []
    codigos = []
    for artigo in colecao:
        codigos.append(artigo["id"])
    for codigo in sorted(codigos):
        for artigo in colecao:
            if artigo["id"] == codigo:
                novo_artigo = {
                    "id" : int(artigo["id"]),
                    "titulo" : str(artigo["titulo"]),
                    "autores" : list(artigo["autores"]),
                    "palavras-chave" : sorted(list(artigo["palavras-chave"])),
                    "ano" : int(artigo["ano"]),
                    "referencias" : sorted(list(artigo["referencias"]))
                }
                lista_artigos.append(novo_artigo)
    return lista_artigos


def gravar_arquivo(colecao, nome_arquivo):
    # FIXME: prepare uma lista de arquivos no formato do arquivo JSON
    lista_artigos = formato_JSON(colecao)
    with open(nome_arquivo, "w") as arquivo:
        json.dump(lista_artigos, arquivo, indent=2, ensure_ascii=False)
        return True