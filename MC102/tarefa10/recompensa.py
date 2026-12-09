def probabilidade(n, x, e):
    if n == 0:
        if x == 0:
            return (1/6)**e
        else:
            return 0
    else:
        if x <= 6*n:    
            if x == 0:
                return (1/6)**e
            else:
                chance = 0
                for valor in range(1, 7):
                    if (x - valor) >= 0:
                        chance += probabilidade(n-1, x-valor, e+1)
                return chance
        else:
            return 0   

def main():
    n, x = input().split()

    odd = probabilidade(int(n), int(x), 0)
    print(f"{odd:.3f}")

main()