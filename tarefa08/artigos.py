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
        colecao = {
            'colecao' : [    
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
                        ],
            'dic_autores' : {},
            'dic_palavras' : {},
            'dic_referencias : {}
        }
    """
    colecao = {
        'colecao' : [],
        'dic_autores' : {},
        'dic_palavras' : {},
        'dic_referencias' : {}
    }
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


def implementar(colecao, p, artigo):
    colecao["colecao"].append(artigo)
    for a in artigo["autores"]:
        if a not in colecao["dic_autores"]:
            colecao["dic_autores"][f"{a}"] = [p]
        else:
            colecao["dic_autores"][f"{a}"].append(p)
    for r in artigo["referencias"]:
        if str(r) not in colecao["dic_referencias"]:
            colecao["dic_referencias"][f"{r}"] = [p]
        else:
            colecao["dic_referencias"][f"{r}"].append(p)
    for w in artigo["palavras-chave"]:
        if w not in colecao["dic_palavras"]:
            colecao["dic_palavras"][f"{w}"] = [p]
        else:
            colecao["dic_palavras"][f"{w}"].append(p)


def obter_nome_artigo(colecao, id_artigo):
    for artigo in colecao["colecao"]:
        if artigo["id"] == id_artigo:
            nome_artigo = artigo["titulo"]
    return nome_artigo


def carregar_arquivo(colecao, nome_arquivo):
    with open(nome_arquivo, encoding="utf-8") as arquivo:
        lista_artigos = json.load(arquivo)

    # FIXME: carregue a lista de artigos lidos na sua coleção
    for p, item in enumerate(lista_artigos):
        artigo = criar_artigo(item)
        implementar(colecao, p, artigo)


def obter_numero_artigos(colecao):
    numero_artigos = len(colecao["colecao"])
    return numero_artigos


def obter_palavras(colecao):
    lista = []
    for palavra in colecao["dic_palavras"]:
        lista.append(palavra)
    return sorted(lista)


def obter_principais_autores(colecao):
    lista = []
    n = 0
    for autor, publicacoes in colecao["dic_autores"].items():
        if len(publicacoes) > n:
            n = len(publicacoes)
    for autor, publicacoes in colecao["dic_autores"].items():
        if len(publicacoes) == n:
            lista.append(autor)
    return n, sorted(lista)


def obter_referencias_orfas(colecao):
    codigos = set()
    for artigo in colecao["colecao"]:
        codigos.add(artigo["id"])
    lista = []
    for referencia in colecao["dic_referencias"]:
        if int(referencia) not in codigos:
            lista.append(int(referencia))
    return sorted(lista)


def buscar_citacoes(colecao, id_artigo):
    lista = []
    if str(id_artigo) in colecao["dic_referencias"]:
        for i in colecao["dic_referencias"][f"{id_artigo}"]:
            lista.append(colecao["colecao"][i]["id"])
    return sorted(lista)


def buscar_palavras(colecao, consulta):
    lista = []
    for palavras in consulta:
        pertence = []
        for chave in palavras:
            pertence += colecao["dic_palavras"][f"{chave}"]
        for i in pertence:
            if pertence.count(i) == len(palavras):
                if colecao["colecao"][i]["id"] not in lista:
                    lista.append(colecao["colecao"][i]["id"])
    return lista


def inserir_artigo(colecao, id_artigo, titulo, autores, ano, palavras, referencias):
    artigo = {
        "id" : id_artigo,
        "titulo" : titulo,
        "autores" : list(autores),
        "palavras-chave" : set(palavras),
        "ano" : ano,
        "referencias" : set(referencias)
    }
    for item in colecao["colecao"]:
        if item["id"] == id_artigo:
            return False
    implementar(colecao, len(colecao["colecao"]), artigo)
    return True


def remover_itens(colecao, p, artigo):
    colecao["colecao"].remove(artigo)
    
    for a in artigo["autores"]:
        colecao["dic_autores"][f"{a}"].remove(p)
        if not colecao["dic_autores"][f"{a}"]:
            del colecao["dic_autores"][f"{a}"]
    for r in artigo["referencias"]:
        colecao["dic_referencias"][f"{r}"].remove(p)
        if not colecao["dic_referencias"][f"{r}"]:
            del colecao["dic_referencias"][f"{r}"]
    for w in artigo["palavras-chave"]:
        colecao["dic_palavras"][f"{w}"].remove(p)
        if not colecao["dic_palavras"][f"{w}"]:
            del colecao["dic_palavras"][f"{w}"]

    n = len(colecao["colecao"])
    for i in range(p+1, n+1):
        for a in colecao["dic_autores"]:
            if i in colecao["dic_autores"][f"{a}"]:
                colecao["dic_autores"][f"{a}"].remove(i)
                colecao["dic_autores"][f"{a}"].append(i-1)
        for r in colecao["dic_referencias"]:
            if i in colecao["dic_referencias"][f"{r}"]:
                colecao["dic_referencias"][f"{r}"].remove(i)
                colecao["dic_referencias"][f"{r}"].append(i-1) 
        for w in colecao["dic_palavras"]:
            if i in colecao["dic_palavras"][f"{w}"]:
                colecao["dic_palavras"][f"{w}"].remove(i)
                colecao["dic_palavras"][f"{w}"].append(i-1)


def remover_artigo(colecao, id_artigo):
    for p, artigo in enumerate(colecao["colecao"]):
        if artigo["id"] == id_artigo:
            remover_itens(colecao, p, artigo)
            return True


def alterar_palavras(colecao, id_artigo, palavras_novas):
    for p, artigo in enumerate(colecao["colecao"]):
        if artigo["id"] == id_artigo:
            removidas = artigo["palavras-chave"] - set(palavras_novas)
            artigo["palavras-chave"] = set(palavras_novas)
            for palavra in palavras_novas:
                if palavra not in colecao["dic_palavras"]:
                    colecao["dic_palavras"][f"{palavra}"] = [p]
                else:
                    if p not in colecao["dic_palavras"][f"{palavra}"]:
                        colecao["dic_palavras"][f"{palavra}"].append(p)
           
            for palavra in removidas:
                colecao["dic_palavras"][f"{palavra}"].remove(p)
            return True


def alterar_referencias(colecao, id_artigo, referencias_novas):
    for p, artigo in enumerate(colecao["colecao"]):
        if artigo["id"] == id_artigo:
            removidas = artigo["referencias"] - set(referencias_novas)
            artigo["referencias"] = set(referencias_novas)     
            for referencia in referencias_novas:
                if str(referencia) not in colecao["dic_referencias"]:
                    colecao["dic_referencias"][f"{referencia}"] = [p]
                else:
                    if p not in colecao["dic_referencias"][f"{referencia}"]:
                        colecao["dic_referencias"][f"{referencia}"].append(p)
            
            for referencia in removidas:
                colecao["dic_referencias"][f"{referencia}"].remove(p) 
            return True


def formato_JSON(colecao):
    lista_artigos = []
    codigos = []
    for artigo in colecao["colecao"]:
        codigos.append(artigo["id"])
    for codigo in sorted(codigos):
        for artigo in colecao["colecao"]:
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