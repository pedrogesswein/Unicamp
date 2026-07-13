def particionar(lista, pivo):

    ordenar(lista, 0, len(lista) - 1)

    for i_pivo, valor in enumerate(lista):
        if valor == pivo:
            return i_pivo

def ordenar(lista, i, f):
    if i < f:   
        m = (i + f) // 2
        ordenar(lista, i, m)
        ordenar(lista, m+1, f)
        mesclar(lista, i, m, f)
        
def mesclar(lista, i, m, f):
    for p in range(m+1):
        if lista[i+p] > lista[f-p]:
            save = lista[i+p]
            lista[i+p] = lista[f-p]
            lista[f-p] = save

def main():
    sequencia = input().split()
    lista = []
    for num in sequencia:
        lista.append(num)
    
    print(particionar(lista, lista[0]))

main()