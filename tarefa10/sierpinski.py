def desenhar(n):
    if n == 1:
        return [
        [' ', '/', '\\', ' '],
        ['/', '_', '_', '\\']
    ]
    else:
        desenho = []
        for _ in range(2**n):   
            desenho.append([' '] * 2**(n+1)) 
        
        for linha in range(0, (2**n)//2):
            for coluna in range(2**(n-1), (2**(n-1))+((2**(n+1))//2)):
                desenho[linha][coluna] = desenhar(n-1)[linha][coluna-(2**(n-1))]
        
        for linha in range((2**n)//2, 2**n):
            for coluna in range(0, 2**(n+1)):
                if coluna < (2**(n+1))//2:
                    desenho[linha][coluna] = desenhar(n-1)[linha-((2**n)//2)][coluna]
                else:
                    desenho[linha][coluna] = desenhar(n-1)[linha-((2**n)//2)][coluna-((2**(n+1))//2)]
        return desenho

def main():
    n = int(input())

    desenho = desenhar(n)

    for linha in desenho:
        for item in linha:
            print(item, end="")
        print()

main()