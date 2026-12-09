def main():
    operador = input()
    while operador != "F":
        n1 = float(input())
        n2 = float(input())
        if operador == "+":
            resultado = n1 + n2
        elif operador == "-":
            resultado = n1 - n2

        print(f"{resultado:.2f}")
        operador = input()

if __name__ == "__main__":
    main()