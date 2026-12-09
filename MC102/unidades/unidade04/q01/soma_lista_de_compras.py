def main():

    soma = 0.0
    while True:
        valor = float(input())

        if valor >= 0:
            soma += valor

        else:
            break

    print(soma)

if __name__ == "__main__":
    main()