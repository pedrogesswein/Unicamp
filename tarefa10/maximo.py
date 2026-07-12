def achar_maior_elemento(lista, i, f):
    if i == f:
        return lista[i]
    else:
        meio = (i + f) // 2
        A = achar_maior_elemento(lista, i, meio)
        B = achar_maior_elemento(lista, meio + 1, f)

        if A >= B:
            return A
        elif B >= A: 
            return B

def main():
    sequencia = input().split()
    lista = []
    for num in sequencia:
        lista.append(int(num))

    maior = achar_maior_elemento(lista, 0, len(lista)-1)

    print(maior)

main()