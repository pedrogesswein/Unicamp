def divisor(m, a, b):
    if a % b == 0:
        return m * b
    elif b % a == 0:
        return m * a
    else:
        if a > b:
            for num in range(2, b):
                if (a % num == 0) and (b % num == 0):
                    return divisor(m*num, a//num, b//num)
        else:
            for num in range(2, a):
                if (a % num == 0) and (b % num == 0):
                    return divisor(m*num, a//num, b//num)
        return m
        
def main():
    a, b = input().split()

    print(divisor(1, int(a), int(b)))

main()