def desenhar(n, lista):
    if lista[n-1] == None:
        if n == 1:
            lista[n-1] = [
            [' ', '/', '\\', ' '],
            ['/', '_', '_', '\\']
        ]
        else:
            desenho = []
            for _ in range(2**n):   
                desenho.append([' '] * 2**(n+1)) 
            
            for linha in range(0, (2**n)//2):
                for coluna in range(2**(n-1), (2**(n-1))+((2**(n+1))//2)):
                    desenho[linha][coluna] = desenhar(n-1, lista)[linha][coluna-(2**(n-1))]
            
            for linha in range((2**n)//2, 2**n):
                for coluna in range(0, 2**(n+1)):
                    if coluna < (2**(n+1))//2:
                        desenho[linha][coluna] = desenhar(n-1, lista)[linha-((2**n)//2)][coluna]
                    else:
                        desenho[linha][coluna] = desenhar(n-1, lista)[linha-((2**n)//2)][coluna-((2**(n+1))//2)]
            lista[n-1] = desenho
    return lista[n-1]

def main():
    n = int(input())

    lista_triangulos = []
    for _ in range(n):
        lista_triangulos.append(None)

    desenho = desenhar(n, lista_triangulos)

    for linha in desenho:
        for item in linha:
            print(item, end="")
        print()

main()