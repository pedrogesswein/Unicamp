def probabilidade(n, x, e):
    if x <= 6*n:    
        if x == 0:
            return (1/6)**e
        else:
            chance = 0
            for valor in range(1, 7):
                if (x - valor) >= 0:
                    chance += probabilidade(n-1, x-valor, e+1)
            return chance      
    elif n == 0:
        return (1/6)**e

def main():
    n, x = input().split()

    odd = probabilidade(int(n), int(x), 0)
    print(f"{odd:.3f}")

main()