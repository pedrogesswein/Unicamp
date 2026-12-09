def sequencia(n):
    lista = [None] * (n + 1)
    return achar_elemento(n, lista)

def achar_elemento(n, lista):
    if lista[n] == None:
        if n == 1:
            lista[n] = 1
        elif n == 2:
            lista[n] = 2
        elif n == 3:
            lista[n] = 3
        else:
            lista[n] = achar_elemento(n-1, lista) + 2*achar_elemento(n-2, lista) + 3*achar_elemento(n-3, lista)
    return lista[n]

def main():
    n = int(input())

    print(sequencia(n))

main()