def main():
    n = int(input())
    divisores = []
    for divisor in range(2, n):
        if n%divisor == 0:
            divisores.append(divisor)

    for d in divisores:
        print(d, end=" ")


if __name__ == "__main__":
    main()