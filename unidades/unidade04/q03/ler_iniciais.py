def main():
    nome = ""
    nomes = []
    while nome != "-":
        nome = input()
        if nome != "-":
            nomes.append(nome)


    iniciais = []
    for n in nomes:
        if n[0] not in iniciais:
            iniciais.append(n[0])
        else:
            continue

    for i in iniciais:
        print(i, end=" ")

if __name__ == "__main__":
    main()
