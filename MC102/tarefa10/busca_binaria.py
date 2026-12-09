def quantidade(lista, x, q, i, f):
    if i == f:
        if lista[i] == x:
            return q+1
        else:
            return q
    else:
        m = (i + f) // 2
        return quantidade(lista, x, q, i, m) + quantidade(lista, x, q, m+1, f) 

def main():
    sequencia = input().split()
    x = int(input())
    lista = []
    for num in sequencia:
        lista.append(int(num))

    print(quantidade(lista, x, 0, 0, len(lista)-1))

main()