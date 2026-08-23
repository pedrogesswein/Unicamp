def ordenar(lista, i, f):
    if i != f:
        i_pivo, n = particionar(lista, i, f)
        end = i_pivo -1
        start = i_pivo +n +1
        if end > i:
            ordenar(lista, i, end)
        if start < f:    
            ordenar(lista, start, f)

def particionar(lista, i, f):   
    i_pivo = i
    pivo = lista[i]
    for p in range(i, f+1):
        if lista[p] < pivo:
            lista[i_pivo] = lista[p]
            i_pivo += 1
            if len(lista) > 2:
                for m in range(p-1, i_pivo-1, -1):
                    lista[m+1] = lista[m] 
    lista[i_pivo] = pivo
    n = -1
    for p in range(i, f+1):
        if lista[p] == pivo:
            n += 1
            if p > i_pivo:
                lista[p] = lista[i_pivo+n]
                lista[i_pivo+n] = pivo
    return i_pivo, n
    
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
        lista.append(int(num))
    
    ordenar(lista, 0, len(lista)-1)

    for num in lista:
        print(num ,end=" ")

main()