"""
FIXME: Como cada artigo seria melhor representado utilizando um dicionário, 
onde cada índice seria uma das informações principais (id, ano, referências, 
título,...), a coleção será representada como uma lista. Foi decidido assim,
pois um conjunto não consegue guardar dicionários. Também optou-se por tornar 
as listas nos artigos em conjuntos, assim a busca por itens específicos se 
torna mais rápida. 
"""

import json
from types import SimpleNamespace


def criar_colecao():
    # FIXME: modifique conforme a sua descrição acima
    """
    Demosntração da ideia de organização da coleção:
        colecao = [
            {
                'id' : ...,
                'titulo' : ...,
                'autores' : {...},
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
        "autores" : set(item["autores"]),
        "palavras-chave" : set(item["palavras-chave"]),
        "ano" : item["ano"],
        "referencias" : set(item["referencias"])
    }
    return artigo


def obter_nome_artigo(colecao, id_artigo):
    for artigo in colecao:
        if artigo["id"] == id_artigo:
            nome_artigo = artigo["titulo"]
    return nome_artigo


def carregar_arquivo(colecao, nome_arquivo):
    with open(nome_arquivo, encoding="utf-8") as arquivo:
        lista_artigos = json.load(arquivo)

    # FIXME: carregue a lista de artigos lidos na sua coleção
    for item in lista_artigos:
        artigo = criar_artigo(item)
        colecao.append(artigo) 


def obter_numero_artigos(colecao):
    numero_artigos = len(colecao)
    return numero_artigos


def obter_palavras(colecao):
    conjunto = set()
    for artigo in colecao:
        for palavra in artigo["palavras-chave"]:
            if palavra not in conjunto:
                conjunto.add(palavra)
    lista = list(conjunto)
    palavras_distintas = sorted(lista)
    return palavras_distintas


def obter_principais_autores(colecao):
    autors = {}
    for artigo in colecao:
        for autor in artigo["autores"]:
            if autor not in autors:
                autors[f"{autor}"] = 1
            elif autor in autors:
                autors[f"{autor}"] += 1
    max_publicacoes = 0
    for escritor in autors:
        if autors[f"{escritor}"] > max_publicacoes:
            max_publicacoes = autors[f"{escritor}"]
    maiores_autores = []
    for pessoa, quantidade in autors.items():
        if quantidade == max_publicacoes:
            maiores_autores.append(pessoa)
    autores_ordenada = sorted(maiores_autores)
    return max_publicacoes, autores_ordenada


def obter_referencias_orfas(colecao):
    orfas = []
    id_artigos = set()
    for artigo in colecao:
        id_artigos.add(artigo["id"])
    for artigo in colecao: 
        for referencia in artigo["referencias"]:
            if referencia not in id_artigos:
                orfas.append(referencia)
                id_artigos.add(referencia)
    orfas_ordenadas = sorted(orfas)
    return orfas_ordenadas


def buscar_citacoes(colecao, id_artigo):
    lista_artigos = []
    for artigo in colecao:
        if id_artigo in artigo["referencias"]:
            lista_artigos.append(artigo["id"])
    return lista_artigos


def buscar_palavras(colecao, consulta):
    lista_artigos = []
    for palavras in consulta:
        for artigo in colecao:
            for chave in palavras:
                if chave in artigo["palavras-chave"]:
                    pertence = True
                else:
                    pertence = False
                    break      
            if pertence:
                if artigo["id"] not in lista_artigos:
                    lista_artigos.append(artigo["id"])
    return lista_artigos

def inserir_artigo(colecao, id_artigo, titulo, autores, ano, palavras, referencias):
    artigo = {
        "id" : id_artigo,
        "titulo" : titulo,
        "autores" : set(autores),
        "palavras-chave" : set(palavras),
        "ano" : ano,
        "referencias" : set(referencias)
    }
    for item in colecao:
        if item["id"] == id_artigo:
            return False
    colecao.append(artigo)
    return True

def remover_artigo(colecao, id_artigo):
    for artigo in colecao:
        if artigo["id"] == id_artigo:
            colecao.remove(artigo)
            return True


def alterar_palavras(colecao, id_artigo, palavras_novas):
    for artigo in colecao:
        if artigo["id"] == id_artigo:
            artigo["palavras-chave"] = set(palavras_novas)
            return True

def alterar_referencias(colecao, id_artigo, referencias_novas):
    for artigo in colecao:
        if artigo["id"] == id_artigo:
            artigo["referencias"] = set(referencias_novas)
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
                    "autores" : sorted(list(artigo["autores"])),
                    "palavras-chave" : sorted(list(artigo["palavras-chave"])),
                    "ano" : int(artigo["ano"]),
                    "referencias" : sorted(list(artigo["referencias"]))
                }
                lista_artigos.append(novo_artigo)
    return lista_artigos

def gravar_arquivo(colecao, nome_arquivo):
    # FIXME: prepare uma lista de arquivos no formato do arquivo JSON
    lista_artigos = formato_JSON(colecao)
    breakpoint()
    with open(nome_arquivo, "w") as arquivo:
        json.dump(lista_artigos, arquivo, indent=2, ensure_ascii=False)
        return True