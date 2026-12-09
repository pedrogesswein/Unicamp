# leia uma sequência de valores de itens
lista_compras = []
valor = float(input())
while valor >= 0:
    lista_compras.append(valor)
    valor = float(input())

# somar todos os valores da lista
soma = 0.0
for valor in lista_compras:
    soma += valor
print(soma)