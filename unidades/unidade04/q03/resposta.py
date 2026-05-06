# ler uma sequência de nomes
lista_nomes = []
nome = input()
while nome != "-":
    lista_nomes.append(nome)
    nome = input()

# guardar as iniciais
lista_iniciais = []
for nome in lista_nomes:
    inicial = nome[0]
    if inicial not in lista_iniciais:
        lista_iniciais.append(inicial)

print(" ".join(lista_iniciais)) # Novidade!! (Devolve os itens da lista com um espaço entre eles)